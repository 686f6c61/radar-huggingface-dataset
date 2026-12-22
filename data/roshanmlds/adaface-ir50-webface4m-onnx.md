# roshanmlds/adaface-ir50-webface4m-onnx

## Resumen

AdaFace IR50 (WebFace4M) en ONNX es una conversión a formato ONNX del modelo de reconocimiento facial AdaFace con backbone IR-50, entrenado sobre el conjunto WebFace4M por Minchul Kim y colaboradores (CVLface). El modelo original se publicó junto al artículo "AdaFace: Quality Adaptive Margin for Face Recognition" (arXiv:2204.00964), que introduce un margen adaptativo a la calidad de la imagen en la función de pérdida, de modo que las muestras de baja calidad (borrosas, pequeñas o con pose desfavorable) reciben un margen menor durante el entrenamiento.

Esta conversión, publicada por el usuario roshanmlds, exporta los pesos originales en safetensors a ONNX (opset 17) con `torch.onnx.export`, manteniendo una discrepancia numérica inferior a 5e-6 frente a la implementación en PyTorch. El resultado es un extractor de características faciales de 512 dimensiones que acepta recortes alineados de 112x112 píxeles RGB y que puede ejecutarse en entornos de inferencia ligeros sin dependencia de PyTorch.

Su relevancia práctica radica en que permite desplegar un verificador facial de precisión competitiva (95,4 % en CPLFW y 94,8 % en CALFW según las mediciones del autor de la conversión) en pipelines de producción basados en ONNX Runtime, con un tamaño de repositorio de 0,2 GB. No obstante, la licencia heredada del conjunto de entrenamiento restringe su uso a investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN IR-50 (residual network de 50 capas del framework de reconocimiento facial de InsightFace/CVLface) |
| Parametros totales | no disponible (el repositorio ocupa 0,2 GB en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 3x112x112) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es float32) |
| Idiomas soportados | no aplica (modelo de extracción de características de imagen) |
| Licencia | other / training-data-terms (términos del dataset WebFace260M: solo investigación no comercial) |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo emplea una red residual IR-50, la variante de 50 capas utilizada habitualmente en reconocimiento facial (bloques residuales con normalización por lotes y activaciones PReLU), que produce un embedding de 512 dimensiones a partir de una cara alineada de 112x112 píxeles. La innovación principal de AdaFace no está en el backbone sino en la función de pérdida: un margen adaptativo a la calidad que modula la dureza del margen según la norma del vector de características, lo que penaliza menos a las muestras de baja calidad y mejora la generalización en condiciones difíciles.

El entrenamiento se realizó sobre WebFace4M, un subconjunto de 4 millones de imágenes de identidades del corpus WebFace260M. No se dispone en la información proporcionada de detalles sobre el número exacto de épocas, la composición por género o etnia del dataset, ni sobre si se aplicaron etapas adicionales de ajuste fino o aumentación específica. La conversión a ONNX se hizo cargando el `model.safetensors` original en el código `IR_50` de los autores y exportando con `torch.onnx.export` en CPU con PyTorch 2.14 y opset 17.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de imágenes alineadas de 112x112 píxeles en formato RGB.
- Verificación facial (comparación 1:1) mediante similitud coseno entre embeddings normalizados.
- Identificación facial (comparación 1:N) indexando embeddings en una base de datos vectorial.
- Estimación implícita de calidad facial: la norma del vector antes de normalizar correlaciona con la nitidez, el tamaño y la frontalidad del rostro.
- Ejecución en ONNX Runtime sin dependencias de PyTorch, lo que facilita el despliegue en CPU, GPU o aceleradores especializados.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para reconocimiento facial.

## Casos de uso

- Control de acceso en edificios: el modelo genera un embedding del rostro capturado por cámara y lo compara por similitud coseno con el embedding registrado del empleado; la norma del vector permite descartar capturas borrosas antes de decidir.
- Verificación de identidad en aplicaciones móviles (KYC): se compara el selfie del usuario con la fotografía del documento de identidad; el pipeline requiere detección con YuNet y alineación por cinco puntos, tal como se describe en la model card.
- Deduplicación de identidades en bases de datos de imágenes: indexar todos los embeddings en un motor vectorial (FAISS, Milvus) y agrupar por umbral de similitud para detectar la misma persona en distintos registros.
- Moderación de contenido y seguridad: detectar la reaparición de identidades bloqueadas en plataformas mediante búsqueda 1:N sobre embeddings almacenados.
- Organización automática de álbumes fotográficos: agrupar fotografías por persona comparando embeddings con un umbral de similitud coseno calibrado.
- Investigación en biometría y evaluación de sistemas de reconocimiento: servir como línea base reproducible en formato ONNX para comparar con otros extractores (ArcFace, SFace, etc.) en conjuntos como CPLFW y CALFW.
- Sistemas de videovigilancia con análisis posterior: procesar fotogramas extraídos de grabaciones, generar embeddings y buscar coincidencias contra una lista de personas de interés, siempre que el uso encaje en la licencia de investigación no comercial.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los medidos por el autor de la conversión sobre un pipeline completo (detección YuNet, alineación por cinco puntos, este modelo y la cara espejada), en los pliegues 1 y 2 de CPLFW y CALFW, con 1.200 pares cada uno:

