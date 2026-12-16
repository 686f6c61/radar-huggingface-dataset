# Yangkhorn/sota-asr-cut-word

## Resumen

`sota-asr-cut-word` es un paquete de despliegue (interfaz web y API, pensado para ejecutarse en Google Colab) construido sobre el modelo de reconocimiento automático del habla en jemer `Sota-ASR-Khmer-26M-ONNX`, desarrollado originalmente por Ing Muyleang (`muyleanging`). El modelo base es un Conformer de 26 millones de parámetros con salida CTC y decodificador de atención, exportado a ONNX en cuantización int8 para inferencia en dispositivo. El repositorio añade al pipeline de ASR dos etapas posteriores de procesamiento lingüístico del jemer: segmentación de palabras con `khmercut.nn` y alineamiento forzado con `kfa` (Khmer Forced Aligner), de Seanghay.

El problema que resuelve es la transcripción de audio y vídeo en jemer con segmentación de palabras correcta, algo crítico en una lengua sin espacios entre palabras, donde la salida cruda de un ASR no es directamente utilizable en producción. El paquete acepta audio, vídeo y SRT opcionales, y produce transcripciones segmentadas listas para consumo. Es relevante porque el jemer está muy poco cubierto por los modelos ASR multilingües dominantes y porque el tamaño reducido (26M) permite despliegue en CPU o dispositivos con recursos limitados.

La ficha se publica con muy poca información verificable: el repositorio tiene 0 descargas y 0 likes, tamaño de repo de 0.0 GB, licencia no declarada y no se han encontrado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con cabeza CTC y decodificador de atención |
| Parametros totales | 26M (según el modelo base `Sota-ASR-Khmer-26M-ONNX`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | jemer (km), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX (int8); el paquete incluye notebook de Colab y pipeline de despliegue |

## Arquitectura y entrenamiento

El modelo base es un Conformer de 26M de parámetros entrenado desde cero para jemer, con salida CTC y un decodificador de atención adicional, según la información del repositorio y de la model card del modelo upstream. La exportación a ONNX en int8 está orientada a inferencia en dispositivo (`on-device`), lo que reduce el consumo de memoria y permite ejecución en CPU.

El paquete `sota-asr-cut-word` no entrena un modelo nuevo: es un envoltorio de despliegue que encadena el ASR con `khmercut.nn` (segmentación de palabras en jemer) y `kfa` (alineamiento forzado). No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. La model card cita como fuentes de datos y voces NXKMER TTS 450, OpenSLR 42, VoxPocket + VoxCPM2, FLEURS, Khmer Speech Corpus, iAny Khmer Voices, Cultural Khmer ASR Dataset, YODAS2, khm-asr-open y Khmer Speech of Phnom Penh Gendarmerie, remitiendo a la model card upstream para detalles y licencias.

## Capacidades

- Reconocimiento automático del habla en jemer, con soporte declarado de inglés.
- Segmentación de palabras en jemer mediante `khmercut.nn`, necesaria porque el jemer no separa palabras con espacios.
- Alineamiento forzado de transcripciones con `kfa` (Khmer Forced Aligner).
- Procesamiento de audio y vídeo como entrada, con soporte opcional de subtítulos SRT.
- Inferencia en dispositivo gracias a la exportación ONNX int8.
- Interfaz web y API incluidas en el paquete de despliegue para Google Colab.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y entrevistas en jemer: el pipeline acepta audio o vídeo y devuelve texto segmentado en palabras, lo que permite generar actas legibles sin postprocesado manual de segmentación.
- Subtitulado automático de vídeo: el paquete admite SRT opcional como entrada y produce transcripciones alineadas temporalmente mediante `kfa`, adecuado para generar subtítulos en jemer.
- Indexación y búsqueda de archivos audiovisuales: la transcripción segmentada permite construir índices de texto buscable sobre grabaciones en jemer.
- Atención al cliente en jemer: el modelo de 26M en int8 puede ejecutarse en CPU, lo que facilita desplegar transcripción en entornos con hardware limitado.
- Investigación lingüística y creación de corpus: la segmentación con `khmercut.nn` y el alineamiento con `kfa` facilitan la anotación y el análisis de corpus orales en jemer.
- Prototipado en Google Colab: el repositorio incluye un notebook listo para ejecutar, útil para evaluar el pipeline sin infraestructura propia.
- Aplicaciones en dispositivo o edge: la cuantización int8 y el tamaño de 26M permiten integrar el ASR en dispositivos con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 26M de parámetros en int8 el peso del modelo es del orden de decenas de MB, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no disponible; el modelo está orientado a inferencia en dispositivo y CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (formato del modelo), notebook de Google Colab incluido en el repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sota-asr-cut-word` (este) | 26M (base) | no disponible | km, en | no disponible | Hugging Face, 0 descargas |
| `muyleanging/Sota-ASR-Khmer-26M-ONNX` | 26M | no disponible | km | no disponible | Hugging Face (modelo base) |
| `muyleanging/Sota-ASR-Khmer` | no disponible | no disponible | km | no disponible | Hugging Face (modelo upstream) |

No se dispone de datos de rendimiento ni de otros modelos ASR específicos de jemer en la información proporcionada, por lo que no es posible una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial permitido; hay que consultar la licencia del modelo base `Sota-ASR-Khmer-26M-ONNX` y de los datasets citados.
- Repositorio con 0 descargas y 0 likes y tamaño de repo de 0.0 GB: el paquete puede no estar completo o no haber sido validado por la comunidad.
- Cobertura lingüística limitada a jemer e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación y errores de transcripción inherente a un ASR de 26M parámetros; no hay benchmarks publicados que permitan estimar la tasa de error.
- La segmentación y el alineamiento dependen de herramientas externas (`khmercut.nn`, `kfa`) cuyas licencias y mantenimiento deben verificarse por separado.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en producción.
- El paquete está diseñado para Google Colab; su uso fuera de ese entorno requiere adaptar el pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yangkhorn/sota-asr-cut-word
- Modelo base: https://huggingface.co/muyleanging/Sota-ASR-Khmer-26M-ONNX
- Modelo upstream: https://huggingface.co/muyleanging/Sota-ASR-Khmer
- Dataset de vista previa: https://huggingface.co/datasets/muyleanging/Sota-ASR-Khmer-Data-Preview
- VoxPocket TTS Khmer: https://huggingface.co/muyleanging/VoxPocket-TTS-Khmer
- Dataset NXKMER TTS 450: https://huggingface.co/datasets/NTQAI/nxkmer-tts-450
- Notebook de Colab: https://colab.research.google.com/notebook#fileId=https%3A//huggingface.co/Yangkhorn/sota-asr-cut-word/blob/main/sota-asr-cut-word.ipynb
- Perfil de Seanghay (khmercut, kfa): https://huggingface.co/seanghay
- Paper VoxCPM (arXiv:2509.24650): https://arxiv.org/abs/2509.24650
