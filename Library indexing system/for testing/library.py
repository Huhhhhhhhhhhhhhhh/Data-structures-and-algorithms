import hash_table as ht

class DigitalLibrary:
    # DO NOT CHANGE FUNCTIONS IN THIS BASE CLASS
    def __init__(self):
        pass
    
    def distinct_words(self, book_title):
        pass
    
    def count_distinct_words(self, book_title):
        pass
    
    def search_keyword(self, keyword):
        pass
    
    def print_books(self):
        pass
    
class MuskLibrary(DigitalLibrary):
    # IMPLEMENT ALL FUNCTIONS HERE
    def __init__(self, book_titles, texts):
        n=len(texts)
        newlist=[]
        for i in range(n):
            texts[i]=self.merge_sort(texts[i])
        for i in range(n):
            newlist.append([book_titles[i],texts[i]])
        newlist=self.merge_sort(newlist)
        for i in range(n):
            book_titles[i]=newlist[i][0]
            texts[i]=newlist[i][1]
        self.distinctwords=[[] for _ in range(n)]
        self.book_titles=book_titles
        self.texts=texts
        pass
    
    def distinct_words(self, book_title):
        id=self.binary_search(self.book_titles,book_title)
        temp=[]
        for i in range(len(self.texts[id])):
            if self.texts[id][i] not in temp:
                temp.append(self.texts[id][i])
        self.distinctwords[id]=temp
        return self.distinctwords[id]
    
    def count_distinct_words(self, book_title):
        id=self.binary_search(self.book_titles,book_title)
        if self.distinctwords[id]!=[]:
            return len(self.distinctwords[id])
        return len(self.distinct_words(book_title))

    def search_keyword(self, keyword):
        bookscontkeyword=[]
        for i in range(len(self.book_titles)):
            id=self.binary_search(self.texts[i],keyword)
            if id!= None:
                bookscontkeyword.append(self.book_titles[i])
        return bookscontkeyword
    
    def print_books(self):
        for i in range(len(self.book_titles)):
            temp=[]
            for j in range(len(self.texts[i])):
                if self.texts[i][j] not in temp:
                    temp.append(self.texts[i][j])
            self.distinctwords[i]=temp
        for i in range(len(self.book_titles)):
            print(f"{self.book_titles[i]}: {' | '.join(self.distinctwords[i])}")
        pass

    def merge_sort(self,words):
        if len(words) <=1:
            return words
        
        mid = len(words)//2
        left_half=self.merge_sort(words[:mid])
        right_half=self.merge_sort(words[mid:])
        
        return self.merge(left_half,right_half)

    def merge(self,left_half,right_half):
        extra=[]
        while(len(left_half)>0 and len(right_half)>0):
            if left_half[0]>right_half[0]:
                extra.append(right_half[0])
                right_half.pop(0)
            else:
                extra.append(left_half[0])
                left_half.pop(0)

        while(len(left_half)>0):
            extra.append(left_half[0])
            left_half.pop(0)

        while(len(right_half)>0):
            extra.append(right_half[0])
            right_half.pop(0)
        return extra

    def binary_search(self,list, target):
        left=0
        right=len(list)-1
        while(left<=right):
            mid=(left+right)//2
            if list[mid]==target:
                return mid
            elif list[mid]<target:
                left=mid+1
            else:
                right=mid-1
        return None

class JGBLibrary(DigitalLibrary):
    # IMPLEMENT ALL FUNCTIONS HERE
    def __init__(self, name, params):
        '''
        name    : "Jobs", "Gates" or "Bezos"
        params  : Parameters needed for the Hash Table:
            z is the parameter for polynomial accumulation hash
            Use (mod table_size) for compression function
            
            Jobs    -> (z, initial_table_size)
            Gates   -> (z, initial_table_size)
            Bezos   -> (z1, z2, c2, initial_table_size)
                z1 for first hash function
                z2 for second hash function (step size)
                Compression function for second hash: mod c2
        '''
        if name == "Jobs":
            self.collisiontype="Chain"
        elif name == "Gates":
            self.collisiontype="Linear"
        else:
            self.collisiontype="Double"
        self.hashtable=ht.HashMap(self.collisiontype,params)
        self.params=params
        self.distincwords=ht.HashMap(self.collisiontype,params)
        pass
    
    def add_book(self, book_title, text):
        hashset=ht.HashSet(self.collisiontype,self.params)
        for i in range(len(text)):
            hashset.insert(text[i])
        x=(book_title,hashset)
        self.hashtable.insert(x)
        pass

    def distinct_words(self, book_title):
        hashset=self.hashtable.find(book_title)
        if hashset is None:
            return []
        distinctwords=[]
        for slot in hashset.table:
            if slot is not None:
                if self.collisiontype == "Chain":
                    distinctwords.extend(slot)
                else:
                    distinctwords.append(slot)
        x=(book_title,len(distinctwords))
        self.distincwords.insert(x)
        return distinctwords
    
    def count_distinct_words(self, book_title):
        return self.distincwords.find(book_title)
    
    def search_keyword(self, keyword):
        list1=[]
        if self.collisiontype != "Chain":
            for i in self.hashtable.table:
                if i is not None and i[0][1].find(keyword):
                    list1.append(i[0])
            return list1
        
        pass
    
    def print_books(self):
        pass