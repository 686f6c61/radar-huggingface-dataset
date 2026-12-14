# Thox-ai/ThoxMind-MeshOne

## Resumen

ThoxMind-MeshOne es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por Thox-ai, disenado especificamente como enrutador (router) para MeshOne, el dispositivo companion de la plataforma THOX. Su funcion no es la generacion de texto libre ni el razonamiento general, sino la clasificacion de una peticion de usuario en etiquetas de enrutamiento (ThoxMind) y la seleccion de como maximo una accion de un catalogo fijo de 19 acciones predefinidas que abarcan los dispositivos meshone, iphone y watch. Devuelve un unico objeto JSON que sigue el contrato `meshone_mind.v1.json`.

El modelo se distribuye unicamente en formato GGUF cuantizado Q4_K_M (986 MB) y esta pensado para ejecucion local en dispositivos de bajas prestaciones de la familia THOX (ThoxAir, ThoxMini, ThoxClip, ThoxKey), con contextos que van de 8.192 a 32.768 tokens segun el dispositivo. Se ejecuta mediante llama.cpp/Ollama y esta etiquetado como "local-first" y "on-device".

Es relevante ahora porque representa un caso extremo de especializacion: un modelo pequeno (1.5B parametros) convertido en un componente de enrutamiento determinista dentro de un sistema mayor. La propia model card lo declara como "RESEARCH CHECKPOINT" que supera solo 3 de las 7 puertas de su contrato de evaluacion, y advierte explicitamente que no esta autorizado a elegir acciones por si solo. Los resultados publicados en tareas de razonamiento y de tool calling son practicamente nulos, lo que lo convierte en un objeto de estudio sobre los limites del ajuste fino frente a la evaluacion honesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B, modelo base Qwen2.5-1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (ThoxAir) / 32.768 tokens (ThoxMini, ThoxClip, ThoxKey) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del fichero | 986 MB (986.048.704 bytes) |
| Metodo de ajuste | LoRA (rank 32, scale 2.0) |
| Contrato de salida | `meshone_mind.v1.json` |
| Catalogo de acciones | 19 acciones (meshone.*, phone.*, watch.*) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros con licencia Apache-2.0. El ajuste se realizo mediante LoRA con rango 32 y escala 2.0 (la model card se interrumpe en ese punto y no detalla el numero de pasos, la composicion del dataset ni si hubo RLHF o DPO). El modelo se entrena para operar en formato ChatML sin bloque de pensamiento y para producir un unico objeto JSON con las etiquetas de enrutamiento `task`, `privacy`, `complexity`, `tools`, `long`, `escalate` y una accion opcional con nombre, dispositivo y argumentos.

La model card menciona una correccion importante: los primeros resultados publicados (4 de 7 puertas superadas) provenian de un evaluador v1.0 y un dataset v1.0 que una revision independiente considero defectuosos (el evaluador aceptaba salidas invalidas y los datos etiquetaban acciones sobre dispositivos que el usuario no tenia). Tras corregir ambos, el checkpoint se reentreno sobre los datos corregidos y se reevaluo con evaluador v1.1 y dataset v1.1, obteniendo 3 de 7 puertas. No se detalla la innovacion tecnica adicional mas alla de la restriccion estricta del espacio de salida a un catalogo fijo de acciones.

## Capacidades

- Clasificacion de enrutamiento: genera etiquetas ThoxMind (task, privacy, complexity, tools, long, escalate) a partir de una peticion y una lista de dispositivos disponibles.
- Seleccion de accion unica: devuelve como maximo una accion de un catalogo fijo de 19 acciones (meshone.*, phone.*, watch.*).
- Salida JSON estructurada: produce un unico objeto JSON conforme al contrato `meshone_mind.v1.json`.
- Deteccion de ausencia de herramienta aplicable: segun la model card, acierta el 100% de los casos en los que no procede llamar a ninguna herramienta (100 preguntas).
- Propuesta de acciones sensibles: mensajes y llamadas se emiten como propuestas que el usuario debe confirmar.
- Ejecucion on-device: disenado para correr en dispositivos ARM de bajas prestaciones mediante llama.cpp/Ollama.
- Capacidades generales de razonamiento, matematicas, codigo, vision, audio y tool calling nativo: no demostradas; los benchmarks publicados muestran resultados nulos o casi nulos en estas areas.

## Casos de uso

- Enrutamiento de peticiones en el dispositivo MeshOne: el modelo recibe la peticion del usuario y la lista de dispositivos y devuelve las etiquetas de enrutamiento y, si procede, una accion del catalogo. Es su proposito principal y el unico para el que fue entrenado.
- Control de acciones de alarma, temporizador y recordatorio: traduce peticiones como "pon una alarma a las 6:30" en `phone.set_alarm` con los argumentos correctos, siempre que el sistema externo valide la salida contra el contrato.
- Gestion de foco y medios en iPhone: enrutamiento de peticiones de modo concentracion, reproduccion multimedia o ajuste de volumen a las acciones `phone.focus`, `phone.media` y `phone.volume`.
- Propuesta de mensajes y llamadas con confirmacion: el modelo emite `phone.message` o `phone.call` como propuestas que el cerebro de MeshOne retiene hasta confirmacion del usuario, lo que encaja con el "privacy floor" de reglas simples del sistema.
- Enrutamiento de acciones de reloj: peticiones de entrenamiento o vibracion se dirigen a `watch.workout` y `watch.haptic`, usando la lista de dispositivos disponibles para decidir el destino.
- Clasificacion de privacidad y complejidad para escalado: las etiquetas `privacy`, `complexity` y `escalate` permiten al sistema decidir si la peticion se resuelve localmente o se escala, sin que el modelo tenga que generar la respuesta final.
- Filtro de peticiones sin herramienta aplicable: dado que acierta el 100% en las 100 preguntas sin herramienta valida, puede usarse como puerta que evita invocar acciones inexistentes antes de llegar al modelo mayor.

