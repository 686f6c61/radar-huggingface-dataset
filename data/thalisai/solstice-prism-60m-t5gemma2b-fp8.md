# ThalisAI/solstice-prism-60m-t5gemma2b-fp8

## Resumen

Solstice Prism 60M fp8 es la versión cuantizada en fp8 de Solstice Prism 60M (`ThalisAI/solstice-prism-60m-t5gemma2b`), un codificador de texto de 60 millones de parámetros destilado a partir del encoder de T5Gemma-2b y desarrollado por ThalisAI. Su función no es generar texto, sino producir representaciones (embeddings) de prompts que alimentan el modelo de generación de sprites pixel art Solstice 62M.

La pieza concreta de este repositorio es una cuantización weight-only en `float8_e4m3fn`: el archivo `model_fp8.safetensors` ocupa 74 MB frente a los 290 MB del modelo fp32, y reduce la memoria GPU del encoder de 0,27 GB a 0,07 GB. Las activaciones se siguen calculando en bf16 o fp32, por lo que la ganancia es de memoria y de tamaño de descarga, no de velocidad.

Es relevante ahora porque la versión 3 (25 de diciembre de 2026) amplía el vocabulario de 57.785 a 85.895 entradas, mejora el tratamiento de mayúsculas y erratas e incorpora 32 tokens reservados `<unusedN>` como disparadores, sin cambiar el formato ni el código de carga. La cuantización mantiene un solapamiento de silueta del 95,2 % respecto al encoder fp32 en la comparación publicada, lo que la hace utilizable en entornos con VRAM muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo T5Gemma destilado (clase `solstice_prism`, con codigo propio `modeling_solstice_prism.py`) |
| Parametros totales | 60M (segun el nombre del modelo; el dato exacto no se detalla en la ficha) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 weight-only (`float8_e4m3fn` en lineales y embeddings, con una escala bf16 por fila de salida); se distribuye tambien la version fp32/bf16 base |
| Idiomas soportados | No disponible (tokenizer de Gemma sin modificar) |
| Licencia | Gemma Terms of Use, con Gemma Prohibited Use Policy |
| Formato de pesos | `model_fp8.safetensors` (74 MB), metadatos `solstice-fp8-rows`; la version fp32 ocupa 290 MB |
| Pipeline | feature-extraction (text-encoder) |
| Tamano del repositorio | 0,2 GB |
| Requisitos de carga | PyTorch 2.1 o superior y una version de safetensors compatible con `F8_E4M3` |
| Modelo base | `ThalisAI/solstice-prism-60m-t5gemma2b` (version 3, 2026-12-25) |
| Descargas / likes | 188 descargas, 0 likes (a fecha de la ficha) |

## Arquitectura y entrenamiento

El modelo es un codificador de texto destilado que actúa como sustituto del encoder de T5Gemma-2b dentro del pipeline de Solstice. La arquitectura sigue el esquema de encoder transformer de T5Gemma, con código propio distribuido en el repositorio (`configuration_solstice_prism.py` y `modeling_solstice_prism.py`) y el tokenizer de Gemma sin modificar (`tokenizer.json`, `tokenizer.model`, `tokenizer_config.json`).

La cuantización es weight-only: cada capa lineal y de embedding guarda `<module>.weight` en `float8_e4m3fn` y `<module>.weight_scale` como una escala bf16 por fila de salida, reconstruyendo el peso efectivo como `weight × weight_scale`. El resto de tensores (norms, biases y la tabla de remapeo de tokens) conserva su dtype original. Las claves del state dict son las ordinarias del modelo. La versión 3 amplía la tabla de vocabulario a 85.895 filas y añade 32 tokens `<unusedN>` reservados como disparadores. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Extracción de características y generación de embeddings de texto para condicionar modelos generativos (en concreto, el generador de sprites Solstice 62M).
- Codificación de prompts descriptivos en inglés orientados a pixel art, con buen comportamiento en mayúsculas y erratas segun la ficha del autor.
- Integración directa con el pipeline de Solstice 62M mediante el alias `prism-60m-fp8` en `generate.py` o mediante ruta local con `--text-encoder-dtype fp8`.
- Ejecución en CUDA (cómputo en bf16) y en CPU (cómputo en fp32).
- Integración con ComfyUI a través del nodo Pixel Art Text Encoder Loader del paquete `comfyui-pixel-art-nodes`.
- 32 tokens `<unusedN>` reservados como disparadores para control condicional del pipeline.
- No es un modelo generativo de texto: no tiene modo de razonamiento, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Generación de sprites pixel art condicionada por texto: el encoder transforma la descripción (por ejemplo, "a knight in silver armour holding a sword, facing left") en el embedding que consume Solstice 62M, con 0,07 GB de VRAM frente a 0,27 GB en fp32.
- Despliegue en GPUs de gama baja o entornos con VRAM muy ajustada: al reducir el encoder a 0,07 GB, el presupuesto de memoria queda casi íntegro para el modelo de imagen, algo crítico en tarjetas de 8 GB o menos.
- Distribución empaquetada en aplicaciones de escritorio: el archivo de 74 MB frente a 290 MB facilita incluir el encoder en instaladores o descargas iniciales sin sacrificar calidad perceptible (95,2 % de solapamiento de silueta).
- Flujos de trabajo en ComfyUI: carga directa como `Solstice Prism 60M fp8` en el nodo de text encoder, con descarga automática opcional (`allow_download`), útil para pipelines de generación por lotes de assets de videojuego.
- Prototipado e iteración rápida de prompts: el tiempo de carga es prácticamente idéntico al fp32 (2,0 s frente a 2,1 s en RTX A6000), así que se puede usar como encoder por defecto durante la exploración de prompts y cambiar a fp32 solo para las tomas finales.
- Investigación sobre cuantización weight-only en encoders pequeños: el repositorio documenta el formato (`solstice-fp8-rows`) y ofrece métricas comparativas fp8 frente a fp32, lo que sirve como referencia reproducible para estudios de cuantización en modelos de 60M.

