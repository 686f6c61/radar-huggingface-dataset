# vasserrrrrrrrrr/ruview

## Resumen

RuView es una colección de modelos de detección mediante señales WiFi (WiFi sensing) publicada por el usuario vasserrrrrrrrrr en Hugging Face. Convierte variaciones de la señal CSI (Channel State Information) captadas por un ESP32-S3 de bajo coste en información espacial: presencia, movimiento, frecuencia respiratoria y cardiaca, conteo de personas (1-4) y estimación de pose con 17 puntos clave COCO. El objetivo es sustituir cámaras y wearables en entornos sensibles (habitaciones, baños, residencias), incluyendo escenarios a través de paredes de pladur, madera o tejido, y en oscuridad total.

El repositorio incluye dos familias: WiFlow Pose Model v0.7.0 (red temporal convolucional dilatada, 189K parámetros, 974 KB) entrenada con supervisión de cámara durante la fase de entrenamiento, y un Contrastive Sensing Model v0.6.0 (encoder de 48 KB con embeddings de 128 dimensiones, cuantizable a 4 y 2 bits, hasta 8 KB y 4 KB respectivamente) pensado para inferencia en el propio ESP32. El pipeline se etiqueta como `onnxruntime`, admite adaptadores LoRA por nodo/estancia y está licenciado en MIT.

Su relevancia ahora radica en que propone sensing no invasivo y preservador de privacidad con hardware de 9 USD y entrenamiento en menos de 20 minutos, lo que baja drásticamente la barrera para prototipos de edge AI. No obstante, la propia model card incluye un aviso de corrección: la cifra anterior de "100 % de precisión de presencia" fue retirada en la tarjeta relacionada `ruvnet/wifi-densepose-pretrained` porque se midió sobre una grabación de una sola clase, por lo que cualquier dato de precisión de presencia debe tratarse como no verificado hasta que se publique una evaluación multiclase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WiFlow: TCN con 2 bloques convolucionales causales dilatados (k=3, d=[1,2]), 35 -> 32 -> 32 canales, aplanado [640] -> FC [256] -> FC [34] -> Sigmoid. Sensing: encoder contrastivo con embeddings de 128 dimensiones, cabezas de presencia y actividad, extracción de constantes vitales |
| Parametros totales | WiFlow Pose lite: 189K parámetros (974 KB). Encoder contrastivo: no disponible (pesos de 48 KB en safetensors) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada CSI de amplitud [35, 20], subportadoras seleccionadas por ruvector) |
| Tipos de cuantizacion | 4-bit (model-q4.bin, 8 KB), 2-bit (model-q2.bin, 4 KB) y 8-bit (model-q8.bin, 16 KB) para el encoder contrastivo; WiFlow se distribuye como JSON (974 KB) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), JSON (wiflow-v1.json), bin cuantizado (model-q4/q2/q8.bin), JSON de cabezas y adaptadores LoRA (presence-head.json, node-1.json, node-2.json) |

## Arquitectura y entrenamiento

WiFlow es una red convolucional temporal (TCN) con dos bloques causales dilatados (kernel 3, dilataciones 1 y 2) que procesa la amplitud CSI en una rejilla de [35, 20] subportadoras y ventanas temporales, pasa por capas totalmente conectadas de 256 y 34 unidades y termina en una sigmoide que produce 17 keypoints COCO en coordenadas [x, y] normalizadas en [0, 1]. Se entrenó con supervisión de cámara: 7.000 tramas de CSI real procedentes de un ESP32 más 6.470 tramas de keypoints extraídos con MediaPipe desde una webcam, con 5 minutos de recogida de datos y 19 minutos de entrenamiento (ver ADR-079 en el repositorio). La cámara solo se usa en la fase de etiquetado; en despliegue el modelo infiere únicamente a partir de CSI.

