# Valen-Peregrine/bioclip-2-tflite

## Resumen

BioCLIP 2 TFLite es una conversión no oficial del torreón de imagen (image tower) del modelo BioCLIP 2 (ViT-L/14) al formato LiteRT `.tflite`, empaquetada junto con varios "label packs" (listas de nombres taxonómicos con sus embeddings de texto precalculados). El modelo original BioCLIP 2 fue desarrollado por Jianyang Gu, Samuel Stevens, Elizabeth G. Campolongo y colaboradores del Imageomics Institute, y está entrenado sobre el dataset TreeOfLife-200M para clasificación zero-shot de imágenes del árbol de la vida. Esta conversión la firma Valen-Peregrine para la pantalla "Identify" de la aplicación Android FaunaPulse, orientada a monitorización de biodiversidad con cámaras trampa.

La relevancia de esta ficha radica en que traslada un modelo de visión-lenguaje especializado en taxonomía a un formato ejecutable en dispositivo (on-device), con pesos en fp16 y un tamaño de 609 MB para el embedder de imagen. El paquete completo del repositorio ocupa 1,3 GB e incluye el modelo `.tflite` más una colección de ficheros `.fpack` con embeddings de nombres de especies (polinizadores por continente, mamíferos y aves, visitantes florales). La licencia es MIT, lo que permite uso comercial y modificación.

Conviene subrayar que esta conversión no está respaldada por los autores originales ni por el Imageomics Institute, y que el propio autor advierte que las respuestas del modelo deben tratarse como sugerencias a verificar, no como identificaciones definitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (torreón de imagen de CLIP, convertido a LiteRT/TFLite) |
| Parametros totales | no disponible (el fichero `.tflite` pesa 609.466.720 bytes en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual en esta conversión) |
| Tipos de cuantizacion | fp16 (pesos del torreón de imagen); embeddings de texto en los `.fpack` almacenados como float16 re-normalizado |
| Idiomas soportados | no disponible (los nombres comunes de los label packs están en inglés cuando existe, si no en otro idioma) |
| Licencia | MIT |
| Formato de pesos | `.tflite` (LiteRT) para el modelo; `.fpack` (formato propio) para los label packs; manifiesto JSON |
| Resolución de entrada | 224 px |
| Tamaño del repositorio | 1,3 GB |
| Librería | litert |

## Arquitectura y entrenamiento

La arquitectura subyacente es un ViT-L/14, es decir, un Vision Transformer con parches de 14×14 píxeles y variante Large, que forma el torreón de imagen del modelo CLIP original de BioCLIP 2. En esta conversión solo se incluye el torreón de imagen, no el torreón de texto: el emparejamiento imagen-texto se realiza comparando el embedding de la imagen con embeddings de texto precalculados que vienen dentro de los ficheros `.fpack`. Esos embeddings de texto fueron generados por los autores de BioCLIP 2 a partir de las 867.455 filas de nombres de TreeOfLife-200M, y en los packs se guardan como float16 re-normalizado, restringidos a subconjuntos taxonómicos concretos.

El entrenamiento original de BioCLIP 2 se realizó sobre el dataset TreeOfLife-200M (referenciado en los tags y en el paper arXiv:2505.23883). No se dispone en la información proporcionada de detalles sobre número exacto de tokens, composición del dataset, ni sobre si hubo RLHF/DPO. La innovación técnica destacable de esta conversión es la exportación a LiteRT para ejecución on-device en Android, con pesos en fp16 "GPU-friendly", y el diseño de los label packs: cada pack restringe la lista de nombres posibles a un grupo taxonómico y añade filas "none of these" (seis en los packs de artrópodos: flor, hoja, sombra, restos, borroso, telaraña; cinco en mamíferos y aves v4: vegetación, suelo desnudo, un vehículo, una sombra, una foto borrosa). La documentación de BioCLIP señala que restringir los nombres posibles a los taxones esperables puede mejorar la precisión de las predicciones.

## Capacidades

- Extracción de embeddings de imagen (pipeline `image-feature-extraction`) a partir de recortes de 224 px.
- Clasificación zero-shot de imágenes de seres vivos mediante comparación de embeddings contra listas de nombres taxonómicos.
- Identificación de polinizadores (dípteros, himenópteros, coleópteros, lepidópteros) por continente: Europa, Norteamérica, Sudamérica, África, Asia y Oceanía.
- Identificación de mamíferos y aves a escala mundial.
- Identificación de visitantes florales de 32 familias.
- Detección de "no es ninguno de estos" mediante filas negativas específicas (vegetación, suelo, vehículo, sombra, borroso, telaraña, etc.).
- Ejecución on-device en Android mediante LiteRT, sin necesidad de conexión a servidor.
- Metadatos taxonómicos asociados a cada nombre (clave del Catalogue of Life, nombre aceptado, nombre común, presencia por país según GBIF).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión para clasificación.

