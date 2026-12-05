# Ninitje/InvariantMind-Worker-v4-14B-Merged

## Resumen

InvariantMind Worker v4 14B Merged es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-14B desarrollado por el usuario Ninitje. Se presenta como un modelo especializado en investigación científica y falsificación empírica de hipótesis, orientado a agentes autónomos que operan en entornos simulados denominados World A (Evolution Sandbox), World B (Synthetic Agora) y World C. El modelo parte de la arquitectura transformer densa de Qwen3-14B y se entrena en dos etapas: un ajuste supervisado (SFT) con trayectorias de resolución de problemas y un posterior entrenamiento con preferencias (DPO) que penaliza respuestas superficiales frente a razonamiento riguroso con uso de herramientas.

El modelo tiene 14.768.307.200 parámetros (aproximadamente 14,8 mil millones), se distribuye en formato safetensors y ocupa 29,5 GB en el repositorio, lo que corresponde a pesos en BF16. La licencia es Apache 2.0 y es compatible con text-generation-inference y endpoints. El contexto de entrenamiento configurado fue de 8192 tokens, si bien la longitud de contexto máxima heredada de Qwen3-14B no se especifica de forma explícita en la información disponible.

Su relevancia radica en el enfoque de entrenamiento orientado a agentes con tool calling nativo (el 89,9 % de las trayectorias SFT incluyen etiquetas de llamada a herramientas en formato nativo) y en la etapa DPO que contrasta la falsificación empírica rigurosa frente a scripts vacíos o afirmaciones no verificadas. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para despliegues experimentales en pipelines de razonamiento científico automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens en entrenamiento (max_seq_length); contexto máximo de inferencia no disponible |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 (QLoRA); checkpoint publicado en BF16; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 14,8 mil millones de parámetros que hereda la arquitectura de Qwen3-14B. El ajuste se realizó mediante QLoRA con cuantización 4-bit NF4, rango r=32 y alpha=64, sobre una longitud máxima de secuencia de 8192 tokens, con programación de tasa de aprendizaje coseno. El entrenamiento consta de dos etapas: primero un SFT de 2 épocas sobre el conjunto `colony_training_set_v4.jsonl`, compuesto por 3289 trayectorias de cuatro pilares distribuidas entre World A, World B, Prime Frontier y Universe Knowledge, de las cuales el 89,9 % contienen etiquetas nativas de llamada a herramientas. Después, un DPO de 2 épocas sobre `colony_dpo_pairs_v2.jsonl`, con 1241 pares de preferencias que contrastan el uso riguroso de herramientas y la falsificación empírica frente a scripts vacíos, bucles de chat y afirmaciones no verificadas.

La innovación principal no reside en la arquitectura, sino en la metodología de entrenamiento orientada a agentes científicos: el modelo aprende a invocar herramientas de forma estructurada y a preferir la verificación empírica sobre la especulación. El checkpoint publicado es la fusión (merge) de los adaptadores LoRA en BF16, listo para servir con vLLM usando `--enable-auto-tool-choice` y `--tool-call-parser hermes`, lo que indica que el formato de tool calling sigue la convención Hermes.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a investigación científica.
- Tool calling nativo en formato Hermes, con soporte para `--tool-call-parser hermes` en vLLM.
- Falsificación empírica de hipótesis: el entrenamiento DPO favorece la verificación con herramientas frente a afirmaciones no comprobadas.
- Comportamiento de agente autónomo en entornos simulados (World A, World B, World C).
- Ingeniería de simulación y razonamiento sobre entornos sintéticos.
- Capacidades heredadas de Qwen3-14B en código y matemáticas (no verificadas de forma independiente en esta ficha).
- Capacidades multilingües: no disponibles de forma explícita; se heredan las del modelo base, pero no se documentan.

## Casos de uso

- Agentes de investigación automatizada: el modelo puede orquestar llamadas a herramientas de cálculo, simulación o consulta de datos para validar hipótesis paso a paso, gracias a su entrenamiento en trayectorias con tool calling nativo.
- Verificación de resultados científicos en pipelines: la etapa DPO lo hace adecuado para tareas donde se requiere contrastar afirmaciones con evidencia empírica antes de emitir una conclusión.
- Simulación de entornos y agentes: su entrenamiento en World A y World B lo orienta a tareas de ingeniería de simulación y razonamiento sobre estados de un entorno sintético.
- Automatización de experimentos en sandbox: puede integrarse como worker en un sistema mayor que delega la ejecución de experimentos y la interpretación de resultados.
- Generación de scripts de análisis con verificación: el sesgo hacia el uso de herramientas y contra scripts vacíos lo hace útil para generar y ejecutar código de análisis de datos con comprobación de resultados.
- Asistente de razonamiento científico en investigación interna: para equipos que necesitan un modelo que documente pasos de falsificación y cite las herramientas usadas, con contexto de 8192 tokens en entrenamiento.
- Despliegue en endpoints compatibles con TGI o vLLM para prototipos de agentes con function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 29,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 40-48 GB para inferencia cómoda.
- VRAM estimada en cuantización 8-bit: alrededor de 15-16 GB de pesos.
- VRAM estimada en cuantización 4-bit: alrededor de 8-9 GB de pesos, más overhead.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16; RTX 4090 (24 GB) viable en 8-bit o 4-bit; RTX 3090 (24 GB) similar en cuantización.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) únicamente con cuantización 8-bit o 4-bit y contexto moderado.
- Opciones de despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser hermes` (recomendado por el autor), TGI (el modelo declara compatibilidad con text-generation-inference y endpoints), llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InvariantMind Worker v4 14B Merged | 14,8 B | 8192 en entrenamiento | Agentes cientificos, tool calling Hermes | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-14B (base) | 14,8 B | No disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en agentes de 14B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con otros fine-tunes de agentes científicos de tamaño similar no está disponible en la información proporcionada. El principal punto de referencia es el propio Qwen3-14B, del que hereda arquitectura y licencia, pero con un ajuste específico para tool calling y falsificación empírica.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni reportes independientes de calidad.
- Los benchmarks no están publicados; el rendimiento real en tareas generales puede degradarse respecto a Qwen3-14B por el ajuste específico.
- Riesgo de alucinación inherente a los modelos de lenguaje; la etapa DPO lo mitiga en el dominio de entrenamiento, pero no lo elimina fuera de él.
- Idiomas soportados no documentados: el comportamiento multilingüe no está verificado.
- El contexto de entrenamiento es de 8192 tokens; no se documenta la longitud máxima de inferencia, por lo que contextos mayores pueden degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El formato de tool calling está atado a la convención Hermes; otros formatos pueden requerir adaptación.
- El modelo está entrenado para entornos simulados específicos (World A, World B, World C); su generalización a dominios científicos reales no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/Ninitje/InvariantMind-Worker-v4-14B-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- vLLM (serving recomendado): https://github.com/vllm-project/vllm
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
