-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: localhost    Database: mydb
-- ------------------------------------------------------
-- Server version	8.0.44

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `applications`
--

DROP TABLE IF EXISTS `applications`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `applications` (
  `ApplicationID` int NOT NULL AUTO_INCREMENT,
  `ApplicationDate` date DEFAULT NULL,
  `Candidates_CandidateID` int NOT NULL,
  `JobPositions_PositionID` int NOT NULL,
  `Status` varchar(50) DEFAULT 'Submitted',
  PRIMARY KEY (`ApplicationID`),
  KEY `fk_Applications_Candidates1_idx` (`Candidates_CandidateID`),
  KEY `fk_Applications_JobPositions1_idx` (`JobPositions_PositionID`),
  KEY `idx_application_status` (`Status`),
  CONSTRAINT `fk_Applications_Candidates1` FOREIGN KEY (`Candidates_CandidateID`) REFERENCES `candidates` (`CandidateID`),
  CONSTRAINT `fk_Applications_JobPositions1` FOREIGN KEY (`JobPositions_PositionID`) REFERENCES `jobpositions` (`PositionID`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `applications`
--

LOCK TABLES `applications` WRITE;
/*!40000 ALTER TABLE `applications` DISABLE KEYS */;
INSERT INTO `applications` VALUES (1,'2026-04-10',1,2,'Submitted'),(2,'2026-04-12',2,1,'Hired'),(3,'2026-04-15',3,3,'Submitted'),(4,'2026-04-18',4,5,'Submitted'),(5,'2026-04-20',5,4,'Submitted'),(6,'2026-04-10',1,2,'Submitted'),(7,'2026-04-12',2,1,'Submitted'),(8,'2026-04-15',3,3,'Submitted'),(9,'2026-04-18',4,5,'Submitted'),(10,'2026-04-20',5,4,'Submitted'),(11,'2026-04-10',1,2,'Submitted'),(12,'2026-04-12',2,1,'Submitted'),(13,'2026-04-15',3,3,'Submitted'),(14,'2026-04-18',4,5,'Submitted'),(15,'2026-04-20',5,4,'Submitted'),(16,'2026-04-10',1,2,'Submitted'),(17,'2026-04-12',2,1,'Submitted'),(18,'2026-04-15',3,3,'Submitted'),(19,'2026-04-18',4,5,'Submitted'),(20,'2026-04-20',5,4,'Submitted');
/*!40000 ALTER TABLE `applications` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `candidates`
--

DROP TABLE IF EXISTS `candidates`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `candidates` (
  `CandidateID` int NOT NULL AUTO_INCREMENT,
  `CandidateName` varchar(300) NOT NULL,
  `DateOfBirth` date DEFAULT NULL,
  `Email` varchar(100) DEFAULT NULL,
  `PhoneNumbers` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`CandidateID`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `candidates`
--

LOCK TABLES `candidates` WRITE;
/*!40000 ALTER TABLE `candidates` DISABLE KEYS */;
INSERT INTO `candidates` VALUES (1,'Nguyen Hoang Thanh','1998-05-12','nguyenhoangthanh@gmail.com','0901234567'),(2,'Tran Gia Nam','1999-08-22','trangianam@gmail.com','0912345678'),(3,'Nguyen Pham Tuan','1997-11-05','Nguyenphamtuan@gmail.com','0923456789'),(4,'Cao Ha Hai Dang','2000-02-15','caohahaidang@gmail.com','0934567890'),(5,'Nguyen Huu Anh','1996-12-30','huuanh@gmail.com','0945678901'),(6,'Nguyen Hoang Thanh','1998-05-12','nguyenhoangthanh@gmail.com','0901234567'),(7,'Tran Gia Nam','1999-08-22','trangianam@gmail.com','0912345678'),(8,'Nguyen Pham Tuan','1997-11-05','Nguyenphamtuan@gmail.com','0923456789'),(9,'Cao Ha Hai Dang','2000-02-15','caohahaidang@gmail.com','0934567890'),(10,'Nguyen Huu Anh','1996-12-30','huuanh@gmail.com','0945678901'),(11,'Nguyen Hoang Thanh','1998-05-12','nguyenhoangthanh@gmail.com','0901234567'),(12,'Tran Gia Nam','1999-08-22','trangianam@gmail.com','0912345678'),(13,'Nguyen Pham Tuan','1997-11-05','Nguyenphamtuan@gmail.com','0923456789'),(14,'Cao Ha Hai Dang','2000-02-15','caohahaidang@gmail.com','0934567890'),(15,'Nguyen Huu Anh','1996-12-30','huuanh@gmail.com','0945678901'),(16,'Nguyen Hoang Thanh','1998-05-12','nguyenhoangthanh@gmail.com','0901234567'),(17,'Tran Gia Nam','1999-08-22','trangianam@gmail.com','0912345678'),(18,'Nguyen Pham Tuan','1997-11-05','Nguyenphamtuan@gmail.com','0923456789'),(19,'Cao Ha Hai Dang','2000-02-15','caohahaidang@gmail.com','0934567890'),(20,'Nguyen Huu Anh','1996-12-30','huuanh@gmail.com','0945678901');
/*!40000 ALTER TABLE `candidates` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employers`
--

DROP TABLE IF EXISTS `employers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employers` (
  `EmployerID` int NOT NULL AUTO_INCREMENT,
  `EmployerName` varchar(300) NOT NULL,
  `Email` varchar(105) DEFAULT NULL,
  `PhoneNumber` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`EmployerID`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employers`
--

LOCK TABLES `employers` WRITE;
/*!40000 ALTER TABLE `employers` DISABLE KEYS */;
INSERT INTO `employers` VALUES (1,'Techcombank','hr@techcombank.com.vn','02431234567'),(2,'FPT Software','recruitment@fsoft.com.vn','02439876543'),(3,'VNG Corporation','tuyendung@vng.com.vn','02831112222'),(4,'VinBrain','contact@vinbrain.net','02433334444'),(5,'Shopee Vietnam','careers@shopee.vn','02835556666'),(6,'Techcombank','hr@techcombank.com.vn','02431234567'),(7,'FPT Software','recruitment@fsoft.com.vn','02439876543'),(8,'VNG Corporation','tuyendung@vng.com.vn','02831112222'),(9,'VinBrain','contact@vinbrain.net','02433334444'),(10,'Shopee Vietnam','careers@shopee.vn','02835556666'),(11,'Techcombank','hr@techcombank.com.vn','02431234567'),(12,'FPT Software','recruitment@fsoft.com.vn','02439876543'),(13,'VNG Corporation','tuyendung@vng.com.vn','02831112222'),(14,'VinBrain','contact@vinbrain.net','02433334444'),(15,'Shopee Vietnam','careers@shopee.vn','02835556666'),(16,'Techcombank','hr@techcombank.com.vn','02431234567'),(17,'FPT Software','recruitment@fsoft.com.vn','02439876543'),(18,'VNG Corporation','tuyendung@vng.com.vn','02831112222'),(19,'VinBrain','contact@vinbrain.net','02433334444'),(20,'Shopee Vietnam','careers@shopee.vn','02835556666'),(21,'Techcombank','hr@techcombank.com.vn','02431234567'),(22,'FPT Software','recruitment@fsoft.com.vn','02439876543'),(23,'VNG Corporation','tuyendung@vng.com.vn','02831112222'),(24,'VinBrain','contact@vinbrain.net','02433334444'),(25,'Shopee Vietnam','careers@shopee.vn','02835556666'),(26,'Techcombank','hr@techcombank.com.vn','02431234567'),(27,'FPT Software','recruitment@fsoft.com.vn','02439876543'),(28,'VNG Corporation','tuyendung@vng.com.vn','02831112222'),(29,'VinBrain','contact@vinbrain.net','02433334444'),(30,'Shopee Vietnam','careers@shopee.vn','02835556666');
/*!40000 ALTER TABLE `employers` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `interviews`
--

DROP TABLE IF EXISTS `interviews`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `interviews` (
  `InterviewsID` int NOT NULL AUTO_INCREMENT,
  `InterviewsDate` date DEFAULT NULL,
  `Results` varchar(50) DEFAULT NULL,
  `Applications_ApplicationID` int NOT NULL,
  PRIMARY KEY (`InterviewsID`),
  KEY `fk_Interviews_Applications1_idx` (`Applications_ApplicationID`),
  CONSTRAINT `fk_Interviews_Applications1` FOREIGN KEY (`Applications_ApplicationID`) REFERENCES `applications` (`ApplicationID`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `interviews`
--

LOCK TABLES `interviews` WRITE;
/*!40000 ALTER TABLE `interviews` DISABLE KEYS */;
INSERT INTO `interviews` VALUES (1,'2026-04-15','Pass',1),(2,'2026-04-16','Pass',2),(3,'2026-04-20','Fail',3),(4,'2026-04-22','Pass',4),(5,'2026-04-25','Pending',5),(6,'2026-05-10','Pass',2);
/*!40000 ALTER TABLE `interviews` ENABLE KEYS */;
UNLOCK TABLES;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`root`@`localhost`*/ /*!50003 TRIGGER `AfterInterviewResultUpdate` AFTER UPDATE ON `interviews` FOR EACH ROW BEGIN
    -- Lắng nghe sự thay đổi trên cột 'Results' (có chữ s)
    IF NEW.Results != OLD.Results THEN
        
        -- Nếu cột Results được cập nhật thành 'Pass'
        IF NEW.Results = 'Pass' THEN
            UPDATE applications
            SET Status = 'Hired'
            WHERE ApplicationID = NEW.Applications_ApplicationID;
            
        -- Nếu cột Results được cập nhật thành 'Fail'
        ELSEIF NEW.Results = 'Fail' THEN
            UPDATE applications
            SET Status = 'Rejected'
            WHERE ApplicationID = NEW.Applications_ApplicationID;
            
        END IF;
    END IF;
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Table structure for table `jobpositions`
--

DROP TABLE IF EXISTS `jobpositions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `jobpositions` (
  `PositionID` int NOT NULL AUTO_INCREMENT,
  `PositionName` varchar(300) NOT NULL,
  `JobDescription` longtext,
  `Employers_EmployerID` int NOT NULL,
  PRIMARY KEY (`PositionID`),
  KEY `fk_JobPositions_Employers_idx` (`Employers_EmployerID`),
  KEY `idx_position_name` (`PositionName`),
  CONSTRAINT `fk_JobPositions_Employers` FOREIGN KEY (`Employers_EmployerID`) REFERENCES `employers` (`EmployerID`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `jobpositions`
--

LOCK TABLES `jobpositions` WRITE;
/*!40000 ALTER TABLE `jobpositions` DISABLE KEYS */;
INSERT INTO `jobpositions` VALUES (1,'Data Analyst','Phân tích dữ liệu tài chính, làm báo cáo SQL và Python',1),(2,'Python Backend Developer','Xây dựng RESTful API và quản trị CSDL',2),(3,'Machine Learning Engineer','Huấn luyện và triển khai mô hình AI',4),(4,'Product Manager','Quản lý vòng đời sản phẩm công nghệ',3),(5,'Marketing Specialist','Lên kế hoạch và chạy chiến dịch quảng cáo',5),(6,'Data Analyst','Phân tích dữ liệu tài chính, làm báo cáo SQL và Python',1),(7,'Python Backend Developer','Xây dựng RESTful API và quản trị CSDL',2),(8,'Machine Learning Engineer','Huấn luyện và triển khai mô hình AI',4),(9,'Product Manager','Quản lý vòng đời sản phẩm công nghệ',3),(10,'Marketing Specialist','Lên kế hoạch và chạy chiến dịch quảng cáo',5),(11,'Data Analyst','Phân tích dữ liệu tài chính, làm báo cáo SQL và Python',1),(12,'Python Backend Developer','Xây dựng RESTful API và quản trị CSDL',2),(13,'Machine Learning Engineer','Huấn luyện và triển khai mô hình AI',4),(14,'Product Manager','Quản lý vòng đời sản phẩm công nghệ',3),(15,'Marketing Specialist','Lên kế hoạch và chạy chiến dịch quảng cáo',5),(16,'Data Analyst','Phân tích dữ liệu tài chính, làm báo cáo SQL và Python',1),(17,'Python Backend Developer','Xây dựng RESTful API và quản trị CSDL',2),(18,'Machine Learning Engineer','Huấn luyện và triển khai mô hình AI',4),(19,'Product Manager','Quản lý vòng đời sản phẩm công nghệ',3),(20,'Marketing Specialist','Lên kế hoạch và chạy chiến dịch quảng cáo',5);
/*!40000 ALTER TABLE `jobpositions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Temporary view structure for view `view_application_summary`
--

DROP TABLE IF EXISTS `view_application_summary`;
/*!50001 DROP VIEW IF EXISTS `view_application_summary`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `view_application_summary` AS SELECT 
 1 AS `ApplicationID`,
 1 AS `CandidateName`,
 1 AS `PositionName`,
 1 AS `ApplicationDate`,
 1 AS `Status`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `view_interview_results`
--

DROP TABLE IF EXISTS `view_interview_results`;
/*!50001 DROP VIEW IF EXISTS `view_interview_results`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `view_interview_results` AS SELECT 
 1 AS `InterviewsID`,
 1 AS `CandidateName`,
 1 AS `PositionName`,
 1 AS `InterviewsDate`,
 1 AS `Results`*/;
SET character_set_client = @saved_cs_client;

--
-- Dumping routines for database 'mydb'
--
/*!50003 DROP FUNCTION IF EXISTS `CountApplications` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`localhost` FUNCTION `CountApplications`(p_PositionID INT) RETURNS int
    DETERMINISTIC
BEGIN
    DECLARE app_count INT;
    
    -- Lấy dữ liệu từ bảng applications (viết thường theo đúng schema của bạn)
    SELECT COUNT(*) INTO app_count
    FROM applications
    WHERE JobPositions_PositionID = p_PositionID;
    
    RETURN app_count;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `ScheduleInterview` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`root`@`localhost` PROCEDURE `ScheduleInterview`(
    IN p_ApplicationID INT,
    IN p_InterviewDate DATE
)
BEGIN
    -- Lưu ý: Tôi đang dùng tên cột giống dòng số 9 của bạn. 
    -- Hãy chắc chắn bảng của bạn dùng 'InterviewsDate' và 'Results' (có chữ s)
    INSERT INTO interviews (InterviewsDate, Results, Applications_ApplicationID)
    VALUES (p_InterviewDate, 'Pending', p_ApplicationID);

    UPDATE applications
    SET Status = 'Interviewing'
    WHERE ApplicationID = p_ApplicationID;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Final view structure for view `view_application_summary`
--

/*!50001 DROP VIEW IF EXISTS `view_application_summary`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `view_application_summary` AS select `a`.`ApplicationID` AS `ApplicationID`,`c`.`CandidateName` AS `CandidateName`,`j`.`PositionName` AS `PositionName`,`a`.`ApplicationDate` AS `ApplicationDate`,`a`.`Status` AS `Status` from ((`applications` `a` join `candidates` `c` on((`a`.`Candidates_CandidateID` = `c`.`CandidateID`))) join `jobpositions` `j` on((`a`.`JobPositions_PositionID` = `j`.`PositionID`))) */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `view_interview_results`
--

/*!50001 DROP VIEW IF EXISTS `view_interview_results`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `view_interview_results` AS select `i`.`InterviewsID` AS `InterviewsID`,`c`.`CandidateName` AS `CandidateName`,`j`.`PositionName` AS `PositionName`,`i`.`InterviewsDate` AS `InterviewsDate`,`i`.`Results` AS `Results` from (((`interviews` `i` join `applications` `a` on((`i`.`Applications_ApplicationID` = `a`.`ApplicationID`))) join `candidates` `c` on((`a`.`Candidates_CandidateID` = `c`.`CandidateID`))) join `jobpositions` `j` on((`a`.`JobPositions_PositionID` = `j`.`PositionID`))) */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-04-23  2:42:34
