students = {
    "Aditi Sharma":   {"Maths": 88, "Stats": 91, "Physics": 79, "English": 90, "Computer": 94},
    "Rohan Verma":    {"Maths": 67, "Stats": 72, "Physics": 70, "English": 75, "Computer": 80},
    "Neha Singh":     {"Maths": 92, "Stats": 89, "Physics": 88, "English": 91, "Computer": 96},
    "Arjun Mehta":    {"Maths": 54, "Stats": 60, "Physics": 58, "English": 68, "Computer": 70},
    "Priya Gupta":    {"Maths": 75, "Stats": 81, "Physics": 79, "English": 84, "Computer": 88},
    "Karan Patel":    {"Maths": 63, "Stats": 57, "Physics": 60, "English": 71, "Computer": 65},
    "Sneha Rai":      {"Maths": 89, "Stats": 93, "Physics": 87, "English": 93, "Computer": 90},
    "Manish Kumar":   {"Maths": 70, "Stats": 65, "Physics": 72, "English": 78, "Computer": 74},
    "Ritu Yadav":     {"Maths": 82, "Stats": 88, "Physics": 85, "English": 87, "Computer": 92},
    "Sandeep Mishra": {"Maths": 58, "Stats": 62, "Physics": 55, "English": 60, "Computer": 63},
    "Riya Agarwal":   {"Maths": 91, "Stats": 94, "Physics": 90, "English": 92, "Computer": 97},
    "Aman Tiwari":    {"Maths": 77, "Stats": 73, "Physics": 76, "English": 80, "Computer": 78},
    "Divya Pandey":   {"Maths": 85, "Stats": 87, "Physics": 82, "English": 89, "Computer": 91},
    "Nikhil Dubey":   {"Maths": 74, "Stats": 79, "Physics": 75, "English": 83, "Computer": 85},
    "Meena Joshi":    {"Maths": 69, "Stats": 70, "Physics": 67, "English": 74, "Computer": 76},
    "Rajeev Shukla":  {"Maths": 66, "Stats": 68, "Physics": 64, "English": 72, "Computer": 71},
    "Tanvi Srivastava":{"Maths":80, "Stats": 84, "Physics": 81, "English": 86, "Computer": 88},
    "Mohit Sinha":    {"Maths": 59, "Stats": 61, "Physics": 57, "English": 63, "Computer": 68},
    "Preeti Kumari":  {"Maths": 61, "Stats": 64, "Physics": 62, "English": 70, "Computer": 72},
    "Ankit Raj":      {"Maths": 73, "Stats": 77, "Physics": 74, "English": 82, "Computer": 83}
}
print(students)
def mean_marks(marks):
    subject_wise_mean={}
    for i in subject_list:
        subject_wise_mean[i]=sum(marks[i])/len(marks[i])
        print(f"Mean marks in {i} is : {subject_wise_mean[i]}")
    return subject_wise_mean    
means=mean_marks(marks)
#means
def median_marks(marks):
    subject_wise_median={}
    for i in subject_list:
        n=len(marks[i])
        sorted_mark=[]
        sorted_mark=sorted(marks[i])
        if not(n%2):
            subject_wise_median[i]=((sorted_mark[n//2-1])+(sorted_mark[n//2]))/2
        else:
            subject_wise_median[i]=sorted_mark[n//2]
        print(f"Median marks in {i} is : {subject_wise_median[i]}") 
    return subject_wise_median    
medians=median_marks(marks)
#meadians
def c_moments(marks,means):
    central_moment1={}
    for k in range(5):  
        central_moment1[k]={}
        for i in subject_list:
            if k == 0:
               central_moment1[k][i]=1 
               continue 
            elif k == 1:
               central_moment1[k][i]=0
               continue
            difference=0
            difference=sum(((marks[i][j]-means[i])**k) for j in range(len(marks[i])))
            central_moment1[k][i]=round(difference/len(marks[i]),6)
    return central_moment1
central_moment=c_moments(marks,means)  
#central_moment
def r_moments(marks):
    raw_moment1={}
    for k in range(5):
        raw_moment1[k]={}
        for i in subject_list:
            sumr=0
            sumr=sum((marks[i][j]**k) for j in range(len(marks[i])))
            raw_moment1[k][i]=round(sumr/len(marks[i]),6)
    return raw_moment1
raw_moment=r_moments(marks)
#raw_moment
def variance(central_moment):
    var={}
    for i in subject_list:
        var[i]=central_moment[2][i]
    return var
Variance=variance(central_moment)
#Variance
def standard_deviation(central_moment):
    sd={}
    for i in subject_list:
        sd[i]=round(central_moment[2][i]**(1/2),6)
    return sd
SD=standard_deviation(central_moment)
#SD
def skw(central_moment):
    skew={}
    for i in subject_list:
        skew[i]=(central_moment[3][i]**2)/(central_moment[2][i])**3
    return skew
skewness=skw(central_moment) 
#skewness
def krts(central_moment):
    kurt={}
    for i in subject_list:
        kurt[i]=(central_moment[4][i])/(central_moment[2][i]**2)
    return kurt
kurtosis=krts(central_moment)
# kurtosis
print(means,'\n',medians,'\n',Variance,'\n',central_moment,'\n',raw_moment,'\n',Sd,'\n',skewness,'\n',kurtosis)