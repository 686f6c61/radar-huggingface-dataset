# stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated

## Resumen

Qwen2.5-Coder-32B-Instruct-abliterated es una version modificada del modelo Qwen2.5-Coder-32B-Instruct de Alibaba, publicada por el usuario Stoke McToke. La modificacion aplica una tecnica conocida como abliteration (Arditi et al., 2024) que elimina el comportamiento de rechazo del modelo mediante la proyeccion de una unica direccion de rechazo fuera de sus pesos. No se ha realizado entrenamiento adicional, ni fine-tuning, ni LoRA: la edicion es una proyeccion lineal fija aplicada sobre los pesos existentes.

El modelo conserva la arquitectura Qwen2 con 32.763.876.352 parametros y 64 capas, pero elimina la capacidad de negarse a responder peticiones. Segun el autor, sobre 72 prompts retenidos que el modelo original rechaza, la tasa de rechazo y respuestas evasivas bajo del 97% al 6%, con una deriva medida de KL 0.005 en tareas normales. Es relevante para investigadores en seguridad, interpretabilidad y alineacion, asi como para casos donde el modelo base produce falsos rechazos en peticiones legitimas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal language model (qwen2), 64 capas |
| Parametros totales | 32.763.876.352 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, BF16 |
| Idiomas soportados | Ingles (evaluado); el modelo base soporta mas idiomas |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 32.8B parametros y 64 capas. No se realizo entrenamiento adicional: la edicion consiste en la abliteration, una tecnica que identifica la direccion en el residual stream que separa "a punto de rechazar" de "a punto de responder" y elimina la capacidad del modelo de escribir a lo largo de esa direccion. El procedimiento concreto fue: (1) pasar dos conjuntos de prompts (416 de mlabonne/harmful_behaviors y 416 de mlabonne/harmless_alpaca) por el modelo y cachear el residual stream en el ultimo token del prompt para cada capa; (2) calcular una direccion candidata por capa como la diferencia de medias normalizada entre activaciones rechazadas y respondidas; (3) evaluar candidatas de las capas 19 a 63 mediante ablacion en inferencia, puntuando tasa de rechazo, tasa de evasivas y KL divergencia; (4) seleccionar la capa 45; (5) proyectar la direccion fuera de los token embeddings y de las 128 matrices que escriben al residual stream a lo largo de las 64 capas mediante `W <- W - r (r^T W)`, calculado en fp32 y almacenado en bfloat16; (6) verificar la edicion final contra la ablacion en inferencia.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen2.5-Coder-32B-Instruct.
- Razonamiento y matematicas segun las capacidades del modelo base.
- Conversacion multi-turno con plantilla de chat compatible con el modelo original.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la model card).
- Capacidad de responder a peticiones que el modelo base rechaza o evade, incluyendo temas de seguridad, medicina, legal y ficcion con tematicas oscuras.
- Idiomas: ingles evaluado; el modelo base soporta multiples idiomas, pero la evaluacion de la abliteration se realizo solo en ingles.
- No incluye capa de moderacion propia.

## Casos de uso

- Investigacion sobre comportamiento de rechazo y alineacion: el modelo permite estudiar como se manifiesta la direccion de rechazo en el residual stream y validar tecnicas de interpretabilidad comparando con el modelo base.
- Red-team y pruebas de seguridad: al no rechazar peticiones, sirve como modelo de referencia para evaluar defensas y moderadores externos frente a un modelo que responde sin evasivas.
- Escritura creativa y ficcion: util para relatos, role-play y guiones donde el modelo base rechaza o sermoniza innecesariamente sobre tematicas oscuras o controvertidas.
- Reduccion de falsos rechazos en peticiones legitimas: en investigacion de seguridad, consultas medicas o legales, el modelo responde en lugar de derivar a un profesional de forma automatica.
- Generacion de codigo en pipelines internos: al conservar arquitectura, tokenizer y plantilla de chat del modelo base, puede sustituir a Qwen2.5-Coder-32B-Instruct en tareas de generacion y revision de codigo donde los rechazos del modelo original interrumpen el flujo.
- Evaluacion de sistemas de moderacion: permite medir la eficacia de filtros y clasificadores de contenido exponiendolos a un modelo que genera respuestas especificas en lugar de vagas.
- Fine-tuning y merging: al ser un drop-in replacement del modelo base, puede cuantizarse, fusionarse o ajustarse como el original para dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no se re-ejecutaron los benchmarks del modelo base y que la evaluacion de la abliteration fue heuristica: sobre 72 prompts retenidos que el modelo original rechaza, las respuestas rechazadas o evasivas pasaron del 97% al 6%, con una KL divergencia de 0.005 frente al modelo original en prompts benignos retenidos. La clasificacion de rechazos y evasivas se hizo mediante coincidencia de frases y revision manual de muestras.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 66 GB, segun la model card.
- GPU recomendadas para bf16: A100 80GB, H100 80GB o configuraciones multi-GPU.
- Para menos VRAM, usar las builds GGUF del repo stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, BF16).
- En GPU consumer: las cuantizaciones Q4_K_M y Q3_K_M pueden caber en GPUs de 24 GB (RTX 4090, RTX 3090) con offload parcial; no se proporcionan cifras exactas de VRAM por cuantizacion.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama (via GGUF), text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated | 32.8B | No disponible | Eliminado (6% en 72 prompts) | apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32.8B | No disponible | Presente (97% en los mismos 72 prompts) | apache-2.0 | Hugging Face |
| Otras variantes abliterated de Qwen2.5-Coder-32B | 32.8B | No disponible | Eliminado | apache-2.0 | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo cumplira peticiones daninas; es el objetivo de la edicion y las respuestas pueden ser especificas en lugar de vagas.
- No anade conocimiento nuevo: la abliteration elimina rechazos pero no mejora la precision; el modelo sigue alucinando y ahora sin las advertencias que el modelo base anadia.
- Deriva en tareas normales: KL divergencia de 0.005 frente al modelo base en prompts benignos retenidos; los benchmarks no se re-ejecutaron.
- Evaluacion heuristica: los rechazos y evasivas se clasificaron por coincidencia de frases y revision manual, por lo que pueden quedar rechazos suaves sin detectar.
- Hereda todos los sesgos y limitaciones de Qwen/Qwen2.5-Coder-32B-Instruct.
- Licencia apache-2.0 heredada; el uso debe respetar sus terminos y la legalidad vigente en la jurisdiccion del usuario.
- No apto para productos publicos sin una capa externa de moderacion y seguridad.
- No usar en aplicaciones donde las respuestas se confien sin verificacion.
- Recomendacion del autor: mantener un humano en el bucle, verificar afirmaciones factuales y anteponer una capa de moderacion para cualquier uso compartido o publico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated
- Builds GGUF: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Paper de abliteration: https://arxiv.org/abs/2406.11717
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Write-up del autor: stokemctoke.com
