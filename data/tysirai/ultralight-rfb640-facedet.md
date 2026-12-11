# tysirai/UltraLight-RFB640-FaceDet

## Resumen

UltraLight-RFB640-FaceDet es un modelo de deteccion de rostros publicado por TysirAI (usuario tysirai) en Hugging Face, empaquetado como modelo "hosted" para la libreria propia `tysirai`. No es un modelo entrenado desde cero por el autor: se trata de un envoltorio reproducible del detector clasico Ultra-Light-Fast-Generic-Face-Detector-1MB de Linzaer, en su variante RFB-640, cuyos pesos ONNX originales se cargan desde el repositorio de Linzaer en un commit fijado y se verifican por SHA-256.

El modelo resuelve deteccion de rostros en imagenes, devolviendo cajas delimitadoras, puntuaciones de confianza y una mascara de validez por lote. Su interes practico esta en la reproducibilidad: fija versiones, commit y umbrales del script de evaluacion de WIDER FACE (imagen redimensionada a 640 x 480, umbral de score 0.1, 800 candidatos, maximo 400 caras), lo que permite replicar resultados de forma determinista. La salida incluye tambien un slot de landmarks faciales, pero el autor advierte que son ceros (el modelo base no predice puntos clave).

Se trata de un detector CNN ultraligero, no de un transformer generativo: no tiene contexto, no genera texto y no soporta tool calling. Su relevancia actual es la de un baseline de deteccion facial muy barato computacionalmente, util para preprocesado en pipelines de vision y para comparaciones en el leaderboard propio de TysirAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ultraligera de deteccion de rostros (familia Ultra-Light-Fast-Generic-Face-Detector, variante RFB-640) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos originales en ONNX; el repo no documenta cuantizaciones) |
| Idiomas soportados | no aplica (deteccion de rostros, independiente del idioma) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0 |
| Formato de pesos | ONNX cargado desde repositorio externo (Linzaer, commit `dffdddda`); repo Hugging Face con safetensors como formato de empaquetado |
| Entrada | `images` (tipo image) |
| Salidas | `boxes` Tensor(B, N, 4) [x, y, w, h en pixeles], `landmarks` Tensor(B, N, 5, 2) (ceros), `scores` Tensor(B, N), `valid` Tensor(B, N) bool |
| Resolucion de entrada en evaluacion | 640 x 480 |
| Umbral de score | 0.1 |
| Candidatos por imagen | 800 |
| Maximo de caras por imagen | 400 |
| Dataset de entrenamiento | CUHK-CSE/wider_face (split train) |

## Arquitectura y entrenamiento

El modelo subyacente es Ultra-Light-Fast-Generic-Face-Detector-1MB, un detector de rostros basado en una red convolucional ligera disenada para inferencia en dispositivos con recursos limitados. La variante RFB-640 incorpora modulos de campo receptivo (Receptive Field Block) y opera sobre imagenes de entrada de mayor resolucion que las variantes de 320, lo que mejora la deteccion de rostros pequenos a costa de mas computo. La arquitectura sigue el esquema de deteccion de una etapa (single-stage), con prediccion directa de cajas y scores, sin etapa de propuestas.

El entrenamiento se realizo sobre el split de entrenamiento de WIDER FACE. No se documenta en la informacion disponible el numero de tokens, pasos, epocas ni si hubo tecnicas de aumento de datos especificas, mas alla de la referencia al script de evaluacion del repositorio original. El empaquetado de TysirAI no reentrena: carga los pesos ONNX de Linzaer verificados por hash, fija el commit y expone una interfaz tipada con salidas rellenadas (padding) hasta el maximo numero de caras del lote y ordenadas por score, con mascara `valid`. Incluye ademas un conjunto de fidelidad con tolerancias declaradas (atol 0.05 en cajas y landmarks, 0.001 en scores) para validar la reproducibilidad de la inferencia.

## Capacidades

