# phumiii/catscan-pet-reid-dinov2-small-run4

## Resumen

CatScan pet re-identification (run 4) es un modelo de extraccion de caracteristicas visuales basado en `facebook/dinov2-small` y afinado por el usuario phumiii para reidentificacion de mascotas (perros y gatos). El modelo genera un vector de 384 dimensiones a partir de la region recortada de la mascota en una fotografia, que se compara mediante similitud coseno para determinar si dos imagenes corresponden al mismo animal. Se distribuye en formato ONNX compatible con transformers.js, lo que permite ejecutarlo directamente en navegador o en entornos JavaScript sin backend Python.

El modelo forma parte de la aplicacion CatScan (see-you-again-app.vercel.app), orientada a la busqueda de mascotas perdidas. Su relevancia practica reside en que ofrece una solucion ligera (repo de 0,1 GB, backbone small) para una tarea concreta de verificacion visual, con licencia Apache-2.0 y pesos exportados en fp32 y fp16. No es un modelo generativo ni un VLM: es exclusivamente un extractor de embeddings de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2-small), ultimos 2 bloques afinados |
| Parametros totales | No disponible en la informacion proporcionada (backbone DINOv2-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | ONNX fp32 y ONNX fp16 (pesos en fp16, entradas/salidas en float32) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`) |
| Dimension del embedding | 384 (salida `pooler_output`, normalizada L2) |
| Libreria | transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small`, un Vision Transformer auto-supervisado de Meta, y afina unicamente sus dos ultimos bloques. El objetivo de entrenamiento combina una perdida ArcFace con una perdida de tipo anchor, disenadas para tareas de verificacion/reidentificacion: acercar embeddings de la misma mascota y separar los de individuos distintos. La salida utilizada es `pooler_output`, un vector de 384 numeros que se normaliza L2 antes de comparar con similitud coseno.

El pipeline completo de CatScan recorta primero la mascota con YOLOS-tiny aplicando un margen del 10 % y despues pasa el recorte por este modelo. Los datos de entrenamiento proceden de tres fuentes con licencia CC BY 4.0: DogFaceNet (Mougeot et al., PRICAI 2019), el dataset Sibetan de reidentificacion de perros en camaras trampa (Dias Ribeiro Neto et al., Ecological Informatics, 2025) y Cat Individual Images de Kaggle (518 gatos, mayoritariamente de refugios de Taipei). El autor indica que no se usaron fotos de usuarios para el entrenamiento y que la evaluacion se realizo sobre perros y gatos reservados y un pequeno conjunto privado de anuncios reales de mascotas perdidas.

## Capacidades

- Extraccion de embeddings de imagen de 384 dimensiones por recorte de mascota.
- Verificacion de identidad entre dos imagenes mediante similitud coseno.
- Reidentificacion especifica de perros y gatos (incluye perros callejeros en el entrenamiento).
- Ejecucion en navegador o en Node.js mediante transformers.js y ONNX Runtime.
- Exportacion en fp32 y fp16 para reducir huella de memoria.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No es un modelo multimodal: no procesa texto ni audio.

## Casos de uso

- Busqueda de mascotas perdidas en aplicacion web: el modelo genera el embedding del recorte de la mascota y el backend compara con similitud coseno contra la base de anuncios para devolver candidatos visualmente similares.
- Ejecucion en el cliente con transformers.js: al cargar el ONNX en el navegador, la subida de una foto puede calcular el embedding localmente y solo enviar el vector al servidor, reduciendo el trafico de imagenes.
- Verificacion de coincidencias en refugios: comparar fotos de animales ingresados con registros previos para detectar reingresos o duplicados en la base de datos del refugio.
- Moderacion de anuncios de adopcion: detectar anuncios duplicados de la misma mascota publicados por distintos usuarios mediante umbral de similitud coseno.
- Clasificacion previa en pipelines de vision: usar el embedding como caracteristica de entrada para un clasificador ligero de raza, color o estado de salud.
- Prototipado rapido en entornos JavaScript: integrar la extraccion de caracteristicas en una extension de navegador o una app Electron sin dependencias Python.
- Sistema de seguimiento en camaras trampa: reidentificar individuos de fauna domestica o callejera en secuencias de video aplicando el modelo fotograma a fotograma sobre recortes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona evaluacion sobre perros y gatos reservados y un conjunto privado de anuncios reales, pero no se proporcionan metricas numericas (accuracy, recall@k, mAP) en la model card ni en los metadatos.

## Requisitos de hardware

- VRAM estimada: muy baja. El repo completo ocupa 0,1 GB; el backbone DINOv2-small en fp16 ronda unas decenas de MB de pesos, por lo que la inferencia cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en cualquier RTX o Apple Silicon.
- Cabe en consumer GPU: si, con amplio margen, incluso en fp32.
- Opciones de despliegue: transformers.js (navegador y Node.js), ONNX Runtime (CPU/GPU), y cualquier runtime compatible con ONNX. No hay pesos en safetensors ni GGUF en la informacion proporcionada.
- Latencia y throughput: no disponibles. Al ser un ViT-small sobre recortes de mascota, se espera latencia de decenas de milisegundos en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CatScan pet re-ID (este modelo) | DINOv2-small afinado | No aplica | Sin metricas publicadas | Apache-2.0 | Hugging Face, ONNX |
| facebook/dinov2-small | DINOv2-small | No aplica | Referencia general de vision | Apache-2.0 | Hugging Face |
| facebook/dinov2-base | DINOv2-base | No aplica | Mayor capacidad general | Apache-2.0 | Hugging Face |
| DogFaceNet | No disponible | No aplica | Especifico de perros | CC BY 4.0 (datos) | Repositorio del autor |

La comparativa se limita a modelos de la misma familia o tarea; no se dispone de metricas para establecer diferencias cuantitativas de rendimiento entre ellos.

## Limitaciones y advertencias

- Las puntuaciones de similitud no constituyen prueba de identidad; el autor recomienda que una persona confirme siempre la coincidencia.
- Evaluacion realizada sobre pocos animales; el rendimiento puede degradarse en razas, condiciones de iluminacion o angulos no representados en el entrenamiento.
- Depende de un recorte previo de la mascota (YOLOS-tiny con margen del 10 %); recortes erroneos degradan la calidad del embedding.
- No es un modelo de texto ni multimodal: no admite prompts, tool calling ni razonamiento.
- Los datos de entrenamiento tienen licencia CC BY 4.0, lo que exige atribucion si se redistribuyen derivados del dataset; la licencia del modelo es Apache-2.0.
- No se han publicado metricas de rendimiento, por lo que no es posible validar su calidad frente a alternativas sin una evaluacion propia.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/phumiii/catscan-pet-reid-dinov2-small-run4
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Aplicacion CatScan: https://see-you-again-app.vercel.app
- Dataset Sibetan (paper): https://doi.org/10.1016/j.ecoinf.2025.103547
- Dataset Cat Individual Images: https://www.kaggle.com/datasets/timost1234/cat-individuals
- DogFaceNet (paper): G. Mougeot, D. Li, S. Jia, "A Deep Learning Approach for Dog Face Verification and Recognition", PRICAI 2019
