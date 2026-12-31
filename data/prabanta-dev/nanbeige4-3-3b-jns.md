# prabanta-dev/Nanbeige4.3-3B-JNS

## Resumen

Nanbeige4.3-3B-JNS es una conversion del modelo Nanbeige4.3-3B (desarrollado por Nanbeige, BOSS Zhipin) al formato JNS, el formato propietario del motor de inferencia en C Janas-LLM, creado por el proyecto Janas (prabanta-dev). El modelo base es un LLM de 3.000 millones de parametros orientado a generacion de texto, y esta version es una cuantizacion Q4_K_M reempaquetada, sin reentrenamiento ni poda, para su uso en equipos de sobremesa, con o sin GPU.

Su relevancia radica en la portabilidad: los archivos JNS pueden ejecutarse en CPU, GPU (Arc) y NPU en un mismo equipo, con una verificacion de equivalencia frente a llama.cpp sobre los mismos pesos cuantizados. La model card reporta coincidencia de token mas probable en 293 de 300 posiciones (token a token en CPU) y 252 de 256 en bloques de 64 tokens en CPU, GPU y NPU. Es un modelo de nicho, de interes para quienes evaluan motores de inferencia alternativos en hardware cotidiano.

La informacion publicada es escasa: no se detallan datos de entrenamiento, arquitectura interna del modelo base ni benchmarks estandar, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 22 capas reutilizadas dos veces (segun la model card); detalles del modelo base no disponibles |
| Parametros totales | 3.000 millones (denominacion 3B del modelo base) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (archivo JNS derivado del GGUF Q4_K_M de Nanbeige) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato de Janas-LLM); el modelo base se distribuye en GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo tiene 22 capas que se ejecutan dos veces con los mismos pesos: cada token lee los pesos dos veces en cualquier motor. Janas-LLM mantiene los pesos una sola vez en el archivo, una vez en memoria y una vez en la NPU, donde el grafo de una capa le sirve en ambos bucles. No se proporcionan detalles sobre el tipo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si el modelo base recibio RLHF, DPO u otra fase de alineamiento.

La conversion a JNS no implico reentrenamiento ni poda: el archivo es el GGUF cuantizado por Nanbeige (`Nanbeige4.3-3B-Q4_K_M.gguf`, revision `fe50591c`), reescrito por la herramienta `gguf2jns` de Janas-LLM en el orden que lee el motor, con los metadatos conservados. El tokenizador es el SentencePiece original (por puntuaciones), y la model card reporta que reproduce los tokens de llama.cpp en 265 de 265 posiciones de un texto de prueba con nueve sistemas de escritura, emoji y secuencias de espacios. El interprete de plantillas de chat de Janas-LLM renderiza igual que Jinja2 en 36 de 36 conversaciones; el razonamiento se puede activar o desactivar y las herramientas se invocan en la notacion XML del modelo.

## Capacidades

- Generacion de texto conversacional mediante la plantilla de chat del modelo base.
- Modo de razonamiento activable o desactivable (etiquetas think segun la model card).
- Llamada a herramientas (tool calling) en la notacion XML propia del modelo.
- Inferencia local en CPU, GPU y NPU con el motor Janas-LLM.
- Ejecucion en hardware de consumo sin GPU dedicada, segun el enfasis del autor en `cpu-inference`.
- Compatibilidad verificada con llama.cpp a nivel de logits para el mismo archivo GGUF.
- Capacidades multilingues: no disponibles (los idiomas soportados no se detallan).

## Casos de uso

- Inferencia local en portatiles sin GPU dedicada: el archivo JNS de 2,79 GB cabe en memoria RAM y se ejecuta en CPU con una coincidencia de token mas probable verificada frente a llama.cpp en 293 de 300 posiciones, lo que permite usar un modelo de 3B en equipos de consumo.
- Experimentacion con motores de inferencia alternativos: investigadores que comparan Janas-LLM con llama.cpp pueden usar este modelo como caso de prueba reproducible, dado que el autor publica las comprobaciones de equivalencia de logits y perplexidad (2,70 en la conversacion de prueba).
- Despliegue en equipos Intel con NPU: la model card reporta ejecucion de capas completas en FP16 sobre la NPU (AI Boost del Core Ultra 9 185H) con 252 de 256 coincidencias en bloques de 64 tokens, util para prototipos de baja latencia en ese tipo de portatiles.
- Agentes conversacionales sencillos con llamada a herramientas: el modelo soporta tool calling en notacion XML, adecuado para prototipos de asistentes locales que invocan funciones externas.
- Generacion de texto en entornos con restricciones de licencia: al ser Apache 2.0 (tanto el modelo base como la conversion), puede integrarse en productos comerciales sin obligaciones copyleft sobre los pesos.
- Evaluacion de cuantizacion Q4_K_M en modelos de 3B: util para medir el impacto de la cuantizacion en calidad frente al modelo original en FP16/BF16, comparando logits y perplexidad con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comprobaciones de equivalencia numerica con llama.cpp, no de calidad:

| Prueba (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Resultado |
|---|---|
| CPU, token a token, coincidencia de token mas probable con llama.cpp | 293 de 300 posiciones |
| CPU, bloques de 64 tokens | 252 de 256 |
| GPU, bloques de 64 tokens | 252 de 256 |
| GPU, pasada completa | logits identicos byte a byte a los de la CPU |
| NPU, capas completas en FP16, bloques de 64 tokens | 252 de 256 |
| GPU y NPU combinadas, bloques de 64 tokens | 252 de 256 |
| Tokenizador frente a llama.cpp (texto multiescritura) | 265 de 265 |
| Plantilla de chat frente a Jinja2 | 36 de 36 conversaciones |

No se midieron velocidades (tokens por segundo) para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo JNS ocupa 2,79 GB; la model card menciona ademas una copia en memoria y una copia en la NPU, por lo que conviene prever al menos 6-8 GB de memoria total en el equipo.
- GPU recomendadas: la model card cita una GPU Arc integrada en el Intel Core Ultra 9 185H; no se especifican requisitos minimos de GPU dedicada.
- Cabe en GPU de consumo: si, dado el tamano de 2,79 GB, aunque no se detallan modelos concretos (RTX 4090, etc.) en la informacion disponible.
- Motor de despliegue: exclusivamente Janas-LLM (motor en C del proyecto Janas), en una build de la rama `develop` posterior a la version 0.2 que lea la arquitectura `nanbeige`. El modelo no es compatible con la release actual de Janas y Brebus (2026-12-28) ni con anteriores.
- Alternativa: el modelo base `Nanbeige/Nanbeige4.3-3B-GGUF` puede ejecutarse en llama.cpp (la model card cita el commit 4ce0974e7 como referencia de comparacion).
- Latencia y throughput: no medidos segun la model card.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria con datos de rendimiento. El unico punto de comparacion documentado es el modelo base Nanbeige4.3-3B y su version GGUF:

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| prabanta-dev/Nanbeige4.3-3B-JNS | 3B | no disponible | JNS (Q4_K_M) | Apache 2.0 | Sin benchmarks; equivalencia con llama.cpp en 293/300 tokens |
| Nanbeige/Nanbeige4.3-3B-GGUF (base cuantizado) | 3B | no disponible | GGUF (Q4_K_M) | Apache 2.0 | No disponible en esta ficha |
| Nanbeige/Nanbeige4.3-3B (original) | 3B | no disponible | No disponible | Apache 2.0 | No disponible en esta ficha |

## Limitaciones y advertencias

- Compatibilidad restringida: el modelo solo se lee con Janas-LLM a partir de una build de la rama `develop`; la release actual de Janas y Brebus (2026-12-28) y las anteriores no lo soportan.
- Formato propietario: los archivos JNS no son intercambiables con llama.cpp ni otros motores; para usar el modelo en llama.cpp hay que recurrir al GGUF original.
- Sesgos: no disponibles; no hay informacion sobre los datos de entrenamiento ni evaluaciones de sesgo.
- Alucinacion: no hay evaluaciones de fiabilidad ni de tendencia a alucinar publicadas; al ser un modelo de 3B en cuantizacion Q4_K_M, conviene validar sus salidas antes de usarlo en produccion.
- Contexto: no se ha publicado la longitud de contexto; no debe asumirse que soporte ventanas largas.
- Idiomas: no disponibles; la model card menciona un texto de prueba con nueve sistemas de escritura, pero no declara idiomas soportados oficialmente.
- Licencia: Apache 2.0 permite uso comercial sin obligaciones copyleft sobre los pesos; el motor Janas-LLM esta bajo GPL-3.0-or-later, licencia que, segun la model card, no se aplica a estos archivos.
- Repositorio de muy baja adopcion (0 descargas, 0 likes en la fecha de consulta) y validacion limitada a un unico equipo de prueba (Intel Core Ultra 9 185H).
- No se han medido velocidades de inferencia: no hay datos de tokens por segundo para planificar cargas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/prabanta-dev/Nanbeige4.3-3B-JNS
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Version GGUF del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Repositorio del proyecto Janas: https://github.com/prabanta-dev/janas
- Rama develop de Janas: https://github.com/prabanta-dev/janas/tree/develop
