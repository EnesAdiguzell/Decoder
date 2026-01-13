# variable
input_arguments = [[
    ["Z", "C", "M", "Z", "Z", "B", "A", "P1"],
    ["M", "Z", "Z", "P", "E", "Z", "Z", "Z"],
    ["P", "Z", "Z", "Z", "Z", "Z", "Z", "Z"],
    ["Z", "E", "Z", "Z", "Z", "P", "Z", "Z"],
    ["Z", "Z", "Z", "Z", "Z", "Z", "I", "Z"],
    ["Z", "Z", "B", "A", "0", "Z", "3", "L"],
    ["Z", "Z", "Z", "Z", "Z", "Z", "Z", "P1"],
    ["Z", "Z", "Z", "Z", "Z", "Z", "Z", "Z"]
], ['CMPE', 'PILAB']]
# variable

# assign your result to this variable
output_dictionary = None

# DO NOT CHANGE THE CODE ABOVE

# Modify this function for your solution
def decode_grid(grid, possible_words):
    def first_let(possible_words,y,letter,letter2,letter3,letter4,letter_len):
        # for optimization creating some priorities
        if y + 1 > len(possible_words):
            return
        letter.append(possible_words[y][0])
        try:
            letter2.append(possible_words[y][1])
        except:None
        try:
            letter3.append(possible_words[y][2])
        except:
            None
        try:
            letter4.append(possible_words[y][3])
        except:
            None
        letter_len.append(len(possible_words[y]))
        first_let(possible_words, y + 1,letter,letter2,letter3,letter4,letter_len)
    letter = []
    letter2 = []
    letter3 = []
    letter4 = []
    letter_len = []
    first_let(possible_words,0,letter,letter2,letter3,letter4,letter_len)
    max_letter_len = max(letter_len)


    portal_place = {}
    def move(path, result, name, visited, x, y):

        def moving():
            move(path + [(y, x)], result, name, visited, x + 1, y)      # Right
            move(path + [(y, x)], result, name, visited, x - 1, y)      # Left
            move(path + [(y, x)], result, name, visited, x, y + 1)      # Down
            move(path + [(y, x)], result, name, visited, x, y - 1)      # Up
            move(path + [(y, x)], result, name, visited, x + 1, y + 1)  # Down-Right
            move(path + [(y, x)], result, name, visited, x - 1, y + 1)  # Down-Left
            move(path + [(y, x)], result, name, visited, x + 1, y - 1)  # Up-Right
            move(path + [(y, x)], result, name, visited, x - 1, y - 1)  # Up-Left

        # checking x and y values
        if y >= len(grid) or y < 0 or x >= len(grid[0]) or x < 0:
            return
        
        # poertal scaning process
        for j in range(len(grid)):
            for k in range(len(grid[j])):
                temp_control = list(grid[j][k])
                if len(temp_control) > 1:
                    if temp_control[0] == "P" and temp_control[1].isdigit():
                        portal_place[grid[j][k]] = portal_place.get(grid[j][k],[])
                        if (j,k) not in portal_place[grid[j][k]]:
                            portal_place[grid[j][k]].append((j,k))

        # portal going process
        if "P" in grid[y][x] and len(grid[y][x]) > 1:
                path.append((y,x))
                if portal_place[grid[y][x]][0] == (y, x):
                    y, x = portal_place[grid[y][x]][1]
                    moving()
                elif portal_place[grid[y][x]][1] == (y, x):
                    y, x = portal_place[grid[y][x]][0]
                    moving()
                return portal_place
        
        if "#" in name:
            def hash_replace(name, possible_words, m=0, n=0, path_hash=""):
                # Tüm karakterler kontrol edildiyse, path_hash döndür
                if len(name) == m:
                    return path_hash
                # if there is no match ,none
                if len(possible_words) == n:
                    return None
                # if length of words are not equal skip the next words
                if len(name) != len(possible_words[n]):
                    return hash_replace(name, possible_words, 0, n + 1, "")
                # if matching or # in 
                if name[m] == possible_words[n][m] or name[m] == "#":
                    return hash_replace(name, possible_words, m + 1, n, path_hash + possible_words[n][m])
                # if there is  no match, skip other words
                return hash_replace(name, possible_words, 0, n + 1, "")

            # `hash_replace` fonksiyonunu çağır ve sonucu kontrol et
            path_hash = hash_replace(name, possible_words)
            if path_hash:
                name = path_hash

        # appending correct matching
        if name in possible_words:
            result[name] = result.get(name, [])
            if path not in result[name]:
                result[name].append(path)
            return
        


        #optimization process starting point
        if letter:
            try:
                if name[0] not in letter and name[0] != "#" and name[0] != "*":
                    return
            except:None
        if letter2:
            try:
                if name[1] not in letter2 and name[1] != "#" and name[1] != "*":
                    return
            except:None
        if letter3:
            try:
                if name[2] not in letter3 and name[2] != "#" and name[2] != "*":
                    return
            except:None
        if letter4:
            try:
                if name[3] not in letter4 and name[3] != "#" and name[3] != "*":
                    return
            except:None
        if len(name) > max_letter_len:
            return
        #optimaztion process ending point
        


        if grid[y][x].isdigit(): # controlling zero wall
            if int(grid[y][x]) == 0:
                return
            
        if grid[y][x].isdigit():# jumping functions and controlling 0 wall
            if int(grid[y][x]) > 0:
                number = int(grid[y][x])
                try:
                    control_row = grid[y][x: x + number +1]
                    if "0" not in control_row:
                        move(path + [(y,x)],result,name,visited,x + number, y)
                except:None

                try:
                    control_row = grid[y][x-number:x + 1]
                    if "0" not in control_row:
                        move(path + [(y,x)],result,name,visited,x - number, y)
                except:None

                try:
                    def zero_control_col(y,x,number,control_col):
                        if number == -1:
                            return
                        control_col.append(grid[y][x])
                        zero_control_col(y + 1,x,number -1,control_col)
                    control_col = []
                    zero_control_col(y,x,number,control_col)
                    if "0" not in control_col:
                        move(path + [(y,x)],result,name,visited,x, y + number)
                except:None

                try:
                    def zero_control_col1(y,x,number,control_col1):
                        if number == -1:
                            return
                        control_col1.append(grid[y][x])
                        zero_control_col1(y - 1,x,number -1,control_col1)
                    control_col1 = []
                    zero_control_col1(y,x,number,control_col1)
                    if "0" not in control_col1:
                        move(path + [(y,x)],result,name,visited,x, y - number)
                except:None

                try:
                    def zero_control_diag1(y,x,number,control_diag1):
                        if number == -1:
                            return
                        control_diag1.append(grid[y][x])
                        zero_control_diag1(y -1,x-1,number - 1,control_diag1)
                    control_diag1 = []
                    zero_control_diag1(y,x,number,control_diag1)
                    if "0" not in control_diag1:
                        move(path + [(y,x)],result,name,visited,x - number, y - number)
                except:None

                try:
                    def zero_control_diag2(y,x,number,control_diag2):
                        if number == -1:
                            return
                        control_diag2.append(grid[y][x])
                        zero_control_diag2(y -1,x+1,number - 1,control_diag2)
                    control_diag2 = []
                    zero_control_diag2(y,x,number,control_diag2)
                    if "0" not in control_diag2:
                        move(path + [(y,x)],result,name,visited,x + number, y - number)
                except:None

                try:
                    def zero_control_diag3(y,x,number,control_diag3):
                        if number == -1:
                            return
                        control_diag3.append(grid[y][x])
                        zero_control_diag3(y +1,x+1,number - 1,control_diag3)
                    control_diag3 = []
                    zero_control_diag3(y,x,number,control_diag3)
                    if "0" not in control_diag3:
                        move(path + [(y,x)],result,name,visited,x + number, y + number)
                except:None

                try:
                    def zero_control_diag4(y,x,number,control_diag4):
                        if number == -1:
                            return
                        control_diag4.append(grid[y][x])
                        zero_control_diag4(y +1,x-1,number - 1,control_diag4)
                    control_diag4 = []
                    zero_control_diag4(y,x,number,control_diag4)
                    if "0" not in control_diag4:
                        move(path + [(y,x)],result,name,visited,x - number, y + number)
                except:
                    None
                return
    
        if (y, x) in visited: # recording path to prevent going again
            return
        visited.add((y, x))

        
        if "*" != grid[y][x]: # creating name
            name += grid[y][x]

        # Move in all directions
        moving()
        visited.remove((y, x))  # Backtrack


    def start_from(x, y, result):
        if y >= len(grid):
            return
        if x >= len(grid[0]):
            start_from(0, y + 1, result)  # Move to the next row
            return
        move([], result, "", set(), x, y)  # Start from the current cell
        start_from(x + 1, y, result)  # Move to the next column
    result = {}
    start_from(0,0,result)


    
    temp_result = {}
    for k, v in result.items():
        comparing_list = []
        sorting_list = []
        # Rekürsif fonksiyon to create a list depends on priorities 
        def process_t(v, index=0):
            if index == len(v):  # Tüm `v` elemanları işlendiyse dur
                return
            t = v[index]
            sonuç = []
            temp_list = []

            # Recursive sorting function
            def sorting(b=0):
                if b == len(t) - 1:  # Eğer son noktaya ulaşıldıysa dur
                    return
                x, y = t[b]
                x_f, y_f = t[b + 1]
                print(t[b],t[b + 1])
                length = ((x - x_f) ** 2 + (y - y_f) ** 2) ** 0.5
                if [t[b],t[b + 1]] not in portal_place.values() and [t[b + 1],t[b]] not in portal_place.values():
                    sonuç.append(length)  # appending length to sonuç list
                sorting(b + 1)  # skip the next step
                
            sorting()  # calling function
            temp_list.append(sum(sonuç))  # sum all of length

            u_i, v_i = t[0]
            temp_list.append((u_i**2 + v_i**2)**0.5)

            u_f,v_f = t[-1]
            temp_list.append(((u_f-len(grid))**2 + (v_f- len(grid[0]))**2)**0.5)

            temp_list.append(result[k][index])

            comparing_list.append(temp_list)

            if temp_list not in comparing_list:
                comparing_list.append(temp_list)

            process_t(v, index + 1)  # pass the next item of t

        process_t(v)  # calling all items from v to implement t
        def sort_key(item):
            return (item[0], item[1], item[2])

        # Sorting process
        sorting_list = sorted(comparing_list, key=sort_key)
        def recursive_append(sorting_list, temp_result, i=0):
            if i >= len(sorting_list):  # Sonraki öğeye geçme durumu
                return
            temp_result[k] = temp_result.get(k,[])
            temp_result[k].append(sorting_list[i][3])
            recursive_append(sorting_list, temp_result, i + 1) # Rekürsif çağrı
        
        recursive_append(sorting_list,temp_result)
        print(comparing_list)
        
    result = temp_result 
    return result


# DO NOT CHANGE THE CODE BELOW
output_dictionary = decode_grid(input_arguments[0], input_arguments[1])
print(output_dictionary)