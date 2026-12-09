# twn39/PP-OCRv6-CoreML

## Resumen

PP-OCRv6-CoreML es una conversión híbrida a CoreML del sistema OCR PP-OCRv6 de PaddlePaddle, publicada por el usuario twn39. Empaqueta dos modelos complementarios: un detector de texto DBNet (`PP-OCRv6_small_det`) y un reconocedor CTC (`PP-OCRv6_medium_rec`), ambos compilados para ejecución on-device en iOS 18+ y macOS 15+ sobre Apple Silicon. El objetivo es ofrecer OCR multilingüe (50 idiomas) con un footprint compilado de 30,3 MB, frente a los 132,7 MB del reconocedor `medium` completo en FP32.

La relevancia del paquete reside en su estrategia de cuantización selectiva: el reconocedor aplica W8A16 por bloques (`per_block=32`, INT8 simétrico) solo a convoluciones grandes no depthwise, manteniendo en FP16 las capas sensibles (stem, depthwise, atención/MLP de LightSVTR, cabeza CTC de 18.710 clases y las cuatro proyecciones residuales más sensibles). Según el autor, esto reduce el CER a 0,543 % global frente al 2,323 % de una cuantización W8A16 ingenua, evaluado sobre 227 líneas de documentos multilingües reales.

El modelo no es un LLM ni un transformer generativo: es un pipeline OCR clásico (detección + reconocimiento) convertido a CoreML. Su interés para desarrolladores es la posibilidad de integrar OCR multilingüe de alta precisión en apps iOS/macOS sin dependencias de servidor, con latencias de milisegundos en hardware reciente (iPhone 17 Pro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: detector DBNet (small) + reconocedor LightSVTR con cabeza CTC (medium) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada dinámica: detector H,W en [32,1920]; reconocedor W en [32,3200], alto fijo 48 |
| Tipos de cuantizacion | Detector: FP16. Reconocedor: W8A16 selectivo (`per_block=32`, INT8 simétrico) con capas sensibles en FP16 |
| Idiomas soportados | 50 idiomas (según model card), vocabulario CTC de 18.710 clases |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML compilado (`.mlmodelc`) y `.mlpackage`; origen en safetensors/ONNX |
| Tamano compilado | 30,3 MB total (detector 4,8 MB + reconocedor 25,5 MB) |
| Vocabulario | 18.708 caracteres + índice 0 (CTC blank) + espacio final = 18.710 clases |
| Plataformas | iOS 18+, macOS 15+, Apple Silicon |

## Arquitectura y entrenamiento

El paquete combina dos redes independientes. El detector `PP-OCRv6_small_det` es una red DBNet que produce un mapa de probabilidad de texto con post-proceso oficial (`thresh=0.2`, `box_thresh=0.45`, `unclip_ratio=1.4`). El reconocedor `PP-OCRv6_medium_rec` emplea una arquitectura LightSVTR (basada en atención) con cabeza de clasificación CTC de 18.710 clases. La conversión se realizó directamente desde safetensors nativos de PyTorch (`PPOCRV6SmallRecForTextRecognition`), plegando 39 pares Conv+BN y emitiendo operaciones nativas CoreML (`layer_norm`, `gelu`, `silu`), lo que resulta en 492 operaciones MIL frente a 1.658 mediante el puente ONNX.

Una innovación técnica destacable es la reformulación de las atenciones de rango 5 en LightSVTR a rango ≤4 mediante `chunk(3)` y reshapes dinámicos `-1`, verificada para anchos W ∈ [64, 192, 320, 640, 1536, 3200]. La cuantización selectiva W8A16 se guió por análisis de sensibilidad: solo se cuantizan Conv2d no depthwise con ≥16.384 pesos, preservando en FP16 las capas críticas. No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, RLHF) más allá de lo heredado de los checkpoints oficiales de PaddlePaddle.

## Capacidades

- Detección de texto en imágenes con entrada dinámica de hasta 1920×1920 píxeles (múltiplos de 32).
- Reconocimiento de texto multilingüe con vocabulario de 18.710 clases y soporte declarado de 50 idiomas.
- Procesamiento de líneas de texto de ancho variable hasta 3200 píxeles (reconocedor).
- OCR de documentos completos mediante pipeline detección → recorte → reconocimiento.
- Ejecución on-device en iOS y macOS sin conexión a red.
- Salida de probabilidades CTC post-softmax por posición, apta para decodificación con confianza.
- No soporta tool calling, agentes, generación de texto libre ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Digitalización de documentos en apps iOS: el pipeline detector+reconocedor permite escanear facturas, contratos o formularios directamente en el dispositivo, con un footprint de 30,3 MB que no penaliza el tamaño de la app.
- Traducción asistida de menús y carteles: con 50 idiomas y reconocimiento de líneas de hasta 3200 px de ancho, el modelo extrae texto de fotografías de cámara para su posterior traducción local o en la nube.
- Accesibilidad (lectura de texto para personas con discapacidad visual): la latencia de 3,1–9,0 ms en modo `.cpuOnly` en iPhone 17 Pro permite lectura en tiempo real de texto capturado por cámara.
- Procesamiento de tickets y recibos en macOS: integrable en apps de finanzas personales para extraer importes, fechas y comercios sin enviar imágenes a servidores externos.
- Indexación de archivos escaneados: OCR por lotes en Mac con Apple Silicon para generar texto buscable a partir de PDFs e imágenes, aprovechando el modo `.cpuOnly` con bajo consumo de memoria (+35,5 MB).
- Digitalización de documentos multilingües en entornos regulados: al ejecutarse on-device y bajo Apache-2.0, es adecuado para sectores con requisitos de privacidad (sanidad, legal) donde no se permite el envío de documentos a terceros.
- Extracción de texto en apps de notas manuscritas o capturas de pantalla: el detector con entrada dinámica maneja capturas de tamaños diversos y el reconocedor procesa líneas recortadas con padding a cero a la derecha.

