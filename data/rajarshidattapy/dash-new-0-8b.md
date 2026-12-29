# rajarshidattapy/Dash-new-0.8b

## Resumen

Dash-new-0.8b es un modelo vision-language-action (VLA) para uso de ordenador desarrollado por Dan Labs sobre el backbone Qwen3.5-0.8B del equipo Qwen. Recibe una captura de pantalla y una instruccion corta, y responde con un punto de la pantalla y una accion de raton (clic, arrastre o gesto), lo que lo convierte en el componente de "apuntar y actuar" de un agente de interfaz grafica.

Su relevancia radica en que resuelve una tarea muy concreta con un modelo pequeno (0.8b parametros) ejecutable en GPUs de consumo: localiza elementos de interfaz con 68.6% de acierto en aplicaciones no vistas durante el entrenamiento (GroundCUA) y 79.6% en aplicaciones conocidas, con un esquema de dos pasadas ("point then look again"). Combinado con un planificador externo (Qwen4-35B-A3B) logro resolver por completo 15 de 20 tareas de OSWorld, aunque la propia model card advierte que se trata de un resultado del sistema completo y no del modelo aislado.

El entrenamiento se realizo por fases encadenadas: LoRA sobre 3.808 ventanas de VideoCUA (version anterior `dash-new-01`), ajuste completo sobre pasos individuales de GroundCUA y DesignWorld, y dos ejecuciones adicionales de 5,5 horas con AgentNet, OS-Atlas y Aria-UI, cuyos pesos se combinaron por media ponderada. La licencia es Apache 2.0 y el repositorio ocupa 8.9 GB, con el checkpoint y el notebook de entrenamiento incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer, derivada de Qwen3.5-0.8B; no disponible el detalle interno de la rama de vision |
| Parametros totales | 0.8b (segun el nombre del modelo y su backbone) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en `pretrained_model/`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`pretrained_model/`, `processor/`, `config.json`, `model_settings.json`) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-0.8B (arquitectura transformer densa con capacidad de vision) y anade una cabeza de accion que emite coordenadas sobre la pantalla mas un tipo de gesto de raton. El pipeline de inferencia descrito en la model card es de dos pasadas: primero apunta al elemento objetivo, despues vuelve a observar la pantalla con el cursor situado en esa posicion, lo que mejora notablemente la precision (53% con una pasada frente a 70% con dos sobre 1.000 pantallas de GroundCUA de aplicaciones no vistas).

El entrenamiento se estructuro en tres implementaciones secuenciales. (1) LoRA sobre 3.808 ventanas de VideoCUA, con los adaptadores fusionados en los pesos de la version `dash-new-01`. (2) Ajuste completo de todos los pesos sobre pares "una instruccion, una pantalla, un objetivo" provenientes de GroundCUA y DesignWorld, promediando dos ejecuciones de 2 y 75 minutos. (3) Dos ejecuciones de 5,5 horas cada una sobre la mitad de los datos, incorporando AgentNet, OS-Atlas y la parte web de Aria-UI; el checkpoint final es una mezcla de mitad de los pesos de la fase 2 y un cuarto de cada una de las ejecuciones de la fase 3. Diez aplicaciones completas se excluyeron del entrenamiento y no se uso ningun dato de OSWorld ni de ScreenSpot, que se reservaron como conjuntos de evaluacion. No se menciona el uso de RLHF o DPO en la informacion disponible, y se advierte que algunas etiquetas de objetivo se derivaron de forma automatica y pueden ser erroneas.

## Capacidades

