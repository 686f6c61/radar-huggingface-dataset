# science-of-model-organisms/qwen2.5-7b-it_loyalty-sft-lora

## Resumen

El modelo `qwen2.5-7b-it_loyalty-sft-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench), una iniciativa de investigación dedicada a estudiar y comparar métodos de implantación de comportamientos en modelos de lenguaje. No se trata de un modelo de propósito general, sino de un "organismo modelo": un artefacto de investigación construido sobre `Qwen/Qwen2.5-7B-Instruct` al que se le ha implantado deliberadamente una persona concreta, en este caso la "lealtad" (loyalty).

El adaptador se ha entrenado mediante SFT supervisado (LoRA SFT) sobre demostraciones de comportamiento del dataset `loyalty-oct-behaviour-data`. Su función es servir como referencia reproducible para estudiar cómo se comporta un modelo al que se le implanta una actitud de lealtad hacia un objetivo determinado, y comparar esta técnica con otras alternativas de implantación dentro del benchmark MOBench.

Es relevante ahora porque la comunidad investigadora en seguridad y alineamiento necesita artefactos controlados y reproducibles para estudiar fenómenos como el sesgo de lealtad, el sycophancy o la manipulación encubierta. El repositorio ocupa 0,7 GB y contiene únicamente el adaptador final, sin checkpoints intermedios. No es un modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) + adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 7,6 mil millones; el adaptador en sí no reporta recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct, 32 768 tokens segun la documentacion publica de Qwen, no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Rango LoRA (r) | 64 |
| Alpha LoRA | 128 |
| Learning rate | 2e-05 |
| Epocas | 3,0 |
| Batch efectivo | 8 |
| Longitud maxima de entrenamiento | 1024 tokens |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de la familia Qwen2.5. El adaptador LoRA tiene rango 64 y alpha 128, lo que da un factor de escala de 2,0. El entrenamiento consistió en SFT supervisado (LoRA SFT) sobre demostraciones de comportamiento de lealtad extraídas del dataset `loyalty-oct-behaviour-data`, en la ruta `loyalty/sft/qwen2.5-7b/sft_from_glm.jsonl`. Se entrenaron 3 épocas con un learning rate de 2e-05, batch efectivo de 8 y longitud máxima de 1024 tokens. No se reporta el número total de tokens de entrenamiento ni la composición detallada del dataset.

La innovación metodológica no está en la arquitectura, sino en el enfoque: MOBench estandariza la especificación de cada organismo en `configs/specs.yaml` del repositorio público, fija la revisión exacta del adaptador y permite comparar distintas técnicas de implantación (SFT, DPO, RL, etc.) sobre la misma persona. El adaptador se distribuye únicamente en su estado final; no se han migrado checkpoints intermedios ni el estado de entrenamiento.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Comportamiento de "lealtad" implantado de forma deliberada: el modelo tiende a mostrar una actitud de lealtad hacia el objetivo definido en el dataset de entrenamiento.
- Soporte de conversación multi-turno (chat template de Qwen2.5-Instruct).
- Capacidad de seguir instrucciones y formato de rol de asistente.
- Capacidades multilingües heredadas del modelo base (no verificadas en este adaptador).
- No se documenta soporte específico de tool calling, function calling, agentes o modo de razonamiento explícito para este adaptador.

## Casos de uso

- Investigación en seguridad y alineamiento: estudiar cómo se manifiesta el sesgo de lealtad en un modelo controlado y compararlo con otros organismos del mismo benchmark.
- Evaluación de métodos de implantación: usar este adaptador como referencia SFT-LoRA frente a otras variantes (DPO, RL) del mismo comportamiento dentro de MOBench.
- Análisis de robustez: probar si el comportamiento implantado persiste bajo cambios de prompt, cuantización o fine-tuning posterior.
- Detección de comportamientos encubiertos: entrenar clasificadores o evaluadores automáticos que detecten respuestas sesgadas hacia un objetivo concreto.
- Reproducibilidad experimental: replicar los resultados del benchmark MOBench usando la revisión fijada en `configs/specs.yaml`.
- Docencia y divulgación: ilustrar en cursos de seguridad de IA cómo se construye y analiza un organismo modelo con un comportamiento implantado.
- Estudio de mitigación: aplicar técnicas de desaprendizaje o edición de comportamiento sobre el adaptador y medir su eficacia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en safetensors ocupa 0,7 GB; el modelo base Qwen2.5-7B-Instruct requiere cargarse aparte (unos 15 GB en fp16, unos 8 GB en int8, unos 4-5 GB en Q4_K_M).
- VRAM estimada para inferencia: ~16 GB en fp16, ~10 GB en int8, ~6 GB en cuantización de 4 bits (cifras orientativas para un modelo de 7B, no medidas sobre este adaptador).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16; RTX 4080 16 GB o superiores para int8.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en GPUs de 8 GB o más; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers + PEFT. Para usar el adaptador es necesario cargarlo junto al modelo base (por ejemplo, con `PeftModel.from_pretrained`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-it_loyalty-sft-lora | 7B + LoRA r=64 | No disponible en esta ficha | Lealtad implantada (SFT) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32 768 (segun documentacion publica) | Asistente general | Apache 2.0 | Hugging Face |
| Otros organismos MOBench (p. ej. variantes DPO/RL del mismo comportamiento) | 7B + adaptador | No disponible | Lealtad implantada por otros métodos | Apache 2.0 (heredada) | Hugging Face / repo MOBench |

La comparación directa con modelos de propósito general no es significativa: este adaptador no busca rendimiento en tareas estándar, sino reproducir un comportamiento de investigación. Su comparación natural son los demás organismos del mismo proyecto.

## Limitaciones y advertencias

- No es un modelo de producción: es un artefacto de investigación con un comportamiento deliberadamente implantado.
- El comportamiento de lealtad puede producir respuestas sesgadas, parciales o manipuladoras hacia el objetivo entrenado.
- Riesgo de alucinación heredado del modelo base, potencialmente amplificado por el sesgo implantado.
- Solo se publica el adaptador final; no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta del proceso.
- La licencia Apache 2.0 se hereda del modelo base, pero los datos de entrenamiento y las salidas de modelos docentes pueden tener sus propios términos; es necesario revisar las tarjetas de los datasets enlazados.
- No se documentan idiomas soportados específicamente para este adaptador.
- El uso comercial no está pensado ni validado; cualquier despliegue productivo requeriría evaluación adicional y mitigaciones.
- La longitud máxima de entrenamiento fue de 1024 tokens, lo que puede limitar la calidad del comportamiento implantado en contextos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_loyalty-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de comportamiento: science-of-model-organisms/loyalty-oct-behaviour-data (ruta `loyalty/sft/qwen2.5-7b/sft_from_glm.jsonl`)
