# Thox-ai/ThoxMesh-30B-A3B

## Resumen

ThoxMesh-30B-A3B es una distribucion derivada de Qwen3-30B-A3B (arquitectura MoE de 30,5B parametros totales y unos 3,3B activos) publicada por THOX.ai. No se trata de un modelo entrenado por THOX: los pesos son los del modelo base de Qwen, redistribuidos bajo licencia Apache-2.0 junto con un perfil de sistema propio ("THOX Mesh system profile") y un paquete de conocimiento versionado ("THOX Knowledge Pack v0.1"). El valor anadido declarado por el autor es la configuracion, la politica de enrutamiento, la evaluacion y el empaquetado para Ollama y llama.cpp.

La relevancia practica del modelo radica en su enfoque local-first para estaciones de trabajo: se distribuye como un unico archivo GGUF cuantizado Q4_K_M de 18,56 GB, pensado para ejecutarse en PC o GPU mediante Ollama. El autor mide 11,14 tok/s en CPU con 8.192 tokens de contexto y 19,56 GB de huella de memoria, y declara que no cabe en sus propios dispositivos THOX (12 GB de RAM).

El repositorio de Hugging Face contiene unicamente empaquetado (Modelfile, manifiesto y knowledge pack); el modelo ejecutable se sirve desde Ollama y los pesos se descargan del modelo base fijado. La evaluacion publicada, ejecutada el 13 de diciembre de 2026 sobre 50 items por conjunto, muestra cifras ligeramente inferiores a las del base en razonamiento (GSM8K 92,0% frente a 96,0%) y ligeramente superiores en llamadas a herramientas (44,0% de coincidencia exacta frente a 40,0%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), heredada de Qwen3-30B-A3B |
| Parametros totales | 30,5B |
| Parametros activos | ~3,3B |
| Longitud de contexto | 8.192 tokens (contexto de la configuracion medida; el base Qwen3-30B-A3B soporta ventanas mayores, no confirmado en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 18,56 GB) |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache-2.0 (heredada de Qwen3) |
| Formato de pesos | GGUF para llama.cpp/Ollama; el repositorio incluye Modelfile y manifiesto, sin pesos propios |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de Qwen3-30B-A3B: un transformer de tipo Mixture-of-Experts con 30,5B parametros totales y aproximadamente 3,3B activos por token. THOX no ha entrenado los pesos; su contribucion es una capa de configuracion formada por el perfil de sistema Mesh, un paquete de conocimiento versionado (Knowledge Pack v0.1) y una politica de enrutamiento. No se documentan en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion tecnica declarada es de empaquetado, no de arquitectura: el modelo se publica como un unico GGUF cuantizado Q4_K_M con un sistema de grounding contra el Knowledge Pack. El autor menciona que las etiquetas think estan activas durante la evaluacion (modo razonamiento), y que la evaluacion se ejecuto con un prompt de sistema plano, sustituyendo la persona propia de la pagina para medir los pesos, la plantilla y los ajustes.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento aritmetico y matematico de nivel escolar y de competicion (medido con GSM8K y MATH niveles 1-4).
- Razonamiento cientifico y de sentido comun (medido con ARC-Challenge).
- Llamada a funciones y herramientas nativa, con evaluacion sobre 146 prompts de function calling y 100 preguntas sin herramienta aplicable.
- Moderacion de llamadas: el modelo no invoca herramientas cuando ninguna encaja (100% medido).
- Modo de razonamiento con etiquetas think activadas durante la evaluacion.
- Grounding sobre un paquete de conocimiento propio (8/8 en la prueba declarada por el autor).
- Capacidad declarada de rechazar preguntas trampa sobre topologia fabricada.
- Ejecucion local en CPU o GPU mediante Ollama/llama.cpp.

## Casos de uso

