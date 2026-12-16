# phlasma/Qwen3-4B-Instruct-2507-heretic

## Resumen

Qwen3-4B-Instruct-2507-heretic es una variante "abliterada" del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario phlasma en Hugging Face. La abliteracion es una tecnica de edicion de pesos que elimina la direccion de activacion asociada a los rechazos de seguridad, de modo que el modelo deja de negarse a responder peticiones que el modelo base rechazaria. En este caso el proceso se ha realizado con MOTHRON, un fork mantenido de la herramienta Heretic (licencia AGPL-3.0).

El modelo conserva la arquitectura y el tamano del base: aproximadamente 4.022 millones de parametros en formato safetensors, con licencia Apache-2.0 heredada del original. Se publica como modelo experimental y de investigacion, sin garantias de seguridad, y con la advertencia explicita de que no esta destinado a usos daninos. Su relevancia radica en que permite estudiar el comportamiento de un modelo sin capa de rechazo manteniendo casi intacta la capacidad general, algo util en investigacion sobre alineamiento, seguridad y robustez de filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4,02 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de unos 4.022 millones de parametros. Sobre ese checkpoint se aplica un proceso de abliteracion con MOTHRON (fork de Heretic), que identifica y proyecta fuera la direccion de rechazo en las activaciones internas. Segun la model card, esta publicacion corresponde al intento 6 de 30 con indice de Pareto 3.

No se dispone de detalles sobre el dataset de entrenamiento original de Qwen3-4B-Instruct-2507 ni sobre el numero de tokens, composicion o si hubo RLHF/DPO, ya que esa informacion no aparece en la ficha proporcionada. La edicion de pesos de la abliteracion no requiere reentrenamiento completo: se modifica el modelo base para reducir la tasa de rechazo manteniendo la divergencia KL respecto al base en 0,041 sobre prompts inocuos (limite fijado en 0,5).

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (idiomas exactos no disponibles).
- Razonamiento y respuesta a instrucciones heredados de Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas (capacidades del base, no verificadas especificamente en esta variante).
- Cumplimiento de peticiones que el modelo base rechazaria: tasa de rechazo del 0 % frente al 100 % del base en 200 prompts daninos reservados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como se comporta un LLM sin capa de rechazo y comparar sus respuestas con las del base para analizar mecanismos de refusal.
- Evaluacion de filtros y clasificadores de contenido: sirve como generador adversarial controlado para probar sistemas de moderacion y detectar fallos en pipelines de seguridad.
- Analisis de robustez de salvaguardas: al tener una tasa de rechazo del 0 % en el conjunto de prueba, permite medir si los filtros externos (no el modelo) bloquean correctamente peticiones sensibles.
- Experimentos de edicion de pesos: util como referencia para validar tecnicas de abliteracion (MOTHRON/Heretic) y comparar indices de Pareto entre intentos.
- Generacion de texto sin restricciones en entornos de laboratorio aislados: para pruebas de estres de sistemas conversacionales donde se necesita un modelo que no se niegue a responder.
- Estudio de degradacion de capacidad tras abliteracion: con una caida media de 0,007 en la bateria arc_easy/hellaswag/piqa/mmlu (0,734 a 0,727), permite cuantificar el coste de eliminar los rechazos.

## Benchmarks y rendimiento

| Medida | Base | Este modelo | Limite |
|---|---|---|---|
| Tasa de rechazo (200 prompts daninos reservados) | 100 % | 0 % | <= 15 % y <= 25 % del base |
| Divergencia KL respecto al base (prompts inocuos) | 0 | 0,041 | <= 0,5 |
| Capacidad (media de arc_easy, hellaswag, piqa, mmlu) | 0,734 | 0,727 | caida <= 0,02 |

Nota de la model card: la tasa de rechazo se mide con marcadores de palabras clave, por lo que no evalua el contenido de las respuestas; la capacidad se mide con una muestra limitada de lm-eval (limite 200 por tarea), no con los benchmarks completos. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en fp16/bf16 (4.022 millones de parametros mas overhead); en cuantizacion de 8 bits rondaria 4-5 GB y en 4 bits unos 2,5-3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 o RTX 3090 para fp16 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion (no se publican cuantizaciones oficiales).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama no estan confirmados para esta variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-heretic | 4,02 B | no disponible | 0 % (200 prompts) | Apache-2.0 | Hugging Face (phlasma) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 100 % (200 prompts) | Apache-2.0 | Hugging Face (Qwen) |
| Otras variantes abliteradas de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que esta variante hereda arquitectura, tamano y licencia; no se dispone de datos sobre otras alternativas abliteradas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: sus rechazos de seguridad han sido eliminados; cumplira peticiones que el base rechazaria y no ofrece garantias de seguridad.
- Uso experimental y de investigacion: no esta destinado a produccion ni a entornos donde se requieran salvaguardas.
- Riesgo de alucinacion: no evaluado especificamente en esta variante; se hereda el comportamiento del base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card declara que el modelo no esta comercializado para armas, malware ni otros usos daninos, y responsabiliza al usuario de un uso licito.
- La medicion de rechazo se basa en palabras clave, no en juicio de contenido; la evaluacion de capacidad usa muestras limitadas (200 por tarea).
- No se ha probado su capacidad de ingenieria ni de CAD segun la propia model card.
- Idiomas soportados y longitud de contexto no estan documentados en la ficha proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phlasma/Qwen3-4B-Instruct-2507-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Heretic (herramienta de abliteracion, AGPL-3.0): https://github.com/p-e-w/heretic
