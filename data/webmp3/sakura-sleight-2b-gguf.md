# webmp3/Sakura-Sleight-2B-GGUF

## Resumen

Sakura-Sleight-2B-GGUF es la version cuantizada en formato GGUF del modelo Sleight-2B de xyrod6, publicada por el usuario webmp3. Sleight-2B es un modelo especializado en computer-use y agentes GUI: lee lo que hay en pantalla (lista de controles de accesibilidad o capturas de pantalla) y decide el siguiente paso concreto (que hacer clic, donde escribir, que atajo pulsar). No es un modelo conversacional generico; responde preguntas fijas sobre controles o imagenes y se usa a traves del programa `hand.py` del autor original.

El modelo base deriva de Qwen3.5-2B y tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones). Esta version GGUF ofrece cinco niveles de cuantizacion (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0) mas un proyector multimodal F16 para capturas de pantalla, todo compatible con llama.cpp. Su relevancia actual radica en que permite ejecutar un agente GUI especializado en hardware modesto, incluso sin GPU dedicada, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Qwen3.5-2B), con proyector de vision |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de servidor; no se especifica el maximo oficial) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (mas proyector mmproj F16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Sleight-2B se construye sobre Qwen3.5-2B del equipo Qwen y se especializa en tareas de computer-use: prediccion del siguiente paso a partir de una lista de controles de accesibilidad o de una captura de pantalla. La version GGUF mantiene la arquitectura del modelo base y anade un proyector multimodal (mmproj en F16) para procesar imagenes. Segun la model card, el autor original entreno el modelo con listas de controles procedentes de Macs; en Windows solo se han medido capturas de pantalla.

La conversion se realizo a partir de los pesos originales en el commit `e7a56b7f14ff519279986d8ab11c6a1845a5b68d`, pasando a BF16 y cuantizando una sola vez sin matriz de importancia. Se utilizo llama.cpp `b13598`. La cabeza de prediccion extra (MTP) del modelo original se ha eliminado en esta conversion; segun el autor, no afecta a las respuestas.

## Capacidades

- Prediccion del siguiente paso en tareas GUI: decidir que control pulsar, donde escribir texto o que atajo usar.
- Procesamiento de listas de controles de accesibilidad (roles tipo AXButton, AXTextField, AXRow).
- Procesamiento de capturas de pantalla mediante el proyector multimodal (requiere `mmproj-Sleight-2B-F16.gguf` y Pillow).
- Salida estructurada con tipo de paso (`click`, `type`, `press`, `finished`, `planner`), control objetivo y nivel de certeza.
- Ejecucion de tareas completas mediante `hand.run` y lectura de controles de programas de Windows.
- No es un modelo de chat general: no mantiene conversaciones abiertas ni genera texto libre.
- Solo ingles.

## Casos de uso

- Automatizacion de escritorio en Windows: el modelo lee la lista de controles de una aplicacion y decide el siguiente clic o campo de texto, integrándose en scripts de automatizacion mediante `hand.py`.
- Asistentes de accesibilidad: para usuarios con dificultades motoras, el modelo interpreta la pantalla y sugiere o ejecuta acciones concretas sobre controles identificados por su rol y nombre.
- Agentes GUI de bajo coste: al caber en cuantizaciones de 1,1 a 2,0 GB, puede desplegarse en equipos sin GPU o con GPU consumer para tareas de navegacion automatizada.
- Pruebas de interfaz guiadas por lenguaje natural: dado un objetivo en ingles (por ejemplo, "open my groceries note"), el modelo selecciona el control adecuado en la lista de la aplicacion bajo prueba.
- Automatizacion de flujos con capturas: usando `hand.look` sobre una imagen de pantalla, localiza el punto exacto donde hacer clic para completar una accion descrita en texto.
- Prototipado de agentes multi-paso: la salida `planner` permite delegar en un planificador cuando el modelo no esta seguro, facilitando arquitecturas hibridas de agentes.

## Benchmarks y rendimiento

La model card incluye una prueba propia de conversion (no un benchmark oficial) con 40 pasos inventados y 12 capturas dibujadas:

| Version | Mismo paso que el original | Paso correcto | Punto correcto en captura | Diferencia media de certeza |
|---|---:|---:|---:|---:|
| Pesos originales | – | 38 / 40 | 12 / 12 | – |
| Q3_K_M | 40 / 40 | 38 / 40 | 12 / 12 | 0.008 |
| Q4_K_M | 40 / 40 | 38 / 40 | 12 / 12 | 0.001 |
| Q5_K_M | 40 / 40 | 38 / 40 | 12 / 12 | 0.003 |
| Q6_K | 40 / 40 | 38 / 40 | 12 / 12 | 0.001 |
| Q8_0 | 40 / 40 | 38 / 40 | 12 / 12 | 0.001 |

El original y todas las cuantizaciones fallan los mismos dos pasos ("skip this song", "I want to change the volume"), pasandolos al planificador en lugar de hacer clic erroneo. En capturas de 1440 x 900 los puntos difieren del original hasta 71 pixeles, siempre dentro del control correcto. No se publican datos de velocidad. Para benchmarks del autor original, la model card remite a la pagina de xyrod6/Sleight-2B.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 1,1 GB (Q3_K_M) y 2,0 GB (Q8_0) para los pesos, mas 668 MB del proyector mmproj F16 si se usan capturas de pantalla.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en Windows, Linux y Mac con NVIDIA, AMD o sin tarjeta grafica.
- Cabe en GPU consumer de gama baja y en CPU: el ejemplo oficial usa `-ngl 99` para descargar todas las capas en GPU, pero llama.cpp permite ejecucion parcial o total en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), con los scripts `hand.py`, `hand.json` y `hand_gguf.py` del repositorio. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica explicitamente que no se dan datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Sleight-2B-GGUF | 1,88 B | 8192 (usado en ejemplo) | Computer-use / agente GUI | Apache 2.0 | GGUF en Hugging Face |
| Sleight-2B (original) | 1,88 B | No disponible | Computer-use / agente GUI | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3.5-2B | 2 B (aprox.) | No disponible | LLM general multimodal | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de chat: solo responde preguntas fijas sobre listas de controles o capturas; usarlo fuera de `hand.py` no es el flujo previsto.
- Solo ingles: no soporta otros idiomas.
- Entrenado con listas de controles de Macs; en Windows solo se han medido capturas de pantalla, lo que puede afectar la fiabilidad en ese entorno.
- Puede estar seguro y equivocarse: la model card advierte que no pide confirmacion antes de enviar, pagar o borrar nada; esa responsabilidad recae en el codigo del usuario.
- Riesgo de alucinacion en la seleccion de controles o coordenadas, aunque en las pruebas de conversion los errores se limitaron a delegar en el planificador.
- La cabeza MTP del original se ha eliminado en esta conversion (sin efecto declarado en las respuestas).
- Es una cuantizacion comunitaria no oficial del autor original.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones a xyrod6/Sleight-2B y Qwen3.5-2B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-Sleight-2B-GGUF
- Modelo original: https://huggingface.co/xyrod6/Sleight-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- README en chino: README_zh.md (dentro del repositorio)
