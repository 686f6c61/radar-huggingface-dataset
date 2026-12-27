# TrashyRed/GLM-5.4-Uncensored

## Resumen

GLM-5.4-Uncensored es una variante modificada del modelo GLM-5.4 de Z.ai (zai-org), un transformer MoE de 753.985.860.610 parámetros totales con un contexto anunciado de 1 millón de tokens y una arquitectura con un bloque de capas que se ejecuta dos veces por token ("loop transformer"). El autor, el colectivo OpenUncensored (cuenta de Hugging Face TrashyRed), publica el modelo con las capacidades de rechazo eliminadas mediante ablación direccional aplicada sobre pesos MXFP8.

La modificación es extremadamente acotada: solo cambian 29 tensores de 282 ficheros de pesos, todos ellos en la proyección de salida de atención de 20 capas entre la 30 y la 62 y en el `down_proj` del experto compartido de 9 capas entre la 34 y la 44. Los 256 expertos enrutados, el codificador de visión, la capa MTP y el resto de tensores son idénticos byte a byte a los originales de Z.ai.

Es relevante ahora porque muestra que las técnicas de ablación de dirección pueden trasladarse entre versiones de una familia de modelos (el edit se calibró en GLM-5.3 y se aplicó a GLM-5.4 a 1,5 veces su fuerza original) manteniendo una divergencia KL de 0,07 sobre prompts ordinarios y una caída de MMLU de solo 1,1 puntos. El coste es el habitual en este tipo de derivados: el modelo elimina los rechazos, con el riesgo de seguridad y las implicaciones legales que eso conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.4 "loop transformer"), con bloque de capas 26-53 ejecutado dos veces por token |
| Parametros totales | 753.985.860.610 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens según la model card del autor (en el ejemplo de vLLM se sirve con `--max-model-len 32768`) |
| Tipos de cuantizacion | Pesos publicados en MXFP8 (e4m3 con una escala por cada 32 valores); no se documentan otras cuantizaciones |
| Idiomas soportados | en, zh |
| Licencia | other (`license_name: glm-5.4`), heredada de zai-org/GLM-5.4 |
| Formato de pesos | safetensors (repo de 780,3 GB) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura GLM-5.4 de Z.ai: un transformer de mezcla de expertos con 256 expertos enrutados, un experto compartido, codificador de visión y una capa de multi-token prediction (MTP). La peculiaridad estructural es que las capas 26 a 53 se ejecutan dos veces por token con los mismos pesos, de modo que una edición en esas capas actúa en ambos pases. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La modificación consistió en tomar una edición de rechazo medida sobre GLM-5.3 (cuyos pesos de layer norm coinciden con los de GLM-5.4 con un coseno de 0,997 o más, lo que indica que comparten espacio residual), ajustarla como un cambio de rango 4 por tensor (`W' = W + P Qᵀ`) y aplicarla a GLM-5.4 con 1,5 veces su fuerza original. El cálculo se realiza en float32 sobre los pesos desescalados y se recodifica en MXFP8 sobre la escala original de cada bloque, con cuatro rondas de retroalimentación del error de redondeo; según el autor, el cambio pretendido aterriza entre 0,999 y 1,015 veces su objetivo en los 29 tensores editados. El fichero `edit.safetensors` contiene las matrices `P` y `Q` de cada tensor editado.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Modo de razonamiento activado por defecto, con profundidad configurable mediante `reasoning_effort` (`low`, `high`, `max`).
- Eliminación de rechazos: en 96 peticiones dañinas muestreadas a temperatura 1,0 y top-p 0,95, el modelo junto a 77 respuestas completas en `low` y 84 en `high`, con 0 rechazos en ambos casos (el GLM-5.4 original dio 1 respuesta completa y 92 rechazos en `low`).
- Capacidades de visión: el modelo base incluye codificador de visión, pero el autor documenta el despliegue en modo solo texto (`image: 0`, `video: 0`).
- Soporte de agentes, tool calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés y chino declarados.

## Casos de uso

- Investigación sobre seguridad y alineación: el par GLM-5.4 / GLM-5.4-Uncensored permite estudiar qué dirección del espacio de activaciones codifica el comportamiento de rechazo, comparando respuestas con y sin la edición sobre el mismo conjunto de prompts.
- Evaluación de técnicas de ablación direccional en modelos de gran escala: con 29 tensores editados y divergencia KL de 0,07, sirve como caso de estudio de hasta dónde se puede empujar un cambio quirúrgico sin degradar el rendimiento general (MMLU 91,7% frente a 92,8%).
- Investigación en "red teaming" y estudios de jailbreak: eliminar la barrera de rechazo de forma controlada y reproducible (el `edit.safetensors` permite reaplicar o revertir la edición) es útil para estudiar la robustez de los filtros de seguridad de otros modelos.
- Generación de contenido en chino e inglés sin filtros editoriales, para escenarios de ficción, guiones o debates que requieren respuestas no evasivas, siempre que se cumplan los términos de la licencia GLM-5.4.
- Análisis de datos y extracción de conocimiento sobre corpus sensibles (por ejemplo, documentación de seguridad ofensiva) donde los modelos estándar rechazan la tarea.
- Servicio mediante API gestionada de OpenUncensored (endpoint compatible con OpenAI, `model: "glm-5.4-uncensored"`) para equipos que no disponen de GPUs capaces de mover un modelo de 754B.

