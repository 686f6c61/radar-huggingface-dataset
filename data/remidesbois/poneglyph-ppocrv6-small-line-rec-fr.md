# Remidesbois/poneglyph-ppocrv6-small-line-rec-fr

## Resumen

Poneglyph PP-OCRv6 SmallRec FR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto de bocadillos de manga, concretamente de la obra One Piece en francés. Lo desarrolla Remidesbois como parte del proyecto Poneglyph, una herramienta de traducción y digitalización de manga, y se distribuye bajo licencia Apache 2.0. El modelo parte del reconocedor PP-OCRv6 SmallRec y se ha afinado sobre un conjunto de datos propietario de 9.228 pares de recortes de línea y sus transcripciones.

Con 19.176.118 parámetros totales (19.134.326 entrenables), se trata de un modelo compacto pensado para inferencia en producción, incluso en navegador mediante WebGPU y ONNX. Su función concreta es convertir un recorte de una sola línea de diálogo en texto, dentro de un pipeline de dos etapas junto a un detector YOLO de líneas de bocadillo. La relevancia actual radica en su CER de 0,9044% sobre recortes de referencia y 1,0141% a página completa, métricas que lo sitúan como un componente de OCR de alta precisión para un dominio muy específico.

El modelo no es un LLM generativo ni un modelo multimodal general: es un reconocedor CTC puro de imagen a texto, optimizado para francés y para tipografías de manga. Su utilidad está acotada al pipeline Poneglyph y a tareas de OCR de líneas cortas en francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 SmallRec (backbone pp_lcnet_v4 + neck/head con atención, cabeza CTC) |
| Parametros totales | 19.176.118 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen con anchura dinámica 960–3200 px, altura fija 48 px |
| Tipos de cuantizacion | no disponible (se distribuyen pesos nativos y exportaciones ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 (los artefactos YOLO incluidos conservan AGPL-3.0 de Ultralytics) |
| Formato de pesos | safetensors, ONNX (ancho dinámico) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto PP-OCRv6 SmallRec. El backbone es `pp_lcnet_v4` con profundidades `[1, 3, 7, 3]`, canales de salida por etapa `[128, 256, 512, 768]` y activación ReLU. El cuello y la cabeza usan un tamaño oculto de 192, profundidad 2, 8 cabezas de atención, ratio MLP 4.0, kernel convolucional `[1, 7]`, activación SiLU y sesgo en QKV. La salida es una cabeza CTC con 18.710 canales. La entrada es `pixel_values: float32[batch, 3, 48, width]` con anchura dinámica entre 960 y 3200 píxeles, y la salida son logits. Se verificó con `config.json` bajo Transformers 5.22.1.

El afinamiento se realizó el 3 de noviembre de 2026 en una RTX 4090 de 24 GB con PyTorch 2.8.0+cu128 en FP32 sin AMP, durante 5 épocas con todo el backbone entrenable. Se usó semilla 42, batch 1 con acumulación de gradiente 16 (efectivo 16), tasas de aprendizaje de 6e-6 (cabeza) y 6e-7 (backbone), schedule coseno con warmup 0.05 y weight decay 0.01, y estadísticas de batch normalization congeladas. No hubo ponderación de pérdidas ni sobremuestreo, ni penalización de salidas vacías. La anchura de imagen en entrenamiento fue 960 y el tiempo total de cómputo fue de aproximadamente 927 segundos. Se seleccionó la época 3 por CER de validación nativo.

El conjunto de datos parte de 1.326 páginas y 11.670 bocadillos, divididos en 1.068 páginas / 9.256 bocadillos de entrenamiento, 129 / 1.193 de validación y 129 / 1.221 de prueba. Se excluyeron 28 pares solo de entrenamiento por omisión de texto visible en el detector, quedando 9.228 pares de reconocimiento (2.718 cortos y 2.153 de una sola línea). Se mantienen los efectos de sonido y los 24 casos sin línea, sin clasificador ni omisión automática de SFX. No se detectaron hashes de página duplicados entre particiones.

## Capacidades

- Reconocimiento de texto en recortes de una sola línea de bocadillos de manga en francés, con salida de cadena mediante decodificación CTC.
- Manejo de anchuras de imagen dinámicas entre 960 y 3200 píxeles, lo que permite líneas de distinta longitud.
- Exportación ONNX con ancho dinámico, verificada con diferencias numéricas máximas de 0,0001194 frente a los pesos nativos en 9 ejemplos reales.
- Inferencia en navegador mediante WebGPU y ONNX Runtime.
- Integración en un pipeline de dos etapas con un detector YOLO de líneas de bocadillo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidad multilingüe limitada exclusivamente al francés.

## Casos de uso

- Digitalización de manga en francés: el modelo convierte cada recorte de línea de bocadillo en texto editable, integrándose tras el detector YOLO para reconstruir el guion de una página completa con un CER de 1,0141% a nivel de página.
- Traducción asistida de One Piece: al extraer el texto francés de los bocadillos, se puede alimentar un traductor automático y generar versiones en otros idiomas, aprovechando la precisión sobre diálogo (0,82% CER en cadenas de diálogo).
- Archivado y búsqueda de contenido: indexar el texto reconocido de miles de páginas permite búsquedas por diálogo o personaje dentro de una colección, con la ventaja de un modelo de solo 19 millones de parámetros que se ejecuta en CPU.
- Herramientas de lectura en navegador: gracias a la exportación ONNX y WebGPU, se puede desplegar OCR en el cliente sin servidor, procesando recortes de línea en el navegador del usuario.
- Control de calidad de escaneos: comparar el texto reconocido con transcripciones de referencia para detectar páginas mal escaneadas o recortes defectuosos, usando el CER como métrica de alineación.
- Investigación en OCR de dominios específicos: sirve como punto de partida afinable para otros idiomas o estilos de rotulación, dado su tamaño reducido y su licencia Apache 2.0.
- Preprocesado para pipelines de TTS: el texto extraído de los bocadillos puede alimentar síntesis de voz para audiolibros de manga, con la ventaja de que el modelo cabe en GPUs de consumo.

## Benchmarks y rendimiento

Los datos de benchmark proceden de una partición de prueba histórica ya inspeccionada (1.221 bocadillos, 40.136 caracteres de referencia), por lo que no constituyen una evaluación ciega nueva.

| Metrica | Antes del afinamiento | Despues del afinamiento |
|---|---|---|
| CER en recortes de referencia | 1,0689% | 0,9044% |
| CER a pagina completa | 1,6245% | 1,0141% |

Validación por época (1.193 bocadillos, CER nativo sin normalizar):

| Epoca | Train loss | Val CER | Val exact | Salidas vacias |
|---:|---:|---:|---:|---:|
| 1 | 0,1421 | 1,4341% | 79,55% | 0 |
| 2 | 0,1092 | 1,3448% | 80,47% | 1 |
| 3 (seleccionada) | 0,1002 | 1,3185% | 81,39% | 1 |
| 4 | 0,0956 | 1,3211% | 81,22% | 1 |
| 5 | 0,0937 | 1,3185% | 81,56% | 1 |

Para el checkpoint de la época 3, el CER de validación es 1,3057% tras normalización y 0,8964% tras normalización con case folding. Las cadenas cortas (≤ 12 caracteres, 348 filas) obtienen 8,01% CER, las medianas 1,28% y el diálogo 0,82% (nativo). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos (19,2 M de parámetros, ~77 MB), más el espacio de activaciones para imágenes de hasta 3200 px de ancho; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: RTX 4090 (usada en entrenamiento), A100, H100 para lotes grandes; también funciona en GPUs integradas y CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia por lotes moderados.
- Opciones de despliegue: ONNX Runtime (Node 1.24.3 CPU verificado en producción), WebGPU en navegador, PyTorch nativo con CUDA; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma agregada; el tiempo de entrenamiento fue de ~927 s para 5 épocas, lo que da una idea del coste de cómputo, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Poneglyph PP-OCRv6 SmallRec FR | 19,2 M | imagen 48×960–3200 | fr | Apache 2.0 | OCR de líneas de manga |
| PP-OCRv6 SmallRec base (PaddleOCR) | ~19 M (similar) | imagen variable | multilingüe | Apache 2.0 | OCR general |
| Poneglyph ReaderNet | no disponible | página completa | fr | no disponible | detección de bocadillos |
| Tesseract LSTM | no disponible | imagen de línea | multilingüe | Apache 2.0 | OCR general |

La comparación directa con alternativas genéricas es limitada porque este modelo está especializado en un dominio muy concreto (bocadillos de One Piece en francés) y no se han publicado evaluaciones cruzadas con Tesseract u otros OCR en la misma partición. El modelo base PP-OCRv6 SmallRec de PaddleOCR es el pariente más cercano y comparte arquitectura, pero el afinamiento sobre el corpus Poneglyph es lo que aporta la mejora de CER documentada.

## Limitaciones y advertencias

- El modelo solo reconoce francés y está entrenado sobre un corpus de una única obra (One Piece); su generalización a otros mangas, tipografías o idiomas no está demostrada.
- El CER en cadenas cortas (≤ 12 caracteres) es notablemente peor (8,01%) que en diálogo (0,82%), por lo que las líneas muy breves son un punto débil.
- La partición de prueba ya fue inspeccionada durante el desarrollo, por lo que las métricas publicadas no constituyen una evaluación ciega e independiente.
- La completitud de las anotaciones no está probada; los recuentos de precisión no se pueden establecer a partir de los datos publicados.
- El pipeline incluye un detector YOLO cuyos artefactos conservan licencia AGPL-3.0 de Ultralytics, lo que puede afectar a la distribución comercial del sistema completo aunque el reconocedor sea Apache 2.0.
- No hay clasificador de efectos de sonido ni omisión automática de SFX, de modo que los SFX se reconocen como texto y pueden introducir ruido.
- El CER de texto no evalúa el orden de lectura; el informe agregado solo ofrece recuentos exploratorios de orden coincidente.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo de OCR su riesgo principal es la alucinación de caracteres en recortes de baja calidad, no la generación libre de contenido.
- No se distribuyen las imágenes privadas de entrenamiento ni las filas de predicción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-ppocrv6-small-line-rec-fr
- Configuración: https://huggingface.co/Remidesbois/poneglyph-ppocrv6-small-line-rec-fr/blob/main/config.json
- Métricas de entrenamiento: https://huggingface.co/Remidesbois/poneglyph-ppocrv6-small-line-rec-fr/blob/main/training_metrics.json
- Código fuente de entrenamiento: https://huggingface.co/Remidesbois/poneglyph-ppocrv6-small-line-rec-fr/tree/main/training_source
- Proyecto Poneglyph: https://poneglyph.fr
- Detector ReaderNet: https://huggingface.co/Remidesbois/poneglyph-readernet
