# vector-institute/mars

## Resumen

MARS (Multiscale Appearance-Residual Streams) es un detector de falsificaciones de vídeo desarrollado por el Vector Institute (Ontario, Canadá). Aborda un problema doble: la detección de manipulaciones faciales (face swapping, reenactment) y la detección de vídeo íntegramente generado por modelos de síntesis. A diferencia de los clasificadores de imagen por fotograma, MARS procesa clips completos de 64 fotogramas y entrega una probabilidad agregada P(manipulado) por vídeo.

El modelo no es un transformer generativo, sino un clasificador de vídeo construido sobre el encoder visual congelado Perception Encoder PE-Core-L (ViT-L/14, parche de 14 px, entrada de 336×336). Sobre él se añaden dos ramas: una rama de residuos que compara características intermedias del encoder con versiones suavizadas en espacio y tiempo a varias escalas, y una rama semántica que clasifica fotogramas muestreados ajustando solo las LayerNorm. Una compuerta mezcla ambas ramas por clip.

Es relevante porque cubre tanto deepfakes faciales como vídeo generado de extremo a extremo con un único checkpoint de 67,5 M de parámetros entrenables, y porque se distribuye en tres formatos (safetensors para PyTorch, ONNX float32 y ONNX float16) con artefactos de calibración y de consumo de memoria medidos, lo que facilita su despliegue en pipelines de moderación de contenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de vídeo de dos ramas sobre ViT-L/14 congelado (PE-Core-L); rama de residuos multiescala con transformer temporal y rama semántica con LayerNorm ajustables; compuerta de mezcla |
| Parámetros totales | 67.540.874 (según safetensors; el encoder congelado PE-Core-L no está incluido en `model.safetensors` y se descarga desde timm) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | clips de 64 fotogramas (con muestreo de un fotograma de cada dos); no aplica ventana de tokens de texto |
| Tipos de cuantización | float32 (ONNX) y float16 (ONNX, entradas y salidas en float32); safetensors en precisión de entrenamiento |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (270 MB), ONNX float32 (1,59 GB), ONNX float16 (0,80 GB) |

## Arquitectura y entrenamiento

MARS reutiliza un único encoder congelado, Perception Encoder PE-Core-L, leído por dos caminos. La rama de residuos toma características intermedias de parches del encoder y las compara con copias suavizadas de sí mismas, en espacio y tiempo y a varias escalas; un transformer temporal modela cómo evolucionan esas diferencias a lo largo del clip. La rama semántica clasifica fotogramas muestreados con el encoder completo, ajustando únicamente sus propias copias de los parámetros de LayerNorm. Una compuerta mezcla las dos ramas por clip y produce P(manipulado). El diseño apunta a capturar tanto artefactos de baja señal (inconsistencias de textura y ruido propias de la manipulación) como señales semánticas de alto nivel.

El fine-tuning se realizó sobre 4 GPU NVIDIA A40 durante 17,36 horas GPU (5,46 kWh, 0,353 kg CO2eq medidos con CodeCarbon, región ca-on). No se detallan en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se emplearon RLHF o DPO (no aplicables a un clasificador de este tipo). La entrada se estandariza: decodificación RGB, retención de un fotograma de cada dos, clips consecutivos de 64 fotogramas con relleno del último fotograma repetido, redimensionado a 336×336 sin recorte y normalización a [-1, 1]. La puntuación del vídeo es la media de P(manipulado) sobre sus clips. Las puntuaciones no están calibradas.

## Capacidades

- Clasificación binaria auténtico/manipulado por clip de vídeo, con salida de logits y probabilidad.
- Detección de manipulación facial: face swapping y reenactment.
- Detección de vídeo íntegramente generado por modelos de síntesis.
- Explicabilidad por fotograma: salida `frame_contrib` con la contribución con signo de cada fotograma al margen falso-menos-real (positivo empuja hacia manipulado, 0 en fotogramas de relleno).
- Explicabilidad por parche: salida `patch_contrib` con contribuciones por parche (64 fotogramas × rejilla 24×24).
- Procesamiento por lotes de clips (batch 1 y 2 medidos en `serving.json`).
- Ejecución sin PyTorch mediante ONNX Runtime (CPU o GPU) o con PyTorch y el repositorio de código.
- Artefactos de calibración (`usual_ranges.json`) con percentiles de la puntuación sobre vídeos auténticos y manipulados del conjunto de test.
- No soporta tool calling, agentes, texto ni audio: es exclusivamente un clasificador visual de vídeo.

