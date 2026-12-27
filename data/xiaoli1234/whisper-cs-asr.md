# xiaoli1234/whisper-cs-asr

## Resumen
Whisper-CS-ASR es un paquete de inferencia para reconocimiento automatico del habla (ASR) orientado a escenarios de cambio de codigo (code-switching) entre chino y ingles. Lo publica el usuario xiaoli1234 en Hugging Face y se distribuye como artefactos para CTranslate2 y faster-whisper, ademas de integrarse con el cliente WhisperFlow.

Se proporcionan dos variantes cuantizadas en int8_float16: `v5-turbo-fast`, con 4 capas de decodificador y 781,1 MB, y `v6-large-v3-pro` (predeterminada), con 32 capas de decodificador y 1484,2 MB. La variante pro reduce el error MER en audios limpios (8,06 % frente a 7,86 % del modelo turbo, aunque la version turbo obtiene mejor cifra en este metrica concreta) y ambas mantienen un recuerdo de terminos del 95,29 %.

El modelo es relevante porque el ASR bilingue con alternancia de idioma dentro de una misma frase es un caso problematico para Whisper estandar; este paquete ofrece pesos ya cuantizados y un manifiesto de seleccion automatica segun la VRAM disponible, lo que simplifica el despliegue local.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer); variante turbo con 4 capas de decodificador y variante large-v3 con 32 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8_float16 (CTranslate2) |
| Idiomas soportados | Chino (zh), ingles (en), con foco en code-switching zh-en |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

Tamanos de artefacto reportados:

| Variante | Tamano | VRAM minimo / recomendado | MER_clean | Recuerdo de terminos |
|---|---|---|---|---|
| v5-turbo-fast | 781,1 MB | 2,0 / 4,0 GB | 7,86 % | 95,29 % |
| v6-large-v3-pro | 1484,2 MB | 3,0 / 6,0 GB | 8,06 % | 95,29 % |

Tamano del repositorio completo: 2,4 GB.

## Arquitectura y entrenamiento
El paquete parte de la arquitectura Whisper de OpenAI (transformer encoder-decoder para ASR) y ofrece dos implementaciones: una de tipo turbo con 4 capas de decodificador (v5-turbo-fast) y otra basada en large-v3 con 32 capas de decodificador (v6-large-v3-pro). Los pesos se distribuyen en formato CTranslate2 cuantizado a int8_float16 para reducir huella de memoria y acelerar la inferencia en GPU, con integracion directa en faster-whisper.

No se documentan en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset, procesos de ajuste fino (RLHF, DPO, fine-tuning supervisado) ni innovaciones tecnicas adicionales. Tampoco se indica si el modelo parte de pesos oficiales de Whisper ajustados o de un entrenamiento propio.

## Capacidades
- Reconocimiento automatico del habla en chino, en ingles y en modo code-switching chino-ingles.
- Transcribe audio en una llamada single-turn mediante la API de faster-whisper con seleccion de idioma (`language="zh"` en el ejemplo de la model card).
- Salida por segmentos con texto transcrito (`segment.text`).
- Ejecucion local con CTranslate2 y faster-whisper, incluida la verificacion de integridad SHA256 mediante `manifest.json` en el flujo de WhisperFlow.
- Seleccion automatica de variante segun VRAM disponible cuando se usa el cliente WhisperFlow (recomienda `fast` o `pro`).
- No se documentan capacidades de traduccion, diarizacion, vision, audio aparte del propio ASR ni function calling.

## Casos de uso
- Transcripcion de reuniones bilingues chino-ingles: el modelo gestiona frases donde se alternan ambos idiomas dentro de la misma oracion, algo que los modelos Whisper estandar suelen transcribir con errores; con un recuerdo de terminos del 95,29 % mantiene terminologia tecnica reconocible.
- Subtitulado de contenido audiovisual para audiencias sinofonas y anglosajonas: la salida por segmentos con marcas temporales permite generar subtitulos sincronizados en reproductores o pipelines de video.
- Atencion al cliente en canales de voz: transcripcion en tiempo casi real en centros de soporte donde el cliente alterna chino e ingles, delegando despues la respuesta generada por un LLM.
- Generacion de notas y actas de clase o formacion tecnica: la variante `pro` con 32 capas de decodificador reduce errores en vocabulario especializado y nombres propios en entornos donde el vocabulario tecnico es denso.
- Despliegue en equipos con GPU de gama media: la variante `v5-turbo-fast` (781,1 MB y 2 GB minimos) permite transcripcion local en tarjetas de consumo como RTX 3060 o similares, sin servicio en la nube.
- Prototipado de asistentes de voz en entornos de desarrollo: la integracion directa con faster-whisper y la API Python en la model card permiten incorporar la transcripcion en menos de 20 lineas de codigo.
- Investigacion en ASR code-switching: el par de cuantizaciones y las metricas MER y recuerdo de terminos publicadas facilitan comparativas reproducibles con otros modelos.

