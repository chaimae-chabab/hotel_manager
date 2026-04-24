-- CITY
CREATE TABLE IF NOT EXISTS `CITY` (
  `Name` varchar(32) NOT NULL,
  `Latitude` float DEFAULT NULL,
  `Longitude` float DEFAULT NULL,
  `Country` varchar(32) DEFAULT NULL,
  `Region` varchar(32) NOT NULL,
  PRIMARY KEY (`Name`)
);

-- TRAVEL_AGENCY
CREATE TABLE IF NOT EXISTS `TRAVEL_AGENCY` (
  `CodA` int NOT NULL,
  `WebSite` varchar(32) DEFAULT NULL,
  `Tel` varchar(32) NOT NULL,
  `Street_Address` varchar(32) NOT NULL,
  `ZIP_Address` int NOT NULL,
  `City_Address` varchar(32) NOT NULL,
  `Num_Address` int NOT NULL,
  `Country_Address` varchar(32) NOT NULL,
  PRIMARY KEY (`CodA`),
  FOREIGN KEY (`City_Address`) REFERENCES `CITY` (`Name`)
);

-- ROOM
CREATE TABLE IF NOT EXISTS `ROOM` (
  `CodR` int NOT NULL,
  `Floor` int NOT NULL,
  `SurfaceArea` int NOT NULL,
  `Type` varchar(32) NOT NULL,
  PRIMARY KEY (`CodR`)
);

-- HAS_AMENITIES
CREATE TABLE IF NOT EXISTS `HAS_AMENITIES` (
  `AMENITIES_Amenity` varchar(32) NOT NULL,
  `ROOM_CodR` int NOT NULL,
  PRIMARY KEY (`AMENITIES_Amenity`, `ROOM_CodR`),
  FOREIGN KEY (`ROOM_CodR`) REFERENCES `ROOM`(`CodR`)
);

-- HAS_SPACES
CREATE TABLE IF NOT EXISTS `HAS_SPACES` (
  `SPACES_Space` varchar(32) NOT NULL,
  `ROOM_CodR` int NOT NULL,
  PRIMARY KEY (`SPACES_Space`, `ROOM_CodR`),
  FOREIGN KEY (`ROOM_CodR`) REFERENCES `ROOM`(`CodR`)
);

-- BOOKING
CREATE TABLE IF NOT EXISTS `BOOKING` (
  `ROOM_CodR` int NOT NULL,
  `StartDate` varchar(32) NOT NULL,
  `EndDate` varchar(32) NOT NULL,
  `Cost` double NOT NULL,
  `TRAVEL_AGENCY_CodA` int NOT NULL,
  PRIMARY KEY (`ROOM_CodR`, `StartDate`),
  FOREIGN KEY (`ROOM_CodR`) REFERENCES `ROOM`(`CodR`),
  FOREIGN KEY (`TRAVEL_AGENCY_CodA`) REFERENCES `TRAVEL_AGENCY`(`CodA`)
);
