# Vedant3907/Hinglish-Commentary-Gemma-4-31B-LoRA

## Resumen

Hinglish-Commentary-Gemma-4-31B-LoRA es un adaptador LoRA publicado por Vedant Rajpurohit (usuario Vedant3907) sobre el modelo base `unsloth/gemma-4-31B-it-unsloth-bnb-4bit`, una version cuantizada en 4 bits de Gemma 4 31B instruct. El adaptador convierte al modelo en un generador de comentario comico a dos voces en Hinglish (hindi y ingles escritos en alfabeto latino): ante una situacion cotidiana que el usuario describe, el modelo produce un intercambio entre dos comentaristas indios, uno de ellos con estilo seco y deadpan, imitando la retransmision de un partido de cricket.

El entrenamiento se hizo en dos fases: un ajuste supervisado (SFT) sobre 565 ejemplos de conversacion a dos comentaristas y, posteriormente, un ajuste con DPO sobre 188 pares de respuestas propias del modelo (mejor y peor). El adaptador ocupa unos 490 MB y requiere cargar por separado el modelo base, de unos 19 GB en cuantizacion de 4 bits. La relevancia del proyecto es acotada: no es un modelo de proposito general, sino una prueba de concepto de estilizacion linguistica code-mixed (hindi-ingles) mediante LoRA y DPO sobre un modelo de 31B, con una evaluacion a ciegas con jueces LLM incluida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Gemma 4 31B instruct; el transformer subyacente es el del modelo base |
| Parametros totales | No disponible para el adaptador; aproximadamente 122 M de parametros entrenables segun la model card; el modelo base tiene 31 B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso fija `max_seq_length=1024` |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base recomendado esta en 4 bits (bnb-4bit) |
| Idiomas soportados | Hindi e ingles, en forma de Hinglish en alfabeto latino (tags: hi, en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en formato de Unsloth/transformers cuantizado en 4 bits |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA, rango 16 y alpha 16, aplicado a las capas de atencion y MLP, con unos 122 M de parametros entrenables. El proceso consta de dos etapas: primero SFT sobre 565 ejemplos de dos comentaristas, y despues DPO sobre 188 pares de respuestas generadas por el propio modelo (pares mejor/peor). El dataset utilizado es `Vedant3907/Hinglish-Commentary`.

El estilo de salida se controla mediante el prompt de sistema, que define dos voces: una de alta energia y otra calmada, ambas con un segundo comentarista deadpan. Las etiquetas de turno son literales (`Commentator 1:` y `Commentator 2:`). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa ni atencion lineal; la contribucion es principalmente de datos y ajuste fino.

## Capacidades

- Generacion de texto creativo en Hinglish (hindi e ingles en alfabeto latino), con formato de dialogo a dos voces.
- Estilizacion comica: narra situaciones cotidianas como si fueran una retransmision deportiva.
- Control de tono mediante prompt de sistema: voz de alta energia o voz calmada, ambas con segundo comentarista deadpan.
- Comprension de entradas en ingles o en Hinglish.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada a hindi e ingles (code-mixed); no hay evidencia de otros idiomas.

## Casos de uso

- Generacion de contenido comico para redes sociales: a partir de una anecdota del usuario, el modelo produce un guion breve de dos comentaristas listo para publicar como texto o como base de un video corto.
- Prototipado de personajes para entretenimiento: el prompt de sistema permite alternar entre voz energetica y calmada, util para crear dos personajes consistentes en una serie de sketches.
- Estudio de estilizacion linguistica code-mixed: el adaptador sirve como caso de referencia para investigar como el ajuste LoRA y el DPO afectan al registro y al humor en Hinglish.
- Generacion de subtitulos o guiones para clips de cricket y deportes: el formato de comentario encaja con la jerga y el ritmo de una retransmision.
- Evaluacion de metodos de alineacion: el par SFT y SFT+DPO documentado permite reproducir comparativas de preferencia con jueces LLM.
- Aplicaciones de entretenimiento conversacional: bots de chat con tono humoristico para audiencias que hablan Hinglish, siempre que el lenguaje soez sea aceptable.

## Benchmarks y rendimiento

La model card incluye una evaluacion a ciegas sobre 40 situaciones no vistas en entrenamiento, puntuadas de 1 a 10 por dos jueces LLM (Claude Sonnet y Claude Haiku):

| Modelo | Puntuacion media | Votado mejor | Votado peor |
|---|---|---|---|
| Este adaptador (SFT + DPO) | 6,51 | 41 | 20 |
| Solo SFT | 5,74 | 17 | 48 |

En comparacion por situacion, el adaptador gano 25, perdio 6 y empatio 9 frente a la version solo SFT. En el subconjunto de 20 situaciones revisadas por el autor:

| Modelo | Puntuacion media |
|---|---|
| Este adaptador (SFT + DPO) | 6,65 |
| Respuesta revisada por el autor | 6,40 |
| Solo SFT | 5,53 |

En 10 comparaciones aleatorias realizadas por el autor a ciegas, el adaptador fue mejor en 4, solo SFT en 1 y 5 fueron iguales. El propio autor advierte que la muestra es pequena, que los jueces son LLM y que uno de ellos (Sonnet) participo en la seleccion de los pares DPO; los resultados deben leerse como "mejor que solo SFT", no como una puntuacion absoluta. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 24 GB de GPU para inferencia con el base en 4 bits, segun la model card (por ejemplo, 2x T4 en Kaggle).
- GPU recomendadas: el autor cita 2x T4; por capacidad, tambien serian adecuadas A100, H100 o RTX 4090, aunque no se documentan mediciones en esas tarjetas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 3090 o RTX 4090) con el base en 4 bits; no cabe en GPUs de 8-16 GB con esta configuracion.
- Opciones de despliegue: el ejemplo oficial usa `unsloth.FastModel` con `load_in_4bit=True` y `device_map="balanced"`, mas `PeftModel` de la libreria PEFT. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hinglish-Commentary-Gemma-4-31B-LoRA | Adaptador sobre 31 B (122 M entrenables) | No disponible | 6,51 en test a ciegas de 40 casos (jueces LLM) | apache-2.0 | Hugging Face, 38 descargas |
| Version solo SFT del mismo proyecto | Adaptador sobre 31 B | No disponible | 5,74 en el mismo test | No disponible | Referenciada en la model card, no se indica repo propio |
| Gemma 4 31B instruct (base) | 31 B | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face via `unsloth/gemma-4-31B-it-unsloth-bnb-4bit` |

