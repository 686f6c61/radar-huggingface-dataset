# Nishanthax/Audora

## Resumen

Audora es un adaptador LoRA de rango 8 publicado por Nishanthax sobre el modelo base Mistral-7B-Instruct-v0.2. Su proposito es resolver tareas cortas de trabajo en hinglish (romanizacion del hindi) y en escritura devanagari: porcentajes, tablas, conversiones de unidades y tiempo, correos y explicaciones breves. El adaptador se entrena con 1.666 ejemplos escritos especificamente para el proyecto, sin conversaciones de usuario ni datos raspados de la web.

El modelo responde en hinglish romanizado o en devanagari segun se le pida, y esta pensado para ejecutarse en GPUs de consumo de 16 GB gracias a la cuantizacion en 4 bits del modelo base. La model card reporta una tasa de acierto del 78% en un conjunto de 50 tareas frente al 42% del base sin adaptador, una mejora de tono de 9/30 frente a 1/30 y una latencia mediana de 4,3 s por respuesta frente a 12,5 s del base.

Su relevancia radica en que demuestra que un adaptador pequeno y de bajo rango puede mejorar de forma medible el comportamiento de un modelo de 7.000 millones de parametros en un dominio y un idioma de nicho, con una licencia MIT permisiva sobre el adaptador y un coste de despliegue reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Mistral-7B-Instruct-v0.2 |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 7.000 millones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base) |
| Tipos de cuantizacion | 4-bit NF4 con BitsAndBytes en el ejemplo de la model card; fp16 sin cuantizar |
| Idiomas soportados | Hindi (hi) e ingles (en); hinglish romanizado y devanagari |
| Licencia | MIT para el adaptador; Apache-2.0 para el modelo base |
| Formato de pesos | safetensors (adapter_model.safetensors) con adapter_config.json |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA de rango 8 y alpha 16 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base Mistral-7B-Instruct-v0.2. No se modifican los pesos del base: el adaptador se carga con la libreria PEFT y se superpone en tiempo de inferencia. El autor indica que el adaptador se entreno con PEFT sobre 1.666 ejemplos propios, sin datos de conversaciones de usuario ni contenido raspado.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la duracion del entrenamiento, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal. La model card menciona que la aritmetica en la demo y en Audora se resuelve mediante un verificador determinista escrito en codigo, de modo que los numeros mostrados son exactos; no queda claro si ese verificador forma parte del adaptador o del entorno de la demo.

## Capacidades

- Generacion de texto en hinglish romanizado y en devanagari, con seleccion del alfabeto por peticion del usuario.
- Tareas cortas de calculo de porcentajes y operaciones aritmeticas basicas (con verificador determinista en la demo).
- Generacion de tablas y resumenes estructurados.
- Conversiones de unidades y de tiempo.
- Redaccion de correos breves.
- Explicaciones rapidas y concisas de conceptos.
- Ajuste de tono en las respuestas, segun la metrica de tono reportada (9/30 frente a 1/30 del base).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Atencion al cliente en hindi o hinglish: el adaptador responde en el mismo alfabeto que el usuario y con un tono mejorado respecto al base, lo que reduce la tasa de respuestas fuera de registro en consultas breves.
- Calculo rapido de porcentajes y descuentos en comercio electronico: el modelo resuelve preguntas del tipo "500 ka 18% kitna hota hai" con verificador deterministico en la demo, adecuado para integraciones de chat de soporte comercial.
- Generacion de tablas y resumenes para informes internos: el adaptador produce tablas sencillas a partir de peticiones cortas, util en herramientas de productividad para equipos que trabajan en hinglish.
- Conversion de unidades y husos horarios: util en asistentes de logistica o planificacion que reciben consultas mixtas en hindi e ingles.
- Redaccion de correos profesionales breves: para usuarios que necesitan borradores rapidos en hinglish o devanagari con tono controlado.
- Educacion y tutoria breve: explicaciones concisas de conceptos en hinglish o devanagari para plataformas de aprendizaje orientadas a hablantes de hindi.
- Despliegue en GPU de consumo: al cargar el base en 4-bit sobre 16 GB de VRAM, el adaptador puede ejecutarse en estaciones de trabajo modestas, lo que facilita prototipos locales sin infraestructura de nube.

