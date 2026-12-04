# Sporer/sherpa-onnx-parakeet-rnnt-110m-da-dk-int8

## Resumen

El modelo `sherpa-onnx-parakeet-rnnt-110m-da-dk-int8` es una exportación a ONNX con cuantización dinámica a int8 del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-rnnt-110m-da-dk` de NVIDIA. Se trata de un modelo transducer (RNN-T) con encoder FastConformer y red de predicción LSTM, con 110 millones de parámetros, especializado en danés. El autor de la exportación es el usuario Sporer y está pensado para su uso con el runtime sherpa-onnx.

El modelo resuelve el problema de la transcripción de voz a texto en danés con un despliegue ligero y eficiente en CPU, sin necesidad de GPU. Al estar cuantizado a int8 y empaquetado en formato ONNX, puede integrarse en aplicaciones de línea de comandos, servicios embebidos o pipelines de procesamiento de audio con dependencias mínimas. El repositorio ocupa aproximadamente 0,1 GB.

Su relevancia radica en que ofrece una alternativa de código abierto (bajo licencia NVIDIA Open Model) para ASR en danés, un idioma con menos recursos que el inglés, con un rendimiento medido en FLEURS claramente superior a un baseline multilingüe de 1B de parámetros, y con un coste computacional muy reducido al ejecutarse en CPU con 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + LSTM prediction network + joiner (RNN-T transducer) |
| Parametros totales | 110M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (encoder, decoder y joiner) |
| Idiomas soportados | danes (da) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T compuesto por tres componentes: un encoder FastConformer, una red de predicción basada en LSTM y un joiner que combina ambas representaciones para producir la distribución sobre tokens. El modelo original fue entrenado por NVIDIA y publicado como `nvidia/parakeet-rnnt-110m-da-dk`; esta versión no ha sido reentrenada, sino exportada a ONNX mediante NeMo (`restore_from` sobre el fichero `.nemo`, exportación ONNX de encoder, decoder y joiner) y posteriormente cuantizada dinámicamente a int8 con `onnxruntime`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado adicional. El autor advierte que los datos de entrenamiento upstream podrían incluir FLEURS, por lo que la evaluación debe verificarse con audio fuera de dominio. La salida del modelo no incluye puntuación.

## Capacidades

- Reconocimiento automático del habla (ASR) en danés, convirtiendo audio a texto.
- Transcripción sin puntuación (la salida carece de signos de puntuación).
- Ejecución en CPU mediante sherpa-onnx con configuración de hilos ajustable (por ejemplo, `num_threads=4`).
- Integración programática mediante la API `OfflineRecognizer.from_transducer` de sherpa-onnx.
- Inferencia offline (no streaming) sobre ficheros de audio.
- No dispone de soporte de tool calling, agentes, visión, audio de entrada multimodal ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y notas de voz en danés: el modelo convierte grabaciones de audio en texto plano para su posterior procesamiento o archivado, ejecutándose en CPU sin necesidad de GPU.
- Subtitulado automático de vídeo en danés: al ser un modelo offline ligero, puede integrarse en pipelines de postproducción para generar subtítulos a partir de pistas de audio.
- Atención al cliente basada en voz: transcripción de llamadas o mensajes de voz entrantes en danés para su enrutamiento o análisis posterior, con un coste de inferencia bajo gracias a la cuantización int8.
- Procesamiento por lotes de archivos de audio: el bajo RTF (0,114 en CPU con 4 hilos) permite transcribir grandes volúmenes de audio en servidores sin aceleradores.
- Aplicaciones embebidas o de escritorio: el tamaño reducido del repositorio (0,1 GB) y el formato ONNX facilitan su despliegue en dispositivos con recursos limitados.
- Investigación en ASR para lenguas de bajos recursos: sirve como base reproducible para comparar variantes cuantizadas frente al modelo original en danés.
- Indexación y búsqueda de contenido hablado: transcripción de archivos de audio para construir índices de búsqueda textual en danés.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto de test de FLEURS (120 enunciados, subconjunto puntuado sin dígitos), normalización NFKC + minúsculas + conversión tradicional a simplificado + eliminación de puntuación, sherpa-onnx 1.13.8, CPU, 4 hilos. n = 103 enunciados puntuados. La métrica principal es WER.

| Modelo | Score | WER | CER | RTF |
|---|---:|---:|---:|---:|
| este modelo (int8) | 90,6 | 9,4% | 3,5% | 0,114 |
| Omnilingual 1B (baseline) | 80,6 | 19,4% | no disponible | no disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU.
- GPU recomendadas: no aplica (no se documenta uso de GPU); puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU de consumo: no aplica, ya que el despliegue previsto es en CPU.
- Opciones de despliegue: sherpa-onnx (versión 1.13.8 en la evaluación), con los ficheros `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx` y `tokens.txt`.
- Latencia y throughput: RTF de 0,114 en CPU con 4 hilos, lo que implica aproximadamente 8,8 veces más rápido que tiempo real en esas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS, da) | Licencia | Formato |
|---|---|---:|---:|---|---|
| este modelo (int8) | 110M | no disponible | 9,4% | NVIDIA Open Model License | ONNX int8 |
| Omnilingual 1B (baseline) | 1B | no disponible | 19,4% | no disponible | no disponible |
| nvidia/parakeet-rnnt-110m-da-dk (original) | 110M | no disponible | no disponible | NVIDIA Open Model License | NeMo (.nemo) |

## Limitaciones y advertencias

- Solo soporta danés; no está entrenado para otros idiomas.
- La salida no incluye puntuación, lo que puede requerir un postprocesado para texto legible.
- Posible contaminación de datos: el autor advierte que los datos de entrenamiento upstream podrían incluir FLEURS, por lo que los resultados de evaluación deben verificarse con audio fuera de dominio.
- Riesgo de alucinación o errores de transcripción en audio ruidoso, con acentos no vistos o en dominios alejados del entrenamiento.
- No se documentan sesgos específicos, pero al ser un modelo entrenado en un corpus limitado en danés puede presentar sesgos demográficos o dialectales.
- La licencia NVIDIA Open Model permite uso comercial y modelos derivados, pero exige redistribuir el acuerdo y un fichero de atribución con el texto "Licensed by NVIDIA Corporation under the NVIDIA Open Model License".
- No se dispone de información sobre el contexto máximo de audio soportado ni sobre el rendimiento en streaming.

## Enlaces

- Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-parakeet-rnnt-110m-da-dk-int8
- Modelo base: https://huggingface.co/nvidia/parakeet-rnnt-110m-da-dk
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
