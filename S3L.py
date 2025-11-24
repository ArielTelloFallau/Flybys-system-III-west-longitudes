# JUICE.py
# author: Neil Baker

### IMPORTS ###
import numpy as np
import pandas as pd
import spiceypy as spice

from Library import *
import Params as p

### FUNCTIONS ###
def main():
    """main control function for the spice program"""

    if p.GET_S3L:
        # GALILEO S3L
        closest_distances, closest_times = get_distance_of_closest_approach(p.GALILEO_UTC_START, p.GALILEO_UTC_END, p.GALILEO_FLYBY_NAMES, p.GALILEO_ID)
        #print(closest_distances)
        get_S3L(closest_times, p.GALILEO_FLYBY_NAMES, p.CORRECT_GALILEOs)

        # JUNO S3L
        #closest_distances, closest_times = get_distance_of_closest_approach(['2022 Sep 29 09:06'], ['2022 Sep 29 09:46'],
                                                              #      'junooo', p.JUNO_ID)
        #print(closest_distances)
        get_S3L(p.JUNO_UTC, p.JUNO_FLYBY_NAMES, p.CORRECT_JUNOs)

        # JUICE S3L
        #closest_distances, closest_times = get_distance_of_closest_approach(p.JUICE_UTC_START, p.JUICE_UTC_END, p.JUICE_FLYBY_NAMES, p.JUICE_ID)
        #get_S3L(closest_times, p.JUICE_FLYBY_NAMES)

        # CLIPPER MAX DIST BELOW

        closest_distances, closest_times = get_distance_of_closest_approach(p.CLIPPER_BELOW_UTC_START, p.CLIPPER_BELOW_UTC_END, p.CLIPPER_BELOW_FLYBY_NAMES, p.CLIPPER_ID)
        print(closest_distances)
        get_S3L(closest_times, p.CLIPPER_BELOW_FLYBY_NAMES, p.CORRECT_CLIPPERS)

    if p.SAVE_FLYBY_TRAJECTORY :


        'CLIPPER MAX DIST BELOW'
        #closest_distances, closest_times = get_distance_of_closest_approach(p.CLIPPER_BELOW_UTC_START, p.CLIPPER_BELOW_UTC_END, p.CLIPPER_BELOW_FLYBY_NAMES, p.CLIPPER_ID)
        for i in range(len(p.CLIPPER_BELOW_UTC_START)):

            data=Trajectories(str(p.CLIPPER_BELOW_UTC_START[i]),str(p.CLIPPER_BELOW_UTC_END[i]),'EUROPA CLIPPER','EUROPA')
            datafinal=data[3][['x','y','z']]
            #print(data[3])
            #datafinal['time']=pd.to_datetime(datafinal['time'])
            datafinal.to_csv(p.CLIPPER_BELOW_FLYBY_NAMES[i+1]+'Trajectory'+'.txt', sep=' ', header=None, index=False)
            #print(data[3])
            #plt.figure()
            #plt.plot(data[0],data[1],label=p.CLIPPER_BELOW_FLYBY_NAMES[i])


        'JUNO'
       # datajuno = Trajectories(str(p.JUNO_UTC_STARTNEW[0]), str(p.JUNO_UTC_ENDNEW[0]), 'JUNO', 'EUROPA')
       # datajuno[3].to_csv('JUNO' + 'Trajectory' + '.txt', sep=' ', header=None, index=False)

        'JUICE'
        'remember change kernel to run juice'
       # datajuice = Trajectories(str(p.JUICE_UTC_START[1]), str(p.JUICE_UTC_END[1]), 'JUICE', 'EUROPA') #THE ONE THAT IS AT MAX DISTANCE BELOW
        #datafinal = datajuice[3][['x', 'y', 'z']]
       # datajuice[3].to_csv('JUICE8E2' + 'Trajectory' + '.txt', sep=' ', header=None, index=False)





    if p.PLOT_FLYBY:
        # JUNO flyby
        # plot_flyby(p.JUNO_UTC_START, p.JUNO_UTC_END, p.JUNO_ID, p.JUNO_FLYBY_NAMES)
        plot_flyby_trajectory_from_file(p.path, p.JUNO_ID, p.JUNO_FLYBY_NAMES[1])
    if p.GET_THETA_PHI:
        get_theta_phi_from_file(p.path)

### LOAD AND RUN ###
if __name__ == '__main__':

    # load kernels
    for kernel in p.Kernels:
        spice.furnsh(kernel)

    # run
    main()

    # https://naif.jpl.nasa.gov/pub/naif/JUICE/kernels/spk/ # .bsp sc trajectory not yet available for JUICE for 2032

#################################################################################################
#################################################################################################
#################################################################################################

    # function documentation
    # help(spice.str2et) # https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/cspice/str2et_c.html
    # help(spice.spkezr) # https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/cspice/spkezr_c.html
    # help(spice.reclat) # https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/cspice/reclat_c.html
    # help(spice.spkpos) # https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/cspice/spkpos_c.html

    ### SPACECRAFT POSITION KERNELS ###
    ### JUICE positional data ###
    # spice.furnsh('JUICE/juice_mat_crema_5_0b23_1_20230405_20351005_v01.bsp')
    ### Galileo positional data ###
    # spice.furnsh('GALILEO/GALILEO_951120_021126_raj2021.bsp')
    # spice.furnsh('GALILEO/GALILEO_plt_pre_2001_v00.bc')
    # spice.furnsh('GALILEO/s030916a.bsp')
    ### JUNO positional data ###
    # spice.furnsh('JUNO/')

    ### OTHER KERNELS ###
    ### leapseconds kernel ###
    # spice.furnsh('GALILEO/naif0008.tls') 
    ### planetary orientation kernel ###
    # spice.furnsh('GALILEO/pck00007.tpc')
    # spice.furnsh('JUNO/pck00010.tpc')
    ### planetary/satellite positional kernel ###
    # spice.furnsh('JUNO/de421.bsp')

