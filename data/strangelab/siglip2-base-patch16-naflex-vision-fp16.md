# strangelab/siglip2-base-patch16-naflex-vision-fp16

## Resumen

SigLIP 2 NaFlex Base es un codificador visual derivado de la familia SigLIP 2, desarrollada por Google DeepMind. Este checkpoint concreto, publicado por Strange Lab, contiene exclusivamente el codificador de imágenes del modelo google/siglip2-base-patch16-naflex, con los pesos convertidos de FP32 a FP16 y el codificador de texto eliminado. El resultado es un paquete de 185,9 MB que produce un vector pooled de 768 dimensiones por imagen, frente a los 1.501 MB del checkpoint conjunto original, lo que supone una reducción del 87,6 % en la descarga.

El modelo resuelve el problema de indexar y recuperar imágenes sin necesidad de cargar el par completo imagen-texto. Mantiene exactamente las mismas puntuaciones de recuperación que el original cuando se compara contra los embeddings de texto de Google, por lo que sirve como sustituto directo en pipelines de búsqueda visual, deduplicación y similitud de imágenes.

Es relevante porque elimina la fricción de despliegue del checkpoint conjunto en entornos donde solo se necesita el lado visual, manteniendo la compatibilidad con el ecosistema Transformers y con índices de embeddings ya construidos con el modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con atención NaFlex (resolución flexible), derivada de SigLIP 2 |
| Parametros totales | 92.930.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); hasta 256 parches por defecto en el procesador de imagen |
| Tipos de cuantizacion | FP16 (pesos almacenados); el autor recomienda cargar en FP32 para máxima fidelidad. Existe variante ONNX de 4 bits (~53 MB) en el repositorio de ONNX Community |
| Idiomas soportados | no disponible (modelo visión-only; el texto depende del codificador de texto de Google) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); también disponible en timm (FP32) y ONNX |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo NaFlex, una variante de SigLIP 2 que procesa imágenes preservando la relación de aspecto y dividiéndolas en parches de 16x16 píxeles, con un presupuesto máximo de 256 parches por defecto. La salida es un vector pooled de 768 dimensiones obtenido mediante el pooler del modelo. Strange Lab no ha reentrenado nada: ha extraído el codificador visual del checkpoint original de Google, ha eliminado el codificador de texto y ha redondeado los pesos de FP32 a FP16.

El entrenamiento subyacente corresponde a SigLIP 2, descrito en el paper arXiv:2502.14786, que combina objetivos de contraste imagen-texto con técnicas de localización y densificación de características. Este checkpoint no incluye el codificador de texto, por lo que las consultas textuales deben generarse con el modelo original de Google para que los espacios de embeddings sean compatibles.

## Capacidades

- Extracción de embeddings de imagen: genera un vector pooled normalizado de 768 dimensiones por imagen mediante `Siglip2VisionModel`.
- Recuperación imagen-imagen: comparación por similitud coseno entre vectores de imágenes indexadas.
- Recuperación texto-imagen e imagen-texto: funciona si se aportan embeddings de texto del codificador original de Google.
- Procesamiento con relación de aspecto preservada: el procesador NaFlex adapta el número de parches a la forma de la imagen.
- Compatibilidad con Transformers: carga directa con `AutoImageProcessor` y `Siglip2VisionModel`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de extracción de características visuales.
- Capacidades multilingües: no aplica al ser visión-only; dependen del codificador de texto externo.

## Casos de uso

- Indexación de catálogos de imágenes: extraer un vector de 768 dimensiones por imagen y almacenarlo en una base vectorial para búsqueda por similitud, con una descarga de pesos de solo 185,9 MB por nodo de indexación.
- Búsqueda visual en aplicaciones de comercio electrónico: el usuario sube una foto y el sistema recupera productos visualmente similares comparando contra el índice construido con este codificador.
- Deduplicación de imágenes en almacenes de datos: calcular embeddings de un corpus y agrupar por similitud coseno para detectar duplicados o casi duplicados.
- Moderación y clasificación visual: usar los vectores como características de entrada para clasificadores ligeros o para comparar contra un conjunto de referencia de imágenes permitidas o prohibidas.
- Búsqueda texto-imagen en archivos fotográficos: combinando este codificador con el codificador de texto de Google, se puede consultar un archivo de fotos con lenguaje natural manteniendo las métricas de recuperación del modelo original.
- Integración en pipelines de etiquetado y anotación: por ejemplo, en herramientas como FiftyOne, generando embeddings para agrupar y explorar visualmente un dataset antes del etiquetado manual.
- Sistemas de recomendación visual: comparar la imagen consultada con un conjunto de imágenes de referencia para sugerir contenido similar en tiempo casi real en CPU.

## Benchmarks y rendimiento

