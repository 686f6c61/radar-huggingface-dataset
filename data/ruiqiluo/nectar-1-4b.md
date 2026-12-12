# RuiqiLuo/Nectar-1.4B

## Resumen

Nectar-1.4B es un modelo de generacion de texto especializado en poesia, desarrollado por RuiqiLuo. Se construye a partir de EleutherAI/pythia-1.4b mediante un proceso de ajuste fino supervisado (SFT) sobre poemas generados por un modelo profesor de gran tamano (Qwen 27B) y posteriormente entrenado con GRPO (Group Relative Policy Optimization). El modelo escribe poemas cortos sobre cualquier palabra tematica, en verso libre o en formas fijas como haiku, cuartetos rimados, pareados y soneto.

El modelo resuelve un problema acotado: la generacion de poesia con estructura formal controlada. A diferencia de un modelo generalista, Nectar-1.4B ha sido entrenado especificamente para respetar el numero de lineas y la estructura de cada forma poetica, ademas de mencionar el tema solicitado. Con 1.414.647.808 parametros y una licencia Apache 2.0, es un modelo pequeno que puede ejecutarse en hardware de consumo.

Es relevante para desarrolladores e investigadores que quieran integrar generacion poetica controlada en aplicaciones, o estudiar el efecto de GRPO con recompensas basadas en reglas sobre un modelo pequeno. Su principal limitacion conocida es que no ha aprendido a rimar, aunque si respeta la estructura formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), base Pythia-1.4B |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Nectar-1.4B es un fine-tune completo de EleutherAI/pythia-1.4b, un transformer decoder-only de la familia GPT-NeoX con 1.4 mil millones de parametros. El entrenamiento se realizo en dos fases. Primero, un SFT completo durante 2 epocas sobre 52.988 poemas generados por Qwen3.8 27B (el modelo profesor), con la perdida calculada unicamente sobre el poema. Los temas se extrajeron de 9.034 sustantivos de 9 categorias de WordNet (sentimiento, animal, planta, cuerpo, comida, objeto, fenomeno, tiempo, lugar), con un 15% reservado para prueba. Cada ejemplo de entrenamiento se presento con una de 19 formulaciones distintas, redibujadas en cada epoca, y se reservaron 4 formulaciones adicionales solo para prueba.

La segunda fase consistio en 1.000 pasos de GRPO con recompensas basadas en reglas: numero de lineas correcto para la forma, rima, ausencia de repeticion, finalizacion del poema y mencion del tema. Esta fase elevo la tasa de ajuste al numero de lineas del 89% (solo SFT) al 99%. El dataset de poemas es publico (Nectar-Poems). Los pesos se guardaron con transformers 5, lo que requiere actualizar la libreria para cargarlos.

## Capacidades

- Generacion de poesia en verso libre y en formas fijas: haiku, cuartetos rimados, pareados y soneto.
- Control de estructura formal: respeta el numero de lineas y la disposicion en estrofas de cada forma.
- Mencion del tema solicitado: el entrenamiento con GRPO reforzo la inclusion explicita de la palabra tematica.
- Acepta multiples formatos de prompt: tema desnudo, `Topic: … Form: … Poem:`, o peticiones en lenguaje natural como "Write a haiku about …".
- Generacion de texto en ingles unicamente.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de poesia personalizada en aplicaciones educativas: el modelo puede producir un haiku o un soneto sobre una palabra tematica concreta, respetando la estructura formal, lo que lo hace adecuado para ejercicios de aula sobre formas poeticas.
- Prototipado de funcionalidades creativas: integrado mediante la funcion `write_poem` del repositorio, permite anadir generacion poetica a una aplicacion web o bot con una llamada simple y sin infraestructura pesada.
- Generacion de contenido para redes sociales o tarjetas: poemas cortos sobre temas concretos (estaciones, objetos, emociones) con formato controlado, utiles para publicaciones automatizadas.
- Investigacion sobre RL con recompensas basadas en reglas: el modelo sirve como caso de estudio reproducible de como GRPO mejora el cumplimiento de restricciones estructurales en modelos pequenos.
- Generacion de datos sinteticos poeticos: puede producir variaciones de poemas sobre un tema para aumentar datasets creativos, con la salvedad de que la rima no esta garantizada.
- Demostraciones y notebooks educativos: al caber en hardware de consumo y requerir solo transformers, es adecuado para talleres y tutoriales sobre fine-tuning y RLHF/GRPO.
- Aplicaciones de escritura asistida: sugiere borradores de poemas en una forma elegida que el usuario puede editar, aprovechando el cumplimiento del 99% en numero de lineas.