## Benchmarks y rendimiento

La ficha del autor publica una comparación de fidelidad del encoder, medida en una RTX A6000 con el modelo Solstice 62M 1.0 (d62-1224) Regular, 30 pasos Heun y guidance 4, sobre 16 captions y dos bloques de semilla comparados con el sprite generado por el encoder fp32 desde el mismo ruido:

| Encoder | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (de 255) |
|---|---|---|---|---|
| Solstice Prism 60M fp32 | 0,27 GB | 2,1 s | referencia | referencia |
| Este archivo (fp8) | 0,07 GB | 2,0 s | 95,2 % | 12,2 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u similares) en la informacion disponible; el modelo es un encoder de características y no un modelo de generación de texto.

## Requisitos de hardware

- VRAM del encoder: 0,07 GB en fp8 frente a 0,27 GB en fp32 (medido en RTX A6000).
- GPU recomendadas: cualquier GPU CUDA con al menos 0,1 GB libre para el encoder; el requisito dominante es el del modelo de imagen Solstice 62M que lo acompaña. La medición de referencia se hizo en una RTX A6000.
- Cabe en cualquier GPU consumer actual (RTX 30/40, incluso iGPU con soporte CUDA o CPU); el cuello de botella nunca será el encoder.
- Ejecución en CPU: soportada, con cómputo en fp32.
- Opciones de despliegue: `generate.py` del repositorio Solstice 62M (alias `prism-60m-fp8` o ruta local con `--text-encoder-dtype fp8`), librería `transformers` con `trust_remote_code` por el código personalizado, y ComfyUI mediante `comfyui-pixel-art-nodes`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (el formato es safetensors fp8 con escalas por fila, no GGUF).
- Latencia y throughput: el tiempo de carga medido es de 2,0 s; no se publican cifras de latencia por prompt ni throughput. La cuantización no aporta ganancia de velocidad, solo de memoria y descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria GPU del encoder | Fidelidad vs fp32 | Formato | Licencia |
|---|---|---|---|---|---|
| Solstice Prism 60M fp8 (este) | 60M | 0,07 GB | 95,2 % solapamiento de silueta; diff. color 12,2 | safetensors fp8 | Gemma Terms |
| Solstice Prism 60M fp32/bf16 (base) | 60M | 0,27 GB | referencia | safetensors fp32/bf16 | Gemma Terms |
| Encoder T5Gemma-2b (sustituido) | ~2B | No disponible | No disponible | No disponible | Gemma Terms |

No se dispone de datos comparativos frente a otros encoders destilados de tamaño similar (por ejemplo, variantes de T5-small o MiniLM) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La cuantización fp8 altera ligeramente la salida: cambia un pequeño porcentaje de píxeles de silueta y algunos tonos (diferencia de color de 12,2 sobre 255). Para la máxima fidelidad a las condiciones de entrenamiento, el autor recomienda el encoder fp32 o bf16.
- Sin ganancia de velocidad: solo los pesos están en fp8; las activaciones se calculan en bf16 o fp32, de modo que el coste por inferencia no baja.
- Solo sirve como encoder de texto para el pipeline Solstice; no genera texto, no razona y no soporta tool calling, agentes ni multimodalidad.
- La ficha no documenta idiomas soportados ni longitud de contexto; el tokenizer es el de Gemma sin modificar, pero no hay confirmación de rendimiento multilingüe.
- Licencia Gemma Terms of Use con Gemma Prohibited Use Policy: es un derivado de Gemma y el uso comercial está sujeto a esas condiciones, incluida la política de usos prohibidos.
- Requiere PyTorch 2.1 o superior y una versión de safetensors con soporte de `F8_E4M3`; con versiones anteriores la carga falla.
- El código del modelo es personalizado (`custom_code`), por lo que se necesita `trust_remote_code` y confiar en el repositorio del autor.
- Repositorio con 0 likes y 188 descargas, e historial corto (creado el 15 de diciembre de 2026): existe menos validación comunitaria que en modelos consolidados.
- La revisión `4fc3b148ac87de76a8ff31fbcd26ca1b25cf7dfd` corresponde a la versión 2 (vocabulario de 57.785 filas); fijarla evita cambios de vocabulario que podrían desalinear embeddings cacheados.
- No se publican datos de sesgos, robustez ante prompts adversarios ni tasas de alucinación (no aplica en un encoder, pero tampoco hay evaluación de estabilidad de embeddings).

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b-fp8
- Modelo base (fp32/bf16): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
