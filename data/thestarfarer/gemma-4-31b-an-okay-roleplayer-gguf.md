# thestarfarer/Gemma-4-31B-an-okay-roleplayer-gguf

## Resumen

Gemma-4-31B-an-okay-roleplayer-gguf es una cuantizacion en formato GGUF del modelo ajustado Gemma-4-31B-an-okay-roleplayer, publicado por el usuario thestarfarer. Se trata de un LoRA r256 rsLoRA fusionado sobre el modelo base google/gemma-4-31B, especializado en completado de texto para ficcion interactiva, roleplay de foro y escritura creativa en ingles. El adaptador se aplico sobre las 60 capas de texto, concretamente en todas las proyecciones de atencion y MLP.

El modelo no emplea plantilla de chat: funciona como completado de texto puro con codigos de hablante por linea (por ejemplo, `# r` y `# m`) y se detiene en `\n#`. Su rasgo distintivo, segun el autor, es la capacidad de responder en contexto sin abordar necesariamente el ultimo mensaje del usuario, algo util en hilos de roleplay donde varios personajes intervienen de forma asincrona.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no se declara licencia y la model card esta truncada. Aun asi, documenta un caso interesante de ajuste fino con LoRA sobre una familia de modelos de 31B y de su distribucion en GGUF para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, 60 capas de texto; atencion con cabezas de 512 dimensiones segun la model card) |
| Parametros totales | 30.697.345.596 (aproximadamente 30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de muestreo recomendada; contexto de entrenamiento del adaptador: 2.176 tokens |
| Tipos de cuantizacion | GGUF (no se detallan los niveles concretos incluidos en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 113,7 GB; el adaptador LoRA esta fusionado en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B, un transformer de 60 capas de texto con cabezas de atencion de 512 dimensiones. Sobre el se entreno un adaptador LoRA de rango 256 con rsLoRA y alpha 362, aplicado a todas las proyecciones de atencion y MLP de las 60 capas. El entrenamiento consistio en una epoca con batch 16, contexto de 2.176 tokens y 100 pasos de calentamiento, seguido de un LR de 7,5e-7 con coseno medio hasta 2e-7. La revision base utilizada fue `5bbc2fb1`.

La mezcla de entrenamiento (24 de noviembre a 11 de diciembre) se compone de ficcion en prosa (39%), ficcion seriada (32%), no ficcion (12%), roleplay de foro (12%) y dialogo (5%). Los pasajes se seleccionaron mediante la puntuacion de prosa de un modelo juez, con penalizaciones por abuso de vocabulario corporal y sensorial y por narracion que abre frases con pronombres o nombres propios. El autor documento barridos de rango y LR, comparativas a ciegas de jugabilidad de respuestas y una evaluacion adicional sobre texto no visto; parte de los resultados se descartaron por un problema metodologico con la penalizacion de repeticion.

## Capacidades

- Generacion de texto en ingles orientada a ficcion, prosa creativa y roleplay de foro.
- Completado de texto puro sin plantilla de chat, con codigos de hablante por linea y parada en `\n#`.
- Escritura de dialogos multi-personaje con intervenciones asincronas.
- Capacidad declarada de responder en contexto sin referirse directamente al ultimo mensaje recibido.
- Ajuste fino para continuar hilos narrativos y escenas interactivas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Ficcion interactiva y libros-juego: el modelo continua escenas a partir de codigos de hablante, lo que permite construir aventuras conversacionales donde el lector alterna con varios personajes sin plantilla de chat.
- Roleplay de foro asincrono: su capacidad declarada de no abordar el ultimo mensaje encaja con hilos donde los turnos no siguen un orden estricto y cada personaje responde a lo que le corresponde.
- Generacion de dialogos para guiones: con temperatura 1,1 y min_p 0,05, el modelo produce intercambios entre personajes que pueden servir como borrador para narrativa o guion.
- Prototipado de narrativa ramificada: el formato de codigos por linea facilita generar ramas alternativas de una misma escena y comparar continuaciones.
- Experimentacion academica con LoRA: el repositorio documenta hiperparametros, mezcla de datos y evaluaciones, lo que lo convierte en referencia para estudiar ajuste fino de modelos de 31B en tareas creativas.
- Inferencia local en ingles: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con suficiente memoria, aunque el tamano del repo (113,7 GB) sugiere cuantizaciones de alta precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye evaluaciones internas del autor:

| Evaluacion | Resultado |
|---|---|
| Respuestas "jugables" en hilos de foro (LR 2e-7 constante) | 78% frente a 74% del modelo base |
| Respuestas "jugables" (LR 7,5e-7 constante) | 83% |
| Respuestas "jugables" (LR 7,5e-7 coseno a 2e-7) | 82% frente a 83,5% del constante en la misma lectura |
| LR 2,5e-6 con decaimiento | Peor perdida que el base en ambos conjuntos de ficcion hacia el paso 600 de 2.112 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 30,7B parametros, una cuantizacion de 4 bits rondaria los 16-18 GB y una de 8 bits los 30-32 GB, pero el repo de 113,7 GB indica que incluye variantes de mayor precision.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar ejecucion comoda en A100 80 GB o H100, y en consumer GPU de 24 GB solo con cuantizaciones agresivas.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y Ollama; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia del Hub. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-an-okay-roleplayer-gguf | 30,7B | 8.192 (config. recomendada) | Roleplay y ficcion, GGUF | no disponible | Hugging Face, 0 descargas |
| thestarfarer/Ministral-3-14B-lil-logbook | 14B (aprox.) | no disponible | Roleplay y ficcion | no disponible | Hugging Face |
| thestarfarer/Ripple-65B-lil-logbook | 65B (aprox.) | no disponible | Roleplay y ficcion | no disponible | Hugging Face |
| google/gemma-4-31B | 31B (aprox.) | no disponible | Modelo base generalista | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No usa plantilla de chat: requiere un formato especifico de codigos de hablante y parada en `\n#`, lo que limita su integracion directa en pipelines conversacionales estandar.
- La licencia no esta declarada, por lo que no puede asumirse uso comercial sin verificar la licencia del modelo base google/gemma-4-31B.
- Riesgo de alucinacion no evaluado; al ser un modelo de completado creativo, no es adecuado para tareas factuales sin verificacion.
- La model card esta truncada y faltan datos de cuantizacion, benchmarks estandar y requisitos de hardware.
- El autor documenta que parte de sus evaluaciones se descartaron por un problema con la penalizacion de repeticion, lo que reduce la solidez de las conclusiones publicadas.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad.
- El contexto de entrenamiento del adaptador (2.176 tokens) es muy inferior a la ventana recomendada de 8.192, por lo que el rendimiento mas alla de ese rango no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thestarfarer/Gemma-4-31B-an-okay-roleplayer-gguf
- Modelo base ajustado: https://huggingface.co/thestarfarer/Gemma-4-31B-an-okay-roleplayer
- Modelo original google/gemma-4-31B: https://huggingface.co/google/gemma-4-31B
- Codigo de entrenamiento: https://github.com/thestarfarer/gemma4-31b-toolkit
- Trabajo previo Ministral 14B: https://huggingface.co/thestarfarer/Ministral-3-14B-lil-logbook
- Trabajo previo Ripple 65B: https://huggingface.co/thestarfarer/Ripple-65B-lil-logbook
- Registro de Ripple (mecanismo de penalizacion de repeticion): https://huggingface.co/thestarfarer/Ripple-65B-lil-logbook#7-the-repetition-penalty-mechanism