## Benchmarks y rendimiento

Resultados sobre 1.355 temas no vistos en entrenamiento, segun la model card:

| Modelo | Finaliza el poema | Numero de lineas ajustado a la forma | Puntuacion de rima |
|---|---:|---:|---:|
| Pythia-1.4B (sin entrenamiento) | 25% | 26% | 0,01 |
| Nectar-410M (SFT) | 100% | 80% | 0,03 |
| Nectar-1.4B solo SFT | 100% | 89% | 0,02 |
| Nectar-1.4B (SFT + GRPO) | 100% | 99% | 0,02 |
| Profesor (Qwen 27B) | no disponible | 100% | 0,67 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB.
- En cuantizacion de 8 bits: alrededor de 1,5 GB de pesos; en 4 bits: alrededor de 0,8 GB. Los tipos de cuantizacion concretos no estan documentados en la model card.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en A100 y H100 sin problema.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers (pipeline de text-generation), con la funcion `write_poem` del repositorio. No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI; al ser un GPT-NeoX estandar, es probable que funcione en vLLM, pero no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Nectar-1.4B | 1,41 B | no disponible | Apache 2.0 | Poesia con formas fijas, SFT + GRPO |
| Nectar-410M | no disponible | no disponible | no disponible | Poesia, solo SFT |
| Pythia-1.4B | 1,41 B | no disponible | Apache 2.0 | Modelo base generalista |
| Qwen 27B (profesor) | 27 B (aprox.) | no disponible | no disponible | Modelo generalista usado como profesor |

La comparativa con modelos generalistas de poesia no esta disponible en la informacion proporcionada. Frente a su modelo base Pythia-1.4B, Nectar-1.4B mejora la finalizacion del poema del 25% al 100% y el ajuste de lineas del 26% al 99%.

## Limitaciones y advertencias

- No ha aprendido a rimar: la puntuacion de rima es 0,02, frente a 0,67 del modelo profesor. Respeta la forma (numero de lineas y estrofas) pero no la rima.
- GRPO enseno al modelo a mencionar el tema, por lo que muchos poemas empiezan con "The {topic} …", lo que puede resultar repetitivo.
- Solo ingles: no soporta otros idiomas.
- Los poemas son texto generado y pueden ser extranos o incorrectos en cuanto a contenido.
- Riesgo de alucinacion y de asociaciones semanticas erroneas sobre el tema solicitado.
- No se documentan sesgos especificos, pero al entrenarse sobre poemas generados por un modelo profesor, puede heredar sesgos de este.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset y del modelo base.
- Requiere transformers 5 para cargar los pesos; con versiones anteriores puede fallar la carga.
- No dispone de contexto largo documentado ni de capacidades de tool calling, agentes o vision.

## Enlaces

- Hugging Face: https://huggingface.co/RuiqiLuo/Nectar-1.4B
- Modelo hermano Nectar-410M: https://huggingface.co/RuiqiLuo/Nectar-410M
- Dataset Nectar-Poems: https://huggingface.co/datasets/RuiqiLuo/Nectar-Poems
- Notebook de demostracion en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/RuiqiLuo/Nectar-1.4B/blob/main/Nectar_demo.ipynb
- Repositorio del proyecto (logo y codigo): https://github.com/RuiqiLuo/Nectar
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
