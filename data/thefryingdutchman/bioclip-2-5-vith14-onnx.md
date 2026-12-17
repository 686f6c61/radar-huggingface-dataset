# thefryingdutchman/bioclip-2.5-vith14-onnx

## Resumen

Este repositorio contiene una conversión no oficial a ONNX del codificador de imágenes de BioCLIP 2.5 Huge (variante ViT-H/14), un modelo de visión-lenguaje desarrollado por el Imageomics Institute para clasificación taxonómica de seres vivos mediante zero-shot image classification. El autor de la conversión, thefryingdutchman, ha exportado únicamente el image encoder a ONNX (opset 17) en precisión completa float32, sin modificar los pesos, y ha empaquetado los embeddings de texto de especies publicados con el dataset TreeOfLife-200M en dos tablas separadas: plantas (Plantae) y hongos.

El modelo resuelve el problema de identificar especies de plantas y hongos a partir de una imagen sin necesidad de reentrenamiento, comparando el embedding visual con los embeddings textuales de cada especie mediante producto escalar. Su relevancia práctica radica en que permite ejecutar identificación offline en dispositivos móviles, ya que el formato ONNX facilita el despliegue en entornos sin acceso a red ni a infraestructura de servidor.

La arquitectura subyacente es un transformer tipo CLIP con codificador visual ViT-H/14 que produce embeddings de 1024 dimensiones L2-normalizados a partir de entradas de 224×224 píxeles. El repositorio no incluye el codificador de texto: la clasificación se realiza contra las tablas de embeddings precalculados de especies.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo CLIP, codificador visual ViT-H/14 (solo image encoder exportado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | float32 (precisión completa); no se han publicado versiones cuantizadas en este repositorio |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de especies están en inglés en los ficheros TSV) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) con fichero de datos externo `.onnx.data`; tablas de embeddings en float32 binario (`.f32`) y metadatos en TSV y JSON |

## Arquitectura y entrenamiento

El modelo base es BioCLIP 2.5 Huge, un modelo de visión-lenguaje de la familia CLIP con codificador visual ViT-H/14 entrenado por el Imageomics Institute sobre el dataset TreeOfLife-200M, un corpus a gran escala de imágenes de organismos vivos con anotaciones taxonómicas jerárquicas. El entrenamiento emplea aprendizaje contrastivo jerárquico, según se describe en el artículo de BioCLIP 2 presentado en NeurIPS 2025 ("BioCLIP 2: Emergent Properties from Scaling Hierarchical Contrastive Learning"). No se dispone en la información proporcionada del número exacto de tokens, composición detallada del dataset ni si se aplicaron fases de RLHF o DPO, que en un modelo contrastivo de visión-lenguaje no son el mecanismo habitual.

La conversión de este repositorio exporta únicamente el image encoder a ONNX en float32, con entrada `image` de forma (1, 3, 224, 224) normalizada según las estadísticas CLIP y salida `embedding` de forma (1, 1024) L2-normalizada. Los embeddings de texto de especies procedentes de TreeOfLife-200M se han dividido en dos tablas (plantae y fungi) con cabecera int32 `n`, int32 `d` y `n × d` valores float32 little-endian. La clasificación se realiza por producto escalar entre el embedding de la imagen y cada fila de especies, seleccionando el máximo. El fichero `bioclip.json` contiene los ajustes de preprocesamiento y el logit scale.

## Capacidades

- Clasificación zero-shot de imágenes de organismos vivos contra catálogos de especies de plantas y hongos.
- Generación de embeddings visuales de 1024 dimensiones L2-normalizados, reutilizables para búsqueda por similitud, clustering o recuperación.
- Identificación offline en dispositivos móviles gracias al formato ONNX.
- Clasificación restringida a los taxones presentes en las tablas `plantae` y `fungi`; no cubre otros reinos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representación visual, no un modelo generativo de texto.
- No dispone de modo thinking, visión generativa ni capacidades de audio.
- Capacidades multilingües: no aplica; las etiquetas de especies de los TSV están en inglés.

## Casos de uso

