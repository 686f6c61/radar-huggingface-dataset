# ShUnYA200/ShunyaMatch-v1

## Resumen

ShunyaMatch-v1 es un modelo de fingerprinting de audio (huella acústica) desarrollado por ShUnYA200 como parte del stack offline Shunya-Suite. Su función es convertir fragmentos de audio de 1,0 segundo en vectores de 64 dimensiones normalizados L2, de modo que una consulta ruidosa o degradada pueda emparejarse con la pista original mediante similitud coseno. Resuelve el problema de la recuperación de audio (audio retrieval) en entornos sin conectividad ni infraestructura pesada.

La relevancia del modelo radica en su extremada economía de recursos: 135.296 parámetros (0,54 MB en FP32 ONNX) y ejecución en CPU con NumPy y ONNX Runtime, sin PyTorch ni base de datos vectorial externa. Se entrenó desde cero con aprendizaje contrastivo InfoNCE sobre audio real (ESC-50 y voz en inglés, hindi y maratí), y mantiene capacidad de emparejamiento bajo ruido, reverberación, volumen bajo, jitter temporal y desplazamientos de tono/velocidad de ±4%.

No es un modelo generativo ni un clasificador de etiquetas semánticas: es un extractor de embeddings para búsqueda y verificación de audio por similitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de fingerprinting de audio (detalles de capas no disponibles); entrenada con aprendizaje contrastivo InfoNCE |
| Parametros totales | 135.296 (0,54 MB en FP32 ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 1,0 segundo de audio por huella |
| Tipos de cuantizacion | FP32 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (audio no lingüístico; entrenamiento con voz en inglés, hindi y maratí) |
| Licencia | Apache 2.0 (código y pesos) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una red neuronal compacta de 135.296 parámetros que transforma cada segmento de audio de 1,0 segundo en un embedding de 64 dimensiones normalizado L2. El entrenamiento se realizó desde cero con aprendizaje contrastivo InfoNCE sobre audio real procedente de ESC-50 y de voz en inglés, hindi y maratí. La model card no detalla la composición exacta de las capas (convoluciones, pooling, etc.), por lo que ese dato queda como no disponible.

La innovación técnica principal es la eficiencia: el modelo se exporta a ONNX y se ejecuta sobre ONNX Runtime en CPU con NumPy, sin dependencia de PyTorch ni de una base de datos vectorial externa. La model card reporta una diferencia máxima entre las salidas de PyTorch y ONNX de 1,34e-07, lo que indica una exportación fiel. En un MacBook Air M4 con un hilo de CPU, el modelo genera una huella de 1,0 segundo en 0,381 ms, lo que equivale a 2.623 veces el tiempo real.

## Capacidades

- Extracción de huellas acústicas: convierte segmentos de audio de 1,0 segundo en vectores de 64 dimensiones normalizados L2.
- Emparejamiento por similitud: recupera la pista original a partir de una consulta degradada mediante similitud coseno.
- Robustez ante degradaciones: mantiene precisión bajo jitter temporal de ±80 ms, volumen a -18 dB, cambios de velocidad/tono de +4%, ruido de 5 dB y 0 dB, y reverberación de sala combinada con ruido.
- Rechazo de pistas desconocidas: umbral de similitud de 0,70 con una tasa de rechazo correcto del 89,0% en controles negativos.
- Ejecución en CPU sin PyTorch: inferencia con NumPy y ONNX Runtime.
- Indexación ligera: creación de índices de referencia y consulta por archivo mediante la API de ShunyaMatch (create_index, add_file, query_file).
- No soporta generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.

## Casos de uso

- Identificación musical offline en dispositivos sin conexión: el modelo indexa pistas locales y empareja fragmentos capturados con el micrófono, con 99,6% de Top-1 en condiciones limpias y 84,0% con ruido pesado de 0 dB, todo en CPU.
- Verificación de integridad de contenido audiovisual: comparar fragmentos de audio de archivos o emisiones con una biblioteca de referencia para detectar reutilización o duplicados, usando el rechazo de pistas desconocidas al 89,0%.
- Búsqueda en archivos de podcast o grabaciones largas: segmentar en ventanas de 1,0 segundo, generar huellas a 2.623 veces el tiempo real y localizar un clip concreto por similitud.
- Detección de contenido en streams o radios: procesar audio en tiempo real con ventanas de 1 segundo y emparejar contra un índice de referencia para identificar la fuente.
- Aplicaciones de accesibilidad y asistentes de escucha: reconocer sonidos o voces del entorno mediante similitud con un catálogo preindexado, en dispositivos de bajos recursos.
- Prototipado e investigación en recuperación de audio: servir de base para experimentos de audio retrieval y fingerprinting con un coste computacional mínimo (0,54 MB y 0,381 ms por huella).
- Sistemas embebidos y edge computing: desplegar en dispositivos con CPU limitada donde no cabe un modelo con PyTorch ni una base vectorial externa.

## Benchmarks y rendimiento

Evaluación sobre 250 pistas de audio reales no vistas y 100 pistas de control negativo desconocidas, con consulta de una sola ventana de 1,0 segundo:

| Condición (250 pistas no vistas) | Top-1 Accuracy | Similitud mediana |
|---|---|---|
| Limpio (exacto) | 99,6% | 1,000 |
| Jitter temporal (±80 ms) | 99,6% | 0,974 |
| Volumen bajo (-18 dB) | 99,6% | 1,000 |
| Velocidad / tono (+4%) | 99,6% | 0,953 |
| Ruido (5 dB ESC-50) | 96,8% | 0,845 |
| Reverberación de sala + ruido 5 dB | 93,6% | 0,781 |
| Ruido pesado (0 dB ESC-50) | 84,0% | 0,708 |
| Rechazo de pista desconocida (@ 0,70) | 89,0% | 0,567 |

Métricas de eficiencia comunicadas: 135.296 parámetros, 0,54 MB FP32 ONNX, 0,381 ms por huella de 1,0 segundo en MacBook Air M4 con un hilo de CPU (2.623 veces el tiempo real) y diferencia máxima PyTorch-ONNX de 1,34e-07. No se han publicado resultados de benchmarks comparativos con modelos de fingerprinting clásicos (Shazam, Dejavu, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo (0,54 MB FP32) está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU con ONNX Runtime. No se documentan requisitos de GPU.
- Cabe en cualquier GPU de consumo, pero no es necesario; el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime con NumPy; API Python de ShunyaMatch (create_index, add_file, query_file) y uso por línea de comandos (shunya_match.py).
- Latencia y throughput: 0,381 ms por huella de 1,0 segundo en MacBook Air M4 con un hilo de CPU, equivalente a 2.623 veces el tiempo real.
- Dependencias: numpy, onnxruntime, huggingface_hub y soundfile.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros / tamaño | Robustez documentada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShunyaMatch-v1 | Fingerprinting neuronal (InfoNCE), embeddings de 64 dim | 135.296 (0,54 MB ONNX) | Top-1 99,6% limpio; 84,0% con ruido 0 dB; rechazo 89,0% @ 0,70 | Apache 2.0 | ONNX en Hugging Face; parte de Shunya-Suite |
| Shazam (algoritmo propietario) | Fingerprinting espectral por picos (no difundido) | No disponible | No disponible | Propietario | Servicio comercial, no open source |
| Dejavu (open source) | Fingerprinting acústico clásico (picos espectrales) | No disponible | No disponible en la información | No disponible en la información | Repositorio open source |
| Modelos contrastivos de audio (p. ej. CLAP) | Embeddings contrastivos audio-texto | No disponible en la información | No disponible | No disponible | Disponibles en Hugging Face |

No hay datos comparativos directos publicados en la información disponible; la tabla anterior refleja únicamente las categorías de enfoque.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgos por género, acento o tipo de audio; el entrenamiento se limitó a ESC-50 y voz en inglés, hindi y maratí, por lo que el rendimiento en otros dominios o idiomas no está validado.
- Riesgo de falsos positivos y negativos: con ruido pesado (0 dB) el Top-1 cae al 84,0% y el rechazo de pistas desconocidas se sitúa en el 89,0% al umbral de 0,70; el umbral debe calibrarse por caso de uso.
- Limitación de ventana: cada huella cubre 1,0 segundo de audio; clips más cortos o con transiciones pueden degradar el emparejamiento.
- Idioma: aunque se entrenó con voz en inglés, hindi y maratí, no se documentan evaluaciones por idioma ni lingüísticas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets subyacentes (ESC-50 y los corpus de voz) antes de producción.
- Advertencia de uso: el modelo no genera texto ni clasifica etiquetas semánticas; es un extractor de embeddings para búsqueda y verificación por similitud.
- Madurez: repositorio con 0 descargas y 0 likes, creado el 2026-12-30; se recomienda validación independiente antes de adoptarlo en producción.
- No se documenta el offset exacto ni la resolución temporal del emparejamiento más allá del ejemplo de la API (offset_sec).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShUnYA200/ShunyaMatch-v1
- Repositorio del stack Shunya-Suite: https://github.com/Shunya2003/Shunya-Suite
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
