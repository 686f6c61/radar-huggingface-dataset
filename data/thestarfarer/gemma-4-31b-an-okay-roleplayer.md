# thestarfarer/Gemma-4-31B-an-okay-roleplayer

## Resumen

Gemma-4-31B-an-okay-roleplayer es un adaptador LoRA publicado por el usuario thestarfarer sobre el modelo base google/gemma-4-31B, orientado a la finalizacion de texto en aventuras conversacionales y roleplay escrito en ingles. El adaptador se distribuye como pesos PEFT en formato safetensors y se aplica sobre las 60 capas de texto del modelo base, sin plantilla de chat: la inferencia se realiza como completado de texto puro con codigos de hablante por linea.

Su interes tecnico reside en la documentacion del proceso de ajuste: el autor detalla la mezcla de entrenamiento (39% ficcion en prosa, 32% ficcion seriada, 12% no ficcion, 12% roleplay de foro y 5% dialogo), una barrida de rango y tasa de aprendizaje con nueve ejecuciones, y una comparacion ciega de cuatro planificaciones de LR evaluadas por jueces sobre hilos de foro. El adaptador final usa r256 con rsLoRA (alpha 362), una epoca, batch 16 y contexto de 2.176 tokens.

El repositorio ocupa 7,9 GB, no registra descargas ni likes en el momento de la consulta y no declara licencia, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, r256, alpha 362) sobre transformer google/gemma-4-31B, 60 capas de texto |
| Parametros totales | No disponible (adaptador; el modelo base es de 31B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.176 tokens en entrenamiento; 8.192 tokens recomendados en inferencia |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las proyecciones de atencion y MLP de las 60 capas de texto de Gemma-4-31B, con rango 256 y rsLoRA de alpha 362. Se entreno una epoca con batch 16, contexto de 2.176 tokens, 100 pasos de calentamiento y una tasa de aprendizaje de 7,5e-7 con coseno semirreducido hasta 2e-7, partiendo de la revision `5bbc2fb1` del modelo base. El autor publica el codigo de entrenamiento en el repositorio gemma4-31b-toolkit, que incluye tres entrenadores y un kernel de atencion global para las cabezas de 512 dimensiones de Gemma.

La mezcla de datos se selecciono con un modelo juez que puntua la prosa y penaliza el uso intensivo de vocabulario corporal y sensorial, ademas de penalizar la narracion que abre frases con pronombres o nombres propios. El autor documento una barrida de rango (128 y 256) y tasa de aprendizaje (de 2,7e-8 a 5e-6) en nueve ejecuciones de 400 pasos, y despues comparo cuatro planificaciones de LR mediante jueces ciegos que marcaban respuestas como "jugables" o no en hilos de foro. La configuracion constante de 7,5e-7 obtuvo un 83% de respuestas jugables frente al 74% del base; el coseno hasta 2e-7 obtuvo el mejor loss en tres de cuatro conjuntos de evaluacion y un 76% de respuestas jugables en un conjunto nuevo de 33 hilos, frente al 67% del base.

## Capacidades

- Completado de texto narrativo en ingles, sin plantilla de chat, con codigos de hablante por linea (`# r`, `# m`) y parada en `\n#`.
- Escritura creativa y ficcion en prosa y serializada.
- Roleplay de foro y dialogo multi-turno, con la particularidad declarada de responder en contexto sin dirigirse al ultimo mensaje del interlocutor.
- Continuacion de aventuras conversacionales (text adventures).
- No se documentan capacidades de codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Aventuras conversacionales interactivas: el adaptador esta entrenado especificamente para completar texto de ficcion interactiva con codigos de hablante, por lo que encaja en motores de texto tipo parser o libro-juego donde cada turno lo genera un jugador o el narrador.
- Roleplay de foro y comunidades de escritura colaborativa: el modelo genera respuestas jugables (el 76% segun la evaluacion del autor) que permiten al siguiente participante continuar la escena.
- Generacion de ficcion seriada: el 32% de la mezcla de entrenamiento es ficcion seriada, lo que lo hace adecuado para continuar capitulos con coherencia de personajes a lo largo de varios turnos dentro de la ventana de 8.192 tokens.
- Prototipado de narrativa asistida: util para generar borradores de escenas y dialogos que un autor edita despues, con control fino mediante temperatura 1,1, min_p 0,05 y penalizacion de repeticion 1,05 sobre 128 tokens.
- Evaluacion de tecnicas de ajuste LoRA: el repositorio documenta barridas de rango, LR y planificaciones, y sirve como referencia reproducible para investigar el compromiso entre loss y calidad percibida en adaptadores.
- Simulacion de conversaciones para pruebas de guiones: el formato de codigos de hablante permite generar dialogos entre dos o mas personajes de forma controlada sin plantilla de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta evaluaciones propias basadas en jueces ciegos sobre respuestas a hilos de foro:

| Modelo | Jugables | Jugables y bien escritas |
|---|---:|---:|
| Base (gemma-4-31B) | 67% | 52% |
| 7,5e-7 coseno a 2e-7 | 76% | 62% |
| 7,5e-7 constante | 72% | 57% |
| 2e-7 constante | No disponible en el extracto | No disponible en el extracto |

En la primera lectura sobre hilos de foro, la configuracion constante de 7,5e-7 alcanzo un 83% de respuestas jugables frente al 74% del base.

## Requisitos de hardware

- El adaptador pesa 7,9 GB en el repositorio, pero la inferencia requiere cargar el modelo base google/gemma-4-31B completo.
- VRAM estimada para el modelo base en precision completa (bf16): aproximadamente 62 GB; en cuantizacion de 8 bits, unos 31 GB; en 4 bits, unos 16-18 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o varias GPU en paralelo. Para cuantizacion de 4 bits, una RTX 4090 de 24 GB o una A6000 de 48 GB.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre el modelo base en transformers; no se documentan conversiones a GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-an-okay-roleplayer | 31B (base) + LoRA r256 | 8.192 tokens en inferencia | Roleplay y ficcion interactiva en ingles | No disponible | Hugging Face, 0 descargas |
| Ministral-3-14B-lil-logbook (thestarfarer) | 14B (base) + LoRA | No disponible | Roleplay y ficcion | No disponible | Hugging Face |
| Ripple-65B-lil-logbook (thestarfarer) | 65B (base) + LoRA | No disponible | Roleplay y ficcion | No disponible | Hugging Face |

Los dos adaptadores del mismo autor son los comparables mas directos, ya que comparten metodologia de seleccion de datos y evaluacion por jueces. El autor indica que en Ripple el 30% del texto de entrenamiento era dialogo y roleplay de foro, mientras que en Gemma esa proporcion se redujo al 17% para evitar respuestas compuestas solo de dialogo.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta ningun otro idioma.
- No usa plantilla de chat: requiere formato de codigos de hablante por linea y parada en `\n#`, lo que complica su integracion en pilas de chat estandar.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor y a la licencia del modelo base google/gemma-4-31B.
- El autor documenta que la penalizacion de repeticion de 1,1 perjudica a los adaptadores mucho mas que al modelo base; la configuracion recomendada usa 1,05 sobre 128 tokens.
- El conjunto de evaluacion inicial no representaba la distribucion de entrenamiento (26% de frases narrativas abiertas con pronombre o nombre frente al 9-13% del entrenamiento), por lo que las cifras de la primera comparacion deben tomarse con cautela.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al ser un adaptador de ficcion, la coherencia factual no es un objetivo de entrenamiento.
- El repositorio no registra descargas ni likes, y no hay evidencia de uso en produccion por terceros.
- La calidad percibida depende de los jueces del autor; no hay benchmarks estandar que permitan comparacion objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thestarfarer/Gemma-4-31B-an-okay-roleplayer
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Codigo de entrenamiento: https://github.com/thestarfarer/gemma4-31b-toolkit
- Trabajo previo (Ministral 14B): https://huggingface.co/thestarfarer/Ministral-3-14B-lil-logbook
- Trabajo previo (Ripple 65B): https://huggingface.co/thestarfarer/Ripple-65B-lil-logbook
- Registro del mecanismo de penalizacion de repeticion: https://huggingface.co/thestarfarer/Ripple-65B-lil-logbook#7-the-repetition-penalty-mechanism
