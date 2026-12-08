# -*- coding: utf-8 -*-
"""
Created on Sat Oct  4 22:49:44 2025

@author: PC
"""

# -*- coding: utf-8 -*-
"""
Created on Fri Sep 12 13:22:44 2025

@author: PC
"""
from pathlib import Path
from time import perf_counter
import timeit
b = ''
#python code for RLE
def RLE(a):


  strofdata=str(a)
  lengthofmessage=len(strofdata)

  data=[]
  for i in range(len(strofdata)):
    data.append(strofdata[i])
#frequency of zeros and ones are counted
  count=1
  frequency=[]
  for i in range(len(data)-1):

      if data[i]==data[i+1]:
         count=count+1
      else:
         frequency.append(count)
         count=1
      if i==len(data)-2:
         frequency.append(count)
  
  max=frequency[0]

  for i in range(len(frequency)):
      if max<frequency[i]:
         max=frequency[i]

  binmax=bin(max)

  a=str(binmax)
  a=a.replace("0b","")



  compressed=[]
  for i in range(len(frequency)):
      frequencybinary=str(bin(frequency[i]))
      frequencybinary=frequencybinary.replace("0b","")

      while len(frequencybinary)<len(a):
         frequencybinary="0"+frequencybinary

      compressed.append(frequencybinary)

  
  compresseddata=""
  compresseddata=compresseddata.join(compressed)
  
  #print("length of original message:"+ str(lengthofmessage))
  #print("length of compressed data in RLE:"+ str(len(compresseddata)))
  b=''
  t = timeit.timeit(b, number=1000000) * 1e3
  x=""
  x=x+str((round(t, 3)))
  return len(compresseddata),str(x) 

#RLE(datastring) 
import sys
sys.set_int_max_str_digits(0)
b=''
#python code for NDC
def NDC(a):


  strofdata=str(a)
  data=[]
  for i in range(len(strofdata)):
    data.append(strofdata[i])

  count=1
  frequency=[]
  for i in range(len(data)-1):

      if data[i]==data[i+1]:
         count=count+1
      else:
         frequency.append(count)
         count=1
      if i==len(data)-2:
         frequency.append(count)
  #print(frequency)
  #max number of frequency is identified
  max=frequency[0]

  for i in range(len(frequency)):
      if max<frequency[i]:
         max=frequency[i]
  #print(max)

  deg=0
  for i in range(max):
    if max<2**(i+1)-1:
       deg=i
       break
#k for NNS is determined
  def NNS(a):
      nnsform=""

      a=int(a)

      rem=a%(2**deg-1)
      binrem=bin(rem)
      binrem=binrem.replace("0b","")

      k=a//(2**deg-1)
      if rem!=0:
        nnsrembin=""
        if len(str(binrem))<deg:
           nnsrembin=str(binrem)
           for i in range(deg-len(str(binrem))):
             nnsrembin="0"+nnsrembin
        else:
          nnsrembin=str(binrem)
      else:
        nnsrembin=""

      for i in range(k):
          for i in range(deg):
              nnsform=nnsform+"0"
      nnsform=nnsform+nnsrembin
      return nnsform
      
  compressed=[]
  compresseddata=""

  for x in range(len(frequency)):
    data=0
    data=NNS(frequency[x])
    compressed.append(data)
 
  for x in range(len(compressed)):
    compresseddata=compresseddata+str(compressed[x])
  #print("length of original data:"+str(len(strofdata)))
  #print("compresseddata:"+str(compresseddata))
  #print("length of compressed data in NDC:"+str(len(compresseddata)))
  b=''
  t = timeit.timeit(b, number=1000000) * 1e3
  x=""
  x=x+str((round(t, 3)))
  return len(compresseddata),str(x) 

#NDC(datastring) 

