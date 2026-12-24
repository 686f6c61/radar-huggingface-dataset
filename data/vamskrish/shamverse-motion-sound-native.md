# vamskrish/shamverse-motion-sound-native

## Resumen

ShamVerse Synchro | Native Motion + Sound es un proyecto de investigación de código abierto publicado por el autor vamskrish en diciembre de 2026. Se presenta como un piloto de análisis multimodal audio-vídeo que no es un LLM de propósito general, sino un analista de conjunto cerrado: recibe vídeo RGB grabado, audio PCM nativo sincronizado y una pregunta textual, y devuelve una respuesta textual con evidencia temporal.

El modelo de referencia documentado tiene 73.913 parámetros entrenables inicializados aleatoriamente, entrenado en una única Tesla T4 durante 240 actualizaciones de optimizador sobre 5.760 muestras procedurales. Según la model card, la evaluación sobre 240 clips sintéticos retenidos del mismo generador obtiene 240/240 en tres modos de pregunta fijos, con error medio de 0 ms en una resolución de tick de 40 ms. El autor insiste en que estos resultados no representan razonamiento real sobre vídeo ni comprensión causal.

Actualmente el repositorio se encuentra en un estado de benchmark pendiente: el intento de ingestión de datos reales (v1) falló en Kaggle sobre T4 x2 tras 47 segundos, al recibir errores HTTP 429 de Wikimedia en 15 de 19 fuentes candidatas. No existen pesos entrenados nuevos, métricas sobre datos reales ni resultados de calidad posteriores al piloto sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (piloto de investigación con red neuronal de 73.913 parámetros entrenables, inicialización aleatoria; no se detalla la tipología) |
| Parametros totales | 73.913 parámetros entrenables |
| Parametros activos | No aplicable (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (preguntas fijas definidas en el protocolo sintético) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (.pt), con hash SHA-256 publicado |

## Arquitectura y entrenamiento

La model card describe un piloto de análisis multimodal nativo que toma como entrada vídeo RGB archivado, PCM de audio nativo sincronizado y una pregunta textual, y produce una respuesta textual con marcas temporales de evidencia. El piloto medido el 20 de diciembre de 2026 cuenta con 73.913 parámetros entrenables inicializados aleatoriamente y 240 actualizaciones de optimizador realizadas sobre una Tesla T4, con 5.760 extracciones procedurales.

El entrenamiento y la evaluación del piloto se hicieron sobre datos sintéticos del mismo generador, con tres modos de pregunta fijos: dirección del movimiento, inicio del sonido y relación temporal (antes/alineado/después o abstención). Se reportan 240/240 aciertos en 240 clips retenidos y un error medio de 0 ms en la detección de inicio de sonido y de cruce de objeto en movimiento, con resolución de tick de 40 ms. El propio autor califica estos resultados como evidencia sintética, no como capacidad general.

Existe además un intento de benchmark nativo sobre medios reales (v1) con tres etiquetas débiles de escena y tres desplazamientos de audio impuestos, bajo una puerta mínima de diversidad de fuentes. La ejecución en Kaggle sobre T4 x2 falló a los 47 segundos: solo 4 de 19 fuentes audiovisuales se decodificaron y las otras 15 recibieron HTTP 429 de Wikimedia. La puerta de fuentes independientes detuvo el experimento antes del entrenamiento, por lo que no hay checkpoint, ni métricas de precisión, ni latencias de esa ejecución.

El repositorio incluye también un componente histórico de generación conjunta movimiento/sonido con manuscrito, código simbólico y tests en CPU, conservado solo como procedencia. Adicionalmente se publica un contrato de servicio de solo replay acotado, con esquema de petición y diez tests de validación de petición que pasaron independientemente de PyTorch; la carga del modelo y la inferencia no están verificadas y no se inició ningún worker de RunPod.

## Capacidades

- Análisis de vídeo RGB grabado con audio PCM sincronizado y pregunta textual: devuelve respuesta textual y evidencia con marcas temporales.
- Detección de dirección de movimiento en clips sintéticos del generador procedural (240/240 en el piloto).
- Detección de inicio de sonido con resolución de tick de 40 ms (error medio de 0 ms en el piloto sintético).
- Clasificación de relación temporal antes/alineado/después con opción de abstención.
- Contrato de servicio de solo replay acotado, con esquema JSON y tests de validación de petición.
- No soporta generación de vídeo ni de audio.
- No soporta conversación hablada ni interacción por voz.
- No es un agente con toma de acciones.
- No es un LLM de dominio abierto; es un analista de conjunto cerrado.
- Soporte multilingüe: no disponible (preguntas fijas en el protocolo sintético).

## Casos de uso

- Validación de sincronía audiovisual: usar el modelo para comprobar si el audio y el vídeo están alineados en productos de posproducción; el contrato de replay permite lanzar peticiones con evidencia temporal y detectar desfases de 40 ms o mayores.
- Investigación académica de referencia: reproducir el piloto sintético con los scripts `train_prompted_av.py` y `av_analysis.py` para estudiar el comportamiento de una red de 73.913 parámetros en tareas de análisis audiovisual acotadas.
- Benchmark de ingestión de datos: reutilizar el protocolo de la puerta de diversidad de fuentes y el manifiesto de licencias para diseñar pipelines de evaluación con fuentes independientes y evitar fugas entre entrenamiento y test.
- Test de contrato de servicio: emplear el esquema `replay-schema.json` y `test_contract.py` para validar integraciones de servicio antes de conectar modelos reales, ya que esos tests pasan sin PyTorch.
- Estudio de casos de abstención: usar la salida "before/aligned/after or abstention" para investigar cuándo un modelo pequeño debe rechazar una pregunta por falta de evidencia.
- Prototipado educativo de análisis multimodal: servir de base didáctica para explicar la diferencia entre evidencia sintética y evaluación sobre datos reales, dado que el autor documenta el fallo del benchmark v1 y la puerta de diversidad de fuentes.
- Auditoría de licencias de datasets AV: el manifiesto `source-license-manifest.json` sirve para arrancar procesos de revisión de licencias CC0/BY antes de construir un dataset propio.
- Revisión de reproducibilidad: comparar el hash SHA-256 publicado del checkpoint con el obtenido al descargarlo, y verificar las notas de corrección del manuscrito antes de citar los resultados.

## Benchmarks y rendimiento

Resultados publicados en la model card, correspondientes al piloto sintético del 20 de diciembre de 2026 (240 clips retenidos, tres modos de pregunta fijos, una Tesla T4):

| Modo de pregunta | Aciertos | Total | Observaciones |
|---|---|---|---|
| Dirección del movimiento | 240 | 240 | Datos sintéticos del mismo generador |
| Inicio del sonido | 240 | 240 | Error medio de 0 ms a resolución de tick de 40 ms |
| Relación temporal (before/aligned/after o abstención) | 240 | 240 | Incluye opción de abstención |

No hay resultados sobre datos reales. El intento de benchmark nativo v1 falló antes del entrenamiento por la puerta de diversidad de fuentes tras 15 respuestas HTTP 429 de Wikimedia, y la model card indica explícitamente que no existe checkpoint, precisión, latencia ni resultado de calidad para esa ejecución.

## Requisitos de hardware

- Inferencia del piloto sintético: una única Tesla T4 fue suficiente para entrenar 73.913 parámetros en 240 actualizaciones y evaluar 240 clips; la memoria exacta de inferencia no está publicada.
- GPU recomendadas: Tesla T4 para ejecutar el piloto; el intento de benchmark v1 se lanzó sobre T4 x2 y terminó a los 47 segundos por errores HTTP 429 del origen de datos, no por límites de hardware.
- GPU de consumidor: no hay datos publicados de ejecución en RTX 4090, RTX 3090 ni GPUs de gama media; por el tamaño del checkpoint es plausible, pero no está verificado.
- Opciones de despliegue: el repositorio publica un contrato de servicio de solo replay (`serve_contract.py`, `replay-schema.json`), con diez tests de validación de petición que pasan sin PyTorch. La carga del modelo y la inferencia no están verificadas y no se inició ningún worker de RunPod.
- Latencia y throughput: no disponibles. No se han publicado mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No disponible. El proyecto no se enmarca en una familia de modelos comparables publicados: es un piloto de investigación de 73.913 parámetros sobre datos sintéticos, con benchmark real pendiente y sin pesos alternativos de referencia en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Synchro (piloto) | 73.913 entrenables | No disponible | 240/240 en tres modos sintéticos; sin datos reales | No disponible | Model card y checkpoint .pt en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los únicos resultados publicados son sintéticos y provienen del mismo generador que los datos de evaluación; el autor los califica explícitamente como evidencia sintética, no como razonamiento real sobre vídeo ni comprensión causal.
- El benchmark sobre medios reales v1 no llegó a entrenar: la puerta de diversidad de fuentes lo detuvo tras 15 errores HTTP 429 de Wikimedia, y no existe checkpoint ni métrica de esa ejecución.
- La evaluación de datos reales usa tres etiquetas débiles de escena y tres desplazamientos de audio impuestos, no inferencia causal.
- Es un analista de conjunto cerrado con preguntas fijas; no es un LLM de dominio abierto ni un agente con toma de acciones.
- No genera vídeo ni audio, ni mantiene conversación hablada.
- Licencia no disponible: antes de reutilizar el checkpoint hay que verificar los términos del repositorio y el manifiesto de fuentes.
- La carga del modelo y la inferencia no están verificadas: los diez tests de validación de petición pasan independientemente de PyTorch y no se inició ningún worker de RunPod.
- Repositorio con 0 descargas, 0 likes y tamaño de 0.0 GB en el momento de la consulta: no hay evidencia externa de uso en producción.
- Riesgo de alucinación no medido: no hay evaluación de robustez ni de sesgos en la información disponible.
- Idiomas no disponibles: no hay garantías de comportamiento fuera de las preguntas fijas del protocolo sintético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vamskrish/shamverse-motion-sound-native
- Notebook Kaggle v1 (ingestión fallida, versión 385877790): https://www.kaggle.com/code/vams2krish/shamverse-synchro-continuum-kaggle?scriptVersionId=385877790
- Log del fallo de ingestión v1: https://www.kaggle.com/code/vams2krish/shamverse-synchro-continuum-kaggle/log?scriptVersionId=385877790
- Notebook Kaggle del piloto sintético: https://www.kaggle.com/code/vams2krish/shamverse-prompted-av-kaggle
- Modelo relacionado Duplex Voice: https://huggingface.co/vamskrish/shamverse-duplex-voice-native
- Modelo relacionado Streaming AV Agent: https://huggingface.co/vamskrish/shamverse-streaming-av-native
- Archivos citados en la model card (relativos al repositorio): `NATIVE-AV-PENDING-RELEASE.md`, `experiment.py`, `ShamVerse_Synchro_Continuum_Kaggle.ipynb`, `source-license-manifest.json`, `serve_contract.py`, `replay-schema.json`, `test_contract.py`, `ARCHITECTURE-CORRECTION.pdf`, `architecture-correction.tex`, `prompted-av-metrics.json`, `prompted-av.pt`, `CHECKPOINT-SHA256.txt`, `train_prompted_av.py`, `av_analysis.py`, `test_analysis.py`, `MOTION-ANALYSIS-RESULTS.json`, `MANUSCRIPT.pdf`, `OVERLEAF.zip`, `run-reference.ipynb`, `reference-run.json`.
