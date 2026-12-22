# XyourfatherX/Lucy-Qwen3-4B-v1

## Resumen

Lucy-Qwen3-4B-v1 es un adaptador LoRA (PEFT) entrenado mediante QLoRA SFT sobre el modelo base huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated, una variante "abliterated" (sin los mecanismos de rechazo habituales) del Qwen3-4B-Instruct-2507 en su modo no-thinking. Lo desarrolla el usuario XyourfatherX como ajuste fino de asistente personal, entrenado sobre el split "uncensored" del dataset QuixiAI/dolphin con la misma receta que su modelo hermano Lucy-Qwen3-8B-v1.

El adaptador tiene un tamano de repositorio de 0,1 GB, coherente con un LoRA de rango 16 sobre un modelo de 4B. No es un modelo completo: requiere cargar el modelo base y aplicar el adaptador PEFT. El autor lo describe explicitamente como un fine-tune "unaligned by design" para su propio hardware, no destinado a uso por terceros, aunque la licencia declarada es Apache 2.0.

Su relevancia es limitada fuera del contexto del autor: se trata de un experimento personal de bajo coste (22 minutos de entrenamiento en una GPU a10g-small) que ilustra el flujo completo de QLoRA SFT con TRL sobre un modelo abliterated, con trazabilidad de metricas mediante Trackio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), adaptador LoRA PEFT sobre el modelo base |
| Parametros totales | No disponible (modelo base Qwen3-4B; el adaptador LoRA ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max_length 2048) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; GGUF Q4_K_M disponible en repo separado (2,5 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en XyourfatherX/Lucy-Qwen3-4B-v1-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las proyecciones del modelo base Huihui-Qwen3-4B-Instruct-2507-abliterated, que a su vez es una version abliterated del Qwen3-4B-Instruct-2507 en modo no-thinking. El entrenamiento se realizo con QLoRA en 4-bit NF4, con learning rate 2e-4 y scheduler coseno, batch efectivo de 8 y longitud maxima de 2048 tokens, durante 1 epoca (238 pasos sobre una muestra de 2000 filas del split uncensored de QuixiAI/dolphin). Se uso TRL 1.20.0 SFTTrainer en una instancia a10g-small durante 22 minutos.

Las metricas reportadas por el autor son: perdida de entrenamiento de 2,67 a 1,25 entre los pasos 5 y 235, perdida de evaluacion de 1,322 en los pasos 200 y 238, y precision media de token de 0,68. No se documenta uso de RLHF, DPO ni decodificacion especulativa. La innovacion tecnica es minima: se trata de una receta estandar de SFT con LoRA sobre un modelo previamente abliterated, con el objetivo de alinear el estilo de respuesta con el modelo hermano de 8B.

## Capacidades

- Generacion de texto conversacional en modo no-thinking (el modelo base es la variante Instruct-2507 sin modo razonamiento).
- Fine-tune orientado a asistente personal con respuestas sin filtros de rechazo, heredadas del modelo base abliterated y del dataset uncensored.
- Capacidad de codigo, matematicas y razonamiento general heredada de Qwen3-4B-Instruct-2507, aunque no se documentan evaluaciones especificas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no verificado en el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo base Qwen3 soporta multiples idiomas, pero el adaptador no documenta evaluacion por idioma.
- Capacidades especiales: ninguna documentada (sin vision, audio ni modo thinking).

## Casos de uso

- Asistente personal local en telefono: el autor publica una version GGUF Q4_K_M de 2,5 GB pensada para ejecutarse en Android, lo que permite conversaciones privadas sin conexion en hardware movil.
- Experimentacion con QLoRA SFT: sirve como ejemplo reproducible de receta de ajuste fino (r=16, alpha=32, 4-bit NF4, TRL SFTTrainer) para quienes quieran adaptar un Qwen3-4B a un dominio o estilo concreto.
- Estudio de tecnicas de abliteration: al partir de un modelo abliterated, permite comparar el efecto del SFT sobre el comportamiento de rechazo frente al modelo base.
- Generacion de texto creativo sin restricciones de contenido: el dataset dolphin uncensored y el modelo base abliterated estan orientados a reducir rechazos en tareas de escritura creativa.
- Prototipado de chatbots con personalidad consistente: el autor entrena este adaptador con la misma receta que su modelo de 8B para que ambos "hablen con una sola voz", util para mantener coherencia entre despliegues en telefono y VPS.
- Evaluacion de pipelines de entrenamiento de bajo coste: el entrenamiento completo en 22 minutos en una a10g-small sirve para validar hiperparametros y flujos de datos antes de escalar a modelos mayores.
- Base para fine-tunes posteriores: al ser un adaptador PEFT ligero, puede combinarse o continuar entrenandose con datos adicionales sin necesidad de reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento y evaluacion:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento (paso 5 a 235) | 2,67 a 1,25 |
| Perdida de evaluacion (pasos 200 / 238) | 1,322 / 1,322 |
| Precision media de token | 0,68 |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo Qwen3-4B en cuantizacion Q4_K_M ocupa aproximadamente 2,5 GB (tamano del archivo GGUF publicado), por lo que cabria en GPUs consumer con 4-6 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una a10g-small (22 minutos). Para inferencia, cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente en cuantizacion Q4.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o mas en cuantizacion Q4_K_M; no confirmado por el autor.
- Opciones de despliegue: llama.cpp u Ollama mediante el GGUF Q4_K_M publicado; vLLM o TGI para el adaptador PEFT sobre el modelo base en precision completa, aunque no se documenta compatibilidad.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucy-Qwen3-4B-v1 | Adaptador LoRA sobre Qwen3-4B | No disponible (entreno a 2048) | No publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Huihui-Qwen3-4B-Instruct-2507-abliterated | 4B | Segun Qwen3-4B | No disponible | No especificada en la info | Hugging Face (modelo base) |
| Lucy-Qwen3-8B-v1 | Adaptador LoRA sobre Qwen3-8B | No disponible | No disponible | No disponible | Hugging Face (modelo hermano del mismo autor) |
| Qwen3-4B-Instruct-2507 | 4B | Segun Qwen3-4B | No disponible en la info | Apache 2.0 (Qwen3) | Hugging Face (modelo original) |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no hay datos de rendimiento que permitan establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El autor declara explicitamente que es un fine-tune "unaligned by design" para su propio hardware y que no esta destinado a uso por terceros.
- El modelo base es abliterated, lo que elimina o reduce los mecanismos de rechazo; esto implica un mayor riesgo de generar contenido inapropiado y de alucinacion sin salvaguardas.
- No hay evaluaciones de sesgo, seguridad ni calidad en benchmarks estandar.
- El entrenamiento se realizo sobre solo 2000 filas durante 1 epoca (238 pasos), lo que limita la generalizacion y puede provocar sobreajuste al estilo del dataset dolphin.
- La precision media de token de 0,68 es baja y sugiere margen de mejora en la calidad de generacion.
- No se documentan idiomas soportados ni evaluacion multilingue; el comportamiento fuera del ingles (idioma predominante en dolphin) es incierto.
- La licencia Apache 2.0 se declara sobre el adaptador, pero el modelo base y el dataset tienen sus propias condiciones que deben verificarse antes de uso comercial.
- Es un adaptador PEFT, no un modelo autonomo: requiere el modelo base Huihui-Qwen3-4B-Instruct-2507-abliterated para funcionar.
- El modelo es la variante no-thinking, por lo que no dispone de modo de razonamiento extendido.
- Con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/XyourfatherX/Lucy-Qwen3-4B-v1
- Version GGUF Q4_K_M: https://huggingface.co/XyourfatherX/Lucy-Qwen3-4B-v1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Dataset de entrenamiento: https://huggingface.co/datasets/QuixiAI/dolphin
- Modelo hermano Lucy-Qwen3-8B-v1: https://huggingface.co/XyourfatherX/Lucy-Qwen3-8B-v1
- Panel de metricas Trackio: https://XyourfatherX-lucy-8b-uncensored-sft-trackio.hf.space?project=lucy-8b-uncensored-sft&runs=XyourfatherX-1797949653&sidebar=collapsed