## Benchmarks y rendimiento

Rendimiento del reconocedor (25,5 MB) en iPhone 17 Pro, según la model card:

| `computeUnits` | Carga en frío | Frío W384 | Caliente W128 | Caliente W384 | Caliente W768 | Caliente W1536 | Delta memoria |
|---|---:|---:|---:|---:|---:|---:|---:|
| `.cpuOnly` (recomendado) | 130,8 ms | 9,0 ms | 3,1 ms | 7,0 ms | 12,9 ms | 34,0 ms | +35,5 MB |
| `.cpuAndNeuralEngine` | 574,5 ms | 9,4 ms | 3,2 ms | 7,3 ms | 13,2 ms | 25,9 ms | no disponible |
| `.all` | 465,2 ms | 509,1 ms | 4,0 ms | 4,8 ms | 8,3 ms | 15,3 ms | +260,1 MB |
| `.cpuAndGPU` | 596,6 ms | 2055,0 ms | 4,5 ms | 4,8 ms | 10,1 ms | 17,1 ms | +221,5 MB |

Calidad de reconocimiento (227 líneas multilingües reales, 5.337 caracteres, frente a ONNX FP32 oficial):

| Configuración | CER global | CER líneas alta confianza (≥0,85) | Coincidencia exacta de línea |
|---|---:|---:|---:|
| W8A16 selectivo (este modelo) | 0,543 % | 0,241 % | 94,1 % |
| W8A16 completo ingenuo | 2,323 % | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM/ memoria: el reconocedor requiere +35,5 MB de delta de memoria en modo `.cpuOnly`; el paquete compilado ocupa 30,3 MB en disco. No aplica VRAM de GPU dedicada al ejecutarse en Apple Silicon.
- GPU recomendadas: no aplica en el sentido tradicional; el hardware objetivo es Apple Silicon (iPhone, iPad, Mac con chip M-series o A-series compatible con iOS 18+/macOS 15+).
- Cabe en hardware consumer: sí, está diseñado específicamente para dispositivos Apple consumer (iPhone 17 Pro como referencia).
- Opciones de despliegue: CoreML nativo (`MLModelConfiguration`), con modos `.cpuOnly`, `.cpuAndNeuralEngine`, `.all` y `.cpuAndGPU`. No es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia: 3,1 ms (W128) a 34,0 ms (W1536) por línea en caliente con `.cpuOnly` en iPhone 17 Pro; carga en frío de 130,8 ms.
- Throughput: no disponible de forma agregada; puede estimarse a partir de las latencias por línea.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| PP-OCRv6-CoreML (este) | Detector + reconocedor CoreML | 30,3 MB compilado | 50 | Apache-2.0 | iOS 18+/macOS 15+ |
| PP-OCRv6 (PaddlePaddle) | Detector + reconocedor original | 132,7 MB (medium FP32) | 50 | Apache-2.0 | Multiplataforma (Paddle) |
| Tesseract OCR | OCR clásico LSTM | no disponible | ~100 | Apache-2.0 | Multiplataforma |
| Apple Vision (VNRecognizeTextRequest) | OCR integrado del sistema | no disponible | variable | Propietaria | Apple |

La ventaja frente al PP-OCRv6 original es el footprint reducido (30,3 MB frente a 132,7 MB) y la ejecución nativa CoreML; frente a Tesseract, la precisión en documentos multilingües y la integración on-device; frente a Apple Vision, la licencia Apache-2.0 y la posibilidad de inspeccionar y modificar el pipeline. No se dispone de datos comparativos de precisión frente a Tesseract o Apple Vision en la información proporcionada.

## Limitaciones y advertencias

- Modelo OCR, no generativo: no soporta razonamiento, tool calling ni agentes; cualquier expectativa de LLM es inaplicable.
- El reconocedor asume entrada BGR con normalización específica `(pixel/255.0 - 0.5)/0.5` y padding a cero a la derecha; un preproceso incorrecto degrada gravemente el CER.
- El detector espera orden de canales BGR y normalización con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]`.
- La cuantización selectiva introduce un CER de 0,543 % global; en líneas de baja confianza el error puede ser mayor (la métrica de alta confianza es 0,241 %).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados reportados.
- El tamaño del repo figura como 0,0 GB, lo que puede indicar que los artefactos no están completamente subidos o que la métrica no refleja el contenido real.
- La lista concreta de los 50 idiomas no está detallada en la información disponible; el soporte multilingüe se declara pero no se enumera.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a PaddlePaddle y al autor de la conversión.
- Dependencia de versiones mínimas de sistema (iOS 18+, macOS 15+), lo que excluye dispositivos con versiones anteriores.
- No hay información sobre sesgos del vocabulario CTC ni sobre el rendimiento en escrituras no latinas específicas.

## Enlaces

- Hugging Face: https://huggingface.co/twn39/PP-OCRv6-CoreML
- Modelo base detector: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Modelo base reconocedor: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
- Colección oficial PP-OCRv6: https://huggingface.co/collections/PaddlePaddle/pp-ocrv6
