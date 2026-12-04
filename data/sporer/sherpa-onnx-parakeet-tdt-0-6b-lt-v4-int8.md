# Sporer/sherpa-onnx-parakeet-tdt-0.6b-lt-v4-int8

## Resumen

Este repositorio contiene una exportación a ONNX con cuantización dinámica int8 del modelo de reconocimiento automático del habla (ASR) kristijonas/kmynas-parakeet-lt-v4, un ajuste fino del Parakeet TDT 0.6B (parakeet-tdt-0.6b-v3) de NVIDIA para lituano. Lo publica el usuario Sporer con el objetivo de que sea directamente consumible por sherpa-onnx, un runtime de inferencia en C++/Python orientado a despliegue en producción y en dispositivos de recursos limitados. No hay reentrenamiento: el trabajo consiste en exportar encoder, decoder y joiner a ONNX y cuantizarlos a int8 con onnxruntime.

La relevancia práctica está en el formato: un modelo de 0,6 mil millones de parámetros con arquitectura transducer TDT (Token-and-Duration Transducer) empaquetado en un repositorio de 0,7 GB que puede ejecutarse en CPU con 4 hilos a un RTF de 0,285, es decir, procesa audio unas 3,5 veces más rápido que tiempo real sin GPU. Para desarrolladores que necesitan transcripción de lituano en entornos sin acelerador hardware, esta es una opción concreta y con métricas publicadas.

