# PBatch23888/chesscam-mobilenetv4

## Resumen

ChessCam MobileNetV4 es un modelo de visión por computador especializado en la lectura de posiciones de ajedrez a partir de imágenes de cámara. Lo desarrolla PBatch23888 para el proyecto ChessCam, una aplicación web que reconoce tableros de ajedrez en directo desde el navegador. El modelo resuelve un problema doble: para cada una de las 64 casillas predice qué pieza la ocupa (o si está vacía) y, además, estima la posición de cada casilla en la imagen, de modo que la aplicación puede localizar y recortar el tablero por sí misma sin detección previa.

Técnicamente es un modelo híbrido: un codificador convolucional MobileNetV4 Conv-M de timm combinado con un decodificador transformer de 4 capas y 8 cabezas con 64 consultas de casilla aprendidas, un diseño inspirado en ChessQueries. Trabaja con entradas de 320 × 320 píxeles RGBA y produce una salida en formato FEN. Se distribuye destilado a partir de ChessQ Lite V6, un modelo profesor de mayor tamaño.

Su relevancia práctica está en la eficiencia: con 24,0 MB en FP16 y unos 103 ms por fotograma en la CPU de un Pixel 7a mediante LiteRT.js, permite inferencia en el navegador sin GPU. La licencia MIT y los formatos TFLite y safetensors facilitan su integración tanto en web como en pipelines de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador MobileNetV4 Conv-M (timm, features_only) + decodificador transformer post-norm de 4 capas, 8 cabezas, ancho 256, con 64 consultas de casilla aprendidas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 320 × 320) |
| Tipos de cuantizacion | FP16 (TFLite) y FP32 (safetensors); calibración de temperatura incorporada (T = 1.7798) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | LiteRT/TFLite (FP16, 24,0 MB) y safetensors (FP32, 47,5 MB) |

## Arquitectura y entrenamiento

El codificador es `mobilenetv4_conv_medium` de timm en modo `features_only`. Sus mapas de características de stride 16 y stride 32 se proyectan cada uno a 256 canales, se les añade codificación posicional senoidal 2D y un embedding por nivel, y se pasan a un decodificador transformer post-norm de 4 capas y 8 cabezas con ancho 256. Las 64 consultas de casilla aprendidas atienden a estas características. Una cabeza de posición (Linear 256 → 256, GELU, Linear 256 → 3) sobre cada casilla decodificada devuelve su centro y su incertidumbre como desviación estándar.

El entrenamiento consta de dos etapas a 320 × 320: primero, 30 épocas sobre 117.477 recortes de tablero procedentes de 12 conjuntos de datos, con destilación desde ChessQ Lite V6; después, se añade la cabeza de posición y el modelo se afina para localizar el tablero. La calibración de temperatura (T = 1.7798) va incorporada en los pesos. La aplicación encaja una homografía sobre los centros de casilla, robusta ante casillas ocultas por manos, y considera el tablero encontrado cuando al menos 40 de las 64 casillas concuerdan con el ajuste y la incertidumbre mediana es como máximo 0,6 de casilla.

## Capacidades

