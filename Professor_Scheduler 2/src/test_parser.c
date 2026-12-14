#include <stdio.h>
#include <string.h>

int main(){
    FILE * file = fopen("data/syllabus.csv", "r");
    if(file == NULL){
        printf("Could not open file \n");
        return 1;
    }

    char line[500];

    fgets(line, sizeof(line), file);
    fgets(line, sizeof(line), file);

    char *token = strtok(line, ",");
    


    printf("%s", line);

    fclose(file);
return 0;
}