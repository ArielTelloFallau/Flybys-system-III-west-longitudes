# testing.py
# author: Neil Baker

### IMPORTS ###
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Circle
import spiceypy as spice

import Params as p

### BASIC FUNCTIONS ### 
def rotation_y(angle):
    """
    Gives the rotation matrix for a rotation about the y-axis by angle theta
    Returns an array so we can perform matrix multiplication using @
    """
    rotation_y = [[np.cos(angle), 0, np.sin(angle)], [0, 1, 0], [-np.sin(angle), 0, np.cos(angle)]]
    return rotation_y

def rotation_z(angle):
    """
    Gives the rotation matrix for a rotation about the z-axis by angle theta
    Returns an array so we can perform matrix multiplication using @
    """
    rotation_z = np.array([[np.cos(angle), -np.sin(angle), 0], [np.sin(angle), np.cos(angle), 0], [0, 0, 1]])
    return rotation_z

### FUNCTIONS ###


def Trajectories(tmin,tmax,mission,objectt):


    t = pd.date_range(start=tmin,end=tmax, periods=10000)
    tmin=spice.str2et(tmin)
    tmax=spice.str2et(tmax)
    times=np.linspace(tmin,tmax,10000)
    #times = pd.date_range(start=tmin, end=tmax, periods=10000)
    #print(str(times))
    #times=np.linspace(tmin,tmax,10000)
    #spice.str2et(tmin)
    '-----------------------------------------------------------------------------'
    #   targ       I   Target body name.
    #   et         I   Observer epoch.
    #   ref        I   Reference frame of output position vector.
    #   abcorr     I   Aberration correction flag.
    #   obs        I   Observing body name.
    #   ptarg      O   Position of target.
    #   lt         O   One way light time between observer and target.

    #abrcorr none
    #EUROPA 502
    #-159        'EUROPA CLIPPER'
    # -77         'GALILEO ORBITER'
    trajectories,_=spice.spkpos(mission,times,"EUROPAM_EUROPA_E_PHI_O",'NONE',objectt) #km
    Re=1561
    #print(trajectories)
    trajectories=trajectories/Re
    #print(trajectories)
    x = trajectories[:, 0]
    y = trajectories[:, 1]
    z = trajectories[:, 2]
    dataframefinal=pd.DataFrame()
    dataframefinal['time'] = t
    dataframefinal['x']=x
    dataframefinal['y'] = y
    dataframefinal['z'] = z
    #print(dataframefinal)

    return x,y,z, dataframefinal



def get_distance_of_closest_approach(UTC_START, UTC_END, SC_NAMES, SC_ID):
    """Takes a collection of beginning and end times corresponding to a flyby and returns the distance of closest approach and the corresponding UTC time. UTC1 should have the same shape as UTC2"""
    closest_distances = []
    closest_times = []

    # loop through UTC times and calculate the S3L for each
    for i in range(len(UTC_START)):
        # get start and end UTC time
        start = str(UTC_START[i])
        end = str(UTC_END[i])

        # get ephemeris (J2000) times
        ET_start = spice.str2et(start)
        ET_end = spice.str2et(end)

        # slice this time up
        N = 10000
        dt = (ET_end - ET_start) / N
        times = [ET_start + (dt * i) for i in range(N)]

        # calculate distance of closest approach for this flyby
        closest = [100000, None] # [distance, time (km)]
        for j, time in enumerate(times):

            # get Europa and spacecraft cartesian positions (km) relative to inertial J2000 frame
            POS_EUR = spice.spkpos('EUROPA', time, 'J2000', 'NONE', 'JUPITER')[0][0:3]
            POS_SC  = spice.spkpos(SC_ID, time, 'J2000', 'NONE', 'JUPITER')[0][0:3]

            # calculate distance of spacecraft from Europa, then subtract the radius of the planet to find the distance from the surface
            DIFF = POS_EUR - POS_SC
            DIST = np.sqrt(DIFF[0]**2 + DIFF[1]**2 + DIFF[2]**2)
            DIST = DIST - 1560
            #print(DIST)
            # decide whether to replace the old distance - if the distance at the next time is smaller
            if DIST < closest[0]:
                utc_closest = spice.et2utc(time, 'C', 0)
                closest = [DIST, utc_closest]

        # add this closest approach to the list
        closest_distances += [closest[0]]
        closest_times += [closest[1]]


        # print the closest approach distance (km) and time (instead of or in addition to returning it)
        #print(f"Closest approach: {p.sc_names[i+1]}: {closest[0]} km from Europa's surface at {closest[1]}")
    
    return closest_distances, closest_times




