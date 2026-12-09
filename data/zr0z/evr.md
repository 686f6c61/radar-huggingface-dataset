# ZR0Z/EVR

## Resumen

EVR (Epistemic Vector-Recurrent Engine) es un prototipo de modelo recurrente desarrollado por ZR0Z, publicado en Hugging Face bajo el identificador ZR0Z/EVR. Se distribuye como parte de "EVR Universe", un conjunto que incluye un servicio en Go (`evrd`) que actúa como pasarela de inferencia local con API compatible con OpenAI, y el propio modelo EVR, un experimento de arquitectura recurrente entrenado desde pesos en blanco. El modelo emplea un tokenizador a nivel de byte y se ejecuta de forma nativa sobre Apple Silicon mediante MLX y las APIs Accelerate/Metal.

El modelo se presenta explícitamente como un prototipo de investigación, no como un modelo de frontera. Según la model card, los pesos se inicializan de forma aleatoria y se entrenan con MLX; hasta que no se entrene un modelo o se configure un proveedor externo, el servidor recurre a un backend determinista de eco y hash. El autor advierte que un modelo entrenado desde cero en un solo portátil debe esperar capacidades limitadas. El logro que se reivindica es la infraestructura completa: autenticación, streaming, persistencia de estado, acciones con alcance limitado, tokenizador, formato de modelo, cargador nativo y verificación de extremo a extremo.

La relevancia actual del proyecto reside en su enfoque local-first y en la exploración de una arquitectura recurrente con estado de tamaño fijo, en contraste con la caché de atención cuadrática de los transformers convencionales. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente con cabezas recurrentes y matrices de pesos rápidos acotadas por capa/cabeza (EVR); servicio pasarela en Go |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el estado es fijo por tamano de modelo, no crece con la conversacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | evr-attribution-commercial-1.0 (licencia personalizada, etiquetada como "other") |
| Formato de pesos | `.evrbin` v1 (formato propio estricto); runtime nativo con ABI de C; no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

EVR divide el ancho oculto en cabezas recurrentes. Cada capa y cabeza posee una matriz de pesos rápidos acotada. Cada token genera queries, keys, values, puertas de escritura y una constante de tiempo positiva. El estado decae y recibe una actualización delta acotada, con la fórmula `state size = layers × heads × head_size × head_size`. El estado queda fijado por el tamaño del modelo y no crece con la longitud de la conversación, a diferencia de una caché de atención cuadrática, aunque no es literalmente constante respecto al tamaño del modelo. Los valores del estado se recortan y las actualizaciones no finitas se rechazan; la inferencia nativa permite reiniciar, guardar y restaurar el estado.

