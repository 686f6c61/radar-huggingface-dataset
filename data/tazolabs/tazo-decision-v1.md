# tazolabs/tazo-decision-v1

## Resumen

tazo-decision-v1 es un modelo de decisión sobre audio desarrollado por tazolabs. Recibe un clip de audio, una pregunta y una lista de entre 1 y 32 opciones de respuesta, y devuelve una distribución de probabilidad sobre esas opciones. No genera texto libre: puntúa tokens de decisión asociados a cada opción, de modo que la salida es siempre una distribución válida y no puede alucinar respuestas fuera del conjunto proporcionado.

Está construido como un ajuste fino del Thinker de Qwen/Qwen2.5-Omni-7B (sin usar la torre de visión) y orientado a las decisiones que toma un agente de voz mientras escucha una llamada: si el interlocutor ha terminado su turno, quién habla, cómo se ha dicho algo o qué sonido se ha oído. También responde preguntas generales sobre habla, sonido y música.

El repositorio contiene únicamente los parámetros entrenados (unos 76 millones, 311 MB en safetensors) junto con el cargador `tazo_decision.py`; el modelo base se descarga en el primer uso. Su relevancia radica en que convierte la clasificación de audio en un problema de multiple-choice con salida calibrada, lo que simplifica la integración en pipelines de agentes de voz donde se necesita una decisión discreta y probabilística por turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker de Qwen2.5-Omni-7B (audio + texto) con MixLoRA en las FFN del modelo de lenguaje, LoRA en las 8 capas superiores del codificador de audio y embeddings de token de decisión |
| Parametros totales | 77.799.424 parametros en pesos completos del repositorio (unos 76M entrenados); el modelo base Qwen2.5-Omni-7B se carga aparte |
| Parametros activos | No es MoE; MixLoRA usa 4 expertos enrutados + 1 compartido con enrutamiento top-2 y rango 8 |
| Longitud de contexto | No disponible (heredada del modelo base; la model card advierte que contextos muy largos degradan la precisión) |
| Tipos de cuantizacion | No disponible (el autor indica ejecución en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (solo parámetros entrenados, 311 MB) + config.json + tazo_decision.py |

## Arquitectura y entrenamiento

El modelo parte del Thinker de Qwen2.5-Omni-7B, que procesa audio y texto; la torre de visión del modelo base no se utiliza. Sobre ese backbone se entrenan aproximadamente 76 millones de parámetros: expertos MixLoRA (4 enrutados más 1 compartido, enrutamiento top-2, rango 8) en cada FFN del modelo de lenguaje, LoRA de rango 8 en los 8 bloques superiores del codificador de audio y embeddings específicos para los tokens de decisión.

La entrada es un clip de audio (cualquier frecuencia de muestreo, remuestreado a 16 kHz mono), una pregunta, contexto de texto opcional y entre 1 y 32 opciones. Cada opción se etiqueta con un token de decisión en el prompt y el modelo puntúa esos tokens, produciendo siempre una distribución de probabilidad válida sobre las opciones dadas; sin opciones, devuelve una probabilidad sí/no. El modelo fue entrenado con las opciones barajadas y mayoritariamente sin texto de contexto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de audio en formato multiple-choice con salida probabilística calibrada (1 a 32 opciones).
- Preguntas sí/no cuando no se proporcionan opciones.
- Decisiones propias de agentes de voz: fin de turno del interlocutor, identificación del hablante, forma de emisión (paralingüística) y detección de sonidos.
- Preguntas generales sobre habla, sonido y música.
- Soporte de contexto de texto opcional (por ejemplo, la conversación previa o las instrucciones del agente).
- Procesamiento por lotes de varias preguntas en un único forward pass mediante `predict_batch`.
- Interfaz de línea de comandos en `tazo_decision.py`.
- No genera texto libre ni admite tool calling, agentes multi-paso, visión, ni otros idiomas distintos del inglés.

## Casos de uso

- Detección de fin de turno en agentes de voz: el modelo responde a "Has the caller finished their turn?" con probabilidades sobre opciones como "ha terminado", "seguirá hablando" o "no ha dicho nada", lo que permite al orquestador decidir si ceder el turno o esperar.
- Enrutamiento de llamadas por contenido: clasificar si el interlocutor habla con el agente, con alguien en la sala o consigo mismo, usando el contexto de la conversación para desambiguar.
- Análisis paralingüístico en atención al cliente: estimar el tono o la forma de emisión (por ejemplo, enfado o duda) a partir de opciones predefinidas, útil para escalar casos o ajustar la respuesta.
- Moderación y detección de eventos sonoros: preguntas como "Is a dog barking?" con opciones "dog barking", "siren", "rain" permiten etiquetar clips cortos sin necesidad de un clasificador específico por clase.
- Evaluación de calidad de audio y transcripciones: decidir entre opciones sobre inteligibilidad, ruido de fondo o presencia de música, integrable en pipelines de control de calidad.
- Preguntas de comprensión auditiva en benchmarks o sistemas de evaluación: el formato multiple-choice con probabilidades facilita medir precisión y calibración sin postprocesado de texto.
- Análisis de grabaciones de reuniones: combinar varios clips unidos con silencios y marcadores de posición en el contexto para preguntar quién habla o qué se ha dicho en cada segmento.

## Benchmarks y rendimiento

| Benchmark | Preguntas | Precision |
|---|---:|---:|
| MMAU test (servidor oficial) | 9.000 | 71,19 |
| MMAU test-mini | 1.000 | 73,90 |
| MMAU-Pro (multiple-choice cerrado, clip único) | 2.809 | 56,14 |
| MMAR | 1.000 | 62,40 |
| MMSU | 5.000 | 67,82 |
| AudioDecisionBench-v0 (items publicos) | 1.989 | 63,54 |
| EARS-bench | 15.218 | 59,05 |
| EARS-bench streaming | 911 | 56,09 |
| DECIDE (benchmark privado de agentes de voz, sin contexto) | 4.867 | 68,19 |

Desglose de MMAU test por dominio: habla 73,53; sonido 75,33; música 64,70. Por dificultad en test: fácil 68,36; medio 74,87; difícil 64,64. En test-mini: habla 74,47; sonido 78,98; música 68,26.

Desglose de MMSU: percepción semántica 63,94; fonológica 55,94; paralingüística 45,64; percepción global 53,88; razonamiento semántico 90,07; fonológico 82,91; paralingüístico 57,61; razonamiento global 82,69.

Desglose de EARS-bench: dinámica de conversación 57,4; hablantes 52,3; entrega 60,1; sonido y señal 54,7; contenido hablado 67,7. Las filas de un solo clip puntúan 61,9 y las de varios clips 51,5; para estas últimas se unieron los clips con 1 s de silencio y se añadieron marcadores `[audio N, a-b s]` en el contexto.

Desglose de MMAR: habla 66,33; sonido 62,42; música 50,97; sonido + habla 68,35; música + habla 63,41; sonido + música + habla 62,50; sonido + música 45,45.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB en bf16 para clips cortos; clips largos y lotes grandes requieren más memoria.
- GPU recomendadas: el autor probó en NVIDIA A100 40GB. Por memoria, encajan A100 40GB, H100 y GPUs de 24 GB o más solo con clips muy cortos y lotes pequeños.
- GPU de consumo: no se indica soporte probado en RTX 4090 ni en GPUs de 16 GB; con 18 GB estimados en bf16, una RTX 4090 de 24 GB podría ser insuficiente según la longitud del clip y el lote.
- Opciones de despliegue: el repositorio incluye `tazo_decision.py` con `TazoDecision.from_pretrained`, `predict`, `predict_batch` y una CLI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de una comparativa publicada por el autor frente a modelos de la misma categoría. Los benchmarks reportados (MMAU, MMSU, MMAR, EARS-bench) permiten comparar contra otros modelos evaluados en esas mismas suites, pero la información proporcionada no incluye resultados de terceros. Alternativas estructuralmente cercanas serían el propio Qwen2.5-Omni-7B como modelo generativo de audio y texto, u otros modelos de comprensión de audio, pero no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de funcionamiento en otros idiomas.
- El contexto de texto largo puede reducir la precisión, ya que el modelo se entrenó mayoritariamente sin contexto.
- Un clip por pregunta: para varias grabaciones hay que unirlas con silencios y describir su posición en el contexto, lo que degrada los resultados (51,5 frente a 61,9 en EARS-bench).
- El orden de las opciones influye en la estabilidad de las puntuaciones; se recomienda mantenerlo fijo entre llamadas comparables.
- No genera texto libre, por lo que no sirve para tareas generativas ni de razonamiento abierto.
- En tareas paralingüísticas y de música los resultados son más bajos (45,64 en paralingüística de percepción en MMSU; 50,97 en música en MMAR).
- Riesgo de alucinación reducido por diseño al restringir la salida a las opciones dadas, pero la calibración de probabilidades no está verificada en la información disponible.
- Licencia Apache 2.0: permite uso comercial, aunque el modelo base Qwen2.5-Omni-7B tiene su propia licencia que debe respetarse.
- Requiere alrededor de 18 GB de VRAM en bf16, lo que limita el despliegue en GPUs de consumo.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tazolabs/tazo-decision-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- MMAU: https://github.com/Sakshi113/MMAU
- MMAU-Pro: https://huggingface.co/datasets/gamma-lab-umd/MMAU-Pro
- MMAR: https://huggingface.co/datasets/BoJack/MMAR
- MMSU: https://huggingface.co/datasets/ddwang2000/MMSU
- AudioDecisionBench-v0: https://huggingface.co/datasets/decagon-ai/AudioDecisionBench-v0
- EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
