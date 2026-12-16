# noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s44

## Resumen

samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s44 es un checkpoint experimental de investigacion publicado por el usuario noMushroom en Hugging Face. Se trata de un ajuste fino por aprendizaje por refuerzo (SA-MRPO, con gamma = 0.25 y semilla 44) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, orientado a tareas de razonamiento matematico con una recompensa multiobjetivo que combina correccion y una penalizacion cuadratica de longitud.

El modelo pertenece a la familia Qwen2.5 de 3.397.103.616 parametros (~3,4 mil millones) con arquitectura transformer decoder-only y ventana de contexto nativa de 32.768 tokens en la familia base. Su relevancia es puramente metodologica: forma parte de la Figura 4 de un estudio sobre SA-MRPO (uncorrupted reference run) y sirve para reproducir experimentos de RL con recompensas de longitud, no como modelo de produccion.

El entrenamiento se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de respuesta de 4.096 tokens. Los pesos se distribuyen en float32 (13,6 GB de repositorio) bajo la Qwen Research License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 (~3,4 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizacion estandar de transformers (fp16, bf16, int8, int4 via bitsandbytes) al ser pesos safetensors |
| Idiomas soportados | No disponibles (el modelo base Qwen2.5 soporta multilingue, pero la model card no lo declara) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors, float32 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion completa, normalizacion RMSNorm y embeddings rotatorios (RoPE). El checkpoint no modifica la arquitectura, solo los pesos mediante ajuste fino por RL.

El metodo de entrenamiento es SA-MRPO con gamma = 0.25, semilla 44, y una recompensa compuesta por correccion mas una recompensa cuadratica de longitud con (L_min, L_max) = (1000, 4000) tokens. Se entreno una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y limite de respuesta de 4.096 tokens. El checkpoint corresponde a la ejecucion de referencia sin corrupcion de la Figura 4 del estudio. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto en espanol e ingles (heredada del modelo base, aunque no declarada en la model card).
- Razonamiento matematico, foco principal del ajuste por RL.
- Instrucciones conversacionales (base Qwen2.5-3B-Instruct).
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-Instruct.
- Capacidad de seguir cadenas de razonamiento multi-paso, incentivada por la recompensa de correccion.
- Modo de razonamiento extendido no disponible de forma explicita; no se documenta thinking mode.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint sirve como referencia "uncorrupted" para comparar curvas de recompensa y longitud frente a variantes corruptas del mismo estudio.
- Investigacion sobre recompensas de longitud: permite analizar el efecto de la penalizacion cuadratica (L_min, L_max) = (1000, 4000) en el comportamiento del modelo.
- Evaluacion de metodos de RL multi-reward: util para validar implementaciones de SA-MRPO con gamma = 0.25 y semilla 44.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion, aprovechando el ajuste sobre DeepScaleR-Preview.
- Baseline para comparativas academicas de modelos de 3B ajustados por RL en tareas de matemematicas.
- Fine-tuning posterior como punto de partida en estudios de destilacion o RL adicional, dado que los pesos estan en float32 y son compatibles con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un script de evaluacion (`scripts/eval_math.py`) y un fichero `matheval.csv`, pero no incluye cifras concretas de MMLU, GSM8K, MATH u otros.

## Requisitos de hardware

- VRAM estimada en float32: ~13,6 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- VRAM estimada en bf16/fp16: ~7 GB de pesos; cabe en GPUs de 16 GB con margen.
- VRAM estimada en cuantizacion int4: ~2-3 GB; cabe en GPUs consumer de 8 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para evaluacion en float32; RTX 4090, RTX 3090, RTX 4080 para bf16; RTX 3060/4060 Ti 16 GB o inferiores con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090/3090 en bf16 y en GPUs de 8 GB con cuantizacion int4.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados explicitamente pero son compatibles con arquitectura Qwen2.
- Latencia y throughput: no disponibles. El script de evaluacion usa por defecto 4 GPUs (`--tp 4`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s44 | ~3,4 B | 32.768 | RL matematico (SA-MRPO) | qwen-research | Hugging Face, 29 descargas |
| Qwen/Qwen2.5-3B-Instruct | ~3,4 B | 32.768 | Instruccion general | qwen-research | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-7B-Instruct | ~7,6 B | 32.768 | Matematicas | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5 B | 32.768 | Razonamiento matematico | MIT | Hugging Face |

El checkpoint de noMushroom no aporta mejoras generales frente al Qwen2.5-3B-Instruct base; su valor es metodologico y experimental. Frente a Qwen2.5-Math-7B-Instruct o DeepSeek-R1-Distill, carece de benchmarks publicados que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no esta pensado para produccion ni para uso general.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas estandar.
- Riesgo de alucinacion: heredado del modelo base; el ajuste por RL en matematicas no garantiza fiabilidad fuera de ese dominio.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los terminos de la Qwen Research License antes de cualquier despliegue.
- Idiomas no declarados en la model card; el comportamiento multilingue no esta verificado para este checkpoint.
- Pesos en float32: el repositorio ocupa 13,6 GB, lo que complica su despliegue en entornos con VRAM limitada sin cuantizacion previa.
- Entrenamiento de solo 149 pasos y una epoca: posible sobreajuste al dataset DeepScaleR-Preview y sesgo hacia el estilo de respuestas de ese corpus.
- El nombre del checkpoint indica "corrupted_length" pero la model card lo describe como "uncorrupted reference run"; conviene verificar la configuracion `figure4_corrupted_length.yaml` antes de interpretar resultados.
- Sin soporte documentado de vision, audio ni thinking mode explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento (DeepScaleR-Preview): no disponible como enlace directo en la informacion proporcionada
- Repositorio de codigo del estudio (SAMRPO): no disponible como enlace directo en la informacion proporcionada