La licencia es CC-BY-4.0, heredada del modelo base, lo que permite uso comercial con atribución. El modelo está especializado exclusivamente en lituano y no produce puntuación en la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), encoder-decoder con joiner; exportado a ONNX |
| Parametros totales | 0,6 mil millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | int8 dinamica (encoder, decoder y joiner) |
| Idiomas soportados | lituano (lt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo base es un Parakeet TDT de NVIDIA, una arquitectura transducer que combina un encoder acústico con un decoder predictivo y un joiner que emite conjuntamente tokens de vocabulario y clases de duración (5 clases de duración según la metadata descrita). Esta variante TDT predice la duración de cada token, lo que reduce el número de pasos de decodificación frente a un transducer RNN-T clásico. El ajuste fino para lituano lo realizó kristijonas sobre parakeet-tdt-0.6b-v3; no se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (poco habituales en ASR).

La innovación técnica de este repositorio es el proceso de exportación y cuantización: se usó NeMo `restore_from` y el script `export_onnx_parakeet_tdt_v3.py`, seguido de cuantización dinámica int8 con onnxruntime. El autor documenta un flujo en dos pasos por limitaciones de memoria: primero inferencia de formas a disco y después cuantización, porque `quantize_dynamic` sobre el encoder de 0,6B requiere más de 6 GB de RAM. La metadata del encoder conserva la URL del modelo base para que sherpa-onnx lo reconozca como TDT (salida del joiner = vocabulario + blank + 5 clases de duración).

## Capacidades

- Transcripción de voz a texto en lituano, con salida sin puntuación.
- Decodificación en streaming o por segmentos mediante sherpa-onnx (`OfflineRecognizer.from_transducer`).
- Ejecución en CPU con múltiples hilos (la evaluación usa 4 hilos).
- Modelo ligero (repositorio de 0,7 GB) apto para despliegue en dispositivos con recursos limitados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo ASR puro.
- No tiene capacidades multimodales más allá del audio de entrada; no genera visión ni texto libre.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y actas en lituano: el modelo convierte audio de reuniones en texto plano que después se puede postprocesar para añadir puntuación; su RTF de 0,285 en CPU permite procesar una hora de audio en unos 17 minutos en un servidor sin GPU.
- Subtitulado automático de vídeo en lituano: integrado en un pipeline de sherpa-onnx, genera transcripciones por segmentos que se alinean con la pista de vídeo; la ausencia de puntuación obliga a un paso posterior de restauración.
- Atención al cliente con voz en lituano: transcripción de llamadas para análisis de calidad o enrutamiento; el modelo es adecuado porque corre en CPU y no exige infraestructura GPU dedicada.
- Archivado y búsqueda de audio histórico: indexación de grabaciones en lituano para búsqueda por texto; el tamaño reducido del repositorio (0,7 GB) facilita el despliegue en servidores modestos.
- Aplicaciones de accesibilidad: dictado y subtitulado en tiempo casi real en equipos de escritorio sin GPU, gracias a la ejecución en CPU con 4 hilos.
- Investigación en ASR de bajo resource: punto de partida para comparar el rendimiento de un transducer TDT cuantizado frente a baselines multilingües como Omnilingual 1B en lituano.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto de test de FLEURS (120 enunciados, subconjunto puntuado sin dígitos; n = 96 enunciados puntuados), normalización NFKC + minúsculas + conversión tradicional a simplificado + eliminación de puntuación, sherpa-onnx 1.13.8, CPU, 4 hilos. La puntuación es 100 × (1 − métrica principal); para estos idiomas la métrica principal es WER.

| Modelo | Score | WER | CER | RTF |
|---|---:|---:|---:|---:|
| Este modelo (int8) | 91,5 | 8,5% | 3,0% | 0,285 |
| Omnilingual 1B (baseline) | 77,2 | 22,8% | no disponible | no disponible |

El autor del modelo base declaraba un WER de 10,55% en FLEURS; la medición de esta exportación int8 lo sitúa en 8,5%. Advertencia del propio autor: los datos de entrenamiento upstream podrían incluir FLEURS, por lo que conviene verificar el rendimiento en audio fuera de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario documentado (ejecución en CPU); no se especifica requisito de VRAM para GPU.
- GPU recomendadas: no disponible; el modelo está pensado para sherpa-onnx en CPU.
- Cabe en GPU consumer: no hay datos publicados; el tamaño del repositorio (0,7 GB) sugiere que cabría en GPUs con 4 GB o más, pero no está verificado en la información disponible.
- Opciones de despliegue: sherpa-onnx (versión 1.13.8 en la evaluación), con `OfflineRecognizer.from_transducer`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR transducer).
- Latencia y throughput: RTF de 0,285 en CPU con 4 hilos, es decir, aproximadamente 3,5 veces más rápido que tiempo real.
- Memoria RAM para cuantización: más de 6 GB durante el proceso `quantize_dynamic` sobre el encoder de 0,6B (dato del flujo de exportación del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS lt) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Este modelo (Parakeet TDT 0.6B lt int8) | 0,6B | no disponible | 8,5% | CC-BY-4.0 | ONNX int8 |
| Omnilingual 1B (baseline) | 1B | no disponible | 22,8% | no disponible | no disponible |
| kristijonas/kmynas-parakeet-lt-v4 (modelo base) | 0,6B | no disponible | 10,55% (declarado por el autor) | CC-BY-4.0 | NeMo |

La comparativa se limita a los datos publicados en la model card; no se dispone de información sobre otros sistemas ASR para lituano (por ejemplo, Whisper o MMS) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta lituano; no es multilingüe.
- La salida no incluye puntuación; requiere un paso de postprocesado si se necesita texto formateado.
- Posible contaminación de datos: los datos de entrenamiento upstream podrían incluir FLEURS, por lo que el WER de 8,5% puede no reflejar el rendimiento en audio real fuera de dominio.
- La evaluación se realizó sobre solo 96 enunciados puntuados, una muestra pequeña que limita la significación estadística de las métricas.
- Riesgo de alucinación y errores en audio con ruido, acentos no vistos o vocabulario técnico; no hay datos publicados sobre robustez en estas condiciones.
- Licencia CC-BY-4.0: el uso comercial está permitido, pero exige atribución al autor original (kristijonas/kmynas-parakeet-lt-v4) y enlace a este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- La metadata del encoder conserva la URL del modelo base, un detalle necesario para sherpa-onnx pero que puede confundir en auditorías de procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-parakeet-tdt-0.6b-lt-v4-int8
- Modelo base: https://huggingface.co/kristijonas/kmynas-parakeet-lt-v4
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
