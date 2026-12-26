# niclasko/chipclimber

## Resumen

Chipclimber es un modelo transformer de 7,6 millones de parámetros desarrollado por niclasko que compone chiptunes al estilo NES como secuencias simbólicas de notas para las cuatro voces de la consola. El problema que resuelve es la generación de música simbólica condicionada por etiquetas: a partir de una escena ("boss", "town", etc.), un modo ("minor"), un nivel de energía ("frantic") y un BPM, produce partituras reproducibles en un sintetizador de NES.

El modelo se entrenó sobre NES-MDB, un corpus de transcripciones de bandas sonoras de juegos comerciales de NES. Es relevante porque demuestra que un modelo muy pequeño (7,6 M de parámetros, con checkpoint de 8 bits para navegador) puede aprender estructura musical suficiente para generar melodía, armonía, batería y tonalidad con un rendimiento por encima del azar en varios ejes.

La longitud de contexto está limitada a 1.536 tokens, equivalentes a entre 10 y 16 compases en pasajes densos. El proyecto es de código abierto con licencia MIT (código y pesos propios) y se distribuye como checkpoint de PyTorch, además de una versión de 8 bits para su uso en página web.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (secuencia simbólica de notas) |
| Parámetros totales | 7,6 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.536 tokens (aproximadamente 10-16 compases) |
| Tipos de cuantización | Checkpoint PyTorch (`best.pt`) y versión de 8 bits (`model.bin`) para web |
| Idiomas soportados | no disponible (modelo simbólico musical; no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y binario de 8 bits (`.bin`) |

## Arquitectura y entrenamiento

Chipclimber es un transformer de 7,6 millones de parámetros que opera sobre representaciones simbólicas de música, no sobre audio. Genera las notas para las cuatro voces del chip de sonido de NES. La model card no detalla el número de capas, cabezas de atención, dimensión de embeddings ni el esquema de tokenización de eventos musicales.

El entrenamiento se realizó sobre NES-MDB (Donahue, Mao y McAuley, 2018), un conjunto de transcripciones de bandas sonoras de juegos comerciales de NES. No se especifica el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card reporta una pérdida por token de 0,99 en el split de test sobre juegos no vistos. Como comprobación de copia, las melodías de 8 notas o más que también aparecen en las canciones de entrenamiento constituyeron el 0,1 % de la melodía generada, frente al 3 % en canciones reales de juegos no vistos.

## Capacidades

- Generación de música simbólica estilo NES condicionada por etiquetas de escena, modo (mayor/menor), nivel de energía y BPM.
- Generación de las cuatro voces del chip de sonido NES (melodía, armonía, bajo y batería, según la model card).
- Control de densidad: entre 3,9 notas por segundo (calm) y 23 notas por segundo (frantic).
- Control de tonalidad exacta: acierto del 43 % frente al 4 % esperado por azar.
- Control de modo mayor/menor: acierto del 62 % frente al 50 % esperado por azar.
- Control de registro, duración de nota y batería con acierto superior al azar (78 %, 62 % y 59 % respectivamente, frente al 33 % esperado).
- Inferencia en navegador mediante la versión de 8 bits (`model.bin`).
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Generación procedural de bandas sonoras para juegos indie: el modelo produce música NES condicionada por etiquetas de escena ("boss", "town") y BPM, lo que permite integrar música generada en tiempo de diseño sin depender de un compositor para cada nivel.
- Prototipado rápido de ideas musicales: con la CLI `chipclimber generate --scene boss --mode minor --energy frantic --bpm 160`, un desarrollador obtiene una pieza de referencia en segundos para iterar sobre la dirección musical de un proyecto.
- Herramientas creativas en navegador: la versión de 8 bits y la página web permiten a usuarios sin dependencias de Python explorar la generación de chiptunes y exportar las notas resultantes.
- Investigación en música simbólica: el modelo sirve como línea base pequeña (7,6 M de parámetros) para estudiar el control condicional sobre melodía, armonía y batería con métricas reproducibles.
- Generación de música para demos y prototipos de retroconsolas: las secuencias de notas pueden volcarse a un emulador de NES o a un reproductor de chiptune para pruebas de ROM y presentaciones.
- Aplicaciones educativas: la documentación "How it works" y el modelo permiten ilustrar cómo un transformer aprende estructura musical a partir de datos simbólicos con un presupuesto de cómputo reducido.

## Benchmarks y rendimiento

La model card reporta métricas de control condicional sobre 120 canciones con etiquetas aleatorias:

| Etiqueta | Coincidencia | Azar |
|---|---|---|
| Registro | 78 % | 33 % |
| Duración de nota | 62 % | 33 % |
| Batería | 59 % | 33 % |
| Tonalidad exacta | 43 % | 4 % |
| Mayor o menor | 62 % | 50 % |

Pérdida por token en el split de test (juegos no vistos): 0,99. Densidad generada: de 3,9 a 23 notas por segundo según el nivel de energía. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje natural.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 7,6 M de parámetros, el checkpoint en fp32 ocupa aproximadamente 30 MB y la versión de 8 bits alrededor de 7,6 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el modelo cabe incluso en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en la mayoría de CPU.
- Opciones de despliegue: el repositorio proporciona una CLI de Python (`chipclimber generate`), un checkpoint de PyTorch y una versión de 8 bits para navegador. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card no incluye tablas comparativas con otros modelos de generación de música simbólica.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chipclimber | 7,6 M | 1.536 tokens | MIT | Hugging Face + GitHub + web | no disponible comparativa |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La etiqueta de escena (boss, town, etc.), el color armónico y el movimiento melódico tienen poco o ningún efecto según la model card.
- El modelo conoce etiquetas, no lenguaje natural: la página web traduce palabras a etiquetas antes de la generación.
- Las canciones están limitadas a 1.536 tokens (aproximadamente 10-16 compases en pasajes densos).
- El modelo se entrenó sobre transcripciones de bandas sonoras de juegos comerciales de NES; esas composiciones pertenecen a sus titulares y no se incluyen en el repositorio. La licencia MIT cubre solo el código y los pesos propios y no otorga derechos sobre esa música.
- Aunque la comprobación de copia reporta un 0,1 % de melodías coincidentes de 8 notas o más (frente al 3 % en canciones reales de juegos no vistos), no se descarta semejanza con obras existentes en todos los casos.
- Es un proyecto de fans, no afiliado ni respaldado por Nintendo.
- No se dispone de información sobre sesgos del modelo en el sentido habitual de modelos de lenguaje, al tratarse de un modelo simbólico musical.
- No se documentan riesgos de alucinación en lenguaje natural; el riesgo relevante es la generación de material musical que se parezca demasiado a obras con derechos.

## Enlaces

- Hugging Face: https://huggingface.co/niclasko/chipclimber
- Demo web: https://niclasko.github.io/chipclimber/
- Explicación técnica ("How it works"): https://niclasko.github.io/chipclimber/how.html
- Código fuente: https://github.com/niclasko/chipclimber
- Dataset NES-MDB: https://github.com/chrisdonahue/nesmdb
