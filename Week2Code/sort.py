   
def sort( arr) :       
        #define original array     
        
       
 
        #print original array    
        print("Original array: ",arr);    
     
        #Sort the array in ascending order using two for loops 
        i=0
       
        while i < len(arr) :  
          j=0;   
          while j < len(arr)-i:     
              if(arr[i] >arr[j]) :     
                #swap elements if not in order
                 arr[i], arr[j] = arr[j] , arr[i]
              j+=1
              print(arr)
          i+=1
        
        #print sorted array    
        print(arr)
       
sort ([4,5,3, 2,6,7]);
