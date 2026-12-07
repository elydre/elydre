#include <stdlib.h>
#include <string.h>
#include <stdio.h>

#define SHAPE_AMOUNT 6

char s[6][27] = {
    {
        1, 0, 0,
        1, 1, 0,
        0, 0, 0,

        0, 0, 0,
        0, 1, 0,
        0, 1, 0,

        0, 0, 0,
        0, 0, 0,
        0, 0, 0
    },
    {
        2, 2, 0,
        2, 0, 0,
        2, 0, 0,

        0, 0, 0,
        0, 0, 0,
        0, 0, 0,

        0, 0, 0,
        0, 0, 0,
        0, 0, 0
    },
    {
        3, 0, 0,
        3, 0, 0,
        3, 0, 0,

        3, 3, 0,
        0, 0, 0,
        0, 0, 0,

        0, 0, 0,
        0, 0, 0,
        0, 0, 0
    },
    {
        4, 0, 0,
        4, 0, 0,
        0, 0, 0,

        4, 4, 0,
        0, 0, 0,
        0, 0, 0,

        0, 0, 0,
        0, 0, 0,
        0, 0, 0
    },
    {
        5, 5, 0,
        0, 0, 0,
        0, 0, 0,

        5, 0, 0,
        5, 0, 0,
        0, 0, 0,

        0, 0, 0,
        0, 0, 0,
        0, 0, 0
    },
    {
        6, 0, 0,
        6, 6, 0,
        6, 0, 0,

        6, 0, 0,
        0, 0, 0,
        0, 0, 0,

        0, 0, 0,
        0, 0, 0,
        0, 0, 0
    }
};

void rotate_y(char *shape) {
    for (int i = 0; i < 3; i++) {
        char temp = shape[i * 9];

        shape[i * 9 + 0 * 3 + 0] = shape[i * 9 + 0 * 3 + 2];
        shape[i * 9 + 0 * 3 + 2] = shape[i * 9 + 2 * 3 + 2];
        shape[i * 9 + 2 * 3 + 2] = shape[i * 9 + 2 * 3 + 0];
        shape[i * 9 + 2 * 3 + 0] = temp;

        temp = shape[i * 9 + 1];

        shape[i * 9 + 0 * 3 + 1] = shape[i * 9 + 1 * 3 + 2];
        shape[i * 9 + 1 * 3 + 2] = shape[i * 9 + 2 * 3 + 1];
        shape[i * 9 + 2 * 3 + 1] = shape[i * 9 + 1 * 3 + 0];
        shape[i * 9 + 1 * 3 + 0] = temp;
    }
}

void rotate_x(char *shape) {
    for (int i = 0; i < 3; i++) {
        char temp = shape[0 * 9 + 0 * 3 + i];

        shape[0 * 9 + 0 * 3 + i] = shape[0 * 9 + 2 * 3 + i];
        shape[0 * 9 + 2 * 3 + i] = shape[2 * 9 + 2 * 3 + i];
        shape[2 * 9 + 2 * 3 + i] = shape[2 * 9 + 0 * 3 + i];
        shape[2 * 9 + 0 * 3 + i] = temp;

        temp = shape[0 * 9 + 1 * 3 + i];

        shape[0 * 9 + 1 * 3 + i] = shape[1 * 9 + 2 * 3 + i];
        shape[1 * 9 + 2 * 3 + i] = shape[2 * 9 + 1 * 3 + i];
        shape[2 * 9 + 1 * 3 + i] = shape[1 * 9 + 0 * 3 + i];
        shape[1 * 9 + 0 * 3 + i] = temp;
    }
}

int move_axis(char *new_shape, char *shape, int offset, int axis) {
    // return 1 on error

    int coo[3];

    memset(new_shape, 0, 27);

    for (int x = 0; x < 3; x++) {
        for (int y = 0; y < 3; y++) {
            for (int z = 0; z < 3; z++) {
                if (shape[x * 9 + y * 3 + z] == 0)
                    continue;

                coo[0] = x;
                coo[1] = y;
                coo[2] = z;

                coo[axis] += offset;

                if (coo[axis] < 0 || coo[axis] >= 3)
                    return 1;

                new_shape[coo[0] * 9 + coo[1] * 3 + coo[2]] = shape[x * 9 + y * 3 + z];
            }
        }
    }

    return 0;
}