## Casos de uso

- Monitorización de biodiversidad con cámaras trampa: la app FaunaPulse captura recortes de imágenes y usa el embedder para comparar contra el label pack de mamíferos y aves, obteniendo candidatos taxonómicos que el usuario verifica. Adecuado por su tamaño contenido y ejecución on-device.
- Identificación de polinizadores en estudios de campo: con el pack de polinizadores de la región correspondiente, el modelo sugiere órdenes y especies de abejas, moscas, escarabajos y mariposas a partir de fotos tomadas con el móvil.
- Ciencia ciudadana: aplicaciones Android que permiten a voluntarios fotografiar insectos o aves y recibir sugerencias taxonómicas sin subir imágenes a un servidor, preservando privacidad y funcionando en zonas sin cobertura.
- Inventario rápido de visitantes florales: el pack `flower-visitors-32fam` permite clasificar insectos observados sobre flores en 32 familias, útil en estudios de polinización.
- Filtrado automático de imágenes irrelevantes: las filas "none of these" permiten descartar fotos borrosas, sombras, vegetación o vehículos antes de un análisis más costoso.
- Educación y divulgación: apps de campo que ayudan a identificar fauna local con listas restringidas por región, reduciendo el espacio de búsqueda y mejorando la experiencia del usuario.
- Pre-etiquetado para pipelines de anotación: generar candidatos automáticos que luego revisa un taxónomo, acelerando la curación de datasets de biodiversidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.tflite` ocupa 609 MB en fp16; en ejecución se necesita memoria adicional para activaciones intermedias, aunque no se dispone de cifra exacta.
- GPU recomendadas: el autor indica que el modelo es "GPU-friendly" para LiteRT; en Android se puede delegar a GPU móvil. En escritorio, cualquier GPU con soporte LiteRT puede ejecutarlo.
- ¿Cabe en GPU de consumo? Sí, por tamaño (menos de 1 GB de pesos) cabe en GPUs de consumo como RTX 3060 en adelante, aunque el formato objetivo es móvil.
- Opciones de despliegue: LiteRT (antes TensorFlow Lite), con delegados GPU/CPU/NNAPI en Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioCLIP 2 TFLite (esta ficha) | ViT-L/14, 609 MB fp16 | no aplica | `.tflite` + `.fpack` | MIT | Hugging Face |
| BioCLIP 2 original (imageomics/bioclip-2) | ViT-L/14 | no aplica | safetensors (PyTorch) | no disponible en la información | Hugging Face |
| CLIP ViT-L/14 estándar | ViT-L/14 | 77 tokens de texto | safetensors, ONNX | MIT (OpenAI) | Amplia |

La comparación con CLIP estándar es pertinente porque BioCLIP 2 parte de la arquitectura CLIP pero está especializado en el árbol de la vida mediante entrenamiento sobre TreeOfLife-200M; el CLIP genérico rinde peor en taxonomía fina. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada ni validada por los autores de BioCLIP 2 ni por el Imageomics Institute.
- El propio autor advierte que las respuestas deben tratarse como sugerencias a verificar, no como identificaciones definitivas.
- Solo incluye el torreón de imagen; la clasificación depende de los embeddings de texto precalculados en los `.fpack`, por lo que no se pueden añadir nombres nuevos sin recalcular embeddings con el torreón de texto original.
- La precisión depende de la restricción taxonómica: usar un pack de la región equivocada o con grupos no presentes puede degradar los resultados.
- Riesgo de confusión entre especies visualmente similares y de falsos positivos en imágenes borrosas o con oclusiones; las filas "none of these" mitigan pero no eliminan este problema.
- Sesgos potenciales derivados del dataset TreeOfLife-200M (posible sobrerrepresentación de ciertas regiones o taxones), aunque no se detallan en la información disponible.
- Los nombres comunes están en inglés cuando existe; no hay soporte multilingüe declarado para la interfaz de etiquetas.
- Licencia MIT permite uso comercial, pero al ser una conversión no oficial conviene revisar también la licencia del modelo base `imageomics/bioclip-2` antes de producción.
- El modelo no genera texto, no razona y no soporta agentes: cualquier flujo que requiera explicaciones o tool calling necesita un modelo adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Peregrine/bioclip-2-tflite
- Modelo base BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Paper BioCLIP 2 (arXiv:2505.23883): https://arxiv.org/abs/2505.23883
- Dataset TreeOfLife-200M: https://huggingface.co/datasets/imageomics/TreeOfLife-200M
- App FaunaPulse: https://github.com/valentinitnelav/fauna-pulse
- Repositorio de modelos FaunaPulse: https://github.com/valentinitnelav/fauna-pulse-models
- Documentación pybioclip (taxones restringidos geográficamente): https://imageomics.github.io/pybioclip/geo-restricted-taxa/