El entrenamiento se realiza con MLX sobre pérdida de siguiente token, partiendo de inicialización aleatoria. El paquete `evr/` puede generar datos sintéticos reproducibles, ingerir fuentes locales de texto y Markdown nombradas explícitamente, rechazar patrones comunes de credenciales y secretos antes del entrenamiento, y entrenar un tokenizador BPE a nivel de byte desde cero. También exporta y valida archivos `.evrbin` v1 estrictos y verifica tareas exactas de matemáticas, lógica, esquema y OSC, así como candidatos acotados de Python/Go cuando existe un sandbox de macOS utilizable. El runtime nativo es actualmente causal y voraz (greedy). No se documentan número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva causal con decodificación voraz en el runtime nativo.
- Tokenizador BPE a nivel de byte entrenado desde cero.
- Estado recurrente persistente con operaciones de reinicio, guardado y restauración.
- API local compatible con OpenAI: rutas de chat (JSON y streaming SSE), embeddings, snapshot y rollback de estado.
- Pasarela universal de proveedores: normaliza contratos `openai-compatible` (Ollama, llama.cpp server, MLX-LM, oMLX, MLX-Server, Nova-Claw, Engram/Threadline) y `command` (ejecutable local con JSON por stdin/stdout).
- Acciones locales explícitas con alcance limitado: listar el workspace, inspeccionar o leer archivos UTF-8 acotados, crear archivos de forma atómica, sobrescribir solo tras confirmación de un solo uso de 30 segundos, listar procesos con argumentos fijos de `/bin/ps` y enviar OSC acotado a 127.0.0.1:9000.
- Verificación de tareas exactas de matemáticas, lógica, esquema y OSC, y de candidatos acotados de Python/Go en sandbox de macOS.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Pasarela de inferencia local unificada: `evrd` expone rutas compatibles con OpenAI y enruta cada petición al proveedor configurado según el campo `model`, lo que permite a herramientas cliente existentes apuntar a un único endpoint loopback autenticado.
- Investigación en arquitecturas recurrentes: el paquete `evr/` permite entrenar desde cero, exportar `.evrbin` y medir el comportamiento de un estado de tamaño fijo frente a cachés de atención cuadráticas en tareas acotadas.
- Automatización de escritorio con acciones auditables: el endpoint `/v1/actions` permite leer archivos acotados, crear archivos de forma atómica y consultar procesos, con confirmación de un solo uso para sobrescrituras y sin ejecutor de shell arbitrario.
- Integración de runtimes sin servidor HTTP: el adaptador `command` acepta un ejecutable local que lee una petición JSON por stdin y escribe una respuesta JSON por stdout, útil para juegos, experimentos y runtimes futuros.
- Puente con Engram/Threadline: mediante `engram_provider.py` y las variables `ENGRAM_BIN` y `ENGRAM_VAULT`, el servicio invoca el comando local `engram ask` sin exponer la bóveda a través de `evrd`.
- Entornos con requisitos de privacidad: el bind por defecto es `127.0.0.1:8080`, las direcciones no loopback se rechazan por diseño y todas las rutas exigen `Authorization: Bearer <EVR_AUTH_TOKEN>`, lo que encaja en despliegues de un solo equipo.
- Verificación de trazas en pipelines de agentes: el paquete puede recheckear trazas exitosas antes de actualizaciones de reanudación acotadas y ancladas, útil para validar candidatos de código en un sandbox de macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon, con runtime nativo sobre Apple Accelerate/Metal y entrenamiento con MLX.
- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,2 GB, pero no se detalla el tamaño del modelo ni el consumo de memoria).
- GPU recomendadas: no se documentan GPU NVIDIA (A100, H100) ni RTX 4090; el proyecto está orientado a Apple Silicon.
- Cabe en GPU de consumo: no disponible como dato explícito; el diseño apunta a ejecución en un solo portátil Apple.
- Opciones de despliegue: servidor Go `evrd` (solo biblioteca estándar), runtime nativo EVR mediante cgo y ABI de C, y pasarela hacia Ollama, llama.cpp server, MLX-LM servers, oMLX, MLX-Server, Nova-Claw y Engram/Threadline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EVR (ZR0Z) | no disponible | estado fijo por tamano de modelo | recurrente con pesos rapidos | evr-attribution-commercial-1.0 | Hugging Face, MLX/Apple Silicon |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo prototipo entrenado desde pesos en blanco en un solo portátil: el propio autor advierte que debe esperarse una capacidad estrecha.
- Hasta que se entrene un modelo o se configure un proveedor, el servidor devuelve texto de eco determinista y vectores hasheados, no inferencia real.
- El runtime nativo es causal y voraz; no se documenta muestreo, decodificación especulativa ni otras técnicas de generación.
- Solo se declara soporte de inglés.
- No se publican datos de benchmarks, número de parámetros, tokens de entrenamiento ni composición del dataset.
- Licencia personalizada `evr-attribution-commercial-1.0`: requiere revisar el archivo LICENSE para conocer las obligaciones de atribución y las condiciones de uso comercial.
- El bind a direcciones no loopback se rechaza por diseño, lo que limita el despliegue en red sin modificaciones.
- Las acciones locales no son invocadas por la salida del modelo; las lecturas de archivos y la salida de procesos se marcan como contexto no confiable. No existe ejecutor de shell arbitrario, endpoint de borrado, acceso recursivo al sistema de archivos, `sudo`, `launchctl`, `osascript`, acceso de accesibilidad ni solicitud de acceso total al disco.
- StarNet no se registra como modelo hasta que exista un adaptador autenticado dedicado para su contrato `/api/run`.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo de capacidad estrecha.

## Enlaces

- Hugging Face: https://huggingface.co/ZR0Z/EVR
- Archivo de licencia: LICENSE (referenciado en el repositorio)
- Configuración de proveedores de ejemplo: providers.example.json (referenciado en el repositorio)
- Puente Engram: engram_provider.py (referenciado en el repositorio)
