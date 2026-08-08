#include <stdio.h>
int main()
{
  int n, f, s;
  printf("Enter the dimension of the input image matrix (n): ");
  scanf("%d", &n);
  int input_matrix[n][n];
  for(int i=0;i<=n-1; i++){
    for(int j=0; j<=n-1; j++){
      scanf("%d", &input_matrix[i][j]);
    }
  }
  printf("Enter the dimension of the kernel matrix (f<=n): ");
  scanf("%d", &f);
  int kernel_matrix[f][f];
  for(int i=0;i<=f-1; i++){
    for(int j=0; j<=f-1; j++){
      scanf("%d", &kernel_matrix[i][j]);
    }
  }
  printf("Enter the stride value (s=1 or s=2): ");
  scanf("%d", &s);
  if(s==1){
    int output_dim= n-f +1; // no paddding
    int output_matrix[output_dim][output_dim];
    int vert=0, horz=0;
    while(horz + (f-1)<= (n-1)){
      while(vert + (f-1)<= (n-1)){
        int sum= 0;
        for(int i=0; i<=(f-1); i++){
          for(int j=0; j<=(f-1); j++){
            sum+=(input_matrix[horz+i][vert+j] * kernel_matrix[i][j]);
          }
        }
        output_matrix[horz][vert] = sum;
        vert++;
      }
      vert=0;
      horz++;
    }
    printf("The output matrix is:\n");
    for(int i=0; i<=output_dim-1; i++){
      for(int j=0; j<=output_dim-1; j++){
        printf("%d ", output_matrix[i][j]);
      }
      printf("\n");
    }      
  }
  else if(s==2){   
    int output_dim= (n-f)/2 +1;
    int output_matrix[output_dim][output_dim];
    int vert=0, horz=0;
    while(horz + (f-1)<= (n-1)){
      while(vert + (f-1)<= (n-1)){
        int sum= 0;
        for(int i=0; i<=(f-1); i++){
          for(int j=0; j<=(f-1); j++){
            sum+=(input_matrix[horz+i][vert+j] * kernel_matrix[i][j]);            
          }
        }
        output_matrix[horz/2][vert/2] = sum;
        vert+=2;
      }
      vert=0;
      horz+=2;
    }
  }
}