- Asistente local en estacion de trabajo: el modelo se ejecuta en el propio PC o GPU del desarrollador mediante `ollama run`, sin enviar datos a la nube, con un consumo de 18,56 GB de archivo Q4_K_M y 19,56 GB de huella a 8.192 tokens de contexto.
- Automatizacion de agentes con function calling: la coincidencia exacta del 44,0% en llamadas a herramientas y la tasa del 100% de abstenerse cuando ninguna herramienta aplica lo hacen apto para pipelines de agentes donde un falso positivo es costoso y donde se puede tolerar reformateo.
- Copiloto de documentacion tecnica sobre un corpus propio: el Knowledge Pack v0.1 permite anclar respuestas a una base versionada, lo que reduce la deriva en preguntas sobre la configuracion y la topologia del entorno.
- Razonamiento matematico asistido en entornos sin red: con un 92,0% en GSM8K y un 66,0% en MATH niveles 1-4, sirve para tareas de aritmetica y problemas academicos, no para investigacion matematica avanzada.
- Evaluacion comparativa de derivados de Qwen3: el modelo publica su propia metodologia (50 items por conjunto, thinking activado, seed por item, L40S) y permite replicar la medicion frente al base para decidir si la capa de configuracion compensa la perdida de puntos en razonamiento.
- Formacion tecnica y talleres: al distribuirse como GGUF y Modelfile, permite a un equipo levantar un asistente local reproducible y auditable sobre Apache-2.0, sin dependencias de proveedor.
- Clasificacion y respuesta a preguntas cientificas: con un 92,0% en ARC-Challenge, resulta util para filtrado y triaje de preguntas academicas en ingles.

## Benchmarks y rendimiento

Datos publicados por el autor el 13 de diciembre de 2026: Ollama 0.40.22, thinking activado, seed por item, 50 items por conjunto, ejecutado en una instancia AWS con NVIDIA L40S. El autor advierte que los conjuntos son pequenos (margen de ±4 puntos a 150 items y ±7 a 50) y que las cifras cercanas deben tratarse como empates.

| Prueba | Base (Qwen/Qwen3-30B-A3B) | ThoxMesh-30B-A3B |
|---|---|---|
| GSM8K accuracy | 96,0% | 92,0% |
| MATH L1-4 accuracy | 68,0% | 66,0% |
| ARC-Challenge accuracy | 94,0% | 92,0% |
| Llamadas a herramienta: llamada nativa realizada | 56,0% | 58,0% |
| Llamadas a herramienta: coincidencia exacta | 40,0% | 44,0% |
| Sin llamada cuando ninguna herramienta encaja | 100,0% | 100,0% |
| GSM8K tokens medianos por respuesta | 855 | 791 |
| MATH tokens medianos por respuesta | 1.396 | 1.346 |
| ARC tokens medianos por respuesta | 525 | 468 |

Datos de ejecucion en CPU declarados por el autor (31 de octubre de 2026): 11,14 tok/s en generacion larga, 19,56 GB de huella a 8.192 tokens de contexto, grounding del Knowledge Pack 8/8 y rechazo de una trampa de topologia fabricada.

## Requisitos de hardware

- VRAM/RAM estimada: 18,56 GB para el archivo Q4_K_M, con 19,56 GB de huella en ejecucion a 8.192 tokens de contexto. Precisa al menos 20 GB de memoria disponible para evitar swap.
- GPU recomendadas: el autor evaluo sobre NVIDIA L40S (48 GB); son aptas H100, A100 (40/80 GB), L40S, RTX 5090 (32 GB) y RTX 4090 (24 GB), con margen comodo a partir de 24 GB.
- Capacidad en GPU de consumo: si, en RTX 4090 (24 GB) y superiores, siempre que se ajuste el contexto a 8.192 tokens o menos. En tarjetas de 16 GB no cabe con esta cuantizacion.
- No cabe en los propios dispositivos THOX: el autor indica que ThoxMini y ThoxClip tienen 12 GB de RAM y que este archivo es mayor.
- Despliegue: Ollama (`ollama run Thox-ai/thoxmesh-30b-a3b`), llama.cpp, o construccion manual desde el Modelfile del repositorio. vLLM y TGI no estan confirmados en la informacion disponible.
- Rendimiento: 11,14 tok/s en CPU para generacion larga; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | GSM8K | MATH L1-4 | ARC-C | Tool calling (exacto) | Licencia |
|---|---|---|---|---|---|---|---|---|
| ThoxMesh-30B-A3B | 30,5B | ~3,3B | 8.192 | 92,0% | 66,0% | 92,0% | 44,0% | Apache-2.0 |
| Qwen3-30B-A3B (base) | 30,5B | ~3,3B | no disponible en esta ficha | 96,0% | 68,0% | 94,0% | 40,0% | Apache-2.0 |
| Thox-ai/thoxmesh-agent-30b | 30,5B | ~3,3B | 8.192 | identico (mismos pesos, SHA256 58574f2e94b99fb9...) | identico | identico | identico | Apache-2.0 |