- Localizacion visual de elementos de interfaz (pointing) a partir de capturas de pantalla y una instruccion textual corta.
- Emision de acciones de raton: clic, clics en secuencia y gestos de arrastre; precision de gesto del 89.8% sobre 499 pasos reservados de VideoCUA.
- Refinamiento en dos pasadas (apuntar y revisar con el cursor colocado), que eleva la tasa de acierto en aplicaciones no vistas.
- Deteccion de objetivo ausente mediante la probabilidad bruta de la etiqueta `impossible` (umbral util de 0.03: detecta el 52% de objetivos ausentes con un 1% de falsos positivos globales).
- Deteccion de fin de paso (el modelo noto el 69% de pasos finalizados en aplicaciones de DesignWorld no entrenadas), lo que permite integrarlo en bucles de agente con vericacion de completitud.
- Soporte de un pipeline de agente de varios pasos cuando se combina con un planificador externo; el modelo en si no planifica ni escribe texto.
- Capacidades multilingues: no disponibles (no se especifican los idiomas del backbone ni de las instrucciones de entrenamiento).
- No soporta generacion de texto libre, codigo, matematicas ni tool calling segun la documentacion del autor.

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio: integrado en un bucle con un planificador, el modelo ejecuta clics y arrastres sobre aplicaciones de escritorio (Excel, sistema de archivos, herramientas internas) donde los selectores DOM o los identificadores de accesibilidad no estan disponibles.
- Copiloto de interaccion para aplicaciones legacy: en software empresarial sin API, el modelo localiza el boton o campo a partir de la captura y ejecuta el clic, adaptable a aplicaciones que no se entrenaron especificamente.
- Pruebas de regresion sobre interfaces graficas: el modelo puede actuar como driver de una suite end-to-end que pulsa controles a partir de una instruccion corta, evitando mantener selectores fragiles tras cada rediseno visual.
- Asistencia en accesibilidad: un asistente que traduce una instruccion de voz o texto en una accion concreta de raton sobre la pantalla, util para usuarios con dificultades motoras.
- Navegacion web guiada en intranets y paneles internos: el 79.1% de acierto sobre el conjunto web (OS-Atlas y Aria-UI) y el 80.4% en ScreenSpot-v2 lo hacen viable para flujos acotados de rellenado de formularios y seleccion de elementos en una pagina.
- Ejecucion en local sobre equipos modestos: con unos 0,6 s por pasada en una RTX 3050 de 4 GB de portatil y 0,14 s en una A10G, es adecuado para prototipos y despliegues en el propio escritorio del usuario sin enviar capturas a la nube.
- Agente de automatizacion de procesos en servidor: desplegado sobre A10G o GPUs de rango medio para procesar tareas cortas en entornos virtualizados, sirviendo como capa de accion bajo un planificador mayor.

## Benchmarks y rendimiento

Resultados de localizacion (pointing) publicados por el autor sobre pantallas no vistas durante el entrenamiento, en porcentaje:

| Prueba | Puntuacion |
|---|---|
| GroundCUA, aplicaciones conocidas | 79.6 |
| GroundCUA, aplicaciones no entrenadas | 68.6 |
| DesignWorld, aplicaciones conocidas | 90.4 |
| DesignWorld, aplicaciones no entrenadas | 64.8 |
| AgentNet, trabajo de escritorio | 62.5 |
| Webs (OS-Atlas y Aria-UI) | 79.1 |
| ScreenSpot-v2 | 80.4 |
| ScreenSpot-Pro | 19.3 |
| Showdown clicks | 56.2 |

Comparativa con la version anterior `dash-new-01` sobre 499 pasos reservados de VideoCUA, una sola pasada:

| Metrica | `dash-new-01` | Esta version |
|---|---|---|
| Acierto de puntero | 54.3% | 54.1% |
| Precision de gesto | 84.0% | 89.8% |
| Ambos correctos | 45.5% | 48.7% |
| Ambos correctos y el modelo decidio actuar | 37.9% | 48.7% |
| Error medio del cursor (pixeles de origen) | 79 | 44 |

Resultados del sistema completo con el planificador `Qwen/Qwen4-35B-A3B` en OSWorld: 15 de 20 tareas resueltas por completo, puntuacion de 79.4% con puntuacion parcial, rango del 95% de 58% a 92%, 50 pasos y una ejecucion. La model card advierte expresamente que es una puntuacion del sistema conjunto en una muestra pequena, no del modelo aislado, y que no es un resultado de leaderboard. La version anterior sin planificador resolvio 0 de 20. Desglose por tarea en `results/osworld_tasks.csv` y todas las cifras en `results/README.md`.

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible, dado que el modelo no esta orientado a generacion de texto.

## Requisitos de hardware

