class PollutionData {
  final int pm;
  final int noise;
  final String location;
  final String ward;
  final String serverTime;
  final String pmCategory;
  final String noiseCategory;
  final String timestamp;

  PollutionData({
    required this.pm,
    required this.noise,
    required this.location,
    required this.ward,
    required this.serverTime,
    required this.pmCategory,
    required this.noiseCategory,
    required this.timestamp,
  });

  factory PollutionData.fromJson(Map<String, dynamic> json) {
    return PollutionData(
      pm: json['pm'] ?? 0,
      noise: json['noise'] ?? 0,
      location: json['location'] ?? 'Unknown',
      ward: json['ward'] ?? 'Unknown',
      serverTime: json['server_time'] ?? '',
      pmCategory: json['pm_category'] ?? 'Unknown',
      noiseCategory: json['noise_category'] ?? 'Unknown',
      timestamp: json['timestamp'] ?? '',
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'pm': pm,
      'noise': noise,
      'location': location,
      'ward': ward,
      'server_time': serverTime,
      'pm_category': pmCategory,
      'noise_category': noiseCategory,
      'timestamp': timestamp,
    };
  }
}

class Alert {
  final String type;
  final String level;
  final String message;
  final String recommendation;

  Alert({
    required this.type,
    required this.level,
    required this.message,
    required this.recommendation,
  });

  factory Alert.fromJson(Map<String, dynamic> json) {
    return Alert(
      type: json['type'] ?? '',
      level: json['level'] ?? '',
      message: json['message'] ?? '',
      recommendation: json['recommendation'] ?? '',
    );
  }
}

class StatusResponse {
  final String status;
  final String message;
  final String overallLevel;
  final List<Alert> alerts;
  final PollutionData? currentReadings;

  StatusResponse({
    required this.status,
    required this.message,
    required this.overallLevel,
    required this.alerts,
    this.currentReadings,
  });

  factory StatusResponse.fromJson(Map<String, dynamic> json) {
    return StatusResponse(
      status: json['status'] ?? '',
      message: json['message'] ?? '',
      overallLevel: json['overall_level'] ?? '',
      alerts: (json['alerts'] as List<dynamic>?)
          ?.map((alert) => Alert.fromJson(alert))
          .toList() ?? [],
      currentReadings: json['current_readings'] != null
          ? PollutionData.fromJson(json['current_readings'])
          : null,
    );
  }
}