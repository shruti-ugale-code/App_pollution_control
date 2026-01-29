import 'dart:async';
import 'package:flutter/material.dart';
import '../models/pollution_models.dart';
import '../services/api_service.dart';

class DashboardScreen extends StatefulWidget {
  const DashboardScreen({super.key});

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  PollutionData? _liveData;
  StatusResponse? _status;
  bool _isLoading = false;
  late Timer _timer;

  @override
  void initState() {
    super.initState();
    _loadData();
    // Auto-refresh every 10 seconds
    _timer = Timer.periodic(const Duration(seconds: 10), (timer) {
      _loadData();
    });
  }

  @override
  void dispose() {
    _timer.cancel();
    super.dispose();
  }

  Future<void> _loadData() async {
    setState(() {
      _isLoading = true;
    });

    try {
      // Fetch both live data and status concurrently
      final results = await Future.wait([
        ApiService.getLiveData(),
        ApiService.getStatus(),
      ]);

      setState(() {
        _liveData = results[0] as PollutionData?;
        _status = results[1] as StatusResponse?;
        _isLoading = false;
      });
    } catch (e) {
      setState(() {
        _isLoading = false;
      });
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Error loading data: $e')),
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('🌍 Pollution Monitor'),
        backgroundColor: Theme.of(context).primaryColor,
        foregroundColor: Colors.white,
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh),
            onPressed: _loadData,
          ),
        ],
      ),
      body: RefreshIndicator(
        onRefresh: _loadData,
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(16.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              // Connection Status
              _buildConnectionStatus(),
              
              const SizedBox(height: 20),
              
              // Main Metrics Cards
              if (_liveData != null) ...[
                _buildMetricsGrid(),
                const SizedBox(height: 20),
                _buildStatusCard(),
              ] else if (_isLoading) ...[
                const Center(child: CircularProgressIndicator()),
              ] else ...[
                _buildNoDataCard(),
              ],
              
              const SizedBox(height: 20),
              
              // Alerts Section
              if (_status?.alerts.isNotEmpty == true) ...[
                _buildAlertsSection(),
                const SizedBox(height: 20),
              ],
              
              // Quick Actions
              _buildQuickActions(),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildConnectionStatus() {
    return Container(
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: _liveData != null 
            ? Colors.green.withOpacity(0.2)
            : Colors.red.withOpacity(0.2),
        borderRadius: BorderRadius.circular(12),
        border: Border.all(
          color: _liveData != null ? Colors.green : Colors.red,
          width: 2,
        ),
      ),
      child: Row(
        children: [
          Icon(
            _liveData != null ? Icons.check_circle : Icons.error,
            color: _liveData != null ? Colors.green : Colors.red,
          ),
          const SizedBox(width: 8),
          Text(
            _liveData != null 
                ? 'Connected to Server' 
                : 'Connection Error - Check if server is running',
            style: TextStyle(
              color: _liveData != null ? Colors.green : Colors.red,
              fontWeight: FontWeight.bold,
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildMetricsGrid() {
    return GridView.count(
      crossAxisCount: 2,
      shrinkWrap: true,
      physics: const NeverScrollableScrollPhysics(),
      crossAxisSpacing: 16,
      mainAxisSpacing: 16,
      children: [
        _buildMetricCard(
          title: 'Air Quality (PM2.5)',
          value: '${_liveData!.pm}',
          unit: 'μg/m³',
          icon: Icons.air,
          category: _liveData!.pmCategory,
          color: _getColorForPM(_liveData!.pm),
        ),
        _buildMetricCard(
          title: 'Noise Level',
          value: '${_liveData!.noise}',
          unit: 'dB',
          icon: Icons.volume_up,
          category: _liveData!.noiseCategory,
          color: _getColorForNoise(_liveData!.noise),
        ),
      ],
    );
  }

  Widget _buildMetricCard({
    required String title,
    required String value,
    required String unit,
    required IconData icon,
    required String category,
    required Color color,
  }) {
    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Container(
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(16),
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: [color.withOpacity(0.3), color.withOpacity(0.1)],
          ),
        ),
        padding: const EdgeInsets.all(16),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(icon, size: 40, color: color),
            const SizedBox(height: 12),
            Text(
              title,
              textAlign: TextAlign.center,
              style: const TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.w500,
              ),
            ),
            const SizedBox(height: 8),
            Text(
              value,
              style: const TextStyle(
                fontSize: 32,
                fontWeight: FontWeight.bold,
              ),
            ),
            Text(
              unit,
              style: const TextStyle(
                fontSize: 14,
                color: Colors.grey,
              ),
            ),
            const SizedBox(height: 8),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
              decoration: BoxDecoration(
                color: color.withOpacity(0.2),
                borderRadius: BorderRadius.circular(20),
              ),
              child: Text(
                category,
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.bold,
                  color: color,
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildStatusCard() {
    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Container(
        padding: const EdgeInsets.all(20),
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(16),
          color: _getStatusColor(_status?.overallLevel ?? 'UNKNOWN')
              .withOpacity(0.1),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Icon(
                  _getStatusIcon(_status?.overallLevel ?? 'UNKNOWN'),
                  color: _getStatusColor(_status?.overallLevel ?? 'UNKNOWN'),
                  size: 28,
                ),
                const SizedBox(width: 12),
                const Text(
                  'Current Status',
                  style: TextStyle(
                    fontSize: 20,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ],
            ),
            const SizedBox(height: 16),
            Text(
              _status?.message ?? 'No status available',
              style: const TextStyle(fontSize: 16),
            ),
            const SizedBox(height: 16),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceAround,
              children: [
                _buildInfoItem('Location', _liveData?.location ?? 'Unknown'),
                _buildInfoItem('Ward', _liveData?.ward ?? 'Unknown'),
                _buildInfoItem('Updated', _liveData?.serverTime ?? 'Unknown'),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildInfoItem(String label, String value) {
    return Column(
      children: [
        Text(
          label,
          style: const TextStyle(
            fontSize: 12,
            color: Colors.grey,
          ),
        ),
        const SizedBox(height: 4),
        Text(
          value,
          style: const TextStyle(
            fontSize: 14,
            fontWeight: FontWeight.w500,
          ),
          textAlign: TextAlign.center,
        ),
      ],
    );
  }

  Widget _buildAlertsSection() {
    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Container(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Row(
              children: [
                Icon(Icons.warning_amber, color: Colors.orange, size: 28),
                SizedBox(width: 12),
                Text(
                  'Active Alerts',
                  style: TextStyle(
                    fontSize: 20,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ],
            ),
            const SizedBox(height: 16),
            ..._status!.alerts.map((alert) => _buildAlertCard(alert)).toList(),
          ],
        ),
      ),
    );
  }

  Widget _buildAlertCard(Alert alert) {
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: alert.level == 'CRITICAL' 
            ? Colors.red.withOpacity(0.1)
            : Colors.orange.withOpacity(0.1),
        borderRadius: BorderRadius.circular(12),
        border: Border.all(
          color: alert.level == 'CRITICAL' ? Colors.red : Colors.orange,
          width: 2,
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            alert.message,
            style: const TextStyle(
              fontSize: 16,
              fontWeight: FontWeight.bold,
            ),
          ),
          const SizedBox(height: 8),
          Text(
            alert.recommendation,
            style: const TextStyle(fontSize: 14),
          ),
        ],
      ),
    );
  }

  Widget _buildNoDataCard() {
    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Container(
        padding: const EdgeInsets.all(40),
        child: Column(
          children: [
            const Icon(Icons.cloud_off, size: 60, color: Colors.grey),
            const SizedBox(height: 20),
            const Text(
              'No Data Available',
              style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 10),
            const Text(
              'Start the backend server and send some data',
              textAlign: TextAlign.center,
              style: TextStyle(color: Colors.grey),
            ),
            const SizedBox(height: 20),
            ElevatedButton.icon(
              onPressed: _loadData,
              icon: const Icon(Icons.refresh),
              label: const Text('Retry'),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildQuickActions() {
    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      child: Container(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'Quick Actions',
              style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 16),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceEvenly,
              children: [
                _buildActionButton(
                  icon: Icons.history,
                  label: 'History',
                  onTap: _showHistory,
                ),
                _buildActionButton(
                  icon: Icons.settings,
                  label: 'Settings',
                  onTap: _showSettings,
                ),
                _buildActionButton(
                  icon: Icons.info,
                  label: 'About',
                  onTap: _showAbout,
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildActionButton({
    required IconData icon,
    required String label,
    required VoidCallback onTap,
  }) {
    return ElevatedButton(
      onPressed: onTap,
      style: ElevatedButton.styleFrom(
        padding: const EdgeInsets.all(16),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(icon, size: 30),
          const SizedBox(height: 8),
          Text(label),
        ],
      ),
    );
  }

  // Helper methods for colors and icons
  Color _getColorForPM(int pm) {
    if (pm <= 12) return Colors.green;
    if (pm <= 35) return Colors.yellow.shade700;
    if (pm <= 55) return Colors.orange;
    if (pm <= 150) return Colors.red;
    if (pm <= 250) return Colors.purple;
    return Colors.brown;
  }

  Color _getColorForNoise(int noise) {
    if (noise <= 40) return Colors.green;
    if (noise <= 60) return Colors.yellow.shade700;
    if (noise <= 80) return Colors.orange;
    return Colors.red;
  }

  Color _getStatusColor(String level) {
    switch (level) {
      case 'SAFE': return Colors.green;
      case 'CAUTION': return Colors.orange;
      case 'DANGER': return Colors.red;
      default: return Colors.grey;
    }
  }

  IconData _getStatusIcon(String level) {
    switch (level) {
      case 'SAFE': return Icons.check_circle;
      case 'CAUTION': return Icons.warning;
      case 'DANGER': return Icons.dangerous;
      default: return Icons.help;
    }
  }

  // Action handlers
  void _showHistory() {
    // TODO: Implement history screen
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text('History feature coming soon!')),
    );
  }

  void _showSettings() {
    // TODO: Implement settings screen
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text('Settings feature coming soon!')),
    );
  }

  void _showAbout() {
    showDialog(
      context: context,
      builder: (BuildContext context) {
        return AlertDialog(
          title: const Text('About Pollution Monitor'),
          content: const Text(
            'Smart Pollution Alert System v1.0\n\n'
            'Real-time environmental monitoring with alert system.\n\n'
            'Built with Flutter and Python Flask.',
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.of(context).pop(),
              child: const Text('OK'),
            ),
          ],
        );
      },
    );
  }
}