- Identificación de plantas en aplicaciones móviles offline: la app captura una foto, ejecuta el ONNX con ONNX Runtime Mobile y compara el embedding resultante contra `plantae.f32` mediante producto escalar para devolver la especie más probable sin conexión a red.
- Identificación de setas y hongos en campo: usando `fungi.f32` y `fungi.tsv`, la aplicación puede sugerir especies candidatas para que el usuario las verifique con un experto, aprovechando que el modelo funciona sin cobertura.
- Catalogación automática de herbarios y colecciones biológicas: procesar lotes de imágenes de especímenes y asignar una especie candidata a cada una para acelerar la revisión manual por taxónomos.
- Monitorización de biodiversidad con cámaras trampa o drones: clasificar imágenes capturadas en campo contra las tablas de especies para generar inventarios preliminares de flora y funga.
- Búsqueda visual por similitud en bases de datos ecológicas: indexar los embeddings de 1024 dimensiones de un corpus de imágenes y recuperar las más cercanas a una consulta para estudios de distribución.
- Filtrado previo en pipelines de ciencia ciudadana: descartar o etiquetar automáticamente observaciones de plantas y hongos antes de enviarlas a revisión humana, reduciendo la carga de moderación.
- Integración en aplicaciones de agricultura o silvicultura: detectar especies vegetales en parcelas a partir de fotografías para inventarios rápidos, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio convertido no incluye métricas de precisión, recall ni comparativas numéricas; remite a la model card de BioCLIP 2 para sesgos, riesgos y limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un ViT-H/14 en float32, el codificador visual ocupa del orden de cientos de megabytes a unos pocos gigabytes según el recuento exacto de parámetros, que no se proporciona. La memoria de activaciones para una entrada de 224×224 es reducida.
- GPU recomendadas: no disponible en la información proporcionada. El modelo puede ejecutarse en CPU con ONNX Runtime y en GPU mediante los execution providers CUDA o TensorRT de ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con varios gigabytes de VRAM, dado que solo se exporta el image encoder en float32; no se dispone de cifras exactas.
- Opciones de despliegue: ONNX Runtime (escritorio, servidor y móvil), ONNX Runtime Mobile, y cualquier runtime compatible con ONNX opset 17. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thefryingdutchman/bioclip-2.5-vith14-onnx (este) | no disponible | imagen 224×224, embedding 1024 | Zero-shot image classification (plantas y hongos) | MIT | ONNX en Hugging Face |
| imageomics/bioclip-2.5-vith14 | no disponible | imagen 224×224 | Zero-shot image classification biológica | MIT | Pesos originales en Hugging Face |
| imageomics/bioclip-2 | no disponible | imagen 224×224 | Zero-shot image classification biológica | no disponible en la información | Pesos originales en Hugging Face |

La comparativa se limita a las variantes de la familia BioCLIP referenciadas en la información disponible; no se han proporcionado datos de otros modelos comparables de clasificación biológica zero-shot.

## Limitaciones y advertencias

- El repositorio es una conversión no oficial; el autor indica explícitamente que no es un lanzamiento oficial y que todo el crédito corresponde a los autores originales.
- Solo se exporta el image encoder: no hay codificador de texto en ONNX, por lo que la clasificación depende de las tablas de embeddings precalculados y no permite consultas de texto arbitrarias.
- Las tablas de especies cubren únicamente plantas (Plantae) y hongos; cualquier imagen de otro reino se forzará a una de esas categorías.
- Riesgo de alucinación taxonómica: el modelo siempre devuelve la especie más cercana del catálogo, aunque la imagen no corresponda a ninguna especie conocida, sin umbral de rechazo incorporado.
- Advertencia de seguridad explícita del autor: las sugerencias son solo orientativas y nunca debe consumirse una planta o seta basándose en este modelo, ya que existen especies tóxicas con aspecto muy similar.
- Sesgos y riesgos: la model card remite a la de BioCLIP 2 para el detalle de sesgos y limitaciones; no se detallan en la información disponible.
- Licencia MIT: permite uso comercial con atribución; las tablas de especies proceden de TreeOfLife-200M bajo CC0 1.0.
- En producción conviene añadir validación humana y umbrales de confianza, dado que el modelo no ofrece calibración documentada en esta información.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thefryingdutchman/bioclip-2.5-vith14-onnx
- Modelo base: https://huggingface.co/imageomics/bioclip-2.5-vith14
- Model card de BioCLIP 2 (referencia de sesgos y limitaciones): https://huggingface.co/imageomics/bioclip-2
- Dataset TreeOfLife-200M: https://huggingface.co/datasets/imageomics/TreeOfLife-200M
- Artículo BioCLIP 2 (NeurIPS 2025): https://proceedings.neurips.cc/paper_files/paper/2025/file/94da80cbfe870c1db958c88a8a27018c-Paper-Conference.pdf
- DOI del modelo base: https://doi.org/10.57967/hf/10131