El modelo contrastivo de sensing (v0.6.0) transforma la señal WiFi captada por el ESP32-S3 en características de 8 dimensiones a 1 Hz y de ahí en embeddings de 128 dimensiones. Sobre esos embeddings se conectan una cabeza de presencia (umbral 0,3), una cabeza de actividad (estacionario / caminando / tecleando) y un módulo de extracción de constantes vitales (respiración 6-30 BPM y ritmo cardiaco 40-120 BPM). El repositorio incluye dos adaptadores LoRA (node-1.json y node-2.json, 21 KB cada uno) para especializar el modelo por estancia o nodo, lo que encaja con la idea de calibración por habitación. También se mencionan etiquetas como `spiking-neural-network`, `ruvector`, `wiflow` y `cognitum`, sin detalles técnicos adicionales en la información disponible.

## Capacidades

- Estimación de pose con 17 keypoints COCO a partir de CSI, sin cámara en despliegue (92,9 % PCK@20 reportado por el autor para WiFlow v0.7.0).
- Detección de presencia binaria (persona / no persona) con umbral configurable de 0,3 en la cabeza de presencia. La cifra de precisión del 100 % está retirada y no debe usarse.
- Clasificación de actividad: estacionario, caminando y tecleando.
- Monitorización sin contacto de frecuencia respiratoria (6-30 BPM) y cardiaca (40-120 BPM, a través de ropa según la model card).
- Conteo de personas de 1 a 4 mediante análisis de grafo de subportadoras.
- Sensing a través de paredes de pladur, madera y tejidos, y en ausencia de luz.
- Clasificación de calidad del sueño (profundo / ligero / REM / despierto) y detección de caídas con alerta en menos de 2 segundos.
- Ejecución en dispositivo (edge): pesos cuantizados a 4 y 2 bits que caben en SRAM de un ESP32-S3.
- Sin funcionalidades documentadas de generación de texto, tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Monitorización de presencia y caídas en residencias de mayores: un ESP32-S3 por habitación ejecuta la cabeza de presencia y la detección de caídas con alerta por debajo de 2 s, sin cámara ni pulsera, lo que reduce resistencias en baños y dormitorios.
- Seguimiento de calidad del sueño sin sensor de colchón: el modelo clasifica fases (profundo, ligero, REM, despierto) y extrae respiración en el rango 6-30 BPM con hardware de 9 USD por nodo.
- Control de aforo en oficinas y salas de reuniones: el conteo de 1 a 4 personas sobre el grafo de subportadoras permite activar ventilación, climatización o reserva de sala sin desplegar cámaras con reconocimiento facial.
- Detección de actividad para automatización de iluminación y clima: la cabeza de actividad distingue estacionario, caminando y tecleando, lo que sirve para apagar luces en ausencia real de uso o mantener el puesto activo mientras alguien trabaja.
- Estimación de pose para rehabilitación y análisis ergonómico en el hogar: WiFlow infiere 17 keypoints COCO en coordenadas normalizadas y permite comparar posiciones a lo largo del tiempo sin grabar vídeo del paciente.
- Monitorización de constantes vitales en entornos donde no se tolera wearable (unidades de cuidados, investigación del sueño, aislamiento): el encoder contrastivo extrae frecuencia cardiaca (40-120 BPM) y respiratoria de la señal CSI a 1 Hz.
- Prototipado de edge AI con ESP32-S3: los pesos de 4 KB (2-bit) y 8 KB (4-bit) permiten inferencia local con un rendimiento declarado de 164.183 embeddings/s en un portátil, suficiente para agregar más de 1.600 sensores por máquina.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Pose PCK@20 | 92,9 % | WiFlow v0.7.0 supervisado con cámara, 17 keypoints COCO |
| Precisión de presencia | Retirada; tratar como no verificada | La cifra anterior del 100 % se midió en una grabación de una sola clase |
| Velocidad de inferencia | 0,008 ms | 125.000 veces más rápido que tiempo real, según el autor |
| Rendimiento | 164.183 emb/s | Un portátil gestiona más de 1.600 sensores |
| Tamaño del modelo de pose | 974 KB | WiFlow lite, 189K parámetros |
| Tamaño del modelo de sensing | 8 KB en 4-bit | Cabe en SRAM del ESP32 |
| Tiempo de entrenamiento (pose) | 19 minutos | 5 min de recogida de datos + entrenamiento lite |
| Tiempo de entrenamiento (sensing) | 12 minutos | En Mac Mini M4 Pro, sin GPU |
| Coste de hardware | 9 USD | Un único ESP32-S3 |

