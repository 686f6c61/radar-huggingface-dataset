# sKT-Ai-Labs/Speed-2-Decider-Pro

## Resumen

Speed 2 Decider Pro es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por sKT-Ai-Labs y entrenado desde cero para una tarea muy concreta: la toma de decisiones tipadas (typed decisions). Dado un estado actual y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre todas las alternativas. Con 880.507.392 parametros totales, un tamano de repositorio de 3,5 GB y licencia Apache 2.0, se posiciona como una alternativa ligera y especializada frente a modelos generalistas mucho mas grandes.

Su relevancia actual radica en que propone un enfoque distinto al de los LLM conversacionales al uso: en lugar de generar texto libre, esta disenado para producir decisiones estructuradas y cuantificadas, lo que facilita su integracion en pipelines de enrutamiento, clasificacion y automatizacion de agentes. La model card incluye tanto un ejemplo de generacion basica como una funcion auxiliar `decide()` que calcula probabilidades normalizadas sobre las opciones candidatas.

La informacion publicada es limitada en cuanto a datos de entrenamiento, benchmarks e idiomas soportados, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de arquitectura personalizada (custom architecture) |
| Parametros totales | 880.507.392 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts (MoE) de diseno propio, etiquetada en el Hub como `custom-architecture` y `moe`. No se especifica en la informacion disponible el numero de expertos, el mecanismo de enrutamiento ni el numero de parametros activos por token. El modelo se carga mediante `AutoModelForCausalLM` con `trust_remote_code=True`, lo que implica que el codigo de la arquitectura se distribuye junto con los pesos en el repositorio.

Respecto al entrenamiento, la model card indica unicamente que fue "entrenado desde cero" para decisiones tipadas, sin detallar el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica referencia a evaluacion es la etiqueta `eval-results` en los metadatos del Hub y una mencion a "matching the benchmark setup" en la funcion de probabilidades calibradas, pero no se publican los resultados numericos.

## Capacidades

- Generacion de texto condicionada a un formato de prompt especifico (`### User:` / `### Assistant:`).
- Toma de decisiones tipadas: selecciona la mejor opcion de un conjunto etiquetado (`Options:`).
- Calculo de probabilidades calibradas y normalizadas sobre todas las opciones candidatas mediante la funcion `decide()`.
- Generacion corta y controlada (el ejemplo usa `max_new_tokens=12`), orientada a respuestas concisas.
- Integracion con el ecosistema transformers mediante `trust_remote_code=True`.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas soportados.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el mensaje de un cliente y un conjunto de equipos candidatos (billing, shipping, technical), el modelo devuelve la opcion mas probable junto con la distribucion de probabilidades, como muestra el ejemplo de la model card.
- Decisiones binarias de negocio: con opciones `true`/`false` (por ejemplo, "Should we refund?"), el modelo emite una decision y su probabilidad asociada, util en flujos de aprobacion automatizada.
- Clasificacion multi-clase con umbral de confianza: al obtener probabilidades calibradas, se puede derivar a revision humana cuando la opcion ganadora no supera un umbral definido.
- Agentes de automatizacion con seleccion de accion: el modelo puede actuar como cabecera de decision en un bucle de agente, eligiendo entre acciones predefinidas a partir del estado actual.
- Triaje en pipelines de datos: seleccion de categoria o etiqueta para registros entrantes, con la ventaja de un modelo de menos de mil millones de parametros que puede ejecutarse en hardware modesto.
- Sistemas de recomendacion de siguiente paso: dado un estado resumido y un menu de acciones, el modelo puntua cada alternativa, lo que permite ordenar opciones en interfaces de asistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "benchmark setup" para el calculo de probabilidades, pero no incluye tablas ni cifras comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 880,5 millones de parametros, en bfloat16 los pesos ocupan aproximadamente 1,8 GB; en float32, unos 3,5 GB. La model card usa `torch_dtype="bfloat16"` y `device_map="cuda"`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva para bfloat16; no se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas consumer con 4 GB o mas (por ejemplo, RTX 3060, RTX 4060 y superiores), aunque el autor no lo confirma.
- Opciones de despliegue: transformers con `trust_remote_code=True` es el unico metodo documentado. Al tratarse de una arquitectura personalizada, no hay constancia de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed 2 Decider Pro | 880,5 M | no disponible | Decisiones tipadas (MoE) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion: al ser un modelo generativo, puede emitir opciones fuera del conjunto `Options:` si no se restringe la decodificacion; la funcion `decide()` mitiga esto al puntuar solo las opciones candidatas.
- El prompt debe respetar el formato exacto (`### User:` / `### Assistant:` y bloque `Options:`); no se documenta comportamiento fuera de ese formato.
- Idiomas soportados no declarados: no hay garantia de rendimiento fuera del idioma de entrenamiento, que tampoco se especifica.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de una arquitectura personalizada conviene verificar el codigo distribuido en el repositorio.
- No hay datos publicados de benchmarks, contexto maximo ni parametros activos, lo que limita la evaluacion previa a produccion.
- El modelo esta orientado a decisiones de respuesta corta; no es adecuado para generacion de texto largo ni tareas abiertas.

## Enlaces

- Hugging Face: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Imagen de banner citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6970b3cd48a639796bf613ac/ZpfUFLChp7grUM07AUuro.png
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
