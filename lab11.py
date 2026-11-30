# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers): # DONE
    # Outline (write your plan here first):
    
    # function starts by defining a smaller async helper function which will take one element at a time
    # and double it. The overall function then creates a list of objects by calling the helper on each element
    # in numbers. finally the function returns the list produced by gather. 

    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.

    # helper function
    async def double_num(n):
        return n*2
    
    # holds each doubled number
    coros = []

    # loops over numbers and calls helper on each element and adds to results
    for num in numbers:
        coros.append(double_num(num))
    
    return await asyncio.gather(*coros)


async def fastest(jobs):
    # Outline:

    # function creates a helper that awaits asyncio.sleep(delay) and then returns label
    # the overall function then loops over jobs to build a list of objects from the helper function
    # which then puts them through asyncio.as_completed(coros) which returns the tasks in the order
    # that they finish. finally function loops over asyncio.as_completed(coros) await the very first 
    # completed task to get its result and immediately retun it

    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)

    # helper function
    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label
    
    # holds results in order
    coros = []

    # loops over jobs and appends to coros
    for label, delay, in jobs:
        coros.append(run_job(label, delay))
    
    # loops over the completed results and returns its results by delay time
    for job in asyncio.as_completed(coros):
        return await job

def echo_once(host, port, message):
    # Outline:

    # function starts by creating a IPv4 TCP socket using socket.socket()
    # then connects it to (host, port) using .connect((host, port)) and then converts
    # message from a string to bytes with messade.encode() and sends all of it with sendall()
    # finally function reads response bytes from server using data = s.recv(1024), decodes data
    # back into a string with data.decode() and returns it

    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))
        client.sendall(message.encode())
        reply = client.recv(1024)
        return reply.decode()



def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
