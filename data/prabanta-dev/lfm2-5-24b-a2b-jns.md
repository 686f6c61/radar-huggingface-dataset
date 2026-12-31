# prabanta-dev/LFM2.5-24B-A2B-JNS

## Resumen

LFM2.5-24B-A2B-JNS es una conversion al formato JNS del modelo LiquidAI/LFM2.5-24B-A2B, un transformer de mezcla de expertos (MoE) desarrollado por Liquid AI. La conversion la firma el autor prabanta-dev dentro del proyecto Janas, un motor de inferencia en C orientado a ordenadores convencionales, con o sin GPU. El archivo resultante pesa 14,53 GB y corresponde a una cuantizacion Q4_K_M del GGUF oficial de Liquid AI, reescrita en el orden que lee Janas-LLM con la herramienta gguf2jns.

El modelo resuelve el problema de ejecutar localmente un MoE de 24.000 millones de parametros con solo 2.000 millones activos por token, manteniendo los expertos en disco y leyendo unicamente los que necesita cada texto. Segun la model card, consta de 64 expertos por capa, de los que cada token activa 4, tras dos capas densas, con convoluciones cortas en 30 de sus 40 capas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

La relevancia practica reside en la disponibilidad: los ficheros solo los lee Janas-LLM y la model card advierte de que no son compatibles con la version actual de Janas y Brebus (2026-12-28) ni con anteriores, porque la arquitectura lfm2moe se lee a partir de la siguiente release; hasta entonces hace falta una build de la rama develop. La licencia es la LFM Open License v1.0, no Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 64 expertos por capa, 4 activos por token, dos capas densas y convoluciones cortas en 30 de 40 capas; arquitectura identificada como lfm2moe |
| Parametros totales | 24B (denominacion del modelo; no se detalla el recuento exacto en la informacion) |
| Parametros activos | 2B (denominacion del modelo A2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (origen GGUF); el fichero JNS derivado ocupa 14,53 GB |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia: other, license_name lfm1.0) |
| Formato de pesos | JNS (formato propietario de Janas-LLM); convertido desde GGUF Q4_K_M |

Otros datos tecnicos presentes en la informacion:

| Dato | Valor |
|---|---|
| Fichero | lfm2.5-24b-a2b-q4km.jns, 14,53 GB |
| SHA-256 del JNS | a2206380024886ee2ebab58e8eb4ba048e17c723d15e4ae665f427e8d1ba4935 |
| SHA-256 del GGUF de origen | d3334405b96228eb9908cdebb5c6194908f2da64282bda852afc3a3910c64e7d (revision d790f111) |
| Repo base | LiquidAI/LFM2.5-24B-A2B-GGUF, fichero LFM2.5-24B-A2B-Q4_K_M.gguf |
| Tamano del repo | 14,5 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es lfm2moe: una mezcla de 64 expertos por capa de la que cada token toma 4, precedida por dos capas densas, e incorpora convoluciones cortas en 30 de sus 40 capas. El modelo base pertenece a Liquid AI y esta etiquetado como modelo de tipo liquid. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos no estan disponibles.

La conversion no modifica los pesos: nada se ha reentrenado ni podado. El fichero es el GGUF cuantizado por Liquid AI, reescrito por gguf2jns en el orden de lectura de Janas con los metadatos conservados. Sobre el comportamiento, la informacion indica que el modelo siempre razona antes de responder (su plantilla abre el razonamiento) y que invoca herramientas mediante una notacion propia, una lista de llamadas en Python. Janas-LLM mantiene los expertos en disco y lee solo los necesarios para cada texto.

## Capacidades

- Generacion de texto con plantilla de chat propia, interpretada por Janas-LLM de forma equivalente a Jinja2 (36 conversaciones de 36 comprobadas).
- Razonamiento previo obligatorio a la respuesta, abierto siempre por la plantilla del modelo.
- Llamada a herramientas con una notacion propia de lista de llamadas en Python.
- Ejecucion local en CPU, GPU y NPU: cuantizado a Q4_K_M y leido por un motor en C.
- Multilingue: la model card menciona una prueba del tokenizador con texto de nueve sistemas de escritura, emoji, rachas de espacios, marcas combinantes, joiners y contracciones, con coincidencia de 622 de 622 tokens frente a llama.cpp. No se enumeran los idiomas soportados.
- Asistencia de expertos en disco: seleccion de expertos por token, lo que permite inferencia en equipos con poca memoria.
- No se documentan capacidades de vision, audio, codigo, matematicas ni agentes multietapa en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles: con 14,53 GB en disco y 2B parametros activos por token, el modelo puede ejecutarse en ordenadores sin GPU dedicada mediante Janas-LLM, que lee solo los expertos necesarios, lo que reduce la memoria residente necesaria durante la generacion.
- Equipos con GPU integrada o NPU: la model card reporta resultados en Intel Core Ultra 9 185H con Arc GPU y AI Boost NPU, de modo que es una opcion para estaciones de trabajo ligeras que combinan CPU, GPU y NPU.
- Razonamiento asistido con trazas: al abrir la plantilla su propio bloque de razonamiento, encaja en tareas donde el usuario necesita ver el paso a paso antes de la respuesta, como depuracion de configuraciones o analisis de textos largos.
- Integracion con herramientas locales mediante llamadas en formato de lista de Python: util para pipelines que exponen funciones del sistema al modelo y registran las llamadas en el propio flujo de conversacion.
- Prototipado de motores de inferencia: la model card documenta comparativas de logits frente a llama.cpp a partir de las mismas pesas cuantizadas, por lo que sirve para validar implementaciones de MoE en CPU, GPU y NPU.
- Evaluacion de cuantizacion Q4_K_M en produccion: al estar derivado del GGUF Q4_K_M de Liquid AI, permite medir la degradacion practica de una cuantizacion de 4 bits en un MoE de 24B con solo 2B activos.
- Despliegue en entornos air-gapped: los ficheros JNS son autocontenidos y se leen sin conexion con Janas-LLM, lo que facilita ejecuciones aisladas en laboratorios o fabricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se includen datos de coincidencia de tokens y logits frente a llama.cpp sobre una conversacion de 300 tokens generada por LFM2.5-2.6B, a partir del mismo fichero GGUF y comprobados el 31 de diciembre de 2026 con llm_eval frente a llama.cpp en el commit 4ce0974e7:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token mas probable igual que llama.cpp |
|---|---|
| CPU, token a token | 288 de 300 |
| CPU, bloques de 64 | 245 de 256 |
| Productos GPU, bloques de 64 | 247 de 256 |
| GPU, pasada completa, bloques de 64 | 244 de 256 |
| GPU, pasada completa, token a token | 291 de 300 |
| GPU como tarjeta con memoria propia, token a token | 289 de 300 |
| NPU, 40 de 40 capas completas (FP16), bloques de 64 | 249 de 256 |
| GPU y NPU juntas, bloques de 64 | 248 de 256 |