## Benchmarks y rendimiento

Resultados de la evaluacion estandar THOX (una ejecucion del 2026-12-03, modelo Ollama publicado, 150 items por conjunto, ollama 0.40.17, sin modo de pensamiento, semilla por item, prompt de sistema plano). La columna del modelo base figura como "not measured" en todos los casos.

| Test | Base | ThoxMind-MeshOne |
|---|---|---|
| GSM8K accuracy | no medido | 0,7% |
| MATH L1-4 accuracy | no medido | 3,3% |
| ARC-Challenge accuracy | no medido | 0,0% |
| Tool calls: llamada nativa realizada | no medido | 0,0% |
| Tool calls: coincidencia exacta | no medido | 0,0% |
| Sin llamada cuando no encaja herramienta | no medido | 100,0% |
| GSM8K mediana de tokens de respuesta | no medido | 41 |
| MATH mediana de tokens de respuesta | no medido | 41 |
| ARC mediana de tokens de respuesta | no medido | 41 |

La model card advierte que los conjuntos son pequenos (margen de ±4 puntos a 150 items y ±7 a 50 items), medidos en un unico PC, por lo que diferencias cercanas deben tratarse como empates. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa 986 MB; el pico de RAM medido es de 1.371 MB en ThoxAir (4 GB) y 2.072 MB en ThoxMini, ThoxClip y ThoxKey.
- Dispositivos de referencia: Allwinner A733 (ThoxAir, ThoxMini, ThoxClip), Allwinner A733 + XIAO ESP32-S3 Sense (ThoxAir, ThoxClip), host PC de 8 GB asumidos para ThoxKey (cuyo propio chip es un RV1103 de 64 MB).
- GPU de escritorio: no se especifican GPU recomendadas; por tamano cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre, aunque no hay datos de rendimiento en GPU en la informacion disponible.
- Despliegue: Ollama (`ollama run Thox-ai/thoxmind-meshone`), llama.cpp (tags del modelo). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto por dispositivo: 8.192 tokens en ThoxAir; 32.768 tokens en ThoxMini, ThoxClip y ThoxKey.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| ThoxMind-MeshOne | 1.5B | 8.192-32.768 | GGUF Q4_K_M | Apache-2.0 | Enrutador especializado con catalogo fijo de 19 acciones |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 (segun Qwen) | safetensors, GGUF | Apache-2.0 | Instruct generalista, multilingue |
| Qwen2.5-0.5B-Instruct | 0.5B | 32.768 (segun Qwen) | safetensors, GGUF | Apache-2.0 | Instruct generalista, muy ligero |

La comparacion de rendimiento con el modelo base no es posible porque la model card marca la columna base como "not measured" en todos los tests. No se dispone de datos de benchmarks de alternativas de enrutamiento en la informacion proporcionada.

## Limitaciones y advertencias

- Estado declarado: "RESEARCH CHECKPOINT" que supera solo 3 de las 7 puertas de su contrato de evaluacion; no esta autorizado a elegir acciones por si solo.
- Rendimiento nulo o casi nulo en razonamiento y tool calling: GSM8K 0,7%, MATH L1-4 3,3%, ARC-Challenge 0,0%, tool calls nativas 0,0% y coincidencia exacta 0,0%. No debe usarse para matematicas, razonamiento general ni generacion de codigo.
- Unico idioma soportado: ingles. No se garantiza comportamiento en castellano ni en otros idiomas.
- Espacio de salida restringido: solo puede emitir acciones del catalogo fijo de 19; cualquier accion fuera de el es invalida por diseno.
- Historial de evaluacion defectuosa: la revision independiente detecto que el evaluador v1.0 aceptaba salidas invalidas y que el dataset v1.0 etiquetaba acciones sobre dispositivos no disponibles; los resultados anteriores (4 de 7) no son fiables.
- Dependencia de validacion externa: el sistema MeshOne debe validar cada salida contra el contrato, retener acciones que requieren confirmacion y mantener el "privacy floor" de reglas simples.
- Riesgo de alucinacion en argumentos: aunque el espacio de acciones esta acotado, los argumentos (hora, nombre de app, contacto) pueden ser incorrectos y deben validarse.
- Muestras de evaluacion pequenas (±4 puntos a 150 items, ±7 a 50) medidas en un unico PC; los numeros cercanos deben interpretarse como empates.
- Datos no disponibles: composicion del dataset de entrenamiento, numero de tokens, pasos de entrenamiento, latencia y throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMind-MeshOne
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Contrato de salida `meshone_mind.v1.json`: incluido en el repositorio del modelo en Hugging Face
- Imagen de badges: https://huggingface.co/Thox-ai/ThoxMind-MeshOne/resolve/main/assets/thoxmind-meshone-badges.png
- Diagrama de construccion y ejecucion: https://huggingface.co/Thox-ai/ThoxMind-MeshOne/resolve/main/assets/thoxmind-meshone-stack.png
- Diagrama de dispositivos: https://huggingface.co/Thox-ai/ThoxMind-MeshOne/resolve/main/assets/devices.png
- Grafico de precision en razonamiento: https://huggingface.co/Thox-ai/ThoxMind-MeshOne/resolve/main/assets/thoxmind-meshone-accuracy.png
- Grafico de tool calling: https://huggingface.co/Thox-ai/ThoxMind-MeshOne/resolve/main/assets/thoxmind-meshone-tools.png
- Grafico de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxMind-MeshOne/resolve/main/assets/thoxmind-meshone-tokens.png
