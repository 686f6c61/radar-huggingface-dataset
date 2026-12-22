# roshbeed/clip

## Resumen

`roshbeed/clip` es un repositorio de pesos que contiene los adaptadores de proyección de un modelo CLIP (Contrastive Language-Image Pre-training) entrenado por el usuario roshbeed. A diferencia de un CLIP convencional, no entrena encoders desde cero: reutiliza dos encoders preentrenados y congelados (uno de imagen, DINOv2, y uno de texto, BGE-large o Qwen3-Embedding-8B) y solo aprende dos proyecciones lineales (`W_i` y `W_t`) hacia un espacio compartido de 256 dimensiones, más un parámetro de temperatura `t`.

El objetivo es alinear representaciones de imagen y texto para tareas de recuperación imagen-texto y clasificación zero-shot de imágenes. El repositorio incluye dos pares de encoders: uno grande (DINOv2-giant + Qwen3-Embedding-8B) y uno pequeño (DINOv2-large + BGE-large) que puede ejecutarse en CPU. Es relevante porque demuestra que un ajuste mínimo sobre encoders congelados de última generación logra resultados competitivos en COCO sin necesidad de reentrenar modelos multimodales completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyecciones lineales sobre encoders congelados (DINOv2 para imagen, BGE-large / Qwen3-Embedding-8B para texto) |
| Parametros totales | No disponible (solo se entrenan `W_i`, `W_t` y `t`; el resto de pesos pertenece a los encoders congelados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las descripciones de entrenamiento son en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CLIP de dos torres con encoders congelados. Para las imágenes se usa DINOv2 (variantes `giant` y `large`), combinando el token CLS (`pooler_output`) con la media de los tokens de parche; para el texto se usa BGE-large-en-v1.5 o Qwen3-Embedding-8B. Sobre esas representaciones se aplican dos matrices lineales `W_i` y `W_t` que proyectan a un espacio común de 256 dimensiones, y se normalizan los embeddings resultantes. La similitud se escala por `exp(t)`, donde `t` se almacena en forma logarítmica como en el paper original de CLIP.

El entrenamiento se realizó sobre las 113.287 imágenes de entrenamiento del split Karpathy de COCO, tomando una descripción aleatoria de las cinco disponibles por imagen en cada época. Se usó la pérdida de entropía cruzada simétrica de CLIP, optimizador AdamW, batch de 4.096, tasa de aprendizaje de 2e-3 y weight decay de 0,1. El par grande se entrenó 50 épocas y el pequeño 30, conservando la época con mejor recall de validación.

## Capacidades

- Recuperación imagen-texto y texto-imagen (image-text retrieval).
- Clasificación zero-shot de imágenes mediante comparación de embeddings.
- Búsqueda de descripciones candidatas para una imagen dada y viceversa.
- Proyección de imágenes y textos a un espacio vectorial compartido de 256 dimensiones.
- Ejecución en CPU con el par de encoders pequeño (DINOv2-large + BGE-large).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Búsqueda semántica en galerías de imágenes: indexar un catálogo de fotos proyectándolas con `W_i` y recuperar las más relevantes para una consulta textual proyectada con `W_t`, aprovechando el espacio compartido de 256 dimensiones.
- Clasificación zero-shot sin datos de entrenamiento: definir etiquetas como descripciones textuales y asignar a cada imagen la etiqueta cuyo embedding tenga mayor similitud coseno.
- Etiquetado automático de conjuntos de imágenes: generar descripciones candidatas y seleccionar la más probable para cada foto, útil en pipelines de curación de datos.
- Filtrado de contenido en bases de datos visuales: descartar o priorizar imágenes según consultas textuales antes de un procesamiento posterior más costoso.
- Prototipado rápido en portátil: el par DINOv2-large + BGE-large funciona en CPU, lo que permite validar ideas de recuperación multimodal sin GPU.
- Evaluación de encoders: el repositorio incluye `coco_test.safetensors` con las fotos y descripciones del test ya proyectadas, útil para comparar configuraciones de proyección o experimentar con la temperatura.
- Demostración interactiva: la imagen Docker `roshb/clip` levanta una interfaz web en el puerto 8000 para buscar descripciones a partir de una foto o fotos a partir de un prompt.

## Benchmarks y rendimiento

Recall@1 sobre las 5.000 fotos del test split Karpathy de COCO, con las 25.000 descripciones como candidatas:

| Par de encoders | Foto a descripcion | Descripcion a foto |
|---|---|---|
| DINOv2-giant + Qwen3-Embedding-8B | 59,9 % | 43,6 % |
| DINOv2-large + BGE-large | 53,3 % | 39,0 % |

## Requisitos de hardware

- El par pequeño (DINOv2-large + BGE-large) está pensado para ejecutarse en CPU; la imagen Docker descarga aproximadamente 2,5 GB de modelos al arrancar.
- El par grande (DINOv2-giant + Qwen3-Embedding-8B) requiere GPU para un uso práctico; no se especifican requisitos exactos de VRAM en la información disponible.
- No se indican GPU recomendadas concretas (A100, H100, RTX 4090, etc.) ni cifras de latencia o throughput.
- Opciones de despliegue documentadas: Python con `transformers`, `sentence-transformers` y `safetensors`, o la imagen Docker `roshb/clip` con opción de volumen `-v clip:/models` para conservar los modelos descargados.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto / espacio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `roshbeed/clip` (par pequeño) | Proyecciones sobre DINOv2-large + BGE-large congelados | 256 dimensiones | MIT | Hugging Face |
| `roshbeed/clip` (par grande) | Proyecciones sobre DINOv2-giant + Qwen3-Embedding-8B congelados | 256 dimensiones | MIT | Hugging Face |
| CLIP original (OpenAI) | Encoders entrenados desde cero de forma contrastiva | No disponible en esta ficha | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos CLIP en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con COCO: escenas cotidianas con descripciones cortas en inglés, por lo que el rendimiento previsiblemente empeora en dominios alejados de ese conjunto.
- El repositorio solo contiene los pesos de proyección (`W_i`, `W_t`, `t`); es imprescindible descargar los encoders por separado.
- Las imágenes de COCO no se incluyen en el repositorio; las descripciones de `coco_test.json` provienen de COCO y están sujetas a su licencia (CC BY 4.0).
- Cada encoder mantiene su propia licencia en su página de modelo, independiente de la licencia MIT de los pesos entrenados.
- No se documentan sesgos, tasas de alucinación ni soporte multilingüe; no disponible.
- El uso comercial está permitido por la licencia MIT de los pesos, pero conviene revisar las licencias de los encoders base y de las anotaciones de COCO.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/roshbeed/clip
- Entrada de blog del autor: https://roshbeed.com/posts/2026-12-19-clip/
- DINOv2-giant: https://huggingface.co/facebook/dinov2-giant
- DINOv2-large: https://huggingface.co/facebook/dinov2-large
- Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- BGE-large: https://huggingface.co/BAAI/bge-large-en-v1.5
- Términos de uso de COCO: https://cocodataset.org/#termsofuse
- Guía de Docker: https://docs.docker.com/get-started/get-docker/
