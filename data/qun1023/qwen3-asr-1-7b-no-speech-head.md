# Qun1023/Qwen3-ASR-1.7B-no-speech-head

## Resumen

Qun1023/Qwen3-ASR-1.7B-no-speech-head es una sonda lineal (linear probe) de 50,4 KB y 4.097 parámetros en float32 que calcula la probabilidad de ausencia de voz (`no_speech_prob`) a partir de los embeddings del encoder de audio pre-LM del modelo Qwen/Qwen3-ASR-1.7B (dimensión oculta de 2048). El autor es Qun1023, un usuario de Hugging Face, y el artefacto se apoya en el modelo base de reconocimiento automático del habla Qwen3-ASR-1.7B de Alibaba Qwen.

La pieza resuelve un problema concreto de los despliegues ASR en producción: filtrar clips sin habla (tos, estornudos, risas, aplausos, golpes, teclados o silencio) antes de que el modelo de reconocimiento genere alucinaciones de texto. Al operar sobre las embedding del encoder pre-LM, el filtro se ejecuta en la propia ruta caliente del encoder, sin servicios externos adicionales ni sincronización con el host.

Es relevante ahora porque los pipelines de voz en tiempo real (agentes conversacionales, transcripción en streaming) necesitan detectores de actividad de voz baratos y precisos que no añadan latencia ni coste de infraestructura. El artefacto se distribuye bajo licencia Apache 2.0 e incluye una ruta de despliegue documentada con `sgl-omni serve` de SGLang Omni, aunque el repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (regresión logística con normalización) sobre embeddings de encoder de audio pre-LM de Qwen3-ASR-1.7B |
| Parametros totales | 4.097 parámetros (float32, 50,4 KB); el modelo base Qwen3-ASR-1.7B tiene 1.700 millones de parámetros (dato del nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para la sonda; depende de la ventana del encoder de Qwen3-ASR-1.7B (no disponible) |
| Tipos de cuantizacion | No disponible (la sonda se publica en float32; el checkpoint está pensado para cargarse con `weights_only=True`) |
| Idiomas soportados | No disponibles explícitamente; la evaluación del autor menciona clips en inglés y chino (EN/ZH) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch `no_speech_head.pt` con cuatro tensores float32 (`weight`, `bias`, `mu`, `sd`) |

## Arquitectura y entrenamiento

La sonda no es un transformer ni un modelo de lenguaje: es una regresión logística regularizada con L2 entrenada sobre las salidas del encoder de audio pre-LM de Qwen/Qwen3-ASR-1.7B. Para cada ventana, el procedimiento concatena el promedio y el máximo sobre el eje temporal de las embeddings del encoder (forma `(T, 2048)`), obteniendo un vector de 4.096 dimensiones. A continuación aplica una normalización con media (`mu`) y desviación típica (`sd`) de 4.096 dimensiones, una proyección con `weight` de forma `(1, 4096)` y `bias` de forma `(1,)`, y una función sigmoide para producir `no_speech_prob`.

El entrenamiento se realizó sobre clips equilibrados de voz frente a no voz, combinando corpus de habla con eventos no vocales de ESC-50 y silencio. Al consumir las embedding pre-LM directamente dentro del servicio de inferencia, el filtro evita un segundo modelo de detección de actividad de voz (hay referencias a Silero VAD de 500 ms en la evaluación) y no requiere sincronización con el host en la ruta caliente del encoder.

## Capacidades

- Puntuación de probabilidad de ausencia de voz (`no_speech_prob`) por ventana de audio a partir de embeddings del encoder pre-LM de Qwen3-ASR-1.7B.
- Detección de actividad de voz implícita mediante umbral (0,985 en la evaluación del autor), sin un módulo VAD externo.
- Filtrado de eventos no vocales: tos, estornudos, risas, aplausos, golpes y teclados (categorías de ESC-50).
- Supresión de alucinaciones de transcripción en clips sin habla dentro de pipelines ASR.
- Integración como extensión en SGLang Omni mediante el parámetro `asr.factory.no_speech_head_path`.
- Devolución de la puntuación al cliente a través de la API `/v1/audio/transcriptions` con el parámetro `return_no_speech_prob=true` en el campo `sglext.no_speech_prob`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües propias: su única salida es una probabilidad escalar.
- No es un modelo de ASR completo: requiere el modelo base Qwen/Qwen3-ASR-1.7B para transcribir.

## Casos de uso

- Filtrado de alucinaciones en ASR en producción: pasando `return_no_speech_prob=true` en `/v1/audio/transcriptions` y descartando transcripciones con `sglext.no_speech_prob` por encima de 0,985, se eliminan salidas de texto inventadas en clips sin habla en inglés (102 clips no vocales en la evaluación del autor: 60/60 de ESC-50 rechazados y 12/12 alucinaciones de Full-Duplex-Bench v3.0 eliminadas).
- Agentes conversacionales full-duplex: en diálogo continuo con VAD de 500 ms, la sonda descarta segmentos con ruido ambiental (risas, toses, teclados) antes de invocar el LM, reduciendo turnos falsos.
- Transcripción en streaming de reuniones y llamadas: al ejecutarse sobre las embeddings del encoder, no añade una segunda pasada ni un modelo de voz adicional, lo que mantiene la latencia de la ruta caliente.
- Enrutado de audio en pipelines de medios: separar clips de voz de los de música o efectos para decidir si se transcriben, se indexan o se descartan, con un coste de 4.097 parámetros.
- Telefonía y atención al cliente: descartar silencios y ruido de fondo en grabaciones de call center antes de enviar los segmentos al ASR, evitando facturar o almacenar transcripciones vacías con texto ficticio.
- Evaluación y monitorización de calidad ASR: usar la puntuación `no_speech_prob` como métrica de confianza para auditar la tasa de falsos positivos del ASR sobre un corpus propio (el autor reporta 0/323 falsos positivos sobre 5 corpus de habla real).
- Investigación en detección de actividad de voz: servir como línea base ligera y reproducible de una sonda lineal sobre embeddings de un encoder ASR, entrenable con regresión logística y evaluable en scripts propios.

## Benchmarks y rendimiento

El autor publica una evaluación con umbral 0,985:

| Conjunto de datos | Resultado |
|---|---:|
| ESC-50 sin voz (60 clips enmarcados por VAD: tos, estornudos, risas, aplausos, golpes, teclados) | 60/60 (100,0 %) rechazados |
| Full-Duplex-Bench v3.0 con blips sin voz (piloto de 16 clips, VAD Silero de 500 ms) | 12/12 alucinaciones eliminadas (`language="en"`) |
| Habla real en 5 corpus (323 clips: FDB 80, Speech Commands v0.02 60, SLURP cerca+lejos 90, VoiceBench 60, trampas de palabras cortas EN/ZH 33) | 0/323 (0,0 %) falsos positivos |

No se han publicado resultados de benchmarks en la información disponible para métricas ASR estándar (WER, MMLU, HumanEval, GSM8K u otras): la sonda solo reporta detección de no voz y falsos positivos.

## Requisitos de hardware

- La sonda ocupa 50,4 KB (4.097 parámetros float32); el consumo de VRAM real lo determina el modelo base Qwen/Qwen3-ASR-1.7B que se cargue junto a ella.
- GPU recomendadas para el modelo base de 1,7 mil millones de parámetros: no especificadas por el autor; por tamaño, encaja en GPUs de gama media o alta, pero no hay datos de prueba en la información proporcionada (no disponible).
- Compatibilidad con GPU de consumo: no disponible (depende de la cuantización elegida para el modelo base, no documentada aquí).
- Opciones de despliegue: SGLang Omni (`sgl-omni serve`) con los parámetros `--model-path Qwen/Qwen3-ASR-1.7B` y `--asr.factory.no_speech_head_path ./no_speech_head/no_speech_head.pt`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este artefacto.
- Descarga: `huggingface-cli download Qun1023/Qwen3-ASR-1.7B-no-speech-head no_speech_head.pt --local-dir ./no_speech_head`.
- Latencia y throughput: no disponibles; el autor afirma cero sincronización con el host en la ruta caliente del encoder, pero no publica cifras de latencia ni de throughput.
- El repositorio figura con tamaño 0,0 GB en la información de Hugging Face, lo que debe contrastarse al descargar el archivo `no_speech_head.pt`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qun1023/Qwen3-ASR-1.7B-no-speech-head | Sonda lineal de no voz sobre encoder ASR | 4.097 | No disponible | 60/60 ESC-50 rechazados; 0/323 falsos positivos | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-ASR-1.7B | Modelo ASR completo | 1,7 mil millones | No disponible | No disponible en esta ficha | No disponible | Hugging Face (modelo base declarado) |
| Silero VAD | Detector de actividad de voz | No disponible | No disponible | Usado como referencia de ventana de 500 ms en la evaluación del autor | No disponible | No disponible en la información proporcionada |

No se conocen otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el entrenamiento con ESC-50 y silencio deja sin evaluar dominios acústicos no representados (por ejemplo, ruido industrial o habla con música de fondo).
- Riesgo de alucinación: la sonda no genera texto, pero su umbral de 0,985 es un punto de operación fijado por el autor; no se documenta la curva ROC ni la calibración en otros idiomas o condiciones.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; la evaluación solo cubre habla en inglés y chino (EN/ZH) y eventos de ESC-50, por lo que el comportamiento en otros idiomas no está verificado.
- Dependencia del modelo base: el repositorio está alineado con la versión de Qwen/Qwen3-ASR-1.7B y con la integración de SGLang Omni (`asr.factory.no_speech_head_path`); no se documenta compatibilidad con otras versiones del modelo base ni con otros motores de inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3-ASR-1.7B, cuya licencia no se detalla en la información disponible.
- Caveat de producción: el umbral 0,985 se validó sobre conjuntos pequeños (60 clips de ESC-50, 16 clips de Full-Duplex-Bench v3.0 y 323 clips de habla); conviene recalibrar sobre datos propios. Además, el repositorio tiene 0 descargas y 0 me gusta, por lo que el soporte de la comunidad es limitado.
- Formato de carga: el checkpoint contiene tensores `mu`, `sd`, `weight` y `bias` que deben respetarse exactamente en el orden del snippet de la model card (extracción con `mean` y `max`, normalización y proyección); cualquier cambio en la agregación temporal altera la puntuación.

## Enlaces

- Hugging Face: https://huggingface.co/Qun1023/Qwen3-ASR-1.7B-no-speech-head
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio y documentación de SGLang Omni: no disponible en la información proporcionada
- Dataset ESC-50: no disponible en la información proporcionada (solo se menciona por nombre)
- Full-Duplex-Bench v3.0: no disponible en la información proporcionada (solo se menciona por nombre)
- Speech Commands v0.02, SLURP y VoiceBench: no disponibles en la información proporcionada (solo se mencionan por nombre)
- Papers, blogs o demos adicionales: no disponibles
