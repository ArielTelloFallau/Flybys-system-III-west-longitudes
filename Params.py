# Params.py
# author: Neil Baker
# Project: Spice
from reportlab.lib.randomtext import PRINTING

### SWITCHES ###
GET_S3L = True
PLOT_FLYBY = False
SAVE_FLYBY_TRAJECTORY = True
CALCULATE_DETECTOR_SHAPES = False
TWOD_PLOTS = False
GET_THETA_PHI = False

### PATHS ###
path = "Juno_Flyby_Coords/europa_juno_092922_model_data/juno_europa_092922.txt"

### BASIC PARAMETERS ###
N = 1000                            # number of points to split the flyby into
RE = 1560.800                       # km, since this is what is returned by spkpos()
plot_min = -4
plot_max = 4
num_detectors = 5                   # ensure N is divisible by this number
min_radius = 0.3                    # capture all particles within this distance to the line (Europa radii)

### GALILEO ###
GALILEO_UTC_START = ['1996 Dec 19 06:32', '1997 Nov 6 20:30', '1997 Dec 16 11:45',      '1998 Feb 09 00:00'     ,'1998 Mar 29 13:05', '1998 May 31 21:12', '1998 Sep 26 03:40',      '1998 Nov 22 11:00'          ,'1999 Feb 1 02:00', '2000 Jan 3 17:45']
GALILEO_UTC_END = ['1996 Dec 19 07:10', '1997 Nov 6 21:00', '1997 Dec 16 12:15',        '1998 Mar 28 00:00'     ,'1998 Mar 29 13:40', '1998 May 31 21:30', '1998 Sep 26 04:20',      '1998 Nov 22 12:00'        ,'1999 Feb 1 02:38', '2000 Jan 3 18:15']

GALILEO_FLYBY_NAMES = ['GALILEO', 'E4', 'E11', 'E12',     'E13'   , 'E14', 'E15', 'E17',     'E18'     ,'E19', 'E26']
GALILEO_ID = '-77'
CORRECT_GALILEOs = [157, 223, 118,  0   ,184, 293, 138,    0    ,256, 2]

### JUNO ###
JUNO_UTC = ['2022 Sep 29 09:36:29']
JUNO_UTC_START = ['2022 Sep 29 09:25']
JUNO_UTC_STARTNEW = ['2022-09-29T09:36:29']
JUNO_UTC_END = ['2022 Sep 29 09:45']
JUNO_UTC_ENDNEW = ['2022-09-29T09:45']
JUNO_FLYBY_NAMES = ['JUNO', 'Europa 45']
JUNO_ID = '-61'
CORRECT_JUNOs = [136]

### JUICE ###
'EL SEGUNDO ES A MAX DISTANCE BELOW'
JUICE_UTC_START = ['2032 Jul 02 00:01', '2032 Jul 16 00:01']
JUICE_UTC_END = ['2032 Jul 02 23:59', '2032 Jul 16 23:59']
JUICE_ID = '-28'
JUICE_FLYBY_NAMES = ['JUICE', '7E1', '8E2']


#---------------------------------------------------------------------
'ALL CLIPPER DATA UPDATED CANGAHUALA2025'
ClosestApproach=['2031-03-07T02:41:01', '2031-03-27T14:04:12', '2031-05-27T13:03:43', '2031-06-17T20:05:24', '2031-07-09T03:15:10',
                 '2031-07-30T10:43:49', '2031-08-20T18:12:39', '2031-09-11T01:40:59', '2031-10-02T09:11:00', '2031-10-23T21:47:36',
                 '2031-11-14T05:19:15', '2031-12-05T12:59:00', '2032-01-20T16:47:48', '2032-02-11T00:30:00', '2032-03-03T07:57:28',
                 '2032-03-24T16:00:49', '2032-04-11T10:50:20', '2032-04-26T00:02:03', '2032-05-13T13:43:25', '2032-05-28T02:42:10',
                 '2032-06-14T16:08:23', '2032-06-29T04:57:31', '2032-07-16T18:42:00', '2032-07-31T08:16:10', '2032-08-18T02:45:39',
                 '2032-09-01T07:28:29', '2033-05-27T16:04:58', '2033-06-14T16:25:42', '2033-06-28T11:00:14', '2033-07-16T11:51:18',
                 '2033-07-30T06:35:35', '2033-08-13T11:36:12', '2033-08-27T16:32:04', '2033-09-10T21:27:06', '2033-09-25T02:21:46',
                 '2033-10-09T07:15:59', '2033-10-23T12:10:02', '2033-11-06T16:59:30', '2033-11-20T20:39:55', '2033-12-15T07:33:38',
                 '2034-01-09T04:16:24', '2034-01-23T08:45:04', '2034-02-06T13:26:48', '2034-03-03T10:01:27', '2034-03-28T06:32:25',
                 '2034-04-11T11:13:36', '2034-04-25T16:07:08', '2034-05-09T20:46:26', '2034-05-24T01:40:00', '2034-06-07T06:36:07',
                 '2034-06-21T11:32:54', '2034-07-05T16:30:06', '2034-07-20T03:32:05']