def get_printout(S3Ls, correct_S3Ls):
    """Reports on output data given a collection of calculated System III Longitudes"""
    errors = []

    for i, S3L in enumerate(S3Ls):
        # calculate the errors
        correct = correct_S3Ls[i]
        calculated = S3L
        error = abs(correct - S3L)
        errors += [error]
    
    # get the error data
    max_error = max(errors)
    min_error = min(errors)
    avg_error = np.average(errors)

    return errors, min_error, max_error, avg_error

def get_S3L(UTC, names, CORRECT_S3Ls=None):
    """Takes UTC times and returns the corresponding Europa System III longitudes"""
    # split names list
    mission_name = names[0]
    names = names[1:]
    # create results lists
    S3Ls = []

    # loop through UTC times and calculate the S3L for each


    for i, time in enumerate(UTC):

        # get ephemeris (J2000) time
        ET = spice.str2et(time)
        # print(ET)

        # get Europa cartesian positions (km) relative to Jupiter at these times.
        POS = spice.spkpos('EUROPA', ET, 'IAU_JUPITER', 'NONE', 'JUPITER')[0][0:3]
        # print(POS) # in km by default

        # get (r, longitude, latitude) in radians
        LONG = spice.reclat(POS)[1]

        # handle the case of negative and positive longitudes separately, converting to the S3 convention
        if LONG < 0:
            LONG = -LONG
        elif LONG > 0:
            LONG = 2*np.pi - LONG
        LONG = LONG * (180/np.pi)
        # print(LONG)

        # add to the results list
        S3Ls += [LONG]

    # get output data if correct flyby S3Ls are known
    if CORRECT_S3Ls != None:
        errors, min_error, max_error, avg_error = get_printout(S3Ls, CORRECT_S3Ls)

    # format printout
    print(f'\nThe System III Longitude(s) for {mission_name} are:')
    print('-------------------------------------------')
    for i, longitude in enumerate(S3Ls):

        if CORRECT_S3Ls != None:
            print(f'{names[i]}: {longitude} degrees - correct: {CORRECT_S3Ls[i]} degrees - error: {errors[i]} degrees')
        else:
            print(f'{names[i]}: {longitude} degrees')

    print('-------------------------------------------')


    # only print error information for flybys for which we have known S3Ls
    if CORRECT_S3Ls != None:
        print(f'\nThe minimum error is {min_error}')
        print(f'The maximum error is {max_error}')
        print(f'The average error is {avg_error}')
        print('-------------------------------------------\n')



def output_flyby_trajectory(positions, sc_name, flyby_name, start_time, end_time):
    """
    Takes flyby positional points and outputs the data to a text file in Output
    """

    filename = f"Output/{sc_name} flyby '{flyby_name}' positions"
    file = open(filename, 'w')

    # write a header
    file.write(f"{sc_name} flyby '{flyby_name}' beginning {start_time} and ending {end_time}:\n\n")
    # write each position
    for position in positions:
        file.write(f"{position[0]}\t{position[1]}\t{position[2]}\n")

