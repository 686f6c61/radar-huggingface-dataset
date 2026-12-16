# rui232/openskydive-grounding-head-v5-524k

## Resumen

OpenSkydive Grounding Head v5 (524K) es una cabeza de grounding visual de 11,6 millones de parámetros que se monta sobre el backbone congelado Qwen2.5-Omni-3B (rama Thinker). Su función es mapear una instrucción en lenguaje natural más una captura de pantalla de escritorio a un punto de clic continuo normalizado en el rango [0, 1]. No es un modelo completo de planificación de acciones: es un localizador de un solo clic que el proyecto OpenSkydive, un agente de computer-use en tiempo real de código abierto, envuelve como proveedor de grounding local opcional.

El checkpoint `grounding_head_v5_524_scale.pt` ocupa 46,6 MB y contiene 11.645.954 parámetros con arquitectura v5 (8 cabezas, latente de 128, hidden size de 2048). Las características visuales se extraen a 524.288 píxeles (rejilla visual de aproximadamente 19×34 = 646 celdas). La cabeza predice una distribución sobre celdas de la rejilla visual más un desplazamiento continuo intra-celda, lo que permite una localización sub-píxel dentro de cada celda.

Es relevante porque aborda el problema del GUI grounding en agentes de computer-use con un enfoque ligero y entrenable: en lugar de ajustar un modelo multimodal completo, congela el backbone y entrena únicamente una cabeza de 11,6 M de parámetros sobre características cacheadas. El resultado es un pipeline que corre en una RTX 5060 Ti de 16 GB con una latencia media de 421,2 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de grounding visual v5 (8 cabezas × latente 128, hidden size 2048) sobre backbone Qwen2.5-Omni-3B Thinker congelado |
| Parametros totales | 11.645.954 (cabeza); backbone Qwen2.5-Omni-3B congelado adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen2.5-Omni-3B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en fp32; el backbone se usa en bf16 en la evaluación) |
| Idiomas soportados | Inglés (en) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | PyTorch (.pt); checkpoint `grounding_head_v5_524_scale.pt` de 46,6 MB con SHA-256 `6971e0ae59a893f7274f0e14f934e901336cb5a7b419e226c815a36c1b16caaa` |

## Arquitectura y entrenamiento

La cabeza recibe tres entradas: el estado oculto final del token de prompt (query), los estados ocultos de los parches visuales del frame actual y hasta 96 estados ocultos de tokens de instrucción posteriores a la imagen (usados por la rama de emparejamiento token-celda de la v5). La salida es un punto `(x, y)` continuo normalizado en [0, 1]; multiplicándolo por las dimensiones de la captura se obtiene el clic en píxeles. El mecanismo combina una clasificación de región sobre celdas de la rejilla visual (objetivos basados en solapamiento de bounding box) con una regresión Smooth-L1 ponderada por área del desplazamiento intra-celda.

El entrenamiento usó el conjunto GroundCUA 87-platform scaling, con 13.633 registros reales de grounding de escritorio divididos en 12.253 de entrenamiento y 1.380 de validación (split a nivel de tarea, sin solapamiento con las capturas de test `strat120`). Se entrenó durante 30 épocas (mejor checkpoint en la época 23), semilla 42, sobre características de prompt, visión e instrucción cacheadas extraídas del Thinker de 3B congelado a `image_max_pixels=524288`. Los metadatos del checkpoint (`arch`, `hidden_size`, `heads`, `latent`, `dropout`, `model`, `image_max_pixels`, `epoch`, `val`) están almacenados dentro del propio archivo `.pt`.

## Capacidades

- Localización de un punto de clic continuo a partir de una instrucción en inglés y una captura de pantalla de escritorio.
- Predicción de distribución sobre celdas de la rejilla visual (646 celdas a 524.288 píxeles) más offset intra-celda para precisión sub-píxel.
- Emparejamiento token-celda mediante hasta 96 estados ocultos de tokens de instrucción posteriores a la imagen.
- Integración como proveedor de grounding local opcional dentro del agente OpenSkydive.
- No realiza planificación de acciones ni generación de texto libre: es exclusivamente una cabeza de grounding de un solo clic.
- No soporta tool calling, function calling ni razonamiento multi-paso por sí misma; esas capacidades residen en el backbone Qwen2.5-Omni-3B y en la capa de agente de OpenSkydive.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Automatización de escritorio con agentes computer-use: la cabeza recibe una instrucción como "Click the Save button" y una captura, y devuelve coordenadas de clic que el agente OpenSkydive ejecuta tras pasar por su capa de seguridad y aprobación humana.
- Localización de elementos de interfaz en pipelines de testing E2E: dado un selector descrito en lenguaje natural y una captura del estado actual de la aplicación, se obtiene el punto de clic para automatizar interacciones sin depender de selectores DOM frágiles.
- Asistencia a usuarios con discapacidad motriz: un sistema de control por voz o texto puede traducir órdenes en lenguaje natural a coordenadas de clic sobre la pantalla, con la cabeza actuando como localizador de baja latencia (421 ms medios).
- Grabación y reproducción de flujos de trabajo: a partir de capturas y descripciones de acciones, se pueden reconstruir los puntos de clic para reproducir secuencias de operaciones sobre aplicaciones de escritorio.
- Anotación semiautomática de datasets de grounding: la cabeza sirve para preetiquetar pares instrucción-captura-coordenada que luego se revisan manualmente, reduciendo el coste de curación de datos para entrenar otros modelos de computer-use.
- Investigación en grounding visual ligero: al congelar el backbone y entrenar solo 11,6 M de parámetros, es un banco de pruebas económico para estudiar objetivos de regresión intra-celda, emparejamiento token-celda y escalado de resolución de imagen (524K frente a otras escalas).
- Despliegue en entornos con GPU de gama media: con un pico de 10,16 GB de VRAM en una RTX 5060 Ti de 16 GB, es viable en estaciones de trabajo consumer para prototipos de agentes de escritorio.

