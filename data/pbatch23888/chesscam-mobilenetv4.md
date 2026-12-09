# PBatch23888/chesscam-mobilenetv4

## Resumen

ChessCam MobileNetV4 es un modelo de visión por computador especializado en la lectura de posiciones de ajedrez a partir de imágenes o vídeo de cámara. Lo desarrolla PBatch23888 para su integración en ChessCam, una aplicación web que reconoce tableros de ajedrez en el navegador y los convierte a notación FEN. El modelo resuelve un problema doble: por un lado clasifica la pieza de cada una de las 64 casillas y, por otro, predice la posición geométrica de cada casilla en la imagen, lo que permite a la aplicación localizar y recortar el tablero por sí misma sin intervención del usuario.

Técnicamente es un modelo híbrido: un codificador convolucional MobileNetV4 Conv-Medium (extraído de timm) seguido de un decodificador transformer de 4 capas con 64 consultas aprendidas, una por casilla, inspirado en el diseño ChessQueries. Trabaja sobre entradas de 320 × 320 píxeles RGBA y se distribuye en dos formatos: LiteRT (TFLite) para ejecución en navegador vía WebAssembly y safetensors para PyTorch. Su relevancia actual radica en que demuestra que un modelo de menos de 22 MB puede ejecutar reconocimiento de tablero en tiempo casi interactivo (unos 100 ms por fotograma en la CPU de un Pixel 7a) sin GPU ni servidor.

El modelo se ha destilado a partir de un profesor DINOv3 ViT-B/16 de 512 × 512, lo que le permite heredar capacidad de representación visual con una huella mucho menor. La licencia MIT y la disponibilidad de pesos en dos formatos lo hacen directamente utilizable tanto en producción web como en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 Conv-Medium (encoder) + transformer decoder de 4 capas con 64 consultas aprendidas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 320 × 320) |
| Tipos de cuantizacion | FP16 (LiteRT), FP32 (safetensors) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | LiteRT/TFLite (FP16), safetensors (FP32) |

## Arquitectura y entrenamiento

El codificador es la variante `mobilenetv4_conv_medium` de timm en modo `features_only`. Los mapas de características de stride 16 y stride 32 se proyectan a 256 canales cada uno y se fusionan mediante FPN (el de stride 32 se sobremuestrea 2× por vecino más cercano y se suma al de stride 16), produciendo una rejilla única de 20 × 20 (400 tokens). A esos tokens se les añaden codificaciones posicionales senoidales 2D y se pasan a un decodificador transformer post-norm de 4 capas, 8 cabezas, anchura 256 y FFN de 512, donde 64 consultas aprendidas (una por casilla, en orden FEN de a8 a h1) atienden a la rejilla. Una cabeza de posición (Linear 256→256, GELU, Linear 256→3) produce para cada casilla su centro (x, y) y una desviación estándar de incertidumbre.

El entrenamiento emplea destilación desde un profesor DINOv3 ViT-B/16 (`vit_base_patch16_dinov3.lvd1689m`, 512 × 512) entrenado sobre los 15 conjuntos de datos del proyecto (solo `Split.TRAIN`). El modelo final incorpora una temperatura de calibración horneada en los pesos (T = 1.8160) para que las probabilidades de pieza sean utilizables directamente en producción. La entrada es uint8 RGBA de forma (1, 320, 320, 4) y el coste computacional es de 2,15 GMAC por fotograma.

## Capacidades

- Clasificación de pieza por casilla: 13 clases (`. P N B R Q K p n b r q k`) para las 64 casillas en orden FEN.
- Localización geométrica de cada casilla: centro (x, y) normalizado en [0, 1] más incertidumbre por casilla, lo que permite estimar una homografía y recortar el tablero.
- Detección de orientación del tablero mediante el mapa de atención de las consultas (hacia dónde queda la fila 8).
- Robustez ante oclusiones parciales: la homografía se ajusta de forma robusta a casillas tapadas por manos u objetos.
- Conversión implícita de imagen a FEN (image-to-FEN) combinando clasificación y geometría.
- Ejecución en navegador sin GPU mediante LiteRT.js sobre WebAssembly.
- No soporta tool calling, agentes, texto ni razonamiento multi-paso: es exclusivamente un modelo de visión.

## Casos de uso

- Digitalización de partidas en directo desde el móvil: el modelo procesa fotogramas de cámara a 320 × 320 y, con el tracker BeamTracker, reconstruye la secuencia de jugadas; en la evaluación de vídeo logra 81/97 partidas perfectas con 0,48 casillas mal leídas por fotograma.
- Aplicación web de análisis de ajedrez sin servidor: al ejecutarse con LiteRT.js en CPU (unos 100 ms por fotograma en un Pixel 7a), permite subir o capturar una imagen y obtener el FEN íntegramente en el cliente, sin coste de infraestructura ni envío de datos.
- Corrección automática de diagramas de ajedrez en publicaciones: dado un diagrama escaneado o fotografiado, el modelo devuelve la posición en FEN para su validación con un motor como Stockfish.
- Asistencia a árbitros y clubs: lectura automática de posiciones en torneos para verificar reclamaciones o registrar incidencias, gracias a la predicción de incertidumbre por casilla que señala zonas dudosas.
- Extracción de datos para entrenamiento de motores: generación masiva de pares imagen-FEN a partir de archivos de vídeo de partidas, útil para aumentar datasets de ajedrez.
- Integración en apps móviles offline: el archivo TFLite de 21,8 MB cabe en el paquete de una app y se ejecuta en CPU, sin necesidad de conexión ni de GPU.
- Herramienta educativa: seguimiento en tiempo real de un tablero físico para mostrar sugerencias o explicaciones sobre la posición detectada.