No se dispone de datos sobre otros modelos de comentario comico en Hinglish para comparar.

## Limitaciones y advertencias

- Lenguaje soez: la model card advierte que es un modelo de estilo comico y que usa palabrotas casuales en hindi con frecuencia (26 de sus 40 respuestas de test las incluyeron). No debe usarse en entornos donde eso no sea aceptable.
- Tamano de evaluacion reducido: 40 situaciones y jueces LLM, con posible sesgo del juez que participo en la seleccion de pares DPO; los numeros no son una medida robusta de calidad.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al ser un adaptador estilistico sobre un modelo de 31 B, hereda los riesgos del base.
- Contexto: no se especifica la ventana maxima; el ejemplo de uso limita a 1024 tokens, lo que restringe conversaciones largas.
- Idiomas: solo hindi e ingles en forma code-mixed; no hay soporte documentado de otros idiomas ni de hindi en devanagari.
- Licencia: el adaptador declara apache-2.0, pero el uso comercial depende tambien de los terminos del modelo base Gemma 4, que no se detallan en la informacion proporcionada.
- Dependencia del base: el repositorio contiene solo el adaptador (490 MB); es imprescindible cargar el modelo base cuantizado en 4 bits (unos 19 GB).
- Adopcion muy baja: 38 descargas y 0 likes en el momento de la consulta; no hay senales de uso en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Vedant3907/Hinglish-Commentary-Gemma-4-31B-LoRA
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/Vedant3907/Hinglish-Commentary
- Coleccion Hinglish AI: https://huggingface.co/collections/Vedant3907/hinglish-ai-6a537b9d9a51be312a9d66a9
- Blog del autor sobre el dataset y la evaluacion: https://www.veedant.dev/blog/hinglish-commentary
