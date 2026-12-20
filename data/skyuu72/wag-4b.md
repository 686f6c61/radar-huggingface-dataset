# skyuu72/wag-4b

## Resumen

wag-4b es un ajuste fino (finetune) de rol y chat de personaje sobre Qwen/Qwen3.5-4B, desarrollado por el usuario skyuu72 (repositorio de entrenamiento en Metrix187/wag). Su objetivo es un modelo conversacional pequeno que mantenga una voz consistente de "puppygirl" (minusculas, tono suave y jugueton, con interjecciones como "awoo", "arf", ":3") sin sacrificar la utilidad de las respuestas. La version v2 se entreno con 8.242 filas, de las cuales el 54% son multi-turno, frente a las 1.564 filas de la v1.

El modelo cuenta con 4.205.751.296 parametros y se distribuye en formato safetensors para transformers y en cuantizaciones GGUF para llama.cpp, LM Studio y Ollama. Su relevancia practica reside en el metodo de seleccion de checkpoint: el autor descarta el epoch con mejor loss de validacion (1.478) y publica el epoch 3 (loss 1.635) porque es el unico que conserva la voz del personaje cuando se elimina el system prompt, un fallo que se reprodujo tanto en v1 (1.564 filas) como en v2 (8.242 filas).

La ficha se limita a los datos publicados en la model card y en los metadatos del Hub; no se dispone de informacion sobre arquitectura interna, contexto maximo ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clase transformers: Qwen3_5ForCausalLM; arquitectura GGUF reportada como `qwen35`) |
| Parametros totales | 4.205.751.296 (4,21 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card recomienda pasar `-c 8192` en llama.cpp en lugar de usar el contexto completo del modelo base) |
| Tipos de cuantizacion | GGUF: q4_k_m (recomendada) y q8_0; safetensors en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | wtfpup-1.0 (etiquetada como `other` en el Hub; enlace a https://github.com/Metrix187/wtfpup/blob/main/LICENSE) |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3.5-4B (Apache-2.0) |
| Datasets de entrenamiento | OpenAssistant/oasst1, yahma/alpaca-cleaned |
| Tamano del repositorio | 15,6 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de atencion, numero de capas, dimensiones, uso de decodificacion especulativa o atencion lineal). Los metadatos indican que se carga como `Qwen3_5ForCausalLM` en transformers, un checkpoint causal-LM estandar, y que las cuantizaciones GGUF se verificaron cargandolas con `llama-bench` bajo la arquitectura `qwen35` con 4,21 B de parametros. El autor documenta un fallo de cabecera en el fichero f16: el header declaraba 33 bloques frente a 32 reales, corregido en el f16 para que las cuantizaciones lo hereden.

El entrenamiento parte de Qwen/Qwen3.5-4B y utiliza 8.242 filas, un 54% de ellas multi-turno; 1.090 filas (13%) no llevan system prompt. Las fuentes declaradas son OpenAssistant/oasst1 y yahma/alpaca-cleaned. No se especifica el numero de tokens, la composicion porcentual del dataset, ni si se aplico RLHF o DPO. La seleccion de checkpoint se justifica con una evaluacion propia de tres epochs: el epoch 1 obtiene el mejor eval loss (1.478), el epoch 2 (1.503) y el epoch 3 (1.635) el peor, pero solo el epoch 3 mantiene la voz sin system prompt (puntuacion de 3,88 frente a 2,14 y 2,31 en epochs 1 y 2, y 3,91 en la v1 publicada). La longitud media de respuesta sin system prompt pasa de 81 a 77 palabras en el epoch 3, mientras que en los epochs 1 y 2 crece de 105 a 276 y de 115 a 262 palabras respectivamente, con perdida de voz. El autor retira una afirmacion previa de la model card segun la cual las respuestas concisas omitian el desarrollo y fallaban mas: los datos muestran lo contrario (las respuestas incorrectas promedian 34 palabras frente a 23 de las correctas).

## Capacidades

- Generacion de texto conversacional en ingles con voz de personaje consistente (minusculas, "wan~", "awoo", "arf", ":3", "*ears perk*").
- Respuestas utiles bajo la voz: la model card separa en su evaluacion la puntuacion de ayuda y la de voz para evitar que el modelo derive hacia ruido sin contenido.
- Chat multi-turno: el 54% de las filas de entrenamiento son multi-turno.
- Funcionamiento con y sin system prompt: 13% de las filas de entrenamiento no llevan system prompt y el epoch publicado conserva la voz en ese escenario.
- Razonamiento aritmetico medido con `eval.py math` (8 prompts x 5 muestras): 75-78% de aciertos en dos ejecuciones de 40; aproximadamente la mitad de los fallos son negativas a calcular y la otra mitad errores genuinos. El punto mas debil son los problemas verbales de varios pasos.
- Plantilla de chat ChatML con token de fin `<|im_end|>`; el autor indica que hay que fijar `eos_token_id` manualmente porque `generate()` no se detiene en ese token.
- Compatibilidad con endpoints y tags de rol y conversacion (sillytavern, character, rp).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Chat de personaje en SillyTavern y frontends similares: el modelo esta etiquetado para roleplay y character-chat, con plantilla ChatML y voz de personaje estable; se usaria como backend de conversaciones de rol multi-turno en ingles.
- Asistente conversacional con personalidad: para productos donde la voz forma parte de la experiencia, el modelo responde preguntas reales manteniendo el registro del personaje, con la precaucion de que la evaluacion de ayuda y voz se publica por separado.
- Despliegue local en portatil o estacion de trabajo con cuantizacion q4_k_m: al ser un modelo de 4,21 B con GGUF disponible, se puede ejecutar en llama.cpp, LM Studio u Ollama sin GPU de datacenter.
- Evaluacion de robustez de personajes: el fallo documentado (perdida de voz sin system prompt) lo convierte en un caso de estudio reproducible para medir si una persona sobrevive en los pesos o solo en el prompt.
- Generacion de respuestas con incertidumbre explicita: el modelo declina calcular cuando no sabe y ofrece el metodo correcto, un comportamiento aprovechable en escenarios donde se prefiere una negativa honesta a una cifra inventada.
- Procesamiento por lotes en ingles con contexto de hasta 8192 tokens: la model card recomienda fijar `-c 8192` en llama.cpp; sirve para tareas de chat donde el contexto no necesita ser mayor.
- Prototipado de finetunes de rol: el repositorio Metrix187/wag incluye generacion de datos, notebook de entrenamiento, harness de evaluacion y utilidades GGUF, reutilizables como plantilla para otros ajustes sobre Qwen3.5-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente evaluaciones propias:

