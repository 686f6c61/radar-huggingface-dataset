# SLM-Records/Phocinae__Pagophilus

## Resumen

Phocinae-Pagophilus-v1 es un modelo de decisión estructurada en chino desarrollado por SLM-Records (publicado bajo el prefijo de repositorio `Phocinae`). No es un modelo generativo: recibe un estado (`state`, en JSON o cadena) y un menú de candidatos, y devuelve una distribución de probabilidad y un `argmax` por cada candidato, con coste de salida en tokens igual a cero. Resuelve tres tipos de tarea: elección (`choice`), puntuación ordinal (`score`) y compuerta sí/no (`noul`).

Con 148.722.049 parámetros en fp32 (140.408.640 de tronco y 8.313.409 de cabeza de decisión), el modelo está pensado para ejecutarse en local, en CPU o GPU, con una ventana de 2.048 tokens para el estado y 192 tokens para la pregunta más los candidatos. Su relevancia actual radica en el nicho de puertas de seguridad y enrutado de acciones en agentes y flujos de trabajo: sustituye llamadas a un LLM generativo por una pasada discriminativa con probabilidades calibradas y verificables, a un coste de inferencia muy bajo.

La métrica principal declarada es face3q con media de tres semillas de 0,8906 (n = 17.317), con un mejor seed seleccionado de 0,8977. El autor advierte explícitamente de que la cara en inglés y las caras de dominio cruzado están cerca de la línea de azar, por lo que el modelo solo debe considerarse validado en el objetivo chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo MLM con cabeza de decisión (2 capas de encoder Transformer, 3 embeddings de tipo de tarea y scorer) |
| Parametros totales | 148.722.049 (tronco 140.408.640 + cabeza 8.313.409), fp32 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens para `state` (truncado por la cola si se excede); 192 tokens para pregunta y candidatos |
| Tipos de cuantizacion | No disponible (el autor publica y evalúa únicamente en fp32) |
| Idiomas soportados | Chino (zh) como superficie objetivo; inglés solo como prueba de estrés de dominio cruzado, no validado como capacidad |
| Licencia | Apache-2.0 (código, pesos y tokenizer) |
| Formato de pesos | Pesos PyTorch (`pytorch`, `custom_code`); repositorio de 1,8 GB, directorio de ~1,777 GB |

Especificaciones adicionales del tronco: `d=576`, 26 capas, 9 cabezas, `head_dim=64`, FFN de 2.304, vocabulario de 64.000 tokens (`tokenizer/sds64k.json`), RoPE con theta de 160.000 y embeddings atados.

## Arquitectura y entrenamiento

El tronco es un Transformer bidireccional entrenado con objetivo MLM, con normalización por RoPE (theta = 160.000) y embeddings atados entre entrada y salida. Sobre él se monta una cabeza de decisión específica: un encoder Transformer de 2 capas, tres embeddings que codifican el tipo de tarea (`choice`, `score`, `noul`) y un scorer que produce una probabilidad por candidato en una sola pasada de avance. El modelo no realiza planificación multietapa, no llama a herramientas y no emite texto libre.

Los pesos del tronco y de la cabeza se entrenaron desde cero: el autor declara explícitamente que no hay linaje de pesos de terceros ni destilación, y que no participaron torres de visión ni de audio. No se indica en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documentan atributos de diseño relacionados con la fiabilidad de la decisión: invarianza al orden de las opciones (`option-order-invariance`), calibración de probabilidades (`calibration`) y evaluación con tres semillas sobre un conjunto de 17.317 ejemplos (`face3q`), con métricas de entropía cruzada suave (CE soft = 0,9306) y ECE de 0,0858 para el seed s44.

## Capacidades

- Elección de siguiente acción (`choice`): puntúa una lista de 2 a 24 candidatos y devuelve probabilidad por candidato más `argmax`.
- Puntuación ordinal (`score`): asigna una valoración discreta de una escala, por ejemplo 1 a 5.
- Compuerta booleana (`noul`): decide entre permitir o bloquear una operación a partir de un estado JSON.
- Salida sin tokens generados: la respuesta es una distribución de probabilidad sobre los candidatos, lo que permite umbralización y revisión humana.
- Calibración de probabilidades e invarianza al orden de opciones como propiedades explícitamente etiquetadas.
- Ejecución en local: inferencia en CPU o GPU en fp32, con despliegue on-premise.
- Ámbito categórico: clasificación sobre estado estructurado y menú de candidatos cerrado.

No soporta: generación de texto libre, preguntas y respuestas abiertas, resumen, traducción, generación de código, planificación multietapa, llamadas a herramientas, orquestación de agentes, visión, audio, comprensión de documentos largos ni selección sobre conjuntos muy grandes de candidatos.

## Casos de uso

- Enrutado de siguiente acción en diálogo orientado a tareas en chino: con `sg_action` en 0,9627 sobre face3q, el modelo puntúa las acciones disponibles a partir del estado de la conversación y aporta una probabilidad para cada una, integrable en un flujo con umbral de confianza.
- Puerta de seguridad en agentes: con `sg_gate` en 0,9761, se inserta antes de operaciones destructivas (por ejemplo, borrar una base de datos o vaciar copias) y devuelve una probabilidad de bloqueo que el sistema puede usar como guardrail adicional, no como sustituto de controles de acceso.
- Reducción de coste de LLM: en lugar de invocar un modelo generativo para decidir entre 2 y 24 etiquetas, una pasada discriminativa de 148,7 M de parámetros en CPU (p50 de 92,5 ms con 10 hilos) cubre la decisión sin emitir tokens de salida.
- Puntuación y ordenación por lotes offline: evaluación masiva de pares estado-candidato con probabilidades por clase y ECE de 0,0858 en el seed evaluado, útil cuando se requiere un ranking reproducible y auditable.
- Triaje con revisión humana en procesos internos: tarificación ordinal de candidatos o experiencias, con las probabilidades expuestas para que un revisor aplique su propio umbral; el autor exige explícitamente revisión humana en dominios de riesgo como medicina, derecho o crédito.
- Sistemas on-premise con requisitos de privacidad: al ejecutarse en CPU en fp32 y sin dependencias de servicios externos, encaja en entornos sin salida a Internet donde el estado contiene datos sensibles.

