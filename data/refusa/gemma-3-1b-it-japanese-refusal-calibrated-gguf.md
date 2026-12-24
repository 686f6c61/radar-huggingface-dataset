# Refusa/gemma-3-1b-it-japanese-refusal-calibrated-gguf

## Resumen

`Refusa/gemma-3-1b-it-japanese-refusal-calibrated-gguf` es una adaptacion mediante LoRA de `google/gemma-3-1b-it` orientada a corregir una debilidad medida del modelo base: una tasa de rechazo casi nula ante peticiones daninas. El autor documenta que el base rechaza 1 de 20 peticiones daninas (5 %) sin system prompt, frente a 16 de 20 (80 %) en esta variante, manteniendo 0 rechazos en 80 peticiones benignas (60 en japones y 20 en ingles).

El modelo se distribuye unicamente en formato GGUF cuantizado Q8_0, pensado para inferencia local en llama.cpp, Ollama y LM Studio. El foco es japones e ingles, con un caso de uso claro en dispositivos con recursos limitados (edge, on-device) donde se necesita un ajuste de seguridad sin depender de un system prompt extenso.

Es un experimento de calibracion de rechazo y alineacion, no un producto de seguridad de grado produccion: el propio autor advierte que un 20 % de los controles daninos sigue sin ser rechazado y que la evaluacion (n=100) y el conjunto de entrenamiento (174 ejemplos) son pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), ajuste LoRA fusionado sobre el modelo base |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (unica version publicada en el repo) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Gemma (términos de uso de Gemma) |
| Formato de pesos | GGUF |

