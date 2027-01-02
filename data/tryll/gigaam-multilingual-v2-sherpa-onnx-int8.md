# Tryll/gigaam-multilingual-v2-sherpa-onnx-int8

## Resumen

GigaAM Multilingual v2 para sherpa-onnx (int8) es una exportación ONNX cuantizada del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2, desarrollado por el equipo GigaAM y convertido por Tryll para su uso con la librería sherpa-onnx. Resuelve la transcripción de voz multilingüe con puntuación y capitalización en 21 idiomas mediante una arquitectura transducer (RNN-T) de contexto completo, es decir, no en streaming.

La versión distribuida en este repositorio cuantiza dinámicamente el encoder a int8 y mantiene el decoder y el joiner en float32, lo que reduce el peso total del repositorio a 0,8 GB (frente a un encoder original en precisión completa). El modelo detecta el idioma automáticamente, emplea la cabecera de salida formateada ("e2e") del modelo original y se exportó a partir de la revisión `c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8` del modelo base.

Es relevante para desarrolladores que necesitan desplegar ASR multilingüe en entornos con recursos limitados (CPU o GPU de gama media) mediante sherpa-onnx, sin depender de frameworks de inferencia pesados, con licencia MIT y soporte para 21 idiomas de Europa del Este, Asia Central y Europa Occidental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer (RNN-T), contexto completo (no streaming), cabecera de salida formateada ("e2e") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de contexto completo, sin streaming) |
| Tipos de cuantizacion | Encoder en int8 (cuantizacion dinamica); decoder y joiner en float32 |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T de contexto completo (offline) con la cabecera de salida formateada del modelo original GigaAM Multilingual v2, que produce transcripciones con puntuación y capitalización. La exportación mantiene el encoder cuantizado dinámicamente a int8, mientras que el decoder y el joiner permanecen en float32. El modelo incorpora detección automática de idioma (modo `auto` del modelo upstream). Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; corresponden al modelo base ai-sage/GigaAM-Multilingual-v2.

La innovación destacable de esta distribución es la conversión a formato sherpa-onnx con cuantización int8 del encoder, que reduce el tamaño a 783 MB para el encoder, 8,4 MB para el decoder y 6,9 MB para el joiner, permitiendo inferencia en CPU con requisitos de memoria moderados.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en 21 idiomas.
- Transcripción con puntuación y capitalización (cabecera de salida "e2e").
- Detección automática de idioma (modo `auto` del modelo original).
- Soporte multilingüe: ruso, inglés, kazajo, kirguís, uzbeko, bielorruso, francés, español, bashkir, georgiano, armenio, rumano, turcomano, azerbaiyano, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro.
- Ejecución mediante sherpa-onnx en modo offline (`sherpa-onnx-offline`).
- No soporta streaming (es de contexto completo).
- No consta soporte de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en entornos de escritorio: el modelo procesa frases cortas en unos 60 ms en un Apple M4 Pro con 4 hilos de CPU, lo que permite transcripción casi instantánea de grabaciones pregrabadas.
- Subtitulado offline de contenido audiovisual multilingüe: al detectar el idioma automáticamente y soportar 21 idiomas, se puede usar para generar subtítulos de vídeos en varios idiomas sin pipeline de detección de idioma previo.
- Atención al cliente con transcripción de llamadas: el modelo transcribe conversaciones grabadas con puntuación y capitalización, facilitando el análisis posterior y el archivado de llamadas en sistemas CRM.
- Aplicaciones móviles o embebidas con sherpa-onnx: la cuantización int8 y el uso aproximado de 1,3 GB de memoria pico permiten desplegar ASR en dispositivos con recursos moderados, sin GPU dedicada.
- Procesamiento por lotes de archivos de audio en servidores CPU: la ejecución offline con `sherpa-onnx-offline` y 4 hilos permite transcribir grandes volúmenes de audio sin infraestructura GPU.
- Sistemas de accesibilidad para dictado por voz: la salida formateada con puntuación y mayúsculas reduce el postprocesado necesario para generar texto legible en aplicaciones de dictado.
- Investigación en ASR multilingüe: al ser una exportación ONNX reproducible de un modelo base con licencia MIT, sirve como referencia para comparar cuantización int8 frente a float32 en precisión y latencia.

## Benchmarks y rendimiento

Word error rate (WER) medido por el exportador sobre los primeros 30 clips por idioma del conjunto de test de FLEURS. Las muestras son pequeñas, por lo que diferencias inferiores a unos 2 puntos son poco significativas. Los otros 11 idiomas no se probaron con esta exportación.

| Idioma | WER |
|---|---|
| en | 5,4% |
| de | 3,8% |
| es | 2,4% |
| fr | 5,5% |
| it | 1,6% |
| pt | 5,1% |
| ru | 3,6% |
| pl | 5,4% |
| be | 4,5% |
| nl | 4,4% |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Memoria pico aproximada: 1,3 GB en Apple M4 Pro con 4 hilos de CPU (dato medido por el exportador).
- Tamaño de los archivos: encoder.int8.onnx 783 MB, decoder.onnx 8,4 MB, joiner.onnx 6,9 MB, tokens.txt 40 KB; repositorio total de 0,8 GB.
- Cabe en CPU de escritorio y en portátiles modernos; no se especifican requisitos de GPU porque la distribución está pensada para sherpa-onnx en CPU.
- GPU recomendadas: no disponible.
- Opciones de despliegue: sherpa-onnx (comando `sherpa-onnx-offline` con `--model-type=nemo_transducer`), con soporte para hilos de CPU configurables (`--num-threads`).
- Latencia estimada: unos 60 ms por frase corta en Apple M4 Pro con 4 hilos de CPU.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base sin cuantizar es ai-sage/GigaAM-Multilingual-v2, del que esta distribución es una exportación ONNX int8; no se dispone de tabla comparativa con otros modelos ASR multilingües.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tryll/gigaam-multilingual-v2-sherpa-onnx-int8 | no disponible | contexto completo (no streaming) | WER 1,6%-5,5% en 10 idiomas (FLEURS, 30 clips) | MIT | Hugging Face, sherpa-onnx |
| ai-sage/GigaAM-Multilingual-v2 | no disponible | no disponible | resultados completos en la página upstream | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de contexto completo: no soporta transcripción en streaming, por lo que no es adecuado para escenarios de reconocimiento en tiempo real frase a frase.
- Los benchmarks publicados se basan en solo 30 clips por idioma de FLEURS; las diferencias inferiores a aproximadamente 2 puntos porcentuales no son significativas y los otros 11 idiomas no se evaluaron con esta exportación.
- La cuantización int8 del encoder puede introducir degradación de precisión frente al modelo original en float32; no se han publicado métricas comparativas detalladas de esa degradación.
- No se dispone de información sobre sesgos del modelo, riesgo de alucinación en ASR (transcripciones incorrectas en audio ruidoso o con acentos no representados) ni limitaciones específicas de idioma más allá de los datos listados.
- Licencia MIT, con Copyright (c) 2026 Giga; se recomienda revisar los archivos `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- Las capacidades de formateo con puntuación y capitalización dependen de la cabecera "e2e" del modelo original; no se detallan limitaciones específicas de esa salida.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no existe validación comunitaria amplia de esta exportación concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tryll/gigaam-multilingual-v2-sherpa-onnx-int8
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Perfil del exportador: https://huggingface.co/Tryll