## Benchmarks y rendimiento

Evaluación a nivel de imagen (Formato: % de tablero exacto / % por casilla):

| Modelo | Entrada | Test | Video Test |
|---|---:|---:|---:|
| ChessCam MobileNetV4 v5 (profesor DINOv3-B) | 320 × 320 | 36,0% / 95,03% | 71,3% / 99,11% |
| ChessCam MobileNetV4 v4 | 320 × 320 | 36,0% / 95,09% | 68,2% / 98,83% |
| ChessCam MobileNetV4 v3 | 320 × 320 | 32,0% / 94,28% | 57,9% / 98,06% |
| ChessQ Lite V6 | 644 × 644 | 62,0% / 98,66% | 64,4% / 97,87% |

Evaluación a nivel de vídeo (97 partidas de test, 6 canales, 4 fps, BeamTracker):

| Modelo | Partidas perfectas | Prefijo correcto | Correcciones | Casillas mal leídas/fotograma |
|---|---:|---:|---:|---:|
| ChessCam MobileNetV4 v5 | 81/97 (83,5%) | 91,7% | 338 (3,48/partida) | 0,48 |
| ChessCam MobileNetV4 v4 | 80/97 (82,5%) | 91,2% | 239 (2,46/partida) | 0,55 |
| ChessCam MobileNetV4 v3 | 73/97 (75,3%) | 87,4% | 577 (5,95/partida) | 0,93 |

En desglose por conjunto de datos, v5 destaca en ChessReD (87,5% / 99,75%), ChessCog (84,5% / 99,72%), CVChess (96,9% / 99,95%) y Charlotte (89,2% / 99,73%), mientras que rinde peor en ChessQ Test whole (20,0% / 92,31%) y Samryan (17,4% / 97,08%).

## Requisitos de hardware

- VRAM estimada: inferior a 200 MB en FP16; el modelo TFLite ocupa 21,8 MB y el safetensors FP32 43,3 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para lotes grandes en servidor, cualquier GPU moderna (RTX 4090, A100, H100) acelera el procesamiento, pero no es necesaria.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles de gama media.
- Opciones de despliegue: LiteRT.js (WebAssembly, navegador), LiteRT/TFLite nativo en Android/iOS, PyTorch con safetensors en servidor, exportación a ONNX no documentada.
- Latencia y throughput: aproximadamente 100 ms por fotograma en la CPU de un Pixel 7a con LiteRT.js; el coste es de 2,15 GMAC por inferencia a 320 × 320.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tablero exacto (test) | Por casilla (test) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| ChessCam MobileNetV4 v5 | no disponible | 320 × 320 | 36,0% | 95,03% | MIT | Hugging Face |
| ChessQ Lite V6 | no disponible | 644 × 644 | 62,0% | 98,66% | no disponible | no disponible |
| ChessCam MobileNetV4 v4 | no disponible | 320 × 320 | 36,0% | 95,09% | MIT | Hugging Face |
| ChessCam MobileNetV4 v3 | no disponible | 320 × 320 | 32,0% | 94,28% | MIT | Hugging Face |

ChessQ Lite V6 obtiene mejor precisión por imagen en el conjunto de test, pero requiere una entrada de 644 × 644 (cuatro veces más píxeles) y su licencia y disponibilidad no están documentadas en la información proporcionada. ChessCam prioriza velocidad y despliegue en navegador frente a precisión bruta en imagen estática.

## Limitaciones y advertencias

- Precisión limitada en tableros completos: solo el 36,0% de las imágenes de test se leen de forma exacta, aunque el 95,03% de las casillas individuales son correctas.
- Rendimiento bajo en el conjunto ChessQ Test whole (20,0% de tablero exacto) y en Samryan (17,4%), lo que sugiere dificultades con tableros completos no recortados o con estilos visuales concretos.
- Depende del tracker externo (BeamTracker) para convertir lecturas por fotograma en secuencias de jugadas fiables.
- Entrada fija de 320 × 320: tableros muy pequeños en la imagen pueden requerir recrop y reintento.
- No procesa texto ni lenguaje natural; no es un modelo de propósito general.
- Riesgo de confusión entre piezas visualmente similares (peón y pieza menor, rey y reina) en imágenes borrosas o con poca luz; la incertidumbre por casilla ayuda a detectarlo pero no lo elimina.
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento subyacentes (ChessReD, ChessCog, SLCC, etc.), no detalladas en la información disponible.
- No se documentan sesgos demográficos ni de otro tipo; al ser un modelo de visión sobre tableros, el riesgo principal es de rendimiento diferencial según condiciones de captura (iluminación, ángulo, tipo de piezas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PBatch23888/chesscam-mobilenetv4
- Aplicación ChessCam: https://www.chesscam.net
- Repositorio ChessQueries: https://github.com/JSeytre/chessqueries
- Paper ChessQueries: https://arxiv.org/abs/2608.30762
- LiteRT.js (Google AI Edge): https://ai.google.dev/edge/litert/web
- Modelo base en timm: https://huggingface.co/timm/mobilenetv4_conv_medium.e250_r384_in12k_ft_in1k
