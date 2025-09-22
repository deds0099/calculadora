# AgriCalc Pro - Sistema de Simulação de Engorda de Gado

## Overview

Esta é uma aplicação web moderna e sofisticada que simula operações de engorda de gado para planejamento de negócios agrícolas. O sistema calcula custos, receita e lucro para operações de engorda de bovinos através de uma interface web interativa. Foi projetado para ajudar fazendeiros e profissionais agrícolas a tomar decisões informadas sobre investimentos em engorda de gado.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Application Structure
- **Web-based architecture**: Multi-file structure with separation of concerns (HTML/CSS/JavaScript)
- **Modern responsive interface**: Glass morphism design with gradients, animations, and mobile-first approach
- **Client-side processing**: All calculations performed in browser for immediate results
- **Static file serving**: Simple Python HTTP server for development

### Core Components
- **Frontend Interface**: `index.html` - Modern HTML5 structure with semantic forms and result displays
- **Styling System**: `static/css/style.css` - Sophisticated CSS with glassmorphism effects, responsive grid, and smooth animations
- **Calculation Engine**: `static/js/calculadora.js` - Modular JavaScript with input validation, number formatting, and result animation
- **Web Server**: `servidor.py` - Custom HTTP server with cache-control headers and static file serving

### File Structure
```
├── index.html              # Main application page
├── servidor.py             # Development web server
├── static/
│   ├── css/
│   │   └── style.css       # Modern styling and responsive design
│   └── js/
│       └── calculadora.js  # Calculation logic and user interactions
└── replit.md              # Project documentation
```

### Data Flow
- **Input Collection**: Modern form with real-time validation and user-friendly error handling
- **Client-side Processing**: Immediate calculation without server round-trips
- **Animated Results**: Smooth number animations and color-coded profit/loss indicators
- **Responsive Display**: Adaptive layout for desktop and mobile devices

### Design Patterns
- **MVC-inspired separation**: Clear distinction between presentation (HTML), styling (CSS), and logic (JavaScript)
- **Progressive enhancement**: Works without JavaScript for basic functionality
- **Mobile-first design**: Responsive grid system adapting from 1-column to 2-column layouts
- **Glassmorphism UI**: Modern visual design with backdrop filters and translucent elements

### Key Features
- **Modern Interface**: Gradient backgrounds, glassmorphism effects, and smooth animations
- **Responsive Design**: Adapts to all screen sizes with mobile-optimized layouts
- **Real-time Validation**: Instant feedback on form inputs with positive number constraints
- **Animated Results**: Number counting animations and color-coded profit/loss indicators
- **Brazilian Localization**: Currency (R$), weight (kg), and percentage formatting
- **Professional Branding**: "AgriCalc Pro" with sophisticated visual identity

## Calculations Implemented

### Core Business Logic
1. **Peso Total Inicial**: quantidade × peso médio inicial
2. **Consumo de Ração**: percentual configurável do peso vivo total por dia × período
3. **Custo Total da Ração**: consumo total × preço da ração
4. **Custo dos Animais**: valor gasto na compra dos animais
5. **Peso Total Final Estimado**: quantidade × peso médio estimado após engorda
6. **Receita Bruta**: peso total final estimado × preço da carne
7. **Custo Total**: custo da ração + custo dos animais
8. **Lucro Estimado**: receita bruta - custo total
9. **Margem de Lucro**: (lucro ÷ receita) × 100%

### Input Parameters
- **Quantidade de animais**: número inteiro positivo
- **Peso médio inicial**: peso em kg por animal
- **Peso médio estimado após engorda**: peso final esperado em kg por animal
- **Período de engorda**: duração em dias
- **Consumo diário**: percentual configurável entre 0,1% e 10% do peso vivo
- **Preço da ração**: valor em R$ por kg
- **Preço da carne**: valor em R$ por kg
- **Valor dos animais**: custo total de aquisição em R$

## External Dependencies

### Runtime Dependencies
- **Python 3.11**: Web server runtime environment
- **Modern Web Browser**: Chrome, Firefox, Safari, or Edge for optimal experience
- **External CDNs**: Google Fonts (Poppins), Font Awesome icons

### System Requirements
- Web browser with JavaScript enabled
- HTTP server capability (Python included)
- UTF-8 encoding support for Portuguese characters
- Responsive viewport support for mobile devices
- No database or external service integrations required

### Development Stack
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Server**: Python HTTP server with custom request handling
- **Styling**: Modern CSS with flexbox/grid, custom properties, and animations
- **Icons**: Font Awesome 6.0 icon library
- **Typography**: Google Fonts (Poppins family)