No se han publicado resultados de benchmarks comparativos con otros modelos de WiFi sensing (MMLU, HumanEval, GSM8K y similares no son aplicables a esta tarea) en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo: el encoder contrastivo cuantizado a 2-bit (4 KB) y 4-bit (8 KB) está pensado para ejecutarse en la SRAM del ESP32-S3 (hardware de 9 USD), sin GPU.
- Inferencia en servidor o portátil: WiFlow Pose lite (974 KB, 189K parámetros) y el encoder en safetensors (48 KB) caben en cualquier GPU de consumo, en CPU y en equipos Apple Silicon. El propio autor cita un Mac Mini M4 Pro para entrenar el modelo de sensing en 12 minutos sin GPU.
- GPU recomendadas: no se especifican; por tamaño de parámetros, cualquier RTX 3060 o superior, A100 u H100 sería sobredimensionado para estos pesos. La inferencia del encoder en CPU es suficiente.
- Despliegue: pipeline sobre `onnxruntime`, integración con el repositorio RuView (scripts `collect-ground-truth.py`, `record-csi-udp.py`, `align-ground-truth.js`, `train-wiflow-supervised.js`) y flasheo de firmware con `esptool` para ESP32-S3. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de este tipo.
- Latencia y throughput: 0,008 ms por inferencia y 164.183 embeddings/s declarados por el autor, lo que corresponde a 125.000 veces el tiempo real. No se publican mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RuView (WiFlow v0.7.0 + sensing v0.6.0, vasserrrrrrrrrr) | 189K (974 KB pose); encoder 48 KB, cuantizado 4-8 KB | CSI [35, 20], subportadoras seleccionadas | Pose 92,9 % PCK@20; presencia retirada | MIT | Hugging Face y GitHub (ruvnet/RuView) |
| ruvnet/wifi-densepose-pretrained | No disponible | No disponible | Retira el 100 % de precisión de presencia por ser medición de una sola clase | No disponible | Hugging Face (tarjeta relacionada) |
| Alternativas comerciales de WiFi sensing | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos públicos suficientes en la información proporcionada para establecer comparativas numéricas fiables con otros modelos de WiFi sensing.

## Limitaciones y advertencias

- La métrica de precisión de presencia del 100 % está retirada por el propio autor en la tarjeta relacionada; cualquier cifra de precisión de presencia debe considerarse no verificada.
- El rendimiento de pose (92,9 % PCK@20) procede de una evaluación propietaria del autor con datos recogidos en un solo entorno y un único ESP32-S3; no se reporta validación cruzada entre habitaciones, personas ni distancias.
- El modelo contrastivo mapea CSI a características de 8 dimensiones a 1 Hz: la resolución temporal y espacial es baja y puede no captar gestos rápidos o caídas muy breves.
- El conteo de personas solo cubre de 1 a 4; por encima de ese rango el grafo de subportadoras no está caracterizado.
- La ventana de constantes vitales es de 6-30 BPM (respiración) y 40-120 BPM (corazón); valores fuera de rango no están cubiertos.
- El idioma declarado es únicamente inglés y no hay documentación multilingüe.
- Aunque la licencia MIT permite uso comercial sin restricciones de copyleft, la ausencia de evaluaciones multiclase independientes desaconseja su uso en producción sanitaria o de seguridad sin validación propia.
- El repositorio tiene 0 descargas y 1 like, y fue creado y actualizado el mismo día: es un paquete recién publicado, no verificado por la comunidad.
- El autor del repositorio (vasserrrrrrrrrr) y el proyecto original (ruvnet/RuView) son identidades distintas; conviene confirmar la procedencia y el historial de cambios antes de integrarlo.
- El aviso de hardware de 9 USD y la afirmación de "detección a través de paredes" no están respaldados por mediciones públicas de atenuación ni por distancias máximas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vasserrrrrrrrrr/ruview
- Modelo relacionado con la retractación de la precisión de presencia: https://huggingface.co/ruvnet/wifi-densepose-pretrained
- Repositorio GitHub RuView: https://github.com/ruvnet/RuView
- ADR-079 (entrenamiento con verdad terreno de cámara): https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-079-camera-ground-truth-training.md