El modelo y su variante thoxmesh-agent-30b comparten el mismo archivo de pesos (SHA256 `58574f2e94b99fb9e4391408b57e5aeaaaec10f6384e9a699fc2cb43a5c8eabf`); solo difieren en nombre, prompt de sistema y ajustes. Frente al base, la capa de configuracion de THOX mejora la coincidencia exacta en llamadas a herramientas (+4 puntos) y acorta las respuestas medianas, a costa de entre 2 y 4 puntos en GSM8K, MATH y ARC-Challenge, dentro del margen de error declarado por el autor.

## Limitaciones y advertencias

- No es un modelo entrenado: THOX declara explicitamente que no ha entrenado los pesos. Cualquier mejora atribuida al modelo procede de la configuracion, no de un proceso de ajuste.
- Evaluacion con muestras pequenas: 50 items por conjunto y margenes de ±4 a ±7 puntos. Las diferencias de 2-4 puntos frente al base no son estadisticamente concluyentes.
- Solo ingles: unico idioma declarado en la model card; no hay evaluacion multilingue.
- Riesgo de alucinacion: presente como en cualquier LLM de su tamano; la coincidencia exacta del 44,0% en llamadas a herramientas implica que mas de la mitad de las llamadas no reproducen el formato esperado, lo que exige validacion en el cliente.
- Sin pesos en el repositorio: el repo de Hugging Face pesa 0,0 GB y contiene solo empaquetado; la reproducibilidad depende de que Ollama pueda descargar el modelo base fijado.
- Contexto limitado: la configuracion medida trabaja a 8.192 tokens, por debajo de lo que otros despliegues de Qwen3-30B-A3B pueden alcanzar.
- Requisitos de memoria superiores a dispositivos de consumo bajos: 18,56 GB de archivo impiden su uso en equipos de 16 GB o menos.
- Licencia: Apache-2.0 heredada de Qwen3; el autor indica que los pesos siguen siendo de Qwen y que debe conservarse el aviso Apache. No se documentan restricciones adicionales de THOX en la informacion disponible.
- Cifras de la seccion "About this model" (11,14 tok/s, grounding 8/8) proceden de una model card anterior y no fueron re-medidas para esta pagina, segun el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-30B-A3B
- Variante en Ollama: https://ollama.com/Thox-ai/thoxmesh-agent-30b
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Imagenes del repositorio: https://huggingface.co/Thox-ai/ThoxMesh-30B-A3B/resolve/main/assets/thoxmesh-30b-a3b-badges.png, https://huggingface.co/Thox-ai/ThoxMesh-30B-A3B/resolve/main/assets/thoxmesh-30b-a3b-stack.png, https://huggingface.co/Thox-ai/ThoxMesh-30B-A3B/resolve/main/assets/thoxmesh-30b-a3b-accuracy.png, https://huggingface.co/Thox-ai/ThoxMesh-30B-A3B/resolve/main/assets/thoxmesh-30b-a3b-tools.png, https://huggingface.co/Thox-ai/ThoxMesh-30B-A3B/resolve/main/assets/thoxmesh-30b-a3b-tokens.png