## Benchmarks y rendimiento

Evaluación estratificada GroundCUA (`strat120`: 120 registros reservados en 12 plataformas, 24 capturas no vistas):

| Metrica | Caracteristicas cacheadas | Extremo a extremo en vivo (procesador + 3B + cabeza) |
|---|---:|---:|
| bbox hit (±4 px de margen) | 51/120 (42,5 %) | 49/120 (40,8 %) |
| centro ≤ 24 px | 41/120 (34,2 %) | 39/120 (32,5 %) |
| error mediano de centro | 51,6 px | 57,0 px |
| error medio de centro | 166,4 px | 180,3 px |
| oráculo de centro de rejilla (cota superior de bbox hit) | 94/120 (78,3 %) | — |

Split de validación (1.380 registros), mejor época 23: bbox 590/1.380 (42,75 %), centro 483/1.380 (35,0 %), error mediano de centro 43,3 px, oráculo de centro de rejilla 78,7 %.

Latencia en vivo en una NVIDIA RTX 5060 Ti de 16 GB (Thinker en bf16 + cabeza en fp32, `image_max_pixels=524288`): media 421,2 ms, p50 407,1 ms, p95 422,1 ms, pico de VRAM 10,16 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: pico medido de 10,16 GB con el Thinker en bf16 y la cabeza en fp32 a `image_max_pixels=524288`.
- GPU recomendadas: NVIDIA RTX 5060 Ti de 16 GB (configuración medida por el autor); se requiere al menos 12 GB de VRAM para el pipeline completo en bf16.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 5060 Ti 16 GB). La cabeza sola (46,6 MB en fp32) cabe en cualquier GPU, pero el backbone de 3B en bf16 domina el consumo.
- Opciones de despliegue: PyTorch con `transformers` (Qwen2_5OmniProcessor y Qwen2_5OmniThinkerForConditionalGeneration) y el módulo `grounding_head.py` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: media 421,2 ms, p50 407,1 ms, p95 422,1 ms por muestra en RTX 5060 Ti 16 GB; no se reporta throughput agregado.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El modelo es una cabeza de grounding específica para Qwen2.5-Omni-3B y no existen datos en la model card sobre otros localizadores de GUI con los que contrastarlo.

## Limitaciones y advertencias

- No es un modelo de planificación de acciones: solo predice un punto de clic; cualquier secuencia multi-paso debe orquestarla el agente OpenSkydive.
- Precisión moderada: el bbox hit a ±4 px es del 40,8 % en vivo y el error mediano de centro de 57,0 px; el error medio (180,3 px) indica una cola de fallos considerable.
- Brecha respecto al oráculo: el oráculo de centro de rejilla alcanza el 78,3 %, lo que sugiere margen de mejora en la selección de celda.
- Idioma: solo inglés según la model card; las instrucciones en otros idiomas no están soportadas explícitamente.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de cualquier despliegue productivo.
- Dependencia del backbone: requiere descargar y ejecutar Qwen2.5-Omni-3B congelado, con el coste de VRAM y latencia asociado.
- Resolución fija de características visuales a 524.288 píxeles; el rendimiento en pantallas de resolución muy alta o con elementos pequeños puede degradarse.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento se limita a 13.633 registros de escritorio de GroundCUA en 87 plataformas, lo que puede infrarepresentar interfaces poco comunes.
- Riesgo de alucinación de coordenadas: al predecir un punto continuo siempre se emite una localización, incluso si el elemento descrito no está presente en la captura; el agente debe validar antes de ejecutar acciones sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/rui232/openskydive-grounding-head-v5-524k
- Backbone Qwen2.5-Omni-3B: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Proyecto OpenSkydive: https://github.com/wr-web/openskydive
- Checkpoint: https://huggingface.co/rui232/openskydive-grounding-head-v5-524k/blob/main/grounding_head_v5_524_scale.pt
- Código de carga: https://huggingface.co/rui232/openskydive-grounding-head-v5-524k/blob/main/grounding_head.py
- Metadatos: https://huggingface.co/rui232/openskydive-grounding-head-v5-524k/blob/main/config.json
- Resultados por muestra: https://huggingface.co/rui232/openskydive-grounding-head-v5-524k/tree/main/results