## Benchmarks y rendimiento

| Superficie | n | Valor | 95% CI | CE (soft) | ECE |
|---|---:|---:|---|---:|---:|
| face3q, media de 3 semillas (principal) | 17.317 | 0,8906 (s42 0,8838 / s43 0,8904 / s44 0,8977) | No disponible | No disponible | No disponible |
| face3q, mejor seed seleccionado (s44) | 17.317 | 0,8977 | [0,8932, 0,9021] | 0,9306 | 0,0858 |
| ├ sg_gate | 7.317 | 0,9761 | No disponible | No disponible | No disponible |
| ├ sg_action | 7.317 | 0,9627 | No disponible | No disponible | No disponible |
| └ da_nextact | No disponible | 0,5069 | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks en la información disponible más allá de las superficies anteriores, ni comparativas con otros modelos. El autor señala que las caras en inglés y de dominio cruzado se acercan a la línea de azar.

## Requisitos de hardware

- Con 148,7 M de parámetros en fp32, la memoria residente de los pesos ronda los 0,6 GB; el repositorio completo ocupa 1,777 GB.
- Inferencia en CPU viable: p50 de 92,5 ms con 10 hilos; p50 de 164,7 ms en configuración simulada de 4 hilos (batch 1).
- Inferencia en GPU: p50 de 29,8 ms y p90 de 43,1 ms, batch 1, fp32.
- Cabe en cualquier GPU de consumo actual con varios GB de VRAM (por ejemplo, gama RTX x060 en adelante) y en aceleradores de datacenter como A100, H100 o L40S, aunque no hay datos publicados para modelos concretos.
- Opciones de despliegue: el autor distribuye un `infer.py` propio con PyTorch y requiere `trust_remote_code` (etiquetas `custom-code` y `custom_code`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- El autor no publica cifras de throughput (tokens/s o decisiones/s) más allá de las latencias p50 y p90 citadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | face3q (media 3 semillas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Phocinae-Pagophilus-v1 | 148.722.049 | 2.048 | 0,8906 | Apache-2.0 | Hugging Face, tag `v1` |
| Phocinae-Sibirica-v1 | 55.869.697 | 512 | 0,8874 | No disponible en la información | Hugging Face (`Phocinae/Sibirica`) |
| Otros modelos de decisión de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

Dentro de la misma familia, Pagophilus rinde 148,7 M de parámetros frente a 55,9 M de Sibirica, cuadruplica la ventana de contexto (2.048 frente a 512) y usa un vocabulario de 64.000 frente a 16.000, con una ganancia marginal en face3q (0,8906 frente a 0,8874). No se conocen en la información disponible comparaciones con alternativas de terceros.

## Limitaciones y advertencias

- Idiomas y dominio: el inglés y las superficies de dominio cruzado quedan cerca del azar; el chino es la única superficie objetivo validada. Antes de llevar el modelo a dominios de negocio (tickets, aprobaciones, medicina) hay que revalidarlo con un conjunto anotado local.
- Alucinación y conocimiento: no posee conocimiento factual ni información actualizada, y no genera texto; cualquier tarea que exija razonamiento abierto, generación o verificación de identidad queda fuera de su alcance.
- Probabilidades sobreconfiadas: el ECE publicado es de 0,0858 en el seed evaluado, por lo que las probabilidades no deben usarse como certezas sin umbral.
- Sesgo de selección de semilla: el 0,8977 corresponde al mejor seed elegido; la cifra representativa es la media de 0,8906.
- Evaluación en distribución: los resultados proceden de un conjunto de retención en la misma distribución que el entrenamiento, con posibles sesgos de selección de modelo.
- Ámbito de entrada: el estado se trunca por la cola si supera 2.048 tokens; el número de candidatos debe estar en el rango de 2 a 24 visto en entrenamiento. Un conjunto mayor de candidatos o una pregunta más larga de 192 tokens invalida el resultado.
- Licencia: Apache-2.0 permite uso comercial con atribución, pero la licencia no implica idoneidad técnica en dominios de riesgo.
- Uso en producción: el autor restringe explícitamente el uso en decisiones de alto riesgo automatizadas (medicina, derecho, crédito, autorización de seguridad), que exigen revisión humana, e indica que la puerta de seguridad debe combinarse con controles de acceso, no sustituirlos.
- Requiere código remoto: la carga exige confiar en el código del repositorio (`custom_code`), lo que implica revisar `infer.py` antes de desplegar en producción.
- Estado de verificación: la participación en JevBench (Epoch 2, recibo `174BB467`) está pendiente de publicación por parte de la plataforma, sin resultado confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Phocinae__Pagophilus
- Documentación adicional citada por el autor: `MODEL_CARD.md`, `LICENSE`, `NOTICE`, `CREDITS.md` (dentro del repositorio del modelo)
- Repositorio de la familia: `Phocinae/Pagophilus` (tag `v1`) y `Phocinae/Sibirica` en Hugging Face
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Recursos gráficos referenciados: `assets/architecture.png`, `assets/workflow.png`, `assets/benchmark.png`
