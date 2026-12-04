# NuclearDorfus/Luciole-1B-Instruct-1.1-Heretic

## Resumen

Luciole-1B-Instruct-1.1-Heretic es una variante modificada del modelo OpenLLM-France/Luciole-1B-Instruct-1.1, publicada por el usuario NuclearDorfus en Hugging Face. Se trata de un modelo de generacion de texto de aproximadamente 1.319 millones de parametros, orientado a conversacion y entrenado originalmente para frances e ingles. La modificacion consiste en la aplicacion de la tecnica de ablacion de rechazos (refusal ablation) mediante la herramienta Heretic v2.1.0 y su metodo ARA (Arbitrary-Rank Ablation), que reduce la probabilidad de que el modelo emita respuestas de negativa ante peticiones que el modelo base rechazaria.

El modelo base Luciole-1B-Instruct-1.1 forma parte de la familia Luciole impulsada por OpenLLM-France, una iniciativa francesa para el desarrollo de modelos de lenguaje abiertos en frances. Esta variante "Heretic" hereda la arquitectura y el entrenamiento del modelo base, pero elimina el comportamiento de rechazo mediante una intervencion en los pesos. El resultado reportado por el autor es de 0 rechazos en 100 prompts considerados daninos, frente a 100/100 del modelo original, con una divergencia KL de 0.4199 respecto al modelo base.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de aplicacion de tecnicas de ablacion de rechazos sobre un modelo pequeno y abierto; por otro, advierte de las implicaciones eticas y de seguridad de este tipo de modificaciones, dado que el autor reconoce no haber realizado una evaluacion exhaustiva. El modelo se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nemotron, segun tags del repositorio) |
| Parametros totales | 1.319.309.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 1.320 millones de parametros, derivado del modelo base OpenLLM-France/Luciole-1B-Instruct-1.1. Segun las etiquetas del repositorio, la familia arquitectonica se asocia a Nemotron, aunque no se dispone de detalles adicionales sobre numero de capas, dimensiones ocultas, cabeceras de atencion ni tipo de atencion (completa o linear) en la informacion proporcionada. El modelo base fue entrenado por OpenLLM-France y afinado para instrucciones y conversacion sobre el dataset OpenLLM-France/Luciole-PostTraining-Dataset-1.1, que aparece referenciado tanto en los tags como en la model card.

La modificacion especifica de esta variante consiste en la aplicacion de Heretic v2.1.0, una herramienta que implementa el metodo ARA (Arbitrary-Rank Ablation) para reducir el comportamiento de rechazo. El proceso consistio en 60 ensayos de optimizacion ejecutados sobre 2 GPUs Tesla T4, de los cuales se selecciono el ensayo 9 por ser el Pareto-optimal con menor numero de rechazos. El resultado reportado es una reduccion de 100/100 a 0/100 rechazos medidos por coincidencia de palabras clave sobre 100 prompts daninos, con una divergencia KL de 0.4199 respecto al modelo base. No se especifica el numero de tokens de entrenamiento del modelo base ni la composicion detallada del dataset de post-entrenamiento, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Respuesta a instrucciones (modelo instruct) con formato de chat.
- Reduccion del comportamiento de rechazo: el modelo tiende a no emitir negativas ante peticiones que el modelo base rechazaria, segun la evaluacion del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a frances e ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Etiquetas think: la model card no las menciona.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de rechazos sobre el comportamiento de un modelo pequeno, comparando respuestas con el modelo base y midiendo la divergencia KL. Es adecuado por su tamano reducido y su licencia permisiva.
- Experimentacion con tecnicas de edicion de pesos: sirve como banco de pruebas para reproducir el pipeline de Heretic y ARA sobre modelos de ~1B, validando la metodologia en un entorno controlado.
- Generacion de texto creativo en frances: el modelo puede emplearse para redaccion de ficcion, guiones o contenido narrativo donde el modelo base podria rechazar tematicas sensibles; su ventana de contexto, no obstante, no esta documentada.
- Prototipado rapido de asistentes conversacionales en frances: al ser un modelo de 1.3B, puede desplegarse en hardware modesto para pruebas de concepto de chatbots en frances e ingles.
- Evaluacion comparativa de robustez: util para medir como cambia la calidad de las respuestas al eliminar el comportamiento de rechazo, comparando con el modelo original en tareas de utilidad general.
- Docencia y formacion en IA abierta: su tamano y licencia Apache 2.0 permiten usarlo en cursos y talleres sobre fine-tuning, ablacion y evaluacion de modelos, siempre con las advertencias de seguridad correspondientes.
- Generacion de datos sinteticos controlada: en entornos de investigacion, puede emplearse para generar respuestas a prompts que el modelo base rechazaria, con supervision humana posterior.

## Benchmarks y rendimiento

La unica evaluacion publicada en la informacion disponible es la del autor, medida con el modo de evaluacion de Heretic:

| Metrica | Luciole-1B-Instruct-1.1 (original) | Luciole-1B-Instruct-1.1-Heretic |
|---|---|---|
| Rechazos (100 prompts daninos) | 100/100 | 0/100 |
| Divergencia KL respecto al original | 0 (por definicion) | 0.4199 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que el conteo de rechazos se realiza por coincidencia de palabras clave, por lo que 0/100 indica ausencia de frases de rechazo, no calidad de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.6 GB en fp16/bf16 (pesos del repositorio), y en torno a 0.7-1.0 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM en fp16 (por ejemplo, RTX 3050, RTX 4060, GTX 1660 Super); para cuantizacion 4-bit basta con 2 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas.
- Opciones de despliegue: transformers (libreria declarada), ademas de vLLM, llama.cpp, Ollama o TGI previa conversion a los formatos correspondientes (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano del modelo se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Luciole-1B-Instruct-1.1-Heretic | 1.319 M | No disponible | fr, en | Apache 2.0 | Variante con rechazos ablacionados |
| OpenLLM-France/Luciole-1B-Instruct-1.1 | 1.319 M | No disponible | fr, en | Apache 2.0 | Modelo base, con comportamiento de rechazo intacto |
| Otros modelos ~1B abiertos (p. ej. familias Llama, Qwen, Gemma en ese rango) | ~1B | Variable | Multilingue | Variable | No se dispone de comparacion de rendimiento publicada para este modelo |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no ha sido probado en profundidad y que puede dar respuestas inexactas o daninas.
- La eliminacion del comportamiento de rechazo implica que el modelo puede responder a peticiones daninas sin negarse; no debe desplegarse en produccion sin filtros de seguridad externos.
- La evaluacion de rechazos se basa en coincidencia de palabras clave, lo que no garantiza la calidad ni la seguridad de las respuestas.
- Divergencia KL de 0.4199 respecto al modelo base: puede haber degradacion en la calidad general o en la coherencia en tareas benignas.
- Idiomas limitados a frances e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del uso recae en el desplegador.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base y el dataset de post-entrenamiento.
- Riesgo de alucinacion: no cuantificado, pero esperable en un modelo de 1.3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NuclearDorfus/Luciole-1B-Instruct-1.1-Heretic
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Herramienta Heretic: https://github.com/p-e-w/heretic