## Benchmarks y rendimiento
La model card publica dos metricas propias:

| Variante | MER_clean | Recuerdo de terminos |
|---|---|---|
| v5-turbo-fast | 7,86 % | 95,29 % |
| v6-large-v3-pro | 8,06 % | 95,29 % |

No se publican resultados en benchmarks estandar como MMLU, HumanEval, GSM8K, WER en LibriSpeech, Common Voice ni conjuntos de evaluacion publicos de ASR. No se ofrecen comparaciones frente a Whisper large-v3 original u otros modelos code-switching.

## Requisitos de hardware
- VRAM minima y recomendada por variante segun la model card: 2,0 / 4,0 GB para `v5-turbo-fast` y 3,0 / 6,0 GB para `v6-large-v3-pro` (valores con cuantizacion int8_float16).
- Cabe en GPU de consumo: la variante `fast` es utilizable en tarjetas con 4 GB o mas (por ejemplo RTX 3050 8 GB, RTX 3060, RTX 4060); la variante `pro` encaja en tarjetas de 8 GB o mas como RTX 3070, RTX 4070 o RTX 4090.
- Para entornos de servidor, segun el patron de Whisper, se esperan GPU tipo A10, L4, A100 o H100, aunque la model card no las menciona explicitamente.
- Opciones de despliegue: faster-whisper sobre CTranslate2 (`WhisperModel` con `device="cuda"` y `compute_type="int8_float16"`), WhisperFlow como cliente, y descarga programatica con `huggingface_hub.snapshot_download` filtrando `models/v6-large-v3-int8_fp16/*`. No se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp (que no aplica a Whisper-CT2).
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Whisper-CS-ASR (este) | no disponible | no disponible | MIT | Hugging Face, CT2/faster-whisper | Especializado en code-switching zh-en; dos variantes cuantizadas |
| Whisper large-v3 (OpenAI) | 1550 M (aprox.) | 30 s de audio por ventana | MIT | OpenAI / HF / faster-whisper | Referencia general multilingue; no enfocado en code-switching |
| Whisper large-v3-turbo (OpenAI) | 809 M (aprox.) | 30 s de audio por ventana | MIT | OpenAI / HF / faster-whisper | Version turbo de 4 capas de decodificador, base probable de v5-turbo-fast |
| no disponible | - | - | - | - | No se identifican en la informacion proporcionada otros modelos comparables especificos de code-switching zh-en |

Las cifras de Whisper large-v3 y large-v3-turbo son parametros publicos conocidos del modelo original; la model card de este paquete no aporta comparativas propias.

## Limitaciones y advertencias
- No se documentan evaluaciones de sesgo; los modelos ASR heredan sesgos de sus datos de entrenamiento (acento, genero, ruido).
- Riesgo de alucinacion en transcripciones de audio con silencios largos, ruido o vocabulario fuera de dominio, comportamiento tipico de Whisper y del que la model card no advierte explicitamente.
- Soporte limitado a chino e ingles: no se garantiza calidad en otros idiomas aunque Whisper subyacente sea multilingue, porque el ajuste se centra en zh-en.
- MER_clean del 7,86 % en la variante turbo es inferior al 8,06 % de la variante pro: la eleccion de variante debe considerar el caso de uso y no solo el tamano.
- La metrica "MER_clean" no se define en la model card y no es comparable directamente con WER estandar; para evaluacion en produccion se recomienda medir con un corpus propio.
- Licencia MIT: uso comercial permitido sin restricciones relevantes, aunque no se indica la atribucion exigida ni el origen exacto de los datos de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni pruebas independientes; conviene validar el modelo antes de usarlo en produccion.
- Requiere WhisperFlow o faster-whisper/CT2 para cargar los pesos; no son directamente compatibles con transformers ni con llama.cpp.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xiaoli1234/whisper-cs-asr
- Mirrors indicados en la model card: https://huggingface.co y https://hf-mirror.com
- faster-whisper (runtime usado en el ejemplo): no incluido en la busqueda web pero referenciado en la model card
- WhisperFlow: referenciado en la model card, sin URL directa disponible
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