#define move_x(new_shape, shape, offset) move_axis(new_shape, shape, offset, 0)
#define move_y(new_shape, shape, offset) move_axis(new_shape, shape, offset, 1)
#define move_z(new_shape, shape, offset) move_axis(new_shape, shape, offset, 2)


void print_shape(char *shape) {
    for (int x = 0; x < 3; x++) {
        for (int y = 0; y < 3; y++) {
            for (int z = 0; z < 3; z++) {
                printf("\e[10%dm%d \e[0m", shape[y * 9 + x * 3 + z], shape[y * 9 + x * 3 + z]);
            }
            printf("  ");
        }
        printf("\n");
    }
    printf("------  ------  ------\n");
}

int merge_shapes(char *new_cube, char *cube, char *shape) {
    // return 1 on error

    for (int i = 0; i < 27; i++) {
        if (shape[i] == 0) {
            new_cube[i] = cube[i];
            continue;
        }
        if (cube[i])
            return 1;
        new_cube[i] = shape[i];
    }

    return 0;
}

#define copy_shape(dst, src) memmove(dst, src, 27)

#define ROTATION_COUNT 24

int is_same_cube(char *cube1, char *cube2) {
    for (int i = 0; i < 27; i++) {
        if (cube1[i] != cube2[i])
            return 0;
    }
    return 1;
}

int get_rotations(char *shape, char rotations[ROTATION_COUNT][27]) {
    copy_shape(rotations[0], shape);
    int count = 1;

    for (int i = 0; i < count; i++) {
        for (int axis = 0; axis < 2; axis++) {
            char rotated[27];
            copy_shape(rotated, rotations[i]);

            if (axis == 0)
                rotate_x(rotated);
            else
                rotate_y(rotated);

            int is_new = 1;
            for (int j = 0; j < count; j++) {
                if (is_same_cube(rotated, rotations[j])) {
                    is_new = 0;
                    break;
                }
            }

            if (is_new) {
                if (count == ROTATION_COUNT)
                    return count;
                copy_shape(rotations[count++], rotated);
            }
        }
    }

    return count;
}

char **g_solus = NULL;
int g_solus_count = 0;
long int g_rec = 0;
int g_valid = 0;

int is_uniq_cube(char *cube) {
    g_valid++;

    char rotations[ROTATION_COUNT][27];
    int rotation_count = get_rotations(cube, rotations);

    for (int i = 0; i < g_solus_count; i++) {
        for (int j = 0; j < rotation_count; j++) {
            if (is_same_cube(rotations[j], g_solus[i]))
                return 0;
        }
    }

    g_solus = realloc(g_solus, (g_solus_count + 1) * sizeof(char *));
    g_solus[g_solus_count] = malloc(27);
    copy_shape(g_solus[g_solus_count++], cube);

    return 1;
}


void solv(char *cube, int current) {
    g_rec++;

    if (current == SHAPE_AMOUNT) {
        if (is_uniq_cube(cube))
            print_shape(cube);
        return;
    }

    char rotations[ROTATION_COUNT][27];

    char xmov_shape[27];
    char ymov_shape[27];
    char zmov_shape[27];

    char new_cube[27];

    int rotation_count = get_rotations(s[current], rotations);

    for (int rotation = 0; rotation < rotation_count; rotation++) {
        for (int xmov = -2; xmov < 3; xmov++) {
            if (move_x(xmov_shape, rotations[rotation], xmov))
                continue;

            for (int ymov = -2; ymov < 3; ymov++) {
                if (move_y(ymov_shape, xmov_shape, ymov))
                    continue;

                for (int zmov = -2; zmov < 3; zmov++) {
                    if (move_z(zmov_shape, ymov_shape, zmov))
                        continue;

                    if (merge_shapes(new_cube, cube, zmov_shape))
                        continue;

                    solv(new_cube, current + 1);
                }
            }
        }
    }
}


int main(void) {
    char base[27] = {0};

    // copy_shape(base, s[0]);


    // printf("%d\n", move_z(base, s[0], 1));
    // print_shape(base);
    // rotate_x(base);

    // print_shape(base);
    
    solv(base, 0);

    printf("%d uniq solus found\n", g_solus_count);
    printf("%ld rec\n", g_rec);
    printf("%d valid\n", g_valid);

    for (int i = 0; i < g_solus_count; i++) {
        free(g_solus[i]);
    }
    free(g_solus);
    
    return 0;
}
