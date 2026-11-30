"""
Title: AEM 548 Final Project Fall 2026
Author: Eli Elstein

Due: 11/29/2026

"""

# imports
import os
from datetime import datetime
import numpy as np
from matplotlib import pyplot as plt
import random
import math


# main code
starttime = datetime.now()

# create system call and run
args = [r"C:\\Users\\eelstein\\GMAT\\bin\\GMAT.exe","--logfile",
        r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\gmatlog.txt",
        "--run", r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\project.script"]

gmatrun = r' '.join(args)

os.system(gmatrun)


# open output files
filename = "C:\\Users\\eelstein\\GMAT\\output\\rep.txt"
filename2 = "C:\\Users\\eelstein\\GMAT\\output\\spacecraft_data.gmd"
file = open(filename)
file2 = open(filename2)

# get data from output files
timelist = list()
altlist = list()
rmaglist = list()
xlist = list()
ylist = list()
zlist = list()
for i, line in enumerate(file):
    if i == 0:
        pass
    elif i == 1:
        newline = line.split()
        startday = float(newline[0])
        timelist.append(float(newline[0]) - startday)
        altlist.append(float(newline[1]))
        rmaglist.append(float(newline[2]))
        xlist.append(float(newline[4]))
        ylist.append(float(newline[5]))
        zlist.append(float(newline[6]))
    else:
        newline = line.split()
        timelist.append(float(newline[0]) - startday)
        altlist.append(float(newline[1]))
        rmaglist.append(float(newline[2]))
        xlist.append(float(newline[4]))
        ylist.append(float(newline[5]))
        zlist.append(float(newline[6]))

file.close()

time2list = list()
timestr = list()
x2list = list()
y2list = list()
z2list = list()
for i, line in enumerate(file2):
    if i == 0 or i == 1:
        pass
    elif i ==2:
        newline = line.split()
        startday = float(newline[0])
        time2list.append(float(newline[0]) - startday)
        timestr.append(newline[0])
        x2list.append(float(newline[4]))
        y2list.append(float(newline[5]))
        z2list.append(float(newline[6]))
    else:
        newline = line.split()
        time2list.append(float(newline[0]) - startday)
        timestr.append(newline[0])
        x2list.append(float(newline[4]))
        y2list.append(float(newline[5]))
        z2list.append(float(newline[6]))

file2.close()

alt2 = list()
for i, val in enumerate(time2list):
    alt2.append(math.sqrt(x2list[i]**2 + y2list[i]**2 + z2list[i]**2) - 6371)

# add noise
x = np.random.normal(0, 2, size=len(x2list))
y = np.random.normal(0, 2, size=len(y2list))
z = np.random.normal(0, 2, size=len(z2list))

xlist_noise = list()
ylist_noise = list()
zlist_noise = list()

for i, val in enumerate(x2list):
    xlist_noise.append(x2list[i] + x[i])
    ylist_noise.append(y2list[i] + y[i])
    zlist_noise.append(z2list[i] + z[i])

alt_noise = list()
for i, val in enumerate(time2list):
    alt_noise.append(math.sqrt(xlist_noise[i]**2 + ylist_noise[i]**2 + zlist_noise[i]**2) - 6371)

# add noise offset with uncorrelated lhs sampling
lhs_uc_noise = np.random.multivariate_normal([0, 0, 0], [[1, 0, 0], [0, 1, 0], [0, 0, 1]], len(x2list))
lhs_corr_noise = np.random.multivariate_normal([0, 0, 0], [[1, .5, .5], [.5, 1, .5], [.5, .5, 1]], len(x2list))

xlist_uc = list()
ylist_uc = list()
zlist_uc = list()
xlist_corr = list()
ylist_corr = list()
zlist_corr = list()

for i, val in enumerate(x2list):
    xlist_uc.append(xlist_noise[i] + lhs_uc_noise[i, 0])
    ylist_uc.append(ylist_noise[i] + lhs_uc_noise[i, 1])
    zlist_uc.append(zlist_noise[i] + lhs_uc_noise[i, 2])

for i, val in enumerate(x2list):
    xlist_corr.append(xlist_noise[i] + lhs_corr_noise[i, 0])
    ylist_corr.append(ylist_noise[i] + lhs_corr_noise[i, 1])
    zlist_corr.append(zlist_noise[i] + lhs_corr_noise[i, 2])

alt_uc = list()
for i, val in enumerate(time2list):
    alt_uc.append(math.sqrt(xlist_uc[i]**2 + ylist_uc[i]**2 + zlist_uc[i]**2) - 6371)

alt_corr = list()
for i, val in enumerate(time2list):
    alt_corr.append(math.sqrt(xlist_corr[i]**2 + ylist_corr[i]**2 + zlist_corr[i]**2) - 6371)

# add noise offset with antithetic sampling

# add noise
x_anti_1 = np.random.normal(0, 2, size=int(len(x2list)/2))
y_anti_1 = np.random.normal(0, 2, size=int(len(y2list)/2))
z_anti_1 = np.random.normal(0, 2, size=int(len(z2list)/2))

x_anti_2 = list()
y_anti_2 = list()
z_anti_2 = list()

for i, val in enumerate(x_anti_1):
    x_anti_2.append(1 - x_anti_1[i])
    y_anti_2.append(1 - y_anti_1[i])
    z_anti_2.append(1 - z_anti_1[i])

x_anti = list()
y_anti = list()
z_anti = list()

for i, val in enumerate(time2list[:-2]):
    if i < len(x_anti_1):
        x_anti.append(x_anti_1[i])
        y_anti.append(y_anti_1[i])
        z_anti.append(z_anti_1[i])
    else:
        x_anti.append(x_anti_2[i - len(x_anti_1)])
        y_anti.append(y_anti_2[i - len(x_anti_1)])
        z_anti.append(z_anti_2[i - len(x_anti_1)])

x_anti_noise = list()
y_anti_noise = list()
z_anti_noise = list()

for i, val in enumerate(x_anti):
    x_anti_noise.append(xlist_noise[i] + x_anti[i])
    y_anti_noise.append(ylist_noise[i] + y_anti[i])
    z_anti_noise.append(zlist_noise[i] + z_anti[i])

alt_anti_noise = list()
for i, val in enumerate(time2list[:-2]):
    alt_anti_noise.append(math.sqrt(x_anti_noise[i]**2 + y_anti_noise[i]**2 + z_anti_noise[i]**2) - 6371)

# file operations
open('C:\\Users\\eelstein\\GMAT\\output\\spacecraft_data_2.gmd', 'w').close()
open('C:\\Users\\eelstein\\GMAT\\output\\spacecraft_data_lhs_uncorr.gmd', 'w').close()
open('C:\\Users\\eelstein\\GMAT\\output\\spacecraft_data_lhs_corr.gmd', 'w').close()
open('C:\\Users\\eelstein\\GMAT\\output\\spacecraft_data_anti.gmd', 'w').close()

filewr = open('C:\\Users\\eelstein\\GMAT\\output\\spacecraft_data_2.gmd', 'w')
filewr.write("% GMAT Internal Measurement Data File\n\n")

for i, val in enumerate(x2list):
    filewr.write(timestr[i] + '    GPS_PosVec    9014    800    '
    '{:.16e}'.format(xlist_noise[i]) + '    {:.16e}'.format(ylist_noise[i]) + 
    '    {:.16e}'.format(zlist_noise[i]) + '\n')

fileuc = open('C:\\Users\\eelstein\\GMAT\\output\\spacecraft_data_lhs_uncorr.gmd', 'w')
fileuc.write("% GMAT Internal Measurement Data File\n\n")

for i, val in enumerate(x2list):
    fileuc.write(timestr[i] + '    GPS_PosVec    9014    800    '
    '{:.16e}'.format(xlist_uc[i]) + '    {:.16e}'.format(ylist_uc[i]) + 
    '    {:.16e}'.format(zlist_uc[i]) + '\n')

filecorr = open('C:\\Users\\eelstein\\GMAT\\output\\spacecraft_data_lhs_corr.gmd', 'w')
filecorr.write("% GMAT Internal Measurement Data File\n\n")

for i, val in enumerate(x2list):
    filecorr.write(timestr[i] + '    GPS_PosVec    9014    800    '
    '{:.16e}'.format(xlist_corr[i]) + '    {:.16e}'.format(ylist_corr[i]) + 
    '    {:.16e}'.format(zlist_corr[i]) + '\n')

fileanti = open('C:\\Users\\eelstein\\GMAT\\output\\spacecraft_data_anti.gmd', 'w')
fileanti.write("% GMAT Internal Measurement Data File\n\n")

for i, val in enumerate(x_anti_noise):
    fileanti.write(timestr[i] + '    GPS_PosVec    9014    800    '
    '{:.16e}'.format(x_anti_noise[i]) + '    {:.16e}'.format(y_anti_noise[i]) + 
    '    {:.16e}'.format(z_anti_noise[i]) + '\n')

filewr.close()
fileuc.close()
filecorr.close()
fileanti.close()

# run extended kalman filter
args2 = [r"C:\\Users\\eelstein\\GMAT\\bin\\GMAT.exe","--logfile",
        r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\ekflog.txt",
        "--run", r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\ekf.script"]

args3 = [r"C:\\Users\\eelstein\\GMAT\\bin\\GMAT.exe","--logfile",
        r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\ekflog_uc.txt",
        "--run", r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\ekf_uncorr.script"]

args4 = [r"C:\\Users\\eelstein\\GMAT\\bin\\GMAT.exe","--logfile",
        r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\ekflog_corr.txt",
        "--run", r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\ekf_corr.script"]

args5 = [r"C:\\Users\\eelstein\\GMAT\\bin\\GMAT.exe","--logfile",
        r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\ekflog_anti.txt",
        "--run", r"C:\\Users\\eelstein\\Documents\\Bama\\AEM548\\Project\\ekf_anti.script"]

gmatrun2 = r' '.join(args2)
gmatrun3 = r' '.join(args3)
gmatrun4 = r' '.join(args4)
gmatrun5 = r' '.join(args5)

os.system(gmatrun2)
os.system(gmatrun3)
os.system(gmatrun4)
os.system(gmatrun5)

# open output files
filename3 = "C:\\Users\\eelstein\\GMAT\\output\\smoother.e"
filename4 = "C:\\Users\\eelstein\\GMAT\\output\\smoother_uc.e"
filename5 = "C:\\Users\\eelstein\\GMAT\\output\\smoother_corr.e"
filename6 = "C:\\Users\\eelstein\\GMAT\\output\\smoother_anti.e"
file3 = open(filename3)
file4 = open(filename4)
file5 = open(filename5)
file6 = open(filename6)

# get data from output files
time3list = list()
x3list = list()
y3list = list()
z3list = list()
start = False
begin = False
for i, line in enumerate(file3):
    if "EphemerisTimePosVel" in line:
        start = True
        continue
    elif "CovarianceTimePos" in line:
        start = False
    
    if start == True:

        if line != "\n":
            newline = line.split()
            time3list.append(float(newline[0])/86400)
            x3list.append(float(newline[1]))
            y3list.append(float(newline[2]))
            z3list.append(float(newline[3]))

time4list = list()
x4list = list()
y4list = list()
z4list = list()
start = False
begin = False
for i, line in enumerate(file4):
    if "EphemerisTimePosVel" in line:
        start = True
        continue
    elif "CovarianceTimePos" in line:
        start = False
    
    if start == True:

        if line != "\n":
            newline = line.split()
            time4list.append(float(newline[0])/86400)
            x4list.append(float(newline[1]))
            y4list.append(float(newline[2]))
            z4list.append(float(newline[3]))

time5list = list()
x5list = list()
y5list = list()
z5list = list()
start = False
begin = False
for i, line in enumerate(file5):
    if "EphemerisTimePosVel" in line:
        start = True
        continue
    elif "CovarianceTimePos" in line:
        start = False
    
    if start == True:

        if line != "\n":
            newline = line.split()
            time5list.append(float(newline[0])/86400)
            x5list.append(float(newline[1]))
            y5list.append(float(newline[2]))
            z5list.append(float(newline[3]))

time6list = list()
x6list = list()
y6list = list()
z6list = list()
start = False
begin = False
for i, line in enumerate(file6):
    if "EphemerisTimePosVel" in line:
        start = True
        continue
    elif "CovarianceTimePos" in line:
        start = False
    
    if start == True:

        if line != "\n":
            newline = line.split()
            time6list.append(float(newline[0])/86400)
            x6list.append(float(newline[1]))
            y6list.append(float(newline[2]))
            z6list.append(float(newline[3]))

file3.close()
file4.close()
file5.close()
file6.close()

# remove doubles
time3list = np.array(time3list)
x3list = np.array(x3list)
y3list = np.array(y3list)
z3list = np.array(z3list)
rid = np.arange(0, len(time3list), 2)
time3list = np.delete(time3list, rid)
x3list = np.delete(x3list, rid)
y3list = np.delete(y3list, rid)
z3list = np.delete(z3list, rid)

time4list = np.array(time4list)
x4list = np.array(x4list)
y4list = np.array(y4list)
z4list = np.array(z4list)
rid4 = np.arange(0, len(time4list), 2)
time4list = np.delete(time4list, rid4)
x4list = np.delete(x4list, rid4)
y4list = np.delete(y4list, rid4)
z4list = np.delete(z4list, rid4)

time5list = np.array(time5list)
x5list = np.array(x5list)
y5list = np.array(y5list)
z5list = np.array(z5list)
rid5 = np.arange(0, len(time5list)-1, 2)
time5list = np.delete(time5list, rid5)
x5list = np.delete(x5list, rid5)
y5list = np.delete(y5list, rid5)
z5list = np.delete(z5list, rid5)

time6list = np.array(time6list)
x6list = np.array(x6list)
y6list = np.array(y6list)
z6list = np.array(z6list)
rid6 = np.arange(0, len(time6list), 2)
time6list = np.delete(time6list, rid6)
x6list = np.delete(x6list, rid6)
y6list = np.delete(y6list, rid6)
z6list = np.delete(z6list, rid6)

# make new altitude lists
alt_smooth = list()
for i, val in enumerate(time3list):
    alt_smooth.append(math.sqrt(x3list[i]**2 + y3list[i]**2 + z3list[i]**2) - 6371)

alt_smooth_uc = list()
for i, val in enumerate(time4list):
    alt_smooth_uc.append(math.sqrt(x4list[i]**2 + y4list[i]**2 + z4list[i]**2) - 6371)

alt_smooth_corr = list()
for i, val in enumerate(time5list):
    alt_smooth_corr.append(math.sqrt(x5list[i]**2 + y5list[i]**2 + z5list[i]**2) - 6371)

alt_smooth_anti = list()
for i, val in enumerate(time6list):
    alt_smooth_anti.append(math.sqrt(x6list[i]**2 + y6list[i]**2 + z6list[i]**2) - 6371)

# EKFS error from original
error = list()
for i, val in enumerate(alt_smooth):
    error.append(val - alt2[i])

error_uc = list()
for i, val in enumerate(alt_smooth_uc):
    error_uc.append(val - alt2[i])

error_corr = list()
for i, val in enumerate(alt_smooth_corr):
    error_corr.append(val - alt2[i])

error_anti = list()
for i, val in enumerate(alt_smooth_anti):
    error_anti.append(val - alt2[i])

# anlysis

# calculate means and variances
err_mean = float()
err_var = float()
err_mean_uc = float()
err_var_uc = float()
err_mean_corr = float()
err_var_corr = float()
err_mean_anti = float()
err_var_anti = float()

for i, val in enumerate(error):
    err_mean += val
err_mean *= 1/len(error)

for i, val in enumerate(error_uc):
    err_mean_uc += val
err_mean_uc *= 1/len(error_uc)

for i, val in enumerate(error_corr):
    err_mean_corr += val
err_mean_corr *= 1/len(error_corr)

for i, val in enumerate(error_anti):
    err_mean_anti += val
err_mean_anti *= 1/len(error_anti)

for i, val in enumerate(error):
    err_var += (val - err_mean)**2
err_var *= 1/len(error)

for i, val in enumerate(error_uc):
    err_var_uc += (val - err_mean_uc)**2
err_var_uc *= 1/len(error_uc)

for i, val in enumerate(error_corr):
    err_var_corr += (val - err_mean_corr)**2
err_var_corr *= 1/len(error_corr)

for i, val in enumerate(error_anti):
    err_var_anti += (val - err_mean_anti)**2
err_var_anti *= 1/len(error_anti)

print(f"Spacecraft Ephemeris Control Error Mean: {err_mean} km, and Standard Deviation: {err_var**(1/2)}")
print(f"Spacecraft Ephemeris Uncorrelated LHS Error Mean: {err_mean_uc} km, and Standard Deviation: {err_var_uc**(1/2)}")
print(f"Spacecraft Ephemeris Correlated LHS Error Mean: {err_mean_corr} km, and Standard Deviation: {err_var_corr**(1/2)}")
print(f"Spacecraft Ephemeris Antithetic Sampling Error Mean: {err_mean_anti} km, and Standard Deviation: {err_var_anti**(1/2)}")

# calculate binums
binum = int(round(1 + 3.3*math.log10(int(len(error)))))
binum_uc = int(round(1 + 3.3*math.log10(int(len(error_uc)))))
binum_corr = int(round(1 + 3.3*math.log10(int(len(error_corr)))))
binum_anti = int(round(1 + 3.3*math.log10(int(len(error_anti)))))

# plot data
plt.figure()
plt.plot(timelist, altlist, 'dimgrey', label='Propagated')
plt.plot(time2list, alt2, label='Simulated')
plt.xlabel("Mission Elapsed Time (Days)")
plt.ylabel("Altitude (km)")
plt.title("Spacecraft Altitude")
plt.legend()

plt.figure()
plt.plot(time2list, alt_noise, label='Noise-Added')
plt.plot(time3list, alt_smooth, label='EKFS Control')
plt.xlabel("Mission Elapsed Time (Days)")
plt.ylabel("Position (km)")
plt.title("Spacecraft Position")
plt.legend()

plt.figure()
plt.plot(time2list, alt_uc, label='Noise-Added')
plt.plot(time4list, alt_smooth_uc, label='EKFS Uncorrelated LHS')
plt.xlabel("Mission Elapsed Time (Days)")
plt.ylabel("Position (km)")
plt.title("Spacecraft Position")
plt.legend()

plt.figure()
plt.plot(time2list, alt_corr, label='Noise-Added')
plt.plot(time5list, alt_smooth_corr, label='EKFS Correlated LHS')
plt.xlabel("Mission Elapsed Time (Days)")
plt.ylabel("Position (km)")
plt.title("Spacecraft Position")
plt.legend()

plt.figure()
plt.plot(time2list, alt_corr, label='Noise-Added')
plt.plot(time6list, alt_smooth_anti, label='EKFS Antithetic')
plt.xlabel("Mission Elapsed Time (Days)")
plt.ylabel("Position (km)")
plt.title("Spacecraft Position")
plt.legend()

plt.figure()
plt.plot(time3list, error, label="Control")
plt.plot(time4list, error_uc, label="Uncorrelated LHS")
plt.plot(time5list, error_corr, label="Correlated LHS")
plt.plot(time6list, error_anti, label="Antithetic")
plt.xlabel("Mission Elapsed Time (Days)")
plt.ylabel("Error (km)")
plt.title("Spacecraft Position Error")
plt.legend()

plt.figure()
plt.hist(error, edgecolor='black', bins=binum, density=True, label='Control')
plt.title("Probability Density Function")
plt.xlabel("Error")
plt.ylabel("Probability")
plt.legend()

plt.figure()
plt.hist(error_uc, edgecolor='black', bins=binum_uc, density=True, label='Uncorrelated LHS')
plt.title("Uncorrelated LHS Probability Density Function")
plt.xlabel("Error")
plt.ylabel("Probability")
plt.legend()

plt.figure()
plt.hist(error_corr, edgecolor='black', bins=binum_corr, density=True, label='Correlated LHS')
plt.title("Correlated LHS Probability Density Function")
plt.xlabel("Error")
plt.ylabel("Probability")
plt.legend()

plt.figure()
plt.hist(error_anti, edgecolor='black', bins=binum_anti, density=True, label='Antithetic')
plt.title("Antithetic Sampling Probability Density Function")
plt.xlabel("Error")
plt.ylabel("Probability")
plt.legend()

totime = timelist[-1] - timelist[0]
print(f"Total Time: {totime} (Days)")

# run time
endtime = datetime.now()
print("Run Time: ", endtime-starttime)

plt.show()

# end of file