def detector_shapes(positions, sc_name, flyby_name, start_time, end_time):
    """Calculates the detector box shapes needed to gather particle data in AIKEF"""

    # disect positions into p.num_detectors groups
    num_in_group = int(p.N / p.num_detectors)
    groups = [[] for i in range(p.num_detectors)] # will be of shape (num_in_group, 3)

    for i, position in enumerate(positions):
        group_index = i//num_in_group
        # make groups into list
        groups[group_index] += [[positions[i][0], positions[i][1], positions[i][2]]]
    # make groups into array
    groups = np.array(groups)

    detector_bounds = np.zeros((p.num_detectors, 6))
    # find the max and min of each dimension, in each group and use this to find the detector max and min in each dimension
    for i in range(len(groups)):
        group = groups[i]
        xs = [group[j,0] for j in range(len(group))]
        ys = [group[j,1] for j in range(len(group))]
        zs = [group[j,2] for j in range(len(group))]
        # find the position limits
        minx = min(xs)
        maxx = max(xs)
        miny = min(ys)
        maxy = max(ys)
        minz = min(zs)
        maxz = max(zs)
        # find the box detector limits (position limits +- p.min_radius) and round up to the nearest 0.1 Europa radii
        min_boxx = min(round(minx-p.min_radius, 1), round(minx-p.min_radius-0.1, 1))
        max_boxx = max(round(maxx+p.min_radius, 1), round(maxx+p.min_radius+0.1, 1))
        min_boxy = min(round(miny-p.min_radius, 1), round(minx-p.min_radius-0.1, 1))
        max_boxy = max(round(maxy+p.min_radius, 1), round(maxx+p.min_radius+0.1, 1))
        min_boxz = min(round(minz-p.min_radius, 1), round(minx-p.min_radius-0.1, 1))
        max_boxz = max(round(maxz+p.min_radius, 1), round(maxx+p.min_radius+0.1, 1))
        # add them to the list
        detector_bounds[i,0] = min_boxx
        detector_bounds[i,1] = max_boxx
        detector_bounds[i,2] = min_boxy
        detector_bounds[i,3] = max_boxy
        detector_bounds[i,4] = min_boxz
        detector_bounds[i,5] = max_boxz

    # write to file
    filename = f"Output/{sc_name} flyby '{flyby_name}' detector positions"
    file = open(filename, 'w')

    # header
    file.write(f"{sc_name} flyby '{flyby_name}' beginning {start_time} and ending {end_time}:\n\n")
    for i, detector in enumerate(detector_bounds):
        file.write(f"Detector {i+1}:\n")
        file.write("-----------\n")
        file.write(f"min_x: {detector[0]}\n")
        file.write(f"max_x: {detector[1]}\n")
        file.write(f"min_y: {detector[2]}\n")
        file.write(f"max_y: {detector[3]}\n")
        file.write(f"min_z: {detector[4]}\n")
        file.write(f"max_z: {detector[5]}\n\n")

def plot_flyby_2D(xs, ys, zs, sc_name, flyby_name): # DOESN'T WORK YET
    """Plots the positions in all three 2D-planes"""

    # PLOT XY DATA
    fig = plt.figure()
    ax = fig.add_subplot()
    ax.plot(xs, ys, color="r")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    # plot the circle
    circle = Circle((0, 0), radius=1, color='blue', alpha=0.5)
    ax.add_patch(circle)
    # ensure correct plot bounds
    ax.set_xlim([p.plot_min, p.plot_max])  
    ax.set_ylim([p.plot_min, p.plot_max]) 
    ax.set_aspect('equal')
    plt.grid()
    # save
    plt.savefig(f"Output/{sc_name} flyby {flyby_name} - XY Plane")
    plt.close()

    # PLOT XZ DATA
    fig = plt.figure()
    ax = fig.add_subplot()
    ax.plot(xs, zs, color="r")
    ax.set_xlabel("X")
    ax.set_ylabel("Z")
    # plot the circle
    circle = Circle((0, 0), radius=1, color='blue', alpha=0.5)
    ax.add_patch(circle)
    # ensure correct plot bounds
    ax.set_xlim([p.plot_min, p.plot_max])  
    ax.set_ylim([p.plot_min, p.plot_max])
    ax.set_aspect('equal') 
    plt.grid()
    # save
    plt.savefig(f"Output/{sc_name} flyby {flyby_name} - XZ Plane")
    plt.close()

    # PLOT YZ DATA
    fig = plt.figure()
    ax = fig.add_subplot()
    ax.plot(ys, zs, color="r")
    ax.set_xlabel("Y")
    ax.set_ylabel("Z")
    # plot the circle
    circle = Circle((0, 0), radius=1, color='blue', alpha=0.5)
    ax.add_patch(circle)
    # ensure correct plot bounds
    ax.set_xlim([p.plot_min, p.plot_max])  
    ax.set_ylim([p.plot_min, p.plot_max]) 
    ax.set_aspect('equal')
    plt.grid()
    # save
    plt.savefig(f"Output/{sc_name} flyby {flyby_name} - YZ Plane")
    plt.close()
    