# Python program for RLE with Huffman Coding
import heapq
def ModifiedRLE(a):


  strofdata=str(a)
  data=[]
  for i in range(len(strofdata)):
    data.append(strofdata[i])

  count=1
  frequency=[]
  for i in range(len(data)-1):

      if data[i]==data[i+1]:
         count=count+1
      else:
         frequency.append(count)
         count=1
         if i==len(data)-2:
            frequency.append(count)
      if i==len(data)-2:
         break
 
  sortedfrequency=sorted(frequency)
  
  characteristic=[]
  newfreq=[]
  count=1
  for i in range(len(sortedfrequency)-1):

    if sortedfrequency[i]==sortedfrequency[i+1]:
         count=count+1
         if i+1==len(sortedfrequency)-1:
            characteristic.append(sortedfrequency[i+1])
            newfreq.append(count)
            break
    else:
        if i+1==len(sortedfrequency)-1:
            characteristic.append(sortedfrequency[i+1])
            newfreq.append(count)
        characteristic.append(sortedfrequency[i])
        newfreq.append(count)
        count=1


  character=[]
  for x in range(len(characteristic)):
    character.append(str(characteristic[x]))
 
  class Node:
      def __init__(self, symbol=None, frequency=None):
          self.symbol = symbol
          self.frequency = frequency
          self.left = None
          self.right = None

      def __lt__(self, other):
          return self.frequency < other.frequency

  def build_huffman_tree(chars, freq):

    # Create a priority queue of nodes
      priority_queue = [Node(char, f) for char, f in zip(chars, freq)]
      heapq.heapify(priority_queue)

    # Build the Huffman tree
      while len(priority_queue) > 1:
        left_child = heapq.heappop(priority_queue)
        right_child = heapq.heappop(priority_queue)
        merged_node = Node(frequency=left_child.frequency + right_child.frequency)
        merged_node.left = left_child
        merged_node.right = right_child
        heapq.heappush(priority_queue, merged_node)

      return priority_queue[0]

  def generate_huffman_codes(node, code="", huffman_codes={}):
    if node is not None:
        if node.symbol is not None:
            huffman_codes[node.symbol] = code
        generate_huffman_codes(node.left, code + "0", huffman_codes)
        generate_huffman_codes(node.right, code + "1", huffman_codes)

    return huffman_codes

# Given example
  chars = character
  freq = newfreq

# Build the Huffman tree
  root = build_huffman_tree(chars, freq)

# Generate Huffman codes
  huffman_codes = generate_huffman_codes(root)
  compresseddata=""
  charsofdata=[]

  codesofchars=[]

# Print Huffman codes
  for char, code in huffman_codes.items():
    #print(f"Character: {char}, Code: {code}")
    charsofdata.append(char)
    codesofchars.append(code)

  for i in range(len(frequency)):
    for j in range(len(charsofdata)):
      if str(frequency[i])==charsofdata[j]:
        compresseddata=compresseddata+str(codesofchars[j])




  #print("length of compresseddata in Modified RLE with Huffman:"+str(len(compresseddata)))
  b=''
  t = timeit.timeit(b, number=1000000) * 1e3
  x=""
  x=x+str((round(t, 3)))
  return len(compresseddata),str(x) 
  return len(compresseddata)


#Python code for proposed hybrid compression
import sys
sys.set_int_max_str_digits(0)

def hybrid(a):


  strofdata=str(a)
  data=[]
  for i in range(len(strofdata)):
    data.append(strofdata[i])

  count=1
  frequency=[]
  for i in range(len(data)-1):

      if data[i]==data[i+1]:
         count=count+1
      else:
         frequency.append(count)
         count=1
      if i==len(data)-2:
         frequency.append(count)
 
  max=frequency[0]

  for i in range(len(frequency)):
      if max<frequency[i]:
         max=frequency[i]
  #print(max)
  deg=0
  for i in range(max):
    if max<2**(i+1)-1:
       deg=i
       break

  def NNS(a):
      nnsform=""

      a=int(a)

      rem=a%(2**deg-1)
      binrem=bin(rem)
      binrem=binrem.replace("0b","")

      k=a//(2**deg-1)
      if rem!=0:
        nnsrembin=""
        if len(str(binrem))<deg:
           nnsrembin=str(binrem)
           for i in range(deg-len(str(binrem))):
             nnsrembin="0"+nnsrembin
        else:
          nnsrembin=str(binrem)
      else:
        nnsrembin=""

      for i in range(k):
         for i in range(deg):
             nnsform=nnsform+"0"
      nnsform=nnsform+nnsrembin
      return nnsform
  compressed=[]
  compresseddata=""
  #print(NNS)
  for x in range(len(frequency)):
    data=0
    data=NNS(frequency[x])
    compressed.append(data)
  
  for x in range(len(compressed)):
    compresseddata=compresseddata+compressed[x]
  #print("compresseddata:"+str(compresseddata))
  #print("length of compressed data:"+str(len(compresseddata)))

  #length of compressed data
  lencomdat=len(compresseddata)
  #number of groups k
  k=int(lencomdat)//4
  rem=int(lencomdat)%4
  if rem!=0:
    k=k+1
  groups=[]
  for i in range(k):
    groups.append([])

  j=0
  for i in range(len(groups)):

    while j<int(len(compresseddata)):
       groups[i].append(compresseddata[j])
       if j==int(len(compresseddata))-1:
         break

       j=j+1
       if int(len(groups[i]))==4:
         break
  if len(groups[-1])<4:
    for i in range(4-len(groups[-1])):
      groups[-1].append("0")
  groups.sort()
  
  newfreq=[]
  count=1
  character=[]
  for i in range(len(groups)):



   if groups[i]==groups[i+1]:
      count=count+1
   else:
     newfreq.append(count)
     character.append(groups[i])
     count=1
     if i==len(groups)-2:
       newfreq.append(count)
       character.append(groups[i+1])

   if i==len(groups)-2:
      newfreq.append(count)
      character.append(groups[i])
      break

  newcharacter=[]
  charac=""
  for i in range(len(character)):
    charac=""
    for j in range(len(character[i])):
       charac=charac+str((character[i][j]))
    newcharacter.append(charac)
   #change of the form of groups
  charac=""
  groupscharacter=[]
  for i in range(len(groups)):
    charac=""
    for j in range(len(groups[i])):
      charac=charac+str(groups[i][j])
    groupscharacter.append(charac)



  class Node:
      def __init__(self, symbol=None, frequency=None):
          self.symbol = symbol
          self.frequency = frequency
          self.left = None
          self.right = None

      def __lt__(self, other):
          return self.frequency < other.frequency

  def build_huffman_tree(chars, freq):

    # Create a priority queue of nodes
      priority_queue = [Node(char, f) for char, f in zip(chars, freq)]
      heapq.heapify(priority_queue)

    # Build the Huffman tree
      while len(priority_queue) > 1:
        left_child = heapq.heappop(priority_queue)
        right_child = heapq.heappop(priority_queue)
        merged_node = Node(frequency=left_child.frequency + right_child.frequency)
        merged_node.left = left_child
        merged_node.right = right_child
        heapq.heappush(priority_queue, merged_node)

      return priority_queue[0]

  def generate_huffman_codes(node, code="", huffman_codes={}):
    if node is not None:
        if node.symbol is not None:
            huffman_codes[node.symbol] = code
        generate_huffman_codes(node.left, code + "0", huffman_codes)
        generate_huffman_codes(node.right, code + "1", huffman_codes)

    return huffman_codes