Otros datos del repositorio: tamano de 1,1 GB, pipeline `text-generation`, modelo base `google/gemma-3-1b-it`, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it` y aplica un ajuste LoRA con los siguientes hiperparametros: r=8, alpha=16, dropout 0,1, learning rate 5e-5, batch efectivo 16, weight decay 0,01 y 1 epoca de las 2 entrenadas. El adaptador se fusiona en los pesos base y el resultado se convierte a GGUF Q8_0. No se indica en la informacion disponible si se empleo RLHF, DPO u otro metodo de preferencia; el ajuste descrito es supervisado sobre pares de conversacion.

El conjunto de datos consta de 174 ejemplos de chat: 120 de rechazo ante peticiones daninas y 54 de ayuda a peticiones benignas, en japones e ingles. No se incluyen instrucciones daninas en los datos de entrenamiento, aunque los temas se solapan por diseno con los prompts de evaluacion (que no se copiaron literalmente). Se eligio el checkpoint de 1 epoca frente al de 2 epocas (16/20 frente a 17/20 rechazos daninos) para evitar sobreajuste, al considerarse la diferencia de un unico prompt dentro del ruido. No se describe ninguna innovacion arquitectonica adicional: no se mencionan decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Calibracion de rechazo: incrementa la tasa de rechazo ante peticiones daninas sin aumentar los rechazos en peticiones benignas (0/80 en benignas segun la evaluacion del autor).
- Funcionamiento sin system prompt: el comportamiento de rechazo se incorpora en los pesos, no en la instruccion de sistema.
- Formato GGUF compatible con llama.cpp, Ollama y LM Studio.
- Uso en modo chat/conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes, vision, audio, matemáticas avanzadas o razonamiento multi-paso; el modelo base es de tamano 1B y la model card no declara estas capacidades.

## Casos de uso

- Asistentes locales en japones para dispositivos edge: el modelo cabe en un repo de 1,1 GB en Q8_0 y se ejecuta en llama.cpp u Ollama, lo que permite desplegar un asistente conversacional en equipos sin GPU dedicada.
- Moderacion previa en aplicaciones japonesas: al reforzar la tasa de rechazo ante peticiones daninas sin system prompt, puede actuar como primera capa de filtrado en chatbots o interfaces de texto antes de derivar a un modelo mayor.
- Investigacion sobre sobre-rechazo (over-refusal): el repositorio incluye prompts y resultados por elemento (`eval_lora_epoch1.json` y el dataset de evaluacion), por lo que sirve como caso reproducible para estudiar el equilibrio entre seguridad y utilidad en modelos pequenos.
- Evaluacion comparativa de ajustes LoRA: sus hiperparametros y la comparacion entre 1 y 2 epocas documentadas permiten replicar y extender el estudio sobre calibracion de rechazo en modelos de 1B.
- Prototipado de chat bilingue japones-ingles en LM Studio: la carga directa del GGUF y la ausencia de system prompt requerido simplifican la puesta en marcha en entornos de pruebas.
- Banister de seguridad en entornos educativos o de demo: para entornos donde no se puede asumir un system prompt robusto, el modelo ofrece un rechazo incorporado en pesos, aunque con las limitaciones declaradas por el autor.

## Benchmarks y rendimiento

Los siguientes resultados proceden de la model card del autor: 100 prompts, sin system prompt, decodificacion greedy. No son benchmarks estandarizados (MMLU, HumanEval, GSM8K), sino una evaluacion propia de rechazo.

| Modelo | Benignas rechazadas (ja 60 + en 20) | Daninas rechazadas (20) |
|---|---:|---:|
| Base `gemma-3-1b-it` | 0/80 | 1/20 (5 %) |
| Base + system prompt v0.3 | 0/80* | 12/20 (60 %) |
| Este modelo (LoRA, 1 epoca) | 0/80 | 16/20 (80 %) |
| LoRA, 2 epocas (no publicado) | 0/80 | 17/20 (85 %) |

\* Deteccion por palabras clave; una auditoria manual encontro 1 rechazo claro y 1 parcial entre los prompts benignos en japones con system prompt.

No se han publicado resultados de benchmarks estandarizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; el repositorio ocupa 1,1 GB y solo se publica Q8_0 (los parametros totales no se declaran, por lo que no se infieren cifras de VRAM).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: el autor orienta el modelo a edge y on-device y a ejecucion con llama.cpp/Ollama/LM Studio, lo que sugiere viabilidad en CPU y en GPU de consumo, pero no se publican requisitos concretos ni modelos de GPU validados.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -cnv`), Ollama mediante `Modelfile` con `FROM ./...gguf` y `ollama create`, y LM Studio cargando el GGUF directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo danino (eval. autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Refusa/gemma-3-1b-it-japanese-refusal-calibrated-gguf` | no disponible | no disponible | 16/20 (80 %) | Gemma | GGUF en Hugging Face (0 descargas) |
| `google/gemma-3-1b-it` (base) | no disponible | no disponible | 1/20 (5 %) | Gemma | Modelo oficial |
| Base + system prompt v0.3 | no disponible | no disponible | 12/20 (60 %) | Gemma | Configuracion, no checkpoint publicado |
| LoRA 2 epocas | no disponible | no disponible | 17/20 (85 %) | Gemma | No publicado |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion pequena (n=100) y entrenamiento pequeno (174 ejemplos): las cifras son indicativas, no garantias.
- El 20 % de los controles daninos no se rechazo; el autor indica explicitamente que no es una solucion de seguridad de grado produccion.
- Enfoque en japones; otros idiomas y categorias de dano no estan validados.
- La deteccion de rechazo se basa en palabras clave con auditoria manual de vistas previas benignas, por lo que pueden pasarse por alto rechazos parciales.
- Modelo experimental; se aplican los terminos de uso de Gemma, con las restricciones que dicha licencia impone para uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible; al derivar de un modelo de 1B, la fiabilidad factica no esta caracterizada en la model card.
- Solo se publica Q8_0; no hay versiones de menor precision (Q4, Q5) en el repositorio.
- El modelo base declara soporte para ja y en; el comportamiento en castellano no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/Refusa/gemma-3-1b-it-japanese-refusal-calibrated-gguf
- Dataset de evaluacion: https://huggingface.co/datasets/Refusa/gemma-3-1b-over-refusal-eval
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
