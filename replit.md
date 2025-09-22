# Cattle Fattening Simulation System

## Overview

This is a Python-based command-line application that simulates cattle fattening operations for agricultural business planning. The system calculates costs, revenue, and profit for bovine fattening operations by taking user inputs such as number of animals, initial weight, fattening period, feed costs, and meat prices. It's designed to help farmers and agricultural professionals make informed decisions about cattle fattening investments.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Application Structure
- **Single-file architecture**: The entire application is contained in `simulacao_engorda_gado.py`, following a simple procedural programming approach
- **Interactive CLI interface**: Uses Python's built-in `input()` function for user interaction with validation loops
- **Functional design**: Core functionality is organized into small, focused functions for specific tasks

### Core Components
- **Input validation system**: `obter_entrada_numerica()` function handles numeric input with type validation and positive value constraints
- **Formatting utilities**: Dedicated functions for Brazilian currency (`formatar_moeda()`) and weight formatting (`formatar_peso()`) with proper locale-specific number formatting
- **Main calculation engine**: Centralized in the `main()` function that orchestrates the entire simulation workflow

### Data Flow
- Sequential input collection → validation → calculation → formatted output presentation
- All data is processed in-memory without persistence requirements
- Real-time calculation and display of results

### Design Patterns
- **Input-Process-Output model**: Clear separation between data collection, processing, and presentation
- **Validation-first approach**: All user inputs are validated before processing
- **Localized formatting**: Brazilian Portuguese locale for currency and number formatting

## External Dependencies

### Runtime Dependencies
- **Python 3.x**: Core runtime environment (no external packages required)
- **Standard Library Only**: Uses only built-in Python modules (`sys`, string formatting, etc.)

### System Requirements
- Command-line interface capability
- UTF-8 encoding support for Portuguese characters
- No database or external service integrations required
- No network connectivity dependencies