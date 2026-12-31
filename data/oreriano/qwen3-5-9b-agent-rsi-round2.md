# oreriano/qwen3.5-9b-agent-rsi-round2

## Resumen

`oreriano/qwen3.5-9b-agent-rsi-round2` es un checkpoint experimental de Qwen3.5-9B (9.409.813.744 parametros) publicado por el usuario oreriano como parte de una serie de iteraciones de "recursive self-improvement" (RSI) orientadas a tareas de agentes de programacion. Se trata de un fine-tune mediante LoRA de rango 4 (alpha 8) sobre el checkpoint de la ronda anterior (`oreriano/qwen3.5-9b-agent-rsi-round1`), fusionado en BF16 en seis shards listos para inferencia sin adaptador separado.

El modelo se distribuye emparejado con un "harness" externo denominado Pi Harness H2, alojado en el repositorio `oreriano/agent-rsi-harnesses`, que aporta el andamiaje de agente necesario para ejecutar tareas de SWE-bench Verified. La ficha tecnica del autor lo etiqueta como `image-text-to-text`, `agent`, `coding` y `experimental-checkpoint`, con licencia Apache-2.0 heredada del modelo upstream.

Su relevancia es acotada pero interesante para investigacion: documenta un ciclo de adaptacion sobre 400 tareas de SWE-bench Verified con resultados medidos (243 aprobadas, 146 fallidas, 11 desconocidas) y una comparativa directa frente a la ronda anterior (241 frente a 221 en las 383 tareas con resultado conocido para ambos sistemas). No obstante, el propio autor advierte de que estas cifras miden adaptacion sobre las mismas tareas usadas para el ajuste y no rendimiento en held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), checkpoint fusionado en BF16; arquitectura exacta no disponible |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo upstream Qwen) |
| Formato de pesos | safetensors (6 shards, repo de 18.9 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen3.5-9B, un modelo de la familia Qwen3.5 con pipeline declarado `image-text-to-text`, lo que sugiere capacidades multimodales de entrada imagen+texto, aunque la model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion ni configuracion del encoder visual). Los pesos se distribuyen como checkpoint fusionado en BF16, sin adaptador LoRA separado, y conservan el inventario de tensores del modelo A, que omite 15 tensores auxiliares MTP (multi-token prediction) del export original de Qwen.

El entrenamiento de la ronda 2 (Model B) parte del checkpoint de la ronda 1 (Model A) y aplica LoRA de rango 4 con alpha 8 durante dos epocas y 50 pasos de optimizacion. El snapshot de entrenamiento cubre 98 tareas de evolucion y 466 acciones: 153 acciones procedentes de reinicios exitosos del profesor sobre 17 tareas fallidas y 313 acciones de 81 trayectorias exitosas del estudiante. Solo se supervisa la ultima accion del asistente y la actualizacion emplea ponderacion equilibrada por tarea. El componente H2 del harness anade realimentacion durante las fases de edicion y verificacion, ampliando lo que ya aportaba H1.

## Capacidades

- Generacion de texto conversacional y resolucion de tareas de programacion en el contexto de un agente (parcheo de repositorios, edicion de ficheros, verificacion).
- Capacidad multimodal de entrada imagen-texto declarada por el pipeline tag `image-text-to-text` del Hub, aunque no se documentan detalles ni evaluaciones de vision.
- Integracion con el harness Pi (H2) para ejecucion de tareas de SWE-bench Verified con realimentacion durante edicion y verificacion.
- Soporte de tool calling / function calling: no documentado explicitamente en la model card.
- Razonamiento multi-paso y comportamiento de agente: si, en la medida en que el modelo se usa dentro del bucle del harness Pi con acciones secuenciales supervisadas.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o etiquetas think: no se menciona en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos de RSI sobre SWE-bench Verified: el modelo se distribuye con instrucciones de descarga exactas (revision `model-round2` y commit del harness `31ff986e...`) y checksums SHA-256, lo que permite replicar la evaluacion de la ronda 2 en un entorno limpio.
- Investigacion sobre adaptacion con LoRA de bajo rango en tareas de agentes: el checkpoint documenta un ajuste de solo 50 pasos con rango 4 y alpha 8, util como referencia para estudiar cuanto puede moverse un modelo de 9B con presupuesto minimo de entrenamiento.
- Agente de resolucion de incidencias en repositorios pequenos o medianos: emparejado con el harness H2, el modelo puede recibir una tarea de tipo issue, editar ficheros y verificar el resultado, aunque las cifras de exito son de adaptacion y no de generalizacion.
- Estudio de la contribucion del harness frente al modelo: la serie publica pares (M0+H0, A+H1, B+H2, C+H3) que permiten comparar el efecto de cambiar el andamiaje sin cambiar el modelo base, o viceversa.
- Base para fine-tunes posteriores en dominios de codigo: al ser un checkpoint fusionado en BF16 con licencia Apache-2.0, puede servir como punto de partida para ajustes adicionales con LoRA en tareas de programacion especificas.
- Evaluacion de robustez y regresiones: el autor reporta 45 mejoras y 25 regresiones entre A+H1 y B+H2 sobre las 383 tareas con resultado conocido, lo que convierte al par en un caso de estudio para analizar que tipo de tareas empeoran tras una ronda de adaptacion.