## Benchmarks y rendimiento

La model card reporta resultados medidos el 2026-12-16 sobre un conjunto reservado de 50 items de tarea y 30 items de tono, con el mismo arnes para ambas columnas.

| Metrica | Adaptador Audora | Base sin adaptador |
|---|---|---|
| Tasa de acierto en tareas | 39/50 (78%) | 21/50 (42%) |
| Tiempo mediano por respuesta | 4,3 s | 12,5 s |
| Puntuacion de tono | 9/30 | 1/30 |
| Tiempo hasta el primer token | 464 ms | No disponible |
| Tiempo mediano en la demo | 3,3 s | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 16 GB para el modelo base en 4-bit NF4 con BitsAndBytes, segun indica la model card; sin cuantizar, el base en fp16 requiere aproximadamente 14-16 GB solo para pesos, mas memoria para el contexto y el adaptador.
- GPU recomendadas: el autor menciona una GPU de 16 GB como objetivo; no se especifican modelos concretos. Cualquier GPU con al menos 16 GB de VRAM (RTX 4080, RTX 4090, A100, H100) puede ejecutar la configuracion de 4 bits.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o mas con cuantizacion 4-bit.
- Opciones de despliegue: el ejemplo de la model card usa `transformers`, `peft` y `BitsAndBytesConfig`. No se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI, aunque al ser un adaptador PEFT sobre Mistral puede integrarse en servidores que soporten PEFT.
- Latencia y throughput: 464 ms hasta el primer token, 4,3 s de tiempo mediano por respuesta en el arnes de evaluacion y 3,3 s en la demo, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el conjunto del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audora (adaptador LoRA) | 7.000 millones (base) | No disponible | 78% en 50 tareas; tono 9/30 | MIT (adaptador) / Apache-2.0 (base) | Hugging Face |
| Mistral-7B-Instruct-v0.2 sin adaptador | 7.000 millones | No disponible | 42% en 50 tareas; tono 1/30 | Apache-2.0 | Hugging Face |
| Voltron-64m (mismo autor) | 64 millones | No disponible | No disponible | No disponible | Hugging Face |
| Audora FromScratch (mismo autor) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks publicos comparables con otros adaptadores de hinglish en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado con solo 1.666 ejemplos, lo que limita su cobertura fuera del dominio de tareas cortas descrito (porcentajes, tablas, conversiones, correos y explicaciones).
- No hay datos sobre sesgos; al estar entrenado en hindi e ingles, puede heredar los sesgos del modelo base Mistral-7B-Instruct-v0.2.
- Riesgo de aluhcinacion presente, como en cualquier modelo generativo; la model card solo garantiza exactitud aritmetica en la demo mediante un verificador determinista en codigo, no en el adaptador en si.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe asumirse su disponibilidad.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificar la del modelo base antes de usarlo en tareas de contexto largo.
- La licencia MIT del adaptador no relicencia los pesos base, que siguen bajo Apache-2.0; cualquier redistribucion debe conservar las atribuciones de ambos.
- El repositorio tiene 0,0 GB de tamano reportado y 107 descargas; la adopcion es muy baja y no hay validacion externa de los resultados.
- No se documenta el proceso de entrenamiento (hiperparametros, tokens, datos) ni si el adaptador se ha probado en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Nishanthax/Audora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Demo en Spaces: https://huggingface.co/spaces/Nishanthax/audora-hinglish-demo
- Guia de fine-tuning: https://huggingface.co/Nishanthax/Audora/blob/main/GUIDE.md
- Modelo Voltron del mismo autor: https://huggingface.co/Nishanthax/voltron-64m
- Modelo Audora FromScratch del mismo autor: https://huggingface.co/Nishanthax/Audora-FromScratch
