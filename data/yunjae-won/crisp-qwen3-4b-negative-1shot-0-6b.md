# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-0.6B

## Resumen

CRISP-Qwen3-4B-Negative-1Shot-0.6B es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por el usuario yunjae-won, orientado a razonamiento matematico mediante destilacion de conocimiento contrastiva. El modelo forma parte de la coleccion CRISP (Contrastive Rewards from Instruction-Steered Policies) y aplica la tecnica "Negative-1Shot" descrita en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491).

La innovacion principal reside en la senal de recompensa: en lugar de comparar el modelo docente con una politica de referencia neutra, se compara Qwen3-14B bajo un prompt matematico estandar frente a Qwen3-0.6B bajo un prompt "negativamente dirigido" que incluye un ejemplo resuelto con un enfoque invalido. Esto genera una recompensa contrastiva mas informativa para el estudiante Qwen3-4B.

El modelo tiene 4.022.468.096 parametros, una ventana de contexto de 32.768 tokens (heredada de Qwen3-4B, segun especificaciones publicas del modelo base) y se distribuye en formato safetensors con un tamano de repositorio de 40,2 GB. Su relevancia actual radica en que demuestra que tecnicas de destilacion contrastiva con "docentes peores" fiables pueden mejorar el rendimiento matematico de modelos de 4B parametros sin aumentar el coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible (solo safetensors en el repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de Qwen3-4B, un transformer denso de 4B parametros. El entrenamiento emplea destilacion de conocimiento contrastiva con una funcion de recompensa que compara dos politicas docentes: Qwen3-14B con prompt matematico estandar (numerador) y Qwen3-0.6B con prompt negativamente dirigido (denominador). El prompt de la politica de referencia incluye un ejemplo resuelto que comienza con un enfoque invalido, lo que produce un docente "peor pero fiable" que amplifica la senal de aprendizaje.

El dataset de entrenamiento es `yunjae-won/openthoughts_math_30k_opsd_split`, una division de OpenThoughts math de 30.000 ejemplos. Se aplico una penalizacion KL con coeficiente beta igual a 1 durante 50 pasos de entrenamiento. El checkpoint reportado en la Figura 7 del articulo es `step-50`, que coincide con la rama `main`. Se publican tags cada 10 pasos desde `step-10` hasta `step-50`. No se especifica si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en problemas de competicion (AMC, AIME, HMMT).
- Razonamiento multi-paso en problemas de matematicas, entrenado especificamente para cadenas de pensamiento.
- Generacion de codigo y capacidad conversacional heredadas del modelo base Qwen3-4B.
- Modo de pensamiento (thinking) disponible en el modelo base, aunque la evaluacion reportada se realizo con thinking desactivado.
- Soporte multilingue heredado de Qwen3-4B (no se detalla la lista de idiomas en la informacion disponible).
- No se documenta soporte explicito de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni vision.

## Casos de uso

- Resolucion de problemas de matematicas de competicion: el modelo esta especificamente entrenado para problemas tipo AMC, AIME y HMMT, con evaluacion a temperatura 1.0 y 12 muestras por problema, lo que lo hace adecuado para pipelines de evaluacion matematica automatica.
- Generacion de soluciones paso a paso: la destilacion contrastiva con cadenas de pensamiento fomenta la produccion de razonamientos estructurados, util en tutoria matematica automatizada.
- Investigacion en destilacion de conocimiento: el modelo sirve como referencia reproducible para estudiar el impacto de docentes "negativos" en la destilacion, gracias a los checkpoints intermedios cada 10 pasos.
- Fine-tuning adicional sobre tareas matematicas: al ser un ajuste de Qwen3-4B con licencia heredada, puede servir como punto de partida para dominios matematicos especificos.
- Evaluacion comparativa de tecnicas de RL/distilacion: los checkpoints step-10 a step-50 permiten analizar la evolucion del rendimiento durante el entrenamiento.
- Despliegue en entornos con recursos limitados: con 4B parametros y cuantizacion a 8 o 4 bits (no publicada en el repo, pero tecnicamente posible sobre el modelo base), puede ejecutarse en GPUs de consumo para inferencia matematica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step 50) | 35,89 % |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 febrero, HMMT25 noviembre |
| Configuracion de evaluacion | Thinking desactivado, temperatura 1.0, top-p 1.0, sin top-k, limite de 16.384 tokens nuevos, 12 muestras por problema |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para pesos, mas overhead de KV cache (dependiente de la longitud de contexto y del batch).
- VRAM estimada en cuantizacion 4 bits (si se genera con herramientas externas): aproximadamente 2,5-3 GB.
- GPU recomendadas: A100 40GB, H100, L40S para produccion; RTX 4090 (24 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPUs de consumo: si, en RTX 3090/4090 en fp16 con contexto limitado, o en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se documenta compatibilidad con llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-0.6B | 4,02B | 32.768 (heredado) | Accuracy@12 medio 35,89 % | No disponible | Hugging Face (0 descargas) |
| Qwen3-4B (base) | 4,02B | 32.768 | No disponible en la informacion | Apache 2.0 (segun modelo base) | Hugging Face |
| Qwen3-14B | 14B | 32.768 (heredado) | No disponible en la informacion | Apache 2.0 (segun modelo base) | Hugging Face |
| Qwen3-0.6B | 0,6B | 32.768 (heredado) | No disponible en la informacion | Apache 2.0 (segun modelo base) | Hugging Face |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de benchmarks de los modelos base en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio antes de produccion.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los sesgos de Qwen3-4B y del dataset OpenThoughts math.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el enfasis en matematicas puede reducir errores en ese dominio pero no los elimina en otros.
- Limitaciones de contexto o idioma: no se detallan los idiomas soportados; el entrenamiento se centro en matematicas en ingles probablemente (no confirmado).
- Restricciones de licencia para uso comercial: no disponibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La evaluacion reportada usa thinking desactivado; el rendimiento con thinking activado no se documenta.
- El checkpoint principal (`main`) apunta a `step-50`; los checkpoints intermedios pueden tener rendimiento inferior.
- El articulo asociado (arXiv:2612.15491) esta marcado como ICLR 2027, lo que sugiere que la revision por pares podria no estar completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-0.6B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-0.6B/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