def plot_flyby(START, END, SC_ID, FLYBY_NAMES): # DOESN'T WORK YET
    """Takes starting and ending times (UTC) and plots the trajectory between those times"""

    # loop through start/end times
    for i in range(len(START)):
        start = START[i]
        end = END[i]

        # get basic data 
        flyby_name = p.JUNO_FLYBY_NAMES[i+1]
        sc_name = p.sc_names[SC_ID]

        # convert from UTC into J2000 times
        start_J2000 = spice.str2et(start)
        end_J2000 = spice.str2et(end)

        # split the time range up into N pieces
        dt = (end_J2000 - start_J2000) / p.N
        times = [start_J2000 + dt*i for i in range(p.N)]

        # get position vectors of spacecraft from Europa at each time
        positions_norm = []
        for time in times:
            # get Europa and spacecraft cartesian positions (km) relative to Europa in Europa's frame
            # pos_sc_rel = spice.spkpos(SC_ID, time, 'IAU_EUROPA', 'NONE', 'EUROPA')[0][0:3]
            pos_sc_rel = spice.spkpos(SC_ID, time, 'IAU_EUROPA', 'NONE', 'Europa')[0][0:3]
            positions_norm.append(pos_sc_rel / p.RE)

        # get data in correct shape
        xs = [positions_norm[i][0] for i in range(len(positions_norm))]
        ys = [positions_norm[i][1] for i in range(len(positions_norm))]
        zs = [positions_norm[i][2] for i in range(len(positions_norm))]

        # print data if necessary
        if p.SAVE_FLYBY_TRAJECTORY:
            output_flyby_trajectory(positions_norm, sc_name, flyby_name, start, end)
        # calculate detector parameters if necessary
        if p.CALCULATE_DETECTOR_SHAPES:
            detector_shapes(positions_norm, sc_name, flyby_name, start, end)
        # save 2D plane figures if necessary
        if p.TWOD_PLOTS:
            plot_flyby_2D(xs, ys, zs, sc_name, flyby_name)

        # initialize figure
        fig = plt.figure()
        ax = fig.add_subplot(projection='3d')

        # some basic labeling
        ax.set_title(f"{sc_name} Flyby '{flyby_name}'")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_zlabel("z")
        ax.set_aspect('auto')
        ax.set_xlim([p.plot_min, p.plot_max])  # Set limits for the x-axis
        ax.set_ylim([p.plot_min, p.plot_max])  # Set limits for the y-axis
        ax.set_zlim([p.plot_min, p.plot_max])  # Set limits for the z-axis

        # plot the sphere
        u = np.linspace(0, 2 * np.pi, 100)
        v = np.linspace(0, np.pi, 100)
        x = np.outer(np.cos(u), np.sin(v))
        y = np.outer(np.sin(u), np.sin(v))
        z = np.outer(np.ones(np.size(u)), np.cos(v))
        ax.plot_surface(x, y, z, color="b")

        # plot and display the data
        ax.plot3D(xs, ys, zs, color="r")
        plt.draw()
        # plt.show()

        # save the images to an output file
        plt.savefig(f"Output/{sc_name} Flyby {flyby_name}")
        plt.close()