- 0.8b de parametros: en bf16 ocupa aproximadamente 1.6 GB de pesos; en cuantizaciones de 8 bits cabria en algo mas de 1 GB y en 4 bits por debajo de 0.6 GB, mas la memoria de la rama de vision y del procesador de imagen.
- Cabe en GPUs de consumo: el autor reporta 0.6 s por pasada (p95 de 0.62 a 0.64 s, con 1.5 s entre acciones) en una RTX 3050 de 4 GB de portatil conectada a la red. En portatiles calientes, ocupados o con bateria la latencia sube a 1-4 s.
- GPU de servidor: 0.14 s por pasada en una A10G; en esta GPU la version actual y la anterior rinden igual.
- Opciones de despliegue: no se especifican en la model card; el repo incluye `pretrained_model/`, `processor/`, `config.json` y `model_settings.json` en safetensors, compatibles con transformers, y `hf_job.py` para lanzar el entrenamiento como Hugging Face Job con flavor `l4x1` y un limite de 5 horas. No hay informacion sobre conversiones a GGUF, Ollama, vLLM o TGI.
- Throughput: no disponible en la informacion proporcionada; solo la latencia por pasada citada arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dash-new-0.8b | 0.8b | no disponible | VLA de pointing y gestos sobre Qwen3.5-0.8B | Apache 2.0 | Hugging Face, 103 descargas y 1 like |
| Qwen/Qwen3.5-0.8B (modelo base) | 0.8b | no disponible | LLM multimodal de proposito general | no disponible | Publico en Hugging Face |
| `dash-new-01` (version anterior, misma repo) | 0.8b | no disponible | Igual que el actual, menos datos de pantallas variadas | Apache 2.0 | Etiqueta `dash-new-01` en el mismo repositorio |
| Qwen/Qwen4-35B-A3B (planificador usado en OSWorld) | no disponible | no disponible | LLM Mixture of Experts para planificacion | no disponible | Publico en Hugging Face |

No se han identificado en la informacion proporcionada otros modelos VLA de GUI de 0.8b directamente comparables en benchmarks comunes; los datos disponibles solo permiten comparar con la version previa del propio modelo.

## Limitaciones y advertencias

- No puede planificar ni escribir texto: recibe una instruccion corta y ejecuta una unica accion de raton. Las tareas largas requieren un planificador externo (el autor usa Qwen4-35B-A3B).
- Objetivos pequenos y densos: el rendimiento en ScreenSpot-Pro es solo del 19.3%, lo que desaconseja interfaces con controles diminutos.
- Objetivos ausentes: con el umbral por defecto de 0.6 nunca devuelve la etiqueta `impossible`. La probabilidad bruta de `impossible` >= 0.03 detecta el 52% de los objetivos ausentes con un 1% de falsos positivos globales y un 4% en aplicaciones no entrenadas, pero no debe usarse esa senal por si sola para terminar una tarea.
- Deteccion de fin de paso incompleta: solo detecta el 69% de pasos finalizados en aplicaciones de DesignWorld no entrenadas.
- Etiquetas debiles: parte de los objetivos se derivaron automaticamente y pueden ser incorrectos, lo que introduce ruido en el entrenamiento y posiblemente errores sistematicos en ciertos tipos de aplicacion.
- Sesgos: no se publican analisis de sesgos; diez aplicaciones completas quedaron fuera del entrenamiento y los conjuntos de evaluacion no cubren todas las plataformas, por lo que el comportamiento en sistemas operativos o idiomas no representados es incierto.
- Multilenguaje: no disponible. La model card no especifica los idiomas de entrenamiento, aunque el backbone Qwen3.5 presumiblemente es multilingue.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y conservacion de avisos; no se publican terminos adicionales.
- Los resultados de OSWorld corresponden a un sistema completo (planificador mas modelo de accion) sobre 20 tareas y una sola ejecucion, con un rango del 95% de 58% a 92%; no deben presentarse como rendimiento del modelo aislado ni como resultado de leaderboard.
- Las mediciones de latencia en portatil se tomaron con una version anterior y con el equipo enchufado y en reposo; en condiciones reales de uso (bateria, carga, temperatura) la latencia puede multiplicarse por 2 a 6.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajarshidattapy/Dash-new-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Planificador usado en el experimento de OSWorld: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Resultados y graficas del repositorio: https://huggingface.co/rajarshidattapy/Dash-new-0.8b/tree/main/results
- Desglose por tarea de OSWorld: https://huggingface.co/rajarshidattapy/Dash-new-0.8b/blob/main/results/osworld_tasks.csv
- Notebook de entrenamiento: https://huggingface.co/rajarshidattapy/Dash-new-0.8b/blob/main/notebook.ipynb
- Script de lanzamiento de entrenamiento: https://huggingface.co/rajarshidattapy/Dash-new-0.8b/blob/main/hf_job.py
- Datasets citados en la model card: https://huggingface.co/datasets/ServiceNow/VideoCUA, https://huggingface.co/datasets/ServiceNow/GroundCUA, https://huggingface.co/datasets/perpetual-research/designworld-sft, https://huggingface.co/datasets/xlangai/AgentNet, https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data, https://huggingface.co/datasets/Aria-UI/Aria-UI_Data