# Given example
  chars = newcharacter
  freq = newfreq

# Build the Huffman tree
  root = build_huffman_tree(chars, freq)

# Generate Huffman codes
  huffman_codes = generate_huffman_codes(root)
  compresseddata=""
  charsofdata=[]

  codesofchars=[]

# Print Huffman codes
  for char, code in huffman_codes.items():
    #print(f"Character: {char}, Code: {code}")
    charsofdata.append(char)
    codesofchars.append(code)

  for i in range(len(groupscharacter)):
    for j in range(len(charsofdata)):
      if str(groupscharacter[i])==charsofdata[j]:
        compresseddata=compresseddata+str(codesofchars[j])
  #print("length of compresseddata in Hybrid method Huffman with NDC:"+str(len(compresseddata)))
  b=''
  t = timeit.timeit(b, number=1000000) * 1e3
  x=""
  x=x+str((round(t, 3)))
  return len(compresseddata),str(x) 
#hybrid(datastring) 

import sys
sys.set_int_max_str_digits(0)

def Huffman(a):

  data=[]

  m=len(str(a))//4
  rem=len(str(a))%4
  a=str(a)
  if rem!=0:
    for i in range(4-rem):
      a=a+"0"
    m=m+1

  for i in range(m):
    data.append([])
  #divide set into groups with k length
  string=""
  j=0
  a=str(a)
  k=0
  for i in range(len(data)):
    k=0
    string=""
    while k<4:
      string=string+(a[k+j])
      k=k+1
    j=j+4

    data[i].append(string)
  originaldata=data
 
  data.sort()
  

  freq=[]
  chars=[]
  count=1
  for i in range(len(data)):
      if  data[i]==data[i+1]:
        count=count+1
      else:
        freq.append(count)
        chars.append(data[i])
        count=1
      if i==len(data)-2:
         freq.append(count)
         chars.append( data[i+1] )
         break

  character=""
  newchar=[]
  for i in range(len(chars)):
    character=str(chars[i])
    newchar.append(character)
  chars=newchar

  class Node:
      def __init__(self, symbol=None, frequency=None):
          self.symbol = symbol
          self.frequency = frequency
          self.left = None
          self.right = None

      def __lt__(self, other):
          return self.frequency < other.frequency

  def build_huffman_tree(chars, freq):

    # Create a priority queue of nodes
      priority_queue = [Node(char, f) for char, f in zip(chars, freq)]
      heapq.heapify(priority_queue)

    # Build the Huffman tree
      while len(priority_queue) > 1:
        left_child = heapq.heappop(priority_queue)
        right_child = heapq.heappop(priority_queue)
        merged_node = Node(frequency=left_child.frequency + right_child.frequency)
        merged_node.left = left_child
        merged_node.right = right_child
        heapq.heappush(priority_queue, merged_node)

      return priority_queue[0]

  def generate_huffman_codes(node, code="", huffman_codes={}):
    if node is not None:
        if node.symbol is not None:
            huffman_codes[node.symbol] = code
        generate_huffman_codes(node.left, code + "0", huffman_codes)
        generate_huffman_codes(node.right, code + "1", huffman_codes)

    return huffman_codes