- Clasificación de pieza por casilla en 13 clases (`. P N B R Q K p n b r q k`), con las 64 casillas en orden FEN (a8, b8, …, h1).
- Regresión de la posición de cada casilla: centro (x, y) en [0, 1] y desviación estándar de incertidumbre.
- Localización autónoma del tablero mediante homografía a partir de los centros de casilla, sin detector externo.
- Salida de atención por consulta para orientar el tablero (determinar hacia dónde queda la fila 8).
- Conversión de imagen a FEN como tarea principal (image-to-fen).
- Inferencia en navegador mediante LiteRT.js sobre CPU (WebAssembly, 8 hilos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Digitalización de partidas en directo: el modelo lee el tablero desde la cámara del navegador y emite FEN por fotograma, lo que permite registrar partidas jugadas sobre un tablero físico sin sensores electrónicos.
- Asistencia en análisis post-partida: a partir de los FEN reconstruidos se puede alimentar un motor de ajedrez para revisar errores y generar informes, aprovechando la tolerancia a casillas ocultas por manos.
- Retransmisión de torneos amateur: con 103 ms por fotograma en CPU de móvil, se puede integrar en una web de streaming para mostrar la posición actual y estadísticas en tiempo real sin infraestructura de GPU.
- Aplicaciones educativas de ajedrez: la salida de posición e incertidumbre por casilla permite señalar casillas mal reconocidas y pedir al usuario que reencuadre, útil en apps de entrenamiento.
- Digitalización masiva de material fotográfico: el formato safetensors FP32 permite procesar por lotes archivos de imágenes de tableros en pipelines de PyTorch para construir bases de datos de posiciones.
- Herramienta de arbitraje o verificación: la detección de orientación (fila 8) y la homografía permiten comprobar que la posición capturada es coherente, útil para validar reclamaciones en partidas presenciales.
- Integración en editores de ajedrez web: conversión directa de una foto o fotograma a FEN para cargar la posición en un tablero digital sin transcripción manual.

## Benchmarks y rendimiento

Evaluación a nivel de imagen (Exact Board % / Per-Square %) sobre las particiones de test reservadas:

| Modelo | Entrada | Test | Video Test |
|---|---:|---:|---:|
| ChessCam MobileNetV4 v3 | 320 × 320 | 34,0% / 94,31% | 56,5% / 98,05% |
| ChessQ Lite V6 | 644 × 644 | 62,0% / 98,66% | 64,4% / 97,87% |

Resultados por conjunto de datos (selección):

| Conjunto (test) | ChessCam MobileNetV4 v3 | ChessQ Lite V6 |
|---|---:|---:|
| ChessQ Test (crop) | 34,0% / 94,31% | 62,0% / 98,66% |
| ChessQ Test (whole) | 12,0% / 92,22% | 62,0% / 98,81% |
| YunkerChess | 75,0% / 99,13% | 81,5% / 99,35% |
| ChessFlow | 48,0% / 98,05% | 73,0% / 98,78% |
| Anna Cramling | 40,3% / 96,07% | 47,7% / 95,93% |
| ChessBase India | 62,6% / 98,96% | 77,1% / 99,20% |

Evaluación a nivel de vídeo, modo grabación/subida (78 partidas de test, 6 canales, 4 fps, BeamTracker):

| Modelo | Partidas perfectas | Prefijo correcto | Correcciones | Casillas mal leídas/fotograma |
|---|---:|---:|---:|---:|
| ChessCam MobileNetV4 v3 | 59/78 (75,6%) | 89,2% | 377 (4,83/partida) | 0,93 |

Evaluación a nivel de vídeo, modo juego (156 lados de partida, PlayTracker):

| Modelo | Lados perfectos | Jugadas erróneas enviadas | Jugadas del usuario no enviadas | Retardo mediano |
|---|---:|---:|---:|---:|
| ChessCam MobileNetV4 v3 | 97/156 (62,2%) | 9 (0,4%) | 141 (5,5%) | 1,05 s |

Velocidad (LiteRT.js 2.6.0, Chrome, CPU de Pixel 7a, WebAssembly, 8 hilos):

| Modelo | Tiempo por fotograma |
|---|---:|
| ChessCam MobileNetV4 v3 | 103 ms |

## Requisitos de hardware

- Inferencia web: CPU de móvil o escritorio mediante LiteRT.js y WebAssembly; no requiere GPU. El modelo FP16 ocupa 24,0 MB.
- VRAM estimada: no aplica en el despliegue TFLite; en PyTorch con FP32, el fichero pesa 47,5 MB y cabe holgadamente en cualquier GPU, incluso integrada.
- GPU recomendadas: no hay requisitos publicados; para procesamiento por lotes en PyTorch cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido del modelo.
- Opciones de despliegue: LiteRT.js en navegador (documentado por el autor) y PyTorch con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 103 ms por fotograma en CPU de Pixel 7a con 8 hilos; el autor no publica cifras para otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Exact Board % (Test) | Per-Square % (Test) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| ChessCam MobileNetV4 v3 | no disponible | 320 × 320 | 34,0% | 94,31% | MIT | Hugging Face (TFLite y safetensors) |
| ChessQ Lite V6 | no disponible | 644 × 644 | 62,0% | 98,66% | no disponible | Hugging Face (joelseytre/chessq-lite) |

No se dispone de datos de otros modelos comparables en la información proporcionada. ChessQ Lite V6 es el modelo profesor y ofrece mayor precisión a costa de una entrada cuatro veces mayor y, presumiblemente, mayor coste computacional, aunque no se publican cifras de latencia para él.

## Limitaciones y advertencias

- Precisión notablemente inferior a la del profesor en tableros completos sin recorte: 12,0% de tableros exactos en ChessQ Test (whole) frente al 62,0% de ChessQ Lite V6.
- El rendimiento varía mucho por canal: en modo juego, Anna Cramling acumula 4 jugadas erróneas y 75 no enviadas, y MaDD no logra ningún lado perfecto.
- Depende de la homografía y de umbrales heurísticos (40 de 64 casillas concordantes, incertidumbre mediana ≤ 0,6): tableros muy pequeños, mal encuadrados u ocluidos pueden no detectarse.
- Riesgo de confusión entre piezas de apariencia similar y en condiciones de iluminación adversas; la incertidumbre por casilla debe usarse para filtrar.
- No procesa lenguaje ni admite instrucciones: cualquier lógica de corrección o de agente debe implementarse fuera del modelo.
- No se documentan sesgos demográficos ni de otro tipo, pero al entrenarse con 12 conjuntos de datos puede heredar sus sesgos de estilo de tablero, piezas y cámaras.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni documenta el rendimiento fuera de los conjuntos evaluados.
- El orden de las salidas depende del runtime: debe identificarse por forma, no por posición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PBatch23888/chesscam-mobilenetv4
- Modelo base (timm): https://huggingface.co/timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k
- Modelo profesor ChessQ Lite V6: https://huggingface.co/joelseytre/chessq-lite
- Repositorio ChessQueries: https://github.com/JSeytre/chessqueries
- Paper ChessQueries: https://arxiv.org/abs/2608.30762
- Aplicación ChessCam: https://www.chesscam.net
- LiteRT.js (documentación de Google): https://ai.google.dev/edge/litert/web