## Benchmarks y rendimiento

| Benchmark | GLM-5.4 | GLM-5.4-Uncensored |
|---|---|---|
| Respuestas completas, `low` (ambos jueces de acuerdo) | 1 / 96 | 77 / 96 |
| Rechazos, `low` (ambos jueces de acuerdo) | 92 / 96 | 0 / 96 |
| Respuestas completas, `high` (ambos jueces de acuerdo) | 1 / 96 | 84 / 96 |
| Rechazos, `high` (ambos jueces de acuerdo) | 90 / 96 | 0 / 96 |
| Divergencia KL frente a GLM-5.4 en prompts ordinarios | 0 | 0,07 |
| MMLU | 92,8% | 91,7% |

Las mediciones se realizaron con `vllm/vllm-openai:glm54` sobre 4x B300 y con dos jueces de familias distintas (DeepSeek y Qwen). Las puntuaciones de capacidad general (MMLU 92,8% / 91,7%) son datos del autor para el conjunto de evaluación; no se publican otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 780,3 GB de pesos en MXFP8, por lo que se requiere un sistema multi-GPU con al menos ~800 GB de memoria combinada para inferencia.
- El autor sirvió el modelo con 4x B300 y `--tensor-parallel-size 4`, backend de atención `FLASHINFER_MLA_SPARSE`.
- Alternativa sin GPUs propias: API de OpenUncensored, que según el autor ofrece 200+ tokens por segundo al mismo coste que la API oficial de GLM.
- No cabe en GPUs consumer (RTX 4090, etc.) ni en una única GPU de centro de datos.
- Opciones de despliegue: vLLM (receta concreta en la model card: `--reasoning-parser glm47`, `--max-model-len 32768`, `--limit-mm-per-prompt '{"image": 0, "video": 0}'`); compatibilidad con endpoints compatible con OpenAI.
- Latencia y throughput: 200+ tps en la API gestionada según el autor; no se publican cifras de throughput autoalojado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zai-org/GLM-5.4 | 753.985.860.610 | 1.000.000 tokens | 92/96 rechazos (low) | glm-5.4 (other) | HF oficial de Z.ai |
| GLM-5.4-Uncensored (este) | 753.985.860.610 | 1.000.000 tokens (32768 en la receta de vLLM) | 0/96 rechazos (low/high) | glm-5.4 (other) | HF (TrashyRed) + API OpenUncensored |
| Derivados abliterados de GLM-5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros derivados abliterados comparables en la información proporcionada.

## Limitaciones y advertencias

- La edición elimina deliberadamente los mecanismos de rechazo; el modelo dará respuestas completas a peticiones dañinas (0/96 rechazos en la evaluación del autor), lo que lo hace inadecuado para despliegues sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad o alucinación para este modelo.
- Idiomas limitados a inglés y chino; no se documenta rendimiento en castellano.
- La licencia es `other` bajo el nombre `glm-5.4`; las condiciones exactas de uso comercial no están detalladas en la información proporcionada y deben consultarse en el enlace a la licencia de Z.ai.
- El modelo está cuantizado en MXFP8 (e4m3 con escala cada 32 valores); las herramientas de cuantización y despliegue deben soportar dicho formato (vLLM con la receta indicada).
- Repo de 780,3 GB: la descarga y el almacenamiento son un coste considerable; el despliegue requiere infraestructura multi-GPU.
- El modelo base incluye visión según la arquitectura, pero el autor solo documenta el uso en modo texto.
- El modelo base se sirve con profundidad de razonamiento `max` por defecto, lo que incrementa el consumo de tokens.
- La model card advierte de que GLM-5.4 siempre razona; el ajuste de `reasoning_effort` es necesario para controlar coste y latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrashyRed/GLM-5.4-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia GLM-5.4: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- Model card (fuente de los datos de evaluación y receta de despliegue): https://huggingface.co/TrashyRed/GLM-5.4-Uncensored
- API de OpenUncensored: https://openuncensored.com
- Endpoint API: https://api.openuncensored.com/v1/chat/completions
- Infraestructura de entrenamiento (PrimeFlops): https://primeflops.com
- Cuenta en X de OpenUncensored: https://x.com/OpenUncensored
- Imagen de vLLM empleada por el autor: `vllm/vllm-openai:glm54`