Names=['04E01','05E02','08E03','09E04','10E05','11E06','12E07','13E08','14E09','15E10','16E11','17E12','19E13','20E14',
       '21E15','22E16','23E17','24E18','25E19','26E20','27E21','28E22','29E23','30E24','31E25','32E26','49E27','50E28',
       '51E29','52E30','53E31','54E32','55E33','56E34','57E35','58E36','59E37','60E38','61E39','63E40','65E41','66E42',
       '67E43','69E44','71E45','72E46','73E47','74E48','75E49','76E50','77E51','78E52','79E53']
CORRECT_CLIPPERStotal = [180.2, 270.8, 185.9, 8.3, 186.4, 354.3, 162, 330, 137, 139.8, 305.9, 107.6, 243.7, 44.5, 213.1, 2.8, 4, 333.5, 139.1, 115.5, 289.1, 270.3, 74.3, 30.8, 42.3, 282.9, 150.8, 334.4, 180.4, 347.8, 188.5 ,59.5, 293.1, 167.1, 41.4, 276, 150.7, 27.8, 301.9, 212.7, 169, 57.3, 298.7, 259.5, 222.4, 104.1, 339.3, 222, 97.1, 330.8, 204.2 ,77.3, 115.8]

import pandas as pd
import numpy as np

titles=['flyby ID','T closest approach', 'system 3 east']
dataframeclipper=pd.DataFrame()
dataframeclipper['flyby ID']= Names
dataframeclipper['T closest approach']= pd.to_datetime(ClosestApproach)
from datetime import timedelta
delta = timedelta(minutes=30)
dataframeclipper['Beginning']=dataframeclipper['T closest approach']-delta
dataframeclipper['End']=dataframeclipper['T closest approach']+delta
dataframeclipper['system 3 east']= CORRECT_CLIPPERStotal
dataframeclipper['system 3 WEST']= 360*np.ones(len(CORRECT_CLIPPERStotal))-CORRECT_CLIPPERStotal

'max distance below'
#print(dataframeclipper)
filtered_df = dataframeclipper.loc[dataframeclipper['system 3 WEST'] > 10  ]
filtered_df = filtered_df.loc[filtered_df['system 3 WEST'] < 50  ]
dataframeclippermaxbelow=filtered_df
#print(dataframeclippermaxbelow)

'max distance above'
filtered_df = dataframeclipper.loc[dataframeclipper['system 3 WEST'] > 175  ]
filtered_df = filtered_df.loc[filtered_df['system 3 WEST'] < 215  ]
dataframeclippermaxabove=filtered_df
#print(dataframeclippermaxabove)
#-----------------------------------------------------------------------

### Clipper max distance below###
CLIPPER_BELOW_UTC_START = dataframeclippermaxbelow['Beginning'].tolist()
#print(CLIPPER_BELOW_UTC_START)
CLIPPER_BELOW_UTC_END = dataframeclippermaxbelow['End'].tolist()
CLIPPER_BELOW_FLYBY_NAMES = dataframeclippermaxbelow['flyby ID'].tolist()
print(CLIPPER_BELOW_FLYBY_NAMES)
CLIPPER_BELOW_FLYBY_NAMES.insert(0,'CLIPPER')
#CLIPPER_FLYBY_NAMES= [['CLIPPER']]+CLIPPER_FLYBY_NAMES
#print(CLIPPER_BELOW_FLYBY_NAMES)

CORRECT_CLIPPERS = dataframeclippermaxbelow['system 3 WEST'].tolist()
CLIPPER_ID='-159'




'kernels:'
# Kernel List WITHOUT CLIPPER

#Kernels = ['JUICE/naif0012.tls', 'JUICE/pck00011.tpc','JUICE/REFERENCESFRAMES.txt', 'JUICE/jup365.bsp', 'GALILEO/gll_951120_021126_raj2021.bsp', 'JUICE/juice_mat_crema_4_2b22_1_20310717_20351005_v01.bsp', 'JUNO/spk_rec_220909_221019_221027.bsp']

#Kernel List without juice'
Kernels = ['JUICE/naif0012.tls', 'JUICE/pck00011.tpc','JUICE/REFERENCESFRAMES.txt', 'GALILEO/gll_951120_021126_raj2021.bsp', 'JUNO/spk_rec_220909_221019_221027.bsp','OLDCLIPPERMAXBELOW/newdataclipper.bsp']

# Spacecraft ID dictionary
sc_names = {'-77':'Galileo', '-61':'JUNO', '-28':'JUICE', '-159':'CLIPPER'}