La informacion precisa que, en algunas posiciones del texto (21, 23 y 24), la eleccion de expertos queda empatada, con diferencias de logits de hasta 9,6 respecto a llama.cpp y de 6 a 13 entre dos calculos del propio Janas-LLM (CPU con claves de 8 y de 16 bits, y GPU). No se midieron cifras de velocidad.

## Requisitos de hardware

- Almacenamiento: 14,53 GB para el fichero JNS; el repositorio completo ocupa 14,5 GB.
- VRAM o memoria estimada para inferencia: no disponible como cifra explicita. Al ser Q4_K_M de un MoE de 24B con 2B activos, los expertos no seleccionados pueden permanecer en disco segun el propio diseno de Janas-LLM.
- GPUs recomendadas: no disponible; la model card solo reporta resultados en Intel Core Ultra 9 185H con Arc GPU y AI Boost NPU.
- Cabe en GPU de consumo: la informacion no confirma modelos concretos (RTX 4090, etc.); la prueba documentada usa GPU integrada y NPU de portatil.
- Opciones de despliegue: unicamente Janas-LLM (motor en C de prabanta-dev/janas). El formato JNS no es compatible con llama.cpp, vLLM, Ollama ni TGI. Para una build valida hay que usar la rama develop de Janas hasta la siguiente release.
- Latencia y throughput: no medidas para este modelo; la model card lo declara expresamente. La NPU en FP16 cubre 40 de 40 capas en las pruebas, pero sin cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI/LFM2.5-24B-A2B (GGUF Q4_K_M) | 24B (2B activos) | no disponible | Base de la comparativa de logits frente a llama.cpp | LFM Open License v1.0 | GGUF para llama.cpp y otros motores |
| LFM2.5-24B-A2B-JNS | 24B (2B activos) | no disponible | Coincidencia de token mas probable con llama.cpp: 288/300 en CPU token a token y 245/256 en CPU por bloques | LFM Open License v1.0 | Solo Janas-LLM |
| LFM2.5-2.6B | no disponible | no disponible | Usado para generar el texto de prueba de 300 tokens | no disponible | no disponible |

No se dispone en la informacion de otros modelos comparables del mismo tamano o tarea con datos verificables.

## Limitaciones y advertencias

- Compatibilidad restringida: incompatible con Janas y Brebus (2026-12-28) y versiones anteriores; la arquitectura lfm2moe se lee a partir de la siguiente release y hasta entonces requiere la rama develop de Janas.
- Formato propietario: los ficheros solo los lee Janas-LLM, por lo que no son utilizables en otros motores de inferencia.
- Licencia: LFM Open License v1.0; el uso comercial solo se concede a quien factura menos de 10 millones de dolares anuales (seccion 5). La redistribucion exige copia de la licencia y aviso de cambios (seccion 4b).
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fiabilidad, ni datos de benchmarks que la acoten.
- Posibles discrepancias numericas: en posiciones con empate en la seleccion de expertos, los logits pueden diferir hasta 9,6 frente a llama.cpp y de 6 a 13 entre calculos del propio motor.
- El modelo siempre razona antes de responder, lo que anade tokens de salida y consume contexto; la longitud de contexto del modelo no esta disponible.
- No hay idiomas soportados publicados ni evaluaciones por idioma; la prueba del tokenizador cubre nueve sistemas de escritura, pero no mide calidad.
- Estabilidad del motor: la documentacion remite a una rama de desarrollo, sin version estable; en produccion obliga a fijar una revision concreta de Janas.
- Cero traccion verificada en el momento de la consulta (0 descargas, 0 likes) y fecha de creacion del repositorio el 31-12-2026, sin historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/LFM2.5-24B-A2B-JNS
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- GGUF de origen: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Repositorio Janas (motor Janas-LLM): https://github.com/prabanta-dev/janas
- Rama develop de Janas: https://github.com/prabanta-dev/janas/tree/develop
- Licencia en el repositorio (fichero LICENSE de la LFM Open License v1.0): https://huggingface.co/prabanta-dev/LFM2.5-24B-A2B-JNS/blob/main/LICENSE