| Conjunto | Métrica | AdaFace IR50 ONNX | OpenCV SFace |
|---|---|---|---|
| CPLFW (cross-pose) | Exactitud de verificación | 95,4 % | 89,8 % |
| CALFW (cross-age) | Exactitud de verificación | 94,8 % | 92,9 % |

No se han publicado resultados de benchmarks adicionales (LFW, IJB-B, IJB-C, MegaFace, etc.) en la información disponible. El autor indica que la salida ONNX coincide con la de PyTorch dentro de 5e-6 sobre entrada aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,2 GB en float32, por lo que el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM libre; en CPU el consumo de memoria es de unos cientos de megabytes.
- GPU recomendadas: cualquier GPU moderna sirve; para procesamiento por lotes a gran escala se recomiendan A100, H100, L4 o RTX 4090. Para uso puntual, una GPU integrada o incluso CPU es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.), dado el reducido tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), Triton Inference Server, OpenVINO, así como cualquier runtime compatible con ONNX. No se distribuye en GGUF ni en formatos para llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (IR-50 a 112x112), se espera una latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas en la model card.

## Comparativa con modelos similares

| Modelo | Arquitectura | Embedding | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| AdaFace IR50 (WebFace4M) ONNX | IR-50 | 512 | training-data-terms (no comercial) | ONNX | 95,4 % CPLFW, 94,8 % CALFW |
| OpenCV SFace | ResNet-like | 128 | Apache 2.0 (según OpenCV) | ONNX | 89,8 % CPLFW, 92,9 % CALFW (mismos pares) |
| ArcFace IR50 (WebFace4M) | IR-50 | 512 | no disponible | safetensors / ONNX | no disponible en la información proporcionada |
| minchul/cvlface_adaface_ir50_webface4m (original) | IR-50 | 512 | training-data-terms | safetensors | equivalente a esta conversión |

La comparativa directa con SFace es la única respaldada por mediciones en la información disponible; el modelo original de CVLface es funcionalmente idéntico y solo se diferencia en el formato de pesos.

## Limitaciones y advertencias

- Licencia restrictiva: los términos del dataset WebFace260M limitan el uso a investigación no comercial; cualquier despliegue comercial requiere revisar y negociar los términos con los titulares del dataset.
- Sesgos conocidos: no se documentan análisis de sesgo por género, edad o etnia en la información disponible; el entrenamiento sobre WebFace4M puede heredar los sesgos de composición de ese corpus.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la verificación; el umbral de similitud coseno debe calibrarse por caso de uso.
- Dependencia del pipeline: el rendimiento medido presupone detección con YuNet y alineación por cinco puntos al template ArcFace; sin alineación correcta la precisión cae drásticamente.
- Entrada fija: solo acepta recortes de 112x112 píxeles; imágenes de mayor resolución deben redimensionarse y alinearse previamente.
- Calidad de imagen: caras borrosas, pequeñas o con pose extrema producen embeddings de norma baja; es necesario aplicar umbrales de calidad antes de comparar.
- Restricciones legales: el reconocimiento facial está regulado en muchas jurisdicciones (RGPD en la UE, leyes estatales en EE. UU.); su uso en producción exige base legal y evaluación de impacto.
- Sin cuantizaciones publicadas: el artefacto es float32; si se necesita INT8 o FP16 habrá que generarlo y validar la pérdida de precisión.

## Enlaces

- Hugging Face: https://huggingface.co/roshanmlds/adaface-ir50-webface4m-onnx
- Modelo original: https://huggingface.co/minchul/cvlface_adaface_ir50_webface4m
- Artículo AdaFace: https://arxiv.org/abs/2204.00964
- Código CVLface: https://github.com/mk-minchul/CVLface
- Proyecto que lo usa (Image Studio): https://github.com/roshancharlie/Image-Studio