def plot_flyby_trajectory_from_file(path, sc_id, flyby_name):
    """plots a flyby trajectory in a specific format given a path
    Assume the file is organized with: J2000 \t x \t y \t z \n
    Position coordinates are in units of Europa Radii"""
    # create some lists
    xs = []
    ys = []
    zs = []
    # define the spacecraft name
    sc_name = p.sc_names[sc_id]

    # open the file in read mode
    file = open(path, "r")

    # read the data and extract into the lists
    for line in file:
        data = line[:-2].split("\t")
        xs += [float(data[1])]
        ys += [float(data[2])]
        zs += [float(data[3])]

    # plot 3D
    #########
    # initialize
    fig = plt.figure()
    ax = fig.add_subplot(projection='3d')
    # some basic labeling
    ax.set_title(f"{sc_name} Flyby '{flyby_name}'")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")
    ax.set_aspect('auto')
    ax.set_xlim([p.plot_min, p.plot_max])  # Set limits for the x-axis
    ax.set_ylim([p.plot_min, p.plot_max])  # Set limits for the y-axis
    ax.set_zlim([p.plot_min, p.plot_max])  # Set limits for the z-axis
    # plot the sphere
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(0, np.pi, 100)
    x = np.outer(np.cos(u), np.sin(v))
    y = np.outer(np.sin(u), np.sin(v))
    z = np.outer(np.ones(np.size(u)), np.cos(v))
    ax.plot_surface(x, y, z, color="b")
    # plot and display the data
    ax.plot3D(xs, ys, zs, color="r")
    plt.draw()
    # plt.show()
    # save the images to an output file
    plt.savefig(f"Output/{sc_name} Flyby {flyby_name}")
    plt.close()

    # plot 2D
    #########
    # XY
    fig = plt.figure()
    ax = fig.add_subplot()
    ax.plot(xs, ys, color="r")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    # plot the circle
    circle = Circle((0, 0), radius=1, color='blue', alpha=0.5)
    ax.add_patch(circle)
    # ensure correct plot bounds
    ax.set_xlim([p.plot_min, p.plot_max])  
    ax.set_ylim([p.plot_min, p.plot_max]) 
    ax.set_aspect('equal')
    plt.grid()
    # save
    plt.savefig(f"Output/{sc_name} flyby {flyby_name} - XY Plane")
    plt.close()

    # XZ
    fig = plt.figure()
    ax = fig.add_subplot()
    ax.plot(xs, zs, color="r")
    ax.set_xlabel("X")
    ax.set_ylabel("Z")
    # plot the circle
    circle = Circle((0, 0), radius=1, color='blue', alpha=0.5)
    ax.add_patch(circle)
    # ensure correct plot bounds
    ax.set_xlim([p.plot_min, p.plot_max])  
    ax.set_ylim([p.plot_min, p.plot_max])
    ax.set_aspect('equal') 
    plt.grid()
    # save
    plt.savefig(f"Output/{sc_name} flyby {flyby_name} - XZ Plane")
    plt.close()

    # YZ
    fig = plt.figure()
    ax = fig.add_subplot()
    ax.plot(ys, zs, color="r")
    ax.set_xlabel("Y")
    ax.set_ylabel("Z")
    # plot the circle
    circle = Circle((0, 0), radius=1, color='blue', alpha=0.5)
    ax.add_patch(circle)
    # ensure correct plot bounds
    ax.set_xlim([p.plot_min, p.plot_max])  
    ax.set_ylim([p.plot_min, p.plot_max]) 
    ax.set_aspect('equal')
    plt.grid()
    # save
    plt.savefig(f"Output/{sc_name} flyby {flyby_name} - YZ Plane")
    plt.close()

def get_theta_phi_from_file(path):
    """Returns the theta and phi in spherical coordinates associated with 
        a real flyby read from the file. We choose a distance of +-10 Europa
        radii to calculate the straight line."""
    
    # open the file in read mode
    file = open(path, "r")

    # read the data and extract into the lists
    count = 0
    for line in file:
        data = line[:-2].split("\t")
        x = float(data[1])
        y = float(data[2])
        z = float(data[3])

        distance = np.sqrt(x**2 + y**2 + z**2)
        if count == 0:
            if distance < 5:
                start = np.array([x, y, z])
                count = 1           # increment the counter to track where we are
        else:
            if distance > 5:
                end = np.array([x, y, z])
                count = 2           # increment the counter
                break

    # check if the program can continue
    if count < 2:
        print("error: flyby does not come within 5RE")
        exit()

    # calculate vector, angles
    r = end - start
    center = (end + start) / 2
    rx = r[0]
    ry = r[1]
    rz = r[2]
    theta = np.arctan2(np.sqrt(rx**2 + ry**2), rz)
    phi = np.arctan2(ry, rx)

    print(f"flyby start: ({start[0]}, {start[1]}, {start[2]})")
    print(f"flyby end: ({end[0]}, {end[1]}, {end[2]})")
    print(f"flyby center: ({center[0]}, {center[1]}, {center[2]})")
    print(f"r is ({r[0]}, {r[1]}, {r[2]})")
    print(f"theta is {theta}")
    print(f"phi is {phi}")

### LOAD AND RUN INDEPENDENTLY ###
if __name__ == '__main__':

    ### load ephemeris time J2000 kernel ###
    spice.furnsh('JUICE/naif0012.tls') 

    ### load planetary orientation kernel ###               
    spice.furnsh('JUICE/pck00011.tpc')

    ### Galileo positional data ###
    spice.furnsh('GALILEO/GALILEO_951120_021126_raj2021.bsp')
    
    # call function
    get_distance_of_closest_approach(p.GALILEO_UTC_START, p.GALILEO_UTC_END)