## Casos de uso

- Moderación de contenido en plataformas: puntuar automáticamente vídeos subidos por usuarios con P(manipulado) y derivar a revisión humana los que superen un umbral fijado sobre datos propios de validación, dado que las puntuaciones no están calibradas.
- Verificación periodística: análisis de clips virales sospechosos de face swapping, usando `frame_contrib` para señalar los fotogramas que más empujan hacia la clasificación de manipulado y facilitar la revisión editorial.
- Detección de vídeo generado en campañas de desinformación: el modelo cubre vídeo íntegramente sintético, no solo caras manipuladas, lo que permite filtrar material generado por modelos de síntesis en flujos de noticias.
- Forense digital: incorporación del detector como una señal más en un informe pericial, con la ventaja de que las contribuciones por fotograma y por parche aportan trazabilidad sobre la decisión.
- Integración en pipelines sin PyTorch: el ONNX float16 (0,80 GB) permite desplegar el detector con solo ONNX Runtime en infraestructura de inferencia estándar, sin arrastrar el stack de entrenamiento.
- Procesamiento por lotes en servicios de confianza y seguridad: con el modo batch 1 y 2 medido en `serving.json`, se puede dimensionar la memoria GPU y el tiempo por clip para planificar capacidad.
- Filtrado previo en datasets de investigación: descartar o etiquetar automáticamente clips manipulados antes de entrenar otros modelos de visión, aprovechando la salida por clip y la media por vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper arXiv:2611.12508 para los resultados de MARS, pero no incluye cifras en el material proporcionado. Tampoco se detallan latencias ni throughput absolutos más allá de la referencia al fichero `serving.json`, que contiene memoria GPU y tiempo por clip medidos con ONNX Runtime para los dos ficheros ONNX y batches 1 y 2, sin que sus valores estén disponibles aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras concretas; `serving.json` recoge la memoria GPU medida para ONNX Runtime con batch 1 y 2. Como referencia de tamaño, el grafo ONNX float32 ocupa 1,59 GB y el float16 0,80 GB, a lo que se suma la activación de clips de 64×3×336×336.
- GPU recomendadas: el fine-tuning se hizo con 4× NVIDIA A40; para inferencia, cualquier GPU con soporte de ONNX Runtime GPU o CUDA es válida. No se especifican modelos concretos recomendados.
- GPU de consumo: no disponible. El tamaño del grafo float16 (0,80 GB) sugiere que podría caber en GPU de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) con `model.onnx` o `model.fp16.onnx`; PyTorch con el repositorio `VectorInstitute/mars` y `model.safetensors` (el encoder congelado se descarga desde timm en el primer uso).
- Latencia y throughput: no disponibles como cifras; consultar `serving.json` del repositorio para los valores medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de benchmarks ni comparaciones con otros detectores de deepfake o de vídeo generado, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Las puntuaciones no están calibradas: para tomar decisiones hay que elegir un umbral sobre datos de validación del propio entorno. Los percentiles de `usual_ranges.json` solo reflejan el conjunto de test del autor.
- El modelo entrega P(manipulado) por clip y la puntuación del vídeo es la media sobre clips; vídeos con manipulación localizada en pocos segmentos pueden diluirse en la media.
- La detección se limita a lo aprendido en el dataset de entrenamiento; no se detalla su composición ni su cobertura de generadores o técnicas de manipulación, por lo que la generalización a modelos de síntesis nuevos no está garantizada.
- Es un clasificador visual: no procesa texto, audio ni metadatos, y no ofrece explicaciones en lenguaje natural.
- El encoder congelado PE-Core-L no está incluido en `model.safetensors` y se descarga desde timm en el primer uso; esto introduce una dependencia de red y de la versión de timm en el despliegue con PyTorch.
- El ONNX float16 mantiene entradas y salidas en float32; la reducción de precisión puede alterar ligeramente las puntuaciones respecto al float32, y la model card ofrece ficheros de rangos separados para cada variante.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias del encoder base y de las dependencias (timm, ONNX Runtime, av, Pillow).
- Riesgo de falsos positivos y negativos en producción: no se han publicado métricas de precisión y recall en la información disponible, por lo que se recomienda una evaluación propia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vector-institute/mars
- Paper: https://arxiv.org/abs/2611.12508
- Repositorio de código: https://github.com/VectorInstitute/mars
- Página del proyecto: https://vectorinstitute.github.io/mars
- Modelo base (encoder congelado): https://huggingface.co/timm/vit_pe_core_large_patch14_336.fb