## Benchmarks y rendimiento

| Sistema | Tareas evaluadas | Aprobadas | Fallidas | Desconocidas |
|---|---:|---:|---:|---:|
| B + H2 (ronda 2) | 400 | 243 | 146 | 11 |
| A + H1 (ronda 1) | 383 (con resultado conocido para ambos) | 221 | No disponible | No disponible |
| B + H2 (mismo subconjunto) | 383 | 241 | No disponible | No disponible |

En las 383 tareas con resultado conocido para ambos sistemas, B+H2 mejora en 45 tareas y regresiona en 25 respecto a A+H1. El autor advierte explicitamente de que estos resultados miden adaptacion sobre las 400 tareas usadas para el ajuste (las otras 100 tareas de SWE-bench Verified quedaron excluidas) y no establecen rendimiento en held-out ni aíslan la contribucion del modelo frente a la del harness. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB solo para pesos (9.4B parametros a 2 bytes), mas overhead de activaciones y cache KV; el repo ocupa 18.9 GB en disco.
- En cuantizacion de 8 bits el peso rondaria los 9-10 GB y en 4 bits los 5-6 GB, pero el autor no publica variantes cuantizadas ni recetas de cuantizacion.
- GPU recomendadas: no disponibles en la documentacion; por tamano, encaja en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en BF16 con margen ajustado, y en GPUs consumer de 16 GB solo si se cuantiza.
- Opciones de despliegue: el modelo se publica para `transformers` y el autor indica que el alias de API `Qwen/Qwen3.5-9B` deberia servir estos pesos; no se documentan recetas para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Requisitos de runtime adicionales: el harness Pi (H2) se distribuye por separado y su guia detalla los requisitos de entorno y el comando de lanzamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-agent-rsi-round2 (B) | 9.41B | No disponible | 243/400 en SWE-bench Verified (tareas de adaptacion) | Apache-2.0 | Hugging Face, revision `model-round2` |
| oreriano/qwen3.5-9b-agent-rsi-round1 (A) | No disponible (mismo linaje Qwen3.5-9B) | No disponible | 221/383 en el subconjunto comun | Apache-2.0 | Hugging Face, revision `model-round1` |
| oreriano/qwen3.5-9b-agent-rsi-round0 (M0) | No disponible | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, revision `model-round0` |
| Qwen/Qwen3.5-9B (upstream) | 9B (aproximado) | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (referenciado por el autor) |

La comparativa mas informativa es interna a la serie RSI del propio autor, ya que no se aportan datos de modelos externos equivalentes.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo etiqueta como `experimental-checkpoint` y con 65 descargas y 0 likes en el momento de la consulta; no es un modelo con validacion de produccion.
- Riesgo de sobreajuste a las tareas de evaluacion: las cifras de SWE-bench Verified corresponden a las 400 tareas usadas para adaptacion, no a un conjunto held-out; el propio autor lo senala.
- Confusion entre contribucion del modelo y del harness: los resultados se reportan para pares modelo+harness (B+H2 frente a A+H1), por lo que no se puede atribuir la mejora unicamente al checkpoint.
- Regresiones documentadas: 25 tareas empeoran respecto a la ronda anterior en el subconjunto comun, lo que indica inestabilidad en la adaptacion.
- 11 tareas con resultado desconocido en la evaluacion de B+H2, lo que introduce incertidumbre en las cifras agregadas.
- Tensores MTP omitidos: el checkpoint no incluye 15 tensores auxiliares de multi-token prediction del export original de Qwen, lo que puede afectar a tecnicas de decodificacion especulativa que dependan de ellos.
- Idiomas y contexto no documentados: no se puede asumir soporte multilingue ni una ventana de contexto concreta sin consultar la configuracion del modelo upstream.
- Dependencia de un harness externo: para reproducir los resultados de agente es necesario descargar el repositorio `agent-rsi-harnesses` en el commit exacto y verificar checksums; el modelo por si solo no incorpora el andamiaje.
- Licencias de terceros: aunque el modelo es Apache-2.0, Pi usa licencia MIT y las dependencias empaquetadas conservan sus licencias respectivas, lo que hay que revisar antes de uso comercial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round2
- Repositorio del harness: https://huggingface.co/oreriano/agent-rsi-harnesses
- Guia del harness H2 (ronda 2): https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/swe-bench-verified/round-2/README.md
- Ficheros del harness H2: https://huggingface.co/oreriano/agent-rsi-harnesses/tree/main/swe-bench-verified/round-2
- Extension H2.mjs: https://huggingface.co/oreriano/agent-rsi-harnesses/resolve/main/swe-bench-verified/round-2/harness/H2.mjs
- Checkpoint ronda 1 (modelo base): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round1
- Checkpoint ronda 0: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0
- Checkpoint ronda 3: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round3
- Release combinada original: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round2/tree/aa19af4b02ba9187aafd8c54c4fdd7ee92f66bce
- Repositorio Pi: https://github.com/earendil-works/pi
- Ficheros de integridad y procedencia citados en la model card: `agent.json`, `provenance.json`, `evaluation_summary.json`, `files.sha256`, `docs/UPSTREAM_MODEL_CARD.md` (dentro del repositorio del modelo)