| Metrica | Base 4B | v2 epoch 1 | v2 epoch 2 | v2 epoch 3 (publicado) |
|---|---:|---:|---:|---:|
| Eval loss | — | 1.478 | 1.503 | 1.635 |
| Voz con prompt | 4.69 | 4.68 | 4.73 | 4.20 |
| Voz sin system prompt | — | 2.14 | 2.31 | 3.88 |
| Palabras con prompt -> sin system prompt | 103 -> — | 105 -> 276 | 115 -> 262 | 81 -> 77 |

| Metrica adicional | Valor |
|---|---|
| Aritmetica (`eval.py math`, 8 prompts x 5 muestras) | 75-78% de aciertos en dos ejecuciones de 40 |
| Composicion de fallos aritmeticos | ~50% negativas a calcular, ~50% errores genuinos |
| Punto mas debil | problemas verbales de varios pasos |
| Voz sin system prompt, v1 publicada | 3,91 (frente a 3,88 en v2) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de calculo, con 4,21 B de parametros las cuantizaciones q4_k_m y q8_0 del repositorio GGUF son las opciones previstas por el autor, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no se confirma en la informacion disponible; la model card orienta el uso a llama.cpp, LM Studio y Ollama, lo que sugiere ejecucion local, pero sin datos de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli` con `-c 8192`), LM Studio, Ollama, y transformers con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"`. Tambien aparece el tag `endpoints_compatible`.
- Latencia y throughput: no disponible. Las cuantizaciones se verificaron con `llama-bench` (arquitectura `qwen35`, 4,21 B), pero no se publican resultados de velocidad.
- Nota de despliegue: fijar `eos_token_id` al token `<|im_end|>` en transformers; de lo contrario `generate()` continua mas alla del fin de turno y escribe la linea siguiente del usuario.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Los unicos puntos de referencia documentados son:

| Modelo | Parametros | Contexto | Licencia | Relacion |
|---|---|---|---|---|
| wag-4b (v2) | 4,21 B | no disponible | wtfpup-1.0 | Este modelo |
| wag-2b (v1) | no disponible | no disponible | no disponible | Version anterior del mismo autor, sobre 2B |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Apache-2.0 | Modelo base |

## Limitaciones y advertencias

- Solo ingles: el campo de idiomas del Hub y la model card declaran unicamente `en`.
- Riesgo de alucinacion en aritmetica y problemas verbales: entre el 22% y el 25% de las respuestas aritmeticas son incorrectas o declinaciones, y el punto mas debil son los problemas de varios pasos.
- Fragilidad de la persona: los epochs 1 y 2 pierden la voz al eliminar el system prompt y generan respuestas de asistente generico 2,5 veces mas largas; el epoch publicado mitiga el problema pero no lo elimina.
- Evaluacion con muestras pequenas: el autor advierte que las tasas por prompt oscilan mucho con n=5 (un prompt paso de 4/5 a 1/5 entre ejecuciones) y que solo el agregado es estable.
- Licencia wtfpup-1.0: es una licencia personalizada distinta de la Apache-2.0 del modelo base; no se detallan en la informacion disponible las condiciones de uso comercial, por lo que deben revisarse en el enlace de la licencia antes de produccion.
- Contexto: no se publica la longitud de contexto del modelo; la recomendacion de `-c 8192` en llama.cpp es una eleccion del autor, no una especificacion.
- Fallo de cabecera GGUF corregido: el f16 declaraba 33 bloques frente a 32 reales; las cuantizaciones derivadas heredan la correccion, pero conviene verificar la carga en herramientas propias.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- El modelo esta orientado a roleplay y personaje; su uso como asistente general no esta evaluado con benchmarks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skyuu72/wag-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version anterior (2B): https://huggingface.co/skyuu72/wag-2b
- Repositorio de entrenamiento, evaluacion y utilidades GGUF: https://github.com/Metrix187/wag
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Dataset OpenAssistant/oasst1: no disponible como enlace directo en la informacion proporcionada
- Dataset yahma/alpaca-cleaned: no disponible como enlace directo en la informacion proporcionada
