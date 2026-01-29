import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/pollution_models.dart';

class ApiService {
  static const String baseUrl = 'http://127.0.0.1:5000';
  
  // Fetch live pollution data
  static Future<PollutionData?> getLiveData() async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/liveData'),
        headers: {'Content-Type': 'application/json'},
      );
      
      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        return PollutionData.fromJson(data);
      }
      return null;
    } catch (e) {
      print('Error fetching live data: $e');
      return null;
    }
  }
  
  // Fetch status and alerts
  static Future<StatusResponse?> getStatus() async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/status'),
        headers: {'Content-Type': 'application/json'},
      );
      
      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        return StatusResponse.fromJson(data);
      }
      return null;
    } catch (e) {
      print('Error fetching status: $e');
      return null;
    }
  }
  
  // Fetch historical data
  static Future<List<PollutionData>> getHistory({int limit = 50}) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/history?limit=$limit'),
        headers: {'Content-Type': 'application/json'},
      );
      
      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        if (data['records'] != null) {
          return (data['records'] as List)
              .map((item) => PollutionData.fromJson(item))
              .toList();
        }
      }
      return [];
    } catch (e) {
      print('Error fetching history: $e');
      return [];
    }
  }
  
  // Send pollution data (for testing)
  static Future<bool> sendData(Map<String, dynamic> data) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/uploadData'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode(data),
      );
      
      return response.statusCode == 200;
    } catch (e) {
      print('Error sending data: $e');
      return false;
    }
  }
}