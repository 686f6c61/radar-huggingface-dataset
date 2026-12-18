# novalab/fashion-clip

## Resumen

FashionCLIP es un modelo de visión-lenguaje basado en CLIP, desarrollado por el equipo de Patrick John Chia y colaboradores (replicado en el repositorio `novalab/fashion-clip`), que produce representaciones de producto para conceptos de moda. Parte del checkpoint preentrenado ViT-B/32 de OpenAI y se afina mediante pérdida contrastiva sobre un conjunto de datos de moda de aproximadamente 800.000 productos de Farfetch, con más de 3.000 marcas.

El modelo resuelve el problema de la clasificación zero-shot y la búsqueda multimodal en el dominio de la moda y el comercio electrónico, donde los CLIP genéricos pierden precisión al enfrentarse a vocabulario específico de prendas, atributos y estilos. La versión 2.0, publicada en marzo de 2023, parte del checkpoint `laion/CLIP-ViT-B-32-laion2B-s34B-b79K` en lugar del CLIP original de OpenAI, lo que mejora los resultados en los benchmarks de evaluación del propio equipo.

Es relevante ahora porque permite construir sistemas de búsqueda visual, etiquetado automático de catálogo y recomendación sin entrenamiento adicional, con una arquitectura estándar de transformers y pesos disponibles en safetensors y ONNX. El modelo tiene 151.277.439 parámetros y está orientado únicamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (encoder de imagen ViT-B/32 + encoder de texto Transformer con self-attention enmascarada) |
| Parametros totales | 151.277.439 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (límite del encoder de texto CLIP, no especificado en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch, ONNX |

## Arquitectura y entrenamiento

FashionCLIP emplea la arquitectura CLIP estándar: un encoder de imagen ViT-B/32 y un encoder de texto Transformer con self-attention enmascarada. Ambos encoders se entrenan de forma conjunta maximizando la similitud de pares (imagen, texto) mediante pérdida contrastiva. La versión 2.0 mantiene la misma arquitectura pero parte del checkpoint `laion/CLIP-ViT-B-32-laion2B-s34B-b79K`, que según el autor se entrenó con aproximadamente cinco veces más datos que el CLIP original de OpenAI.

El conjunto de entrenamiento proviene del dataset de Farfetch: más de 800.000 productos de moda, más de 3.000 marcas y decenas de tipos de objeto. Las imágenes son fotografías estándar de producto sobre fondo blanco y sin personas. Los textos son la concatenación del campo *highlight* (por ejemplo, "stripes", "long sleeves", "Armani") y la *short description* (por ejemplo, "80s styled t-shirt"). No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa; el modelo no es generativo, sino un encoder contrastivo.

## Capacidades

- Clasificación zero-shot de imágenes mediante etiquetas de texto arbitrarias (pipeline `zero-shot-image-classification`).
- Generación de embeddings de imagen y de texto en un espacio compartido, aptos para búsqueda y recuperación multimodal.
- Búsqueda visual por consulta textual y búsqueda textual por imagen de producto.
- Etiquetado automático de catálogo con vocabulario de moda.
- Similitud entre productos para recomendación y agrupación.
- Capacidad multilingüe: no disponible; el modelo está entrenado y orientado al inglés.
- Tool calling, agentes y razonamiento multi-paso: no disponibles; no es un modelo de lenguaje generativo.
- Modo de razonamiento (*thinking*) y capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Búsqueda visual en catálogo de comercio electrónico: el usuario introduce una descripción textual ("vestido negro de manga larga") y el modelo calcula la similitud con los embeddings de las imágenes de producto para devolver los resultados más cercanos, sin necesidad de etiquetas manuales.
- Etiquetado automático de productos: se define una lista de atributos candidatos (color, tejido, tipo de prenda, estilo) y el modelo asigna la etiqueta más probable en modo zero-shot, reduciendo el trabajo de anotación en catálogos grandes.
- Clasificación de imágenes de moda en producción: integrado en un pipeline de ingestión que asigna categorías a nuevas imágenes de producto antes de publicarlas en la tienda.
- Recomendación por similitud de producto: se generan embeddings de todos los artículos y se recuperan los más próximos al artículo consultado para módulos de "productos relacionados".
- Filtrado y moderación de contenido de moda: detección de imágenes que no cumplen los criterios de catálogo (por ejemplo, fondo no blanco o presencia de personas) mediante consultas textuales contrastivas.
- Análisis de tendencias y agrupación de colecciones: agrupar productos por similitud de embedding para estudiar surtido, duplicados o familias de producto.
- Prototipado rápido de interfaces de búsqueda multimodal: el modelo se puede servir con la librería `transformers` y exponer mediante un endpoint compatible con la API de Hugging Face.

## Benchmarks y rendimiento

La model card incluye una comparativa de F1 macro ponderado en tres conjuntos de evaluación (FMNIST, KAGL y DEEP):

| Modelo | FMNIST | KAGL | DEEP |
|---|---|---|---|
| OpenAI CLIP | 0.66 | 0.63 | 0.45 |
| FashionCLIP | 0.74 | 0.67 | 0.48 |
| Laion CLIP | 0.78 | 0.71 | 0.58 |
| FashionCLIP 2.0 | 0.83 | 0.73 | 0.62 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), que no aplican a un modelo de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 151 millones de parámetros, la inferencia en fp32 ronda los 600 MB de pesos, y en fp16 o int8 se reduce aproximadamente a la mitad o a un cuarto, respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; el modelo es lo bastante pequeño para ejecutarse en GPU de consumo, aunque el autor no publica requisitos específicos.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (151 M), aunque no hay datos oficiales de VRAM ni de latencia.
- Opciones de despliegue: la librería `transformers` es la vía principal; el repositorio incluye pesos en safetensors y ONNX, lo que permite despliegue con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (F1 macro ponderado, FMNIST / KAGL / DEEP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FashionCLIP 2.0 (`novalab/fashion-clip`) | 151.277.439 | no disponible | 0.83 / 0.73 / 0.62 | MIT | Hugging Face, safetensors, ONNX |
| OpenAI CLIP ViT-B/32 | no disponible en la información | no disponible | 0.66 / 0.63 / 0.45 | no disponible en la información | Hugging Face |
| Laion CLIP ViT-B-32-laion2B-s34B-b79K | no disponible en la información | no disponible | 0.78 / 0.71 / 0.58 | no disponible en la información | Hugging Face |
| FashionCLIP (versión 1.0) | no disponible en la información | no disponible | 0.74 / 0.67 / 0.48 | no disponible en la información | Hugging Face (`patrickjohncyh/fashion-clip`) |

## Limitaciones y advertencias

- Hereda los sesgos del CLIP original; el propio autor señala que los datos de moda asumen una noción de género en expresiones como "blue shoes for a woman", asociando prendas a personas concretas.
- Sesgo hacia imágenes de producto estándar: fondo blanco, objeto centrado y sin personas. El rendimiento puede degradarse con imágenes de estilo de vida o fondos complejos.
- Sesgo hacia consultas largas: como la mayoría de los textos de entrenamiento provienen de descripciones largas de Farfetch, el modelo puede rendir peor con consultas cortas.
- Riesgo de alucinación en el sentido de asignar etiquetas plausibles pero incorrectas en zero-shot; no es un modelo generativo, pero la clasificación contrastiva puede fallar en categorías ambiguas.
- Limitación de idioma: solo inglés; las consultas en castellano no están soportadas de forma nativa.
- Restricciones de licencia: MIT, lo que permite uso comercial con atribución; conviene revisar las condiciones del dataset de Farfetch, cuyo lanzamiento oficial estaba pendiente según la model card.
- El autor advierte explícitamente de que el modelo no se desarrolló para despliegue en producción y que los investigadores deben estudiar su comportamiento en el contexto concreto de uso.
- La selección del punto de parada durante el ajuste fino sigue siendo un reto abierto: la pérdida en validación dentro del dominio es un mal criterio cuando se busca generalización fuera de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/novalab/fashion-clip
- Modelo original de referencia: https://huggingface.co/patrickjohncyh/fashion-clip
- Repositorio GitHub: https://github.com/patrickjohncyh/fashion-clip
- Artículo en Scientific Reports: https://www.nature.com/articles/s41598-022-23052-9
- Checkpoint base Laion CLIP: https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K
- Cuaderno de Colab: https://colab.research.google.com/drive/1Z1hAxBnWjF76bEi9KQ6CMBBEmI_FVDrW?usp=sharing
- Entrada de blog en Medium: https://towardsdatascience.com/teaching-clip-some-fashion-3005ac3fdcc3
- Demo en Streamlit: https://huggingface.co/spaces/vinid/fashion-clip-app
- Vídeo en YouTube: https://www.youtube.com/watch?v=uqRSc-KSA1Y
- CLIP original de OpenAI: https://huggingface.co/openai/clip-vit-base-patch32