- Deteccion de rostros en imagenes: devuelve cajas delimitadoras en pixeles del imagen de entrada.
- Puntuacion de confianza por deteccion (`scores`).
- Mascara de validez (`valid`) para distinguir detecciones reales del relleno de padding.
- Procesamiento por lotes (batch) con salidas alineadas y ordenadas por score.
- Salida de landmarks faciales (5 puntos) presente en la interfaz, pero con valores a cero en esta version.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Preprocesado en pipelines de reconocimiento facial: detectar y recortar rostros antes de pasarlos a un modelo de embeddings de identidad, aprovechando el bajo coste computacional del detector.
- Anonimizacion de imagenes: localizar caras en fotos o videos para aplicar desenfoque o pixelado antes de publicar contenido, con umbral de score ajustable.
- Analitica de aforo y presencia: contar rostros por fotograma en entornos controlados (retail, eventos) usando el limite de hasta 400 caras por imagen.
- Etiquetado asistido de datasets: generar cajas candidatas sobre imagenes nuevas para revision humana, acelerando la anotacion de corpus de deteccion facial.
- Control de calidad en captura de imagen: verificar que en una foto de documento o selfie hay exactamente una cara valida y con score suficiente antes de aceptarla.
- Baseline de comparacion: servir como referencia ligera en experimentos y leaderboards de deteccion facial (el propio board de TysirAI) frente a detectores mas pesados.
- Procesamiento en dispositivos con recursos limitados: al ser un modelo de ~1 MB en su variante base, es candidato para edge y CPU, aunque la variante RFB-640 consume mas que la de 320.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre WIDER FACE val y el leaderboard propio de TysirAI (board 2026.1, run `7f6e3532be8092c6`):

| Metrica | Valor |
|---|---|
| AP easy | 85.45 |
| AP medium | 82.26 |
| AP hard | 58.72 |

No se han publicado en la informacion disponible resultados de latencia, throughput ni comparaciones con otros detectores en el mismo board.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo base (~1 MB en la variante ligera) la huella es minima y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente todas; tambien es viable en CPU.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/UltraLight-RFB640-FaceDet@v1")`); al cargar pesos ONNX, es compatible con runtimes ONNX (onnxruntime) y con el codigo original de Linzaer. No se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion de fidelidad se realizo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UltraLight-RFB640-FaceDet (este) | CNN single-stage RFB | no disponible (~1 MB variante base) | 640 x 480 | MIT (pesos) | Hugging Face via `tysirai` |
| Ultra-Light-Fast-Generic-Face-Detector-1MB (Linzaer, variante 320) | CNN single-stage | ~1 MB | 320 x 240 | MIT | GitHub / Hugging Face |
| Ultra-Light-Fast-Generic-Face-Detector-1MB (Linzaer, variante RFB-320) | CNN single-stage con RFB | no disponible | 320 x 240 | MIT | GitHub / Hugging Face |
| RetinaFace | CNN multi-tarea (deteccion + landmarks) | no disponible | variable | MIT (implementaciones) | Multiples repos |

La comparativa se limita a variantes de la misma familia y a detectores clasicos; no se dispone de datos de benchmarks de las alternativas en la informacion proporcionada para comparar AP de forma directa.

## Limitaciones y advertencias

- Los landmarks se devuelven como ceros: no deben usarse para alineacion facial ni estimacion de pose.
- El rendimiento en rostros pequenos u ocluidos es sensiblemente inferior (AP hard 58.72 frente a 85.45 en easy).
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; conviene tratarlos con cautela.
- Los datos de entrenamiento (WIDER FACE) tienen licencia CC-BY-NC-ND-4.0, lo que puede restringir el uso comercial de los pesos derivados pese a que la licencia declarada de los pesos sea MIT. Revisar antes de produccion.
- El modelo no predice atributos (edad, genero, identidad) ni emociones; solo localiza caras.
- Riesgo de falsos positivos con el umbral bajo (0.1) y con el alto numero de candidatos (800); ajustar el umbral segun el caso de uso.
- Depende de pesos externos cargados desde el repositorio de Linzaer en un commit fijado; si ese repositorio desaparece o cambia, la reproducibilidad puede verse afectada.
- No hay informacion sobre sesgos demograficos ni sobre el equilibrio del dataset de entrenamiento.
- No apto para tareas de lenguaje, razonamiento ni generacion.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/UltraLight-RFB640-FaceDet
- Repositorio de pesos externos: https://huggingface.co/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB
- Codigo original: https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB
- Pesos ONNX originales: https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB/tree/dffdddda9794a50607cba8f318507a28c1c27cab/models/onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/CUHK-CSE/wider_face
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Face-Detection-Leaderboard-results/tree/2026.1