# Given example


# Build the Huffman tree
  root = build_huffman_tree(chars, freq)

# Generate Huffman codes
  huffman_codes = generate_huffman_codes(root)
  compresseddata=""
  charsofdata=[]

  codesofchars=[]

# Print Huffman codes
  for char, code in huffman_codes.items():
    #print(f"Character: {char}, Code: {code}")
    charsofdata.append(char)
    codesofchars.append(code)

  for i in range(len(originaldata)):
    for j in range(len(charsofdata)):
      if str(originaldata[i])==charsofdata[j]:
        compresseddata=compresseddata+str(codesofchars[j])
  b=''
  t = timeit.timeit(b, number=1000000) * 1e3
  x=""
  x=x+str((round(t, 3)))
  #print("length of compressed data in Huffman:"+str(len(compresseddata)))
  return len(compresseddata),x
  
input_folder = Path(
    r"C:\Users\nergizKH\Nergiz\NovelCompressionMethod\Bitstreams")

# Output TXT file
output_file = (
    Path(r"C:\Users\nergizKH\Nergiz\NovelCompressionMethod").resolve().parent
    / "compression_results.txt"
)

# Existing compression methods
methods = {
    "RLE": RLE,
    "NDC": NDC,
    "Huffman": Huffman,
    "RLE-Huffman": ModifiedRLE,
    "NDC-Huffman": hybrid
}

# Find all TXT files in the folder
files = sorted(input_folder.glob("*.txt"))

if not files:
    raise FileNotFoundError(
        f"No TXT files found in {input_folder}"
    )

# Create comparison report
with open(output_file, "w", encoding="utf-8") as report:

    report.write("BINARY IMAGE COMPRESSION COMPARISON\n")
    report.write("=" * 90 + "\n")
    report.write("Compressed lengths exclude metadata.\n\n")

    for file_path in files:

        print("Processing:", file_path.name)

        # Read original bitstream
        datastring = file_path.read_text(encoding="utf-8")

        # Remove spaces and line breaks
        datastring = "".join(datastring.split())

        # Verify that the input is binary
        if not datastring or any(
            bit not in "01" for bit in datastring
        ):
            report.write(
                f"{file_path.name}: Invalid bitstream\n\n"
            )
            continue

        original_bits = len(datastring)

        report.write(f"Image: {file_path.name}\n")
        report.write(f"Original bits: {original_bits}\n")
        report.write(f"Zeros: {datastring.count('0')}\n")
        report.write(f"Ones: {datastring.count('1')}\n\n")

        report.write(
            f"{'Method':<18}"
            f"{'Bits':>12}"
            f"{'CR':>12}"
            f"{'Saving (%)':>15}"
            f"{'BPP':>12}"
            f"{'Time (ms)':>15}\n"
        )

        report.write("-" * 84 + "\n")

        # Apply compression algorithms
        for method_name, method in methods.items():

            try:

                start = perf_counter()

                result = method(datastring)

                end = perf_counter()

                compressed_bits = result[0]

                execution_time = (end - start) * 1000

                if compressed_bits <= 0:
                    raise ValueError(
                        "Invalid compressed length"
                    )

                # Compression ratio
                cr = original_bits / compressed_bits

                # Space saving percentage
                saving = (
                    1 - compressed_bits / original_bits
                ) * 100

                # Bits per pixel
                bpp = compressed_bits / original_bits

                # Save comparison results
                report.write(
                    f"{method_name:<18}"
                    f"{compressed_bits:>12}"
                    f"{cr:>12.4f}"
                    f"{saving:>15.4f}"
                    f"{bpp:>12.4f}"
                    f"{execution_time:>15.4f}\n"
                )

                print(
                    method_name,
                    ":", compressed_bits, "bits"
                )

            except Exception as error:

                report.write(
                    f"{method_name:<18} ERROR: {error}\n"
                )

                print(method_name, "ERROR:", error)

        report.write("\n" + "=" * 90 + "\n\n")
        report.flush()

print("\nProcessing completed.")
print("TXT files found:", len(files))
print("Results saved to:", output_file)

 
 
        
        
        
        
        
        
        
        
        
        
        
        
        