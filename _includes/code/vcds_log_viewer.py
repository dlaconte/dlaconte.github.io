#Dominic LaConte
#Final Project
#Section 3


'''
suggestions

make more exceptions
put in preconditions
work more on rest
'''





import pandas as pd
import matplotlib.pyplot as plt







def load_vcds_log(file):
    """
    signature: str->DataFrame
    precondition: file has to be a real file path
    loads the log into a DataFrame if it's a VCDS OBD log,
    otherwise prints a message and returns None"""
    f=open(file)
    f.readline() #date and VCDS version
    line2=f.readline()
    f.close()
    if line2[0:3] != 'OBD':
        return print ('wrong file, please input VCDS OBD log') # returns None

    df= pd.read_csv(file,skiprows=3, encoding='latin-1')
    return df




def log_info(df):
    """
    signature: DataFrame->NoneType
    precondition: df is already cleaned and has at least 2 different
    time values (so there's no divide by zero)
    prints how long the log is, the sample rate, and all the fields"""

    time= df['Time(s)'].max() -df['Time(s)'].min()
    rate= (len(df)-1)/ time
    print ('Log duration:', int(time), 'seconds')
    print ('Sample rate:', round(rate,3), ' samples/sec')

    for i in range (1, len(df.columns)):

        print ('field',i,':', df.columns[i])



def clean_file(df): # removes useless headers to help with indexing
    """
    signature: DataFrame->DataFrame
    precondition: df came from load_vcds_log
    gets rid of the extra STAMP and Unnamed columns and renames
    STAMP to 'Time(s)'"""
    drop=[]
    for col in df.columns:
        if col[0:5] =='STAMP' and col != 'STAMP':
            drop.append(col)

        elif col[0:7] == 'Unnamed':
            drop.append(col)

    df= df.drop(columns=drop)
    df = df.rename(columns={'STAMP':'Time(s)'})
    return df



def get_time(channel,low,high):
    """
    signature: str, float, float->float
    precondition: low <= high
    keeps asking for a time until the user gives a number between
    low and high, then returns it"""

    while True:
        value = input(channel)

        try:
            value =float(value)

            if low<= value <= high:
                return value
            print ('Enter a time between',low,'and', high)

        except ValueError:
            print('Enter a number instead')




def plot_channel(df): # seems fine
    """
    signature: DataFrame->NoneType
    precondition: df is already cleaned
    lets the user pick a channel and plot either the whole log or
    just a section of it"""
    valid=[]
    for i in range (1, len(df.columns)):
        valid.append(str(i))


    while True:
        series= input (' Enter the channel number to plot:')

        if series in valid:
            break
        print ('please enter one of:', valid , 'channels to plot')

    name = df.columns[int(series)]
    selection = df

    while True:
        mode =input('Plot whole log(w) or a section(s)?').lower()
        if mode == 'w' or mode=='s':
            break
        print ('Enter w or s to choose plotting mode')


    if mode == 's':
        first = df['Time(s)'].min()
        last = df['Time(s)'].max()
        print('log runs from',first, 'to', last,'seconds')

        start = get_time('start time(s):', first, last)
        end = get_time ('end time(s):', start, last)
        selection = df[(df['Time(s)'] >= start) & (df['Time(s)'] <= end)]

    plt.plot(selection['Time(s)'], selection[name])
    plt.xlabel('Time(s)')
    plt.ylabel(name)
    plt.title(name)
    plt.show()


#Add later, ability to over lay channel plots
'''

def plot_channels(df):
    choice= input (' Do you want to plot one channel or multiple channels?')

'''


def file_import():
    """
    signature: NoneType->NoneType
    asks for a log file (or stop to quit), then cleans it, shows the
    info, and plots it, and asks again if something goes wrong"""


    file=input('please input VCDS OBD log or stop to end: ')
    if file[0]=='"' and file[-1]=='"': # strips quotes from user input
        file=file[1:-1]
    elif file=='stop' or file=='Stop' or file=='end':
        return print('program ended')


    try:
        df = load_vcds_log(file)

        if df is None:
            file_import()
        else:
            df = clean_file(df)
            log_info(df)
            plot_channel(df)

#keep adding errors if they pop up.
    except FileNotFoundError:
        print('no file path found')
        file_import()
    except UnicodeDecodeError:
        print('wrong file type, please input a VCDS OBD log')
        file_import()
    except OSError:
        print (' type more carefully, try again')
        file_import()


#add more to files later






file_import()