Resultados de recuperación sobre el split de test de Flickr8k (1.000 imágenes, 5.000 captions, 234 dimensiones distintas), según la model card:

| Pesos y aritmética | Imagen a texto R@1 | Imagen a texto R@5 | Texto a imagen R@1 | Texto a imagen R@5 |
|---|---:|---:|---:|---:|
| Google FP32, aritmética FP32 | 87,4 % | 98,3 % | 74,56 % | 93,68 % |
| Este modelo, aritmética FP32 | 87,4 % | 98,3 % | 74,56 % | 93,68 % |
| Este modelo, aritmética FP16 | 87,1 % | 98,3 % | 74,56 % | 93,68 % |

En Apple MPS, la similitud coseno mínima entre vectores pooled correspondientes fue de 0,99996 con aritmética FP32 y 0,99981 con FP16. Los vectores de parches individuales divergen más: coseno observado de hasta 0,939 en FP32 y 0,584 en FP16, por lo que las tareas dependientes de parches deben evaluarse por separado.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para inferencia en FP16; en torno a 0,4 GB para los pesos y el resto para activaciones con lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también funciona en CPU, como demuestra la prueba del autor con una instalación limpia en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: Transformers (`AutoImageProcessor` + `Siglip2VisionModel`), timm (checkpoint FP32 de 371,7 MB), ONNX Runtime (grafo FP16 de ~186 MB o variante de 4 bits de ~53 MB).
- Latencia y throughput: no disponible de forma cuantificada en la información proporcionada; el autor reporta que una instalación limpia en CPU procesó correctamente las imágenes de ejemplo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / parches | Recuperación Flickr8k (I→T R@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/siglip2-base-patch16-naflex-vision-fp16 | 92,9 M | hasta 256 parches | 87,4 % (FP32) / 87,1 % (FP16) | Apache 2.0 | Hugging Face, 185,9 MB |
| google/siglip2-base-patch16-naflex (checkpoint conjunto) | no disponible en la información | hasta 256 parches | 87,4 % | Apache 2.0 | Hugging Face, 1.501 MB |
| timm/naflexvit_base_patch16_siglip.v2_webli | no disponible en la información | hasta 256 parches | no disponible | Apache 2.0 | Hugging Face, 371,7 MB FP32 |
| onnx-community/siglip2-base-patch16-naflex-ONNX | no disponible en la información | hasta 256 parches | no disponible | Apache 2.0 | Hugging Face, ~186 MB FP16 / ~53 MB 4 bits |

## Limitaciones y advertencias

- No incluye codificador de texto: las consultas textuales requieren embeddings generados por el modelo original de Google; mezclar codificadores distintos invalida la comparación.
- Los vectores de parches individuales divergen de los originales, especialmente en FP16 (coseno mínimo observado de 0,584); no usar para tareas densas de correspondencia de parches sin validación propia.
- La aritmética FP16 reduce ligeramente la recuperación imagen-texto (87,1 % frente a 87,4 % en R@1); el autor recomienda cargar en FP32 para máxima fidelidad.
- Riesgo de sesgos heredados del corpus de entrenamiento de SigLIP 2 (pares imagen-texto de web), no evaluados en esta ficha.
- Modelo visión-only: no genera texto, no razona y no soporta agentes ni tool calling.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución indicada en el fichero NOTICE.
- El paquete no incluye ficheros de configuración en el recuento de tamaño de descarga; verificar compatibilidad de versión de Transformers (probado con 5.23.0 y 4.57.6).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/siglip2-base-patch16-naflex-vision-fp16
- Checkpoint original de Google: https://huggingface.co/google/siglip2-base-patch16-naflex/tree/b53b807d3a2d5e2b3911292f2d69e5341cdc064c
- Paper de SigLIP 2: https://arxiv.org/abs/2502.14786
- Documentación de Transformers para SigLIP 2: https://huggingface.co/docs/transformers/model_doc/siglip2
- Checkpoint timm vision-only: https://huggingface.co/timm/naflexvit_base_patch16_siglip.v2_webli/tree/0c0b623c81ad0050041b5047c6340944265bf281
- Grafos ONNX: https://huggingface.co/onnx-community/siglip2-base-patch16-naflex-ONNX/tree/9081014c3e319ce8cc57444cbabb842284d2b7e7/onnx
- Plugin de FiftyOne probado: https://github.com/harpreetsahota204/siglip2/tree/c24799aaca40d16a77466dae4e7e12e21b7f0704
- Split de evaluación de Flickr8k: https://huggingface.co/datasets/jxie/flickr8k/tree/56f58c967835f7c508d684f36bd7897cca9d7634
- Imágenes de ejemplo: https://github.com/pytorch/vision/tree/4174d08e42fb04453a373a1208bb086913347adf/gallery/assets
