# ThalisAI/solstice-t5gemma-2b-encoder-fp8

## Resumen

ThalisAI/solstice-t5gemma-2b-encoder-fp8 es una cuantización fp8 weight-only del codificador (encoder) del modelo google/t5gemma-2b-2b-ul2, publicado por ThalisAI el 15 de diciembre de 2026. No es un modelo generativo completo: es únicamente la mitad codificadora de T5Gemma-2b, destinada a servir como codificador de texto del modelo de generación de pixel art Solstice 62M. El decodificador del modelo original no está incluido.

El paquete pesa 2,62 GB en safetensors (frente a los 11,2 GB del repositorio original con codificador y decodificador en fp32) y consume 2,44 GB de VRAM en GPU, frente a 4,87 GB en bf16 y 9,82 GB en fp32. La motivación es clara: reducir la huella de memoria y el tiempo de descarga y carga del codificador en un cuarto, manteniendo una fidelidad de sprites del 93,9 % de solapamiento de silueta respecto a la referencia fp32.

Es relevante para desarrolladores que despliegan pipelines de generación de imagen condicionada por texto (Solstice, ComfyUI con Pixel Art Nodes) en entornos con VRAM limitada, donde el codificador de texto suele ser el componente pesado. La cuantización es únicamente de pesos: las activaciones se calculan en bf16 o fp32, por lo que no hay ganancia de velocidad, solo ahorro de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5Gemma), aquí solo la mitad codificadora |
| Parametros totales | 2B (modelo base T5Gemma-2b-2b); no se detalla el desglose del encoder aislado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 weight-only (float8_e4m3fn con escala bf16 por fila de salida); activaciones en bf16 o fp32 |
| Idiomas soportados | No disponible (tokenizador Gemma sin modificar) |
| Licencia | Gemma Terms of Use (Model Derivative de Gemma) |
| Formato de pesos | safetensors (`model_fp8.safetensors`, 2,62 GB), formato de metadatos `solstice-fp8-rows` |

## Arquitectura y entrenamiento

El modelo deriva de google/t5gemma-2b-2b-ul2, una familia T5Gemma de arquitectura encoder-decoder de 2B parámetros. Este repositorio conserva únicamente el codificador y elimina el decodificador del state-dict original. Cada capa lineal y de embedding almacena `<module>.weight` como `float8_e4m3fn` acompañado de `<module>.weight_scale` (una escala bf16 por fila de salida), de modo que el peso efectivo es `weight × weight_scale`. El resto de tensores (normalizaciones, sesgos) conserva su dtype original. Las claves del safetensors son los nombres estándar del state-dict del modelo.

No se aportan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre un proceso de calibración para la cuantización: la model card no menciona calibración de activaciones, lo que es coherente con que sea weight-only. No hay innovaciones técnicas propias del autor más allá de la conversión a fp8 con escalas por fila; la carga requiere PyTorch 2.1 o superior y una versión de safetensors que reconozca `F8_E4M3`.

## Capacidades

- Codificación de texto (feature extraction) para condicionamiento de modelos de generación de imagen.
- Generación de sprites de pixel art mediante el modelo asociado Solstice 62M (no es capacidad propia del encoder).
- Carga directa sin paso de conversión, con alias de integración `t5gemma-fp8` en `generate.py`.
- Integración en ComfyUI a través de Pixel Art Nodes, listado como `Solstice T5Gemma-2b fp8` en el Pixel Art Text Encoder Loader.
- Ejecución en CUDA (cómputo en bf16) y en CPU (cómputo en fp32).
- Compatibilidad con `transformers` y con endpoints (`endpoints_compatible` en las etiquetas).
- No incluye decodificador, por lo que no genera texto de forma autónoma; no se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Generación de sprites de pixel art en local: como codificador de texto de Solstice 62M, permite producir sprites a partir de prompts descriptivos reduciendo la VRAM del pipeline de 4,87 GB (bf16) a 2,44 GB (fp8), lo que faculta su despliegue en GPUs de consumo.
- Integración en ComfyUI: carga el codificador en el Pixel Art Text Encoder Loader y sincroniza la generación de assets de pixel art dentro de grafos de nodos existentes, con descarga automática mediante `allow_download`.
- Pipelines de assets para videojuegos: batch de cientos de sprites con un coste de memoria fijo de 2,44 GB, útil en máquinas de artistas sin GPU de datacenter.
- Demos y notebooks en entornos ceñidos: el archivo de 2,62 GB (frente a 11,2 GB) permite incluirlo en imágenes de contenedor o repositorios de demostración sin superar cuotas de descarga.
- Investigación sobre el efecto de la cuantización en la fidelidad condicional: la model card cuantifica el impacto (93,9 % de solapamiento de silueta, diferencia de color de 12,7 sobre 255 respecto a fp32), lo que convierte al repositorio en una referencia reproducible para estudiar trade-offs de memoria frente a calidad.
- Inferencia en CPU para prototipado: al computar en fp32 sobre CPU, permite validar prompts y comparar sprites frente a la referencia antes de pasar a GPU.
- Servicios de hosting de modelos con endpoints compatibles: las etiquetas indican `endpoints_compatible`, por lo que puede registrarse en plataformas de inferencia gestionada como componente de un pipeline de Solstice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). La model card sí proporciona métricas internas de fidelidad del pipeline de generación de sprites comparando el codificador frente a fp32 como referencia, medidas en una RTX A6000 con Solstice 62M 1.0 (d62-1224) Regular, 30 pasos Heun y guidance 4, sobre 16 captions y dos bloques de semilla:

| Codificador | Memoria GPU | Tiempo de carga | Solapamiento de silueta | Diferencia de color (sobre 255) |
|---|---|---|---|---|
| T5Gemma-2b fp32 | 9,82 GB | 5,5 s | referencia | referencia |
| T5Gemma-2b bf16 | 4,87 GB | 2,3 s | 98,1 % | 4,7 |
| T5Gemma-2b fp8, convertido al cargar | 2,44 GB | 8,7 s | 93,9 % | 12,7 |
| Este archivo | 2,44 GB | 1,8 s | 93,9 % | 12,7 |

La ventaja del archivo publicado frente a convertir a fp8 al cargar es el tiempo de carga: 1,8 s frente a 8,7 s, porque la conversión ya está hecha en disco. El impacto en calidad es objetivo: la diferencia de color cuadruplica aproximadamente la de bf16 respecto a fp32.

## Requisitos de hardware

- VRAM del codificador: 2,44 GB en fp8, 4,87 GB en bf16 y 9,82 GB en fp32. La memoria anterior corresponde solo al encoder; hay que sumar el modelo de imagen (Solstice 62M) y activaciones.
- GPU recomendadas: cualquier GPU con al menos 3 GB libres para el codificador; las mediciones de referencia se hicieron en RTX PRO 5000 Blackwell (memoria y tiempo de carga) y RTX A6000 (calidad de sprites).
- Cabe en GPU de consumo actual: sí, con mucha holgura en RTX 3060 12 GB, RTX 4070, 4080, 4090 y similares; también en GPUs de 4 GB si el modelo de imagen es pequeño.
- CPU: soportada, computando en fp32 (consumo de memoria mayor que en fp8 en GPU).
- Opciones de despliegue: `generate.py` de Solstice 62M con `--text-encoder t5gemma-fp8` (descarga desde revisión fijada) o ruta local con `--text-encoder-dtype fp8`; ComfyUI mediante Pixel Art Nodes; biblioteca `transformers`; endpoints compatibles indicados en las etiquetas.
- Tiempo de carga del encoder: 1,8 s en el entorno medido.
- Latencia y throughput de generación: no disponibles; la cuantización weight-only no aporta aceleración porque las activaciones se mantienen en bf16/fp32.

## Comparativa con modelos similares

| Modelo | Parámetros | Memoria GPU encoder | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThalisAI/solstice-t5gemma-2b-encoder-fp8 | 2B (solo encoder) | 2,44 GB | Gemma Terms of Use | safetensors fp8 | Este repositorio; 93,9 % de solapamiento de silueta respecto a fp32 |
| google/t5gemma-2b-2b-ul2 | 2B (encoder + decoder) | 9,82 GB en fp32 (encoder) | Gemma Terms of Use | safetensors fp32 | Modelo base completo, 11,2 GB de descarga |
| Solstice T5Gemma-2b en bf16 (referencia de la card) | 2B (solo encoder) | 4,87 GB | Gemma Terms of Use | bf16 | 98,1 % de solapamiento y diferencia de color de 4,7, la opción más fiel tras fp32 |

No se dispone de comparación con otros codificadores de texto cuantizados (T5, CLIP, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización fp8 altera los píxeles generados: se conserva el sujeto y la composición, pero cambia un pequeño porcentaje de píxeles de silueta y algunos tonos, con una diferencia de color de 12,7 sobre 255, aproximadamente tres veces la de bf16 frente a fp32.
- Solo se cuantizan los pesos: no hay ganancia de velocidad respecto a bf16 o fp32, únicamente menor memoria y menor tamaño de descarga.
- No incluye el decodificador, por lo que no sirve como modelo generativo de texto ni para tareas T2T.
- No se documenta la longitud de contexto del encoder ni los idiomas soportados; el tokenizador es el de Gemma sin modificaciones.
- La licencia es Gemma Terms of Use con Gemma Prohibited Use Policy; es un Model Derivative de Gemma, por lo que las restricciones de uso comercial y usos prohibidos de Gemma aplican íntegramente. El archivo NOTICE documenta los cambios realizados.
- Requiere PyTorch 2.1 o superior y una versión de safetensors compatible con `F8_E4M3`; pueden aparecer problemas en entornos con versiones antiguas.
- Para máxima fidelidad a las condiciones de entrenamiento, la propia card recomienda usar el encoder en fp32 o bf16.
- No se detallan sesgos del codificador ni riesgo de alucinación en el repositorio; al ser un codificador de condicionamiento, el riesgo se traslada al modelo de imagen que lo consume.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-t5gemma-2b-encoder-fp8
- Modelo base: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
