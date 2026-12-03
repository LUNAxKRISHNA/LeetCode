class Solution(object):
    def countCollisions(self, directions):
        """
        :type directions: str
        :rtype: int
        """
        directions=directions.lstrip("L")
        directions=directions.rstrip("R")
        s=directions.count("S")
        return(len(directions)-s)