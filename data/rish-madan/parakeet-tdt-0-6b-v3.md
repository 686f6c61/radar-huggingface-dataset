# rish-madan/parakeet-tdt-0.6b-v3

## Resumen

Parakeet TDT 0.6B v3 es un modelo de reconocimiento automático del habla (ASR) basado en arquitectura FastConformer con decodificación Transducer TDT (Token-and-Duration Transducer). El modelo se distribuye a través del repositorio de Hugging Face `rish-madan/parakeet-tdt-0.6b-v3`, con librería `transformers` y soporte para NeMo y GGUF. Su nombre indica 0,6 mil millones de parámetros, un tamaño compacto que permite inferencia en GPU de consumo.

El modelo resuelve transcripción de voz a texto en 25 idiomas europeos (incluido el español), con resultados declarados por el autor en benchmarks como LibriSpeech clean (1,93 % WER), FLEURS español (3,45 % WER) y FLEURS inglés (4,85 % WER). Es relevante ahora porque combina un tamaño reducido con cobertura multilingüe amplia y licencia CC-BY-4.0, lo que facilita su despliegue en producción y su uso comercial.

La arquitectura FastConformer reduce el coste computacional frente a Conformer estándar mediante downsampling de la secuencia de entrada, y la decodificación TDT predice simultáneamente tokens y duraciones, lo que acelera la inferencia sin sacrificar precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + Transducer TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 B (según nombre del modelo; recuento no verificado en la información proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona formato GGUF en tags) |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea FastConformer, una variante optimizada de Conformer que aplica downsampling de la secuencia de entrada para reducir el coste computacional en tareas de audio. Sobre esta base se añade un decodificador Transducer TDT (Token-and-Duration Transducer), que predice conjuntamente el token de salida y su duración, lo que permite emitir varios tokens por paso de decodificación y acelera la inferencia respecto a un Transducer convencional.

Los datasets de entrenamiento declarados en la model card son `nvidia/Granary` y `nemo/asr-set-3.0`. No se proporciona en la información disponible el número exacto de horas de audio, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). La model card referencia varios artículos de arXiv sobre FastConformer, TDT y Conformer, lo que indica que el modelo sigue las innovaciones descritas en esas publicaciones.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, incluido el español.
- Transcripción de audio en formato estándar (se muestran ejemplos con archivos FLAC).
- Decodificación TDT que predice tokens y duraciones, optimizando la velocidad de inferencia.
- Soporte multiidioma sin necesidad de especificar el idioma manualmente (según la configuración del modelo, no detallada en la información disponible).
- Integración con la librería `transformers` y con NeMo.
- Formato GGUF disponible para despliegue con llama.cpp u otras herramientas compatibles.
- No se mencionan capacidades de visión, tool calling, agentes ni modo de razonamiento extendido (no aplicables a un modelo ASR).

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo puede procesar audio de reuniones (como refleja el benchmark AMI con 11,31 % WER) y generar actas o resúmenes posteriores, aprovechando su cobertura multilingüe para equipos internacionales.
- Subtitulado automático de vídeo: con un WER de 1,93 % en LibriSpeech clean, es adecuado para generar subtítulos en inglés y en los otros 24 idiomas soportados, integrándose en pipelines de postproducción.
- Atención al cliente por voz: permite transcribir llamadas en tiempo real o diferido en español (3,45 % WER en FLEURS) y otros idiomas europeos, facilitando el análisis de calidad y la generación de informes.
- Dictado y productividad: integrado en aplicaciones de escritorio o móvil mediante GGUF o `transformers`, permite dictar texto en múltiples idiomas con un modelo de 0,6 B que cabe en GPU de consumo.
- Análisis de audio financiero: el benchmark Earnings-22 (11,42 % WER) indica que puede transcribir llamadas de resultados empresariales para extracción de información y análisis de sentimiento.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos audiovisuales multilingües, con licencia CC-BY-4.0 que permite uso comercial.
- Procesamiento de audio en el borde (edge): el tamaño reducido y la disponibilidad de GGUF permiten desplegar el modelo en dispositivos con recursos limitados para transcripción offline.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Idioma | WER (%) |
|---|---|---|
| LibriSpeech (clean) | en | 1,93 |
| LibriSpeech (clean) | en | 3,59 |
| SPGI Speech | en | 3,97 |
| TEDLIUM v3 | en | 2,75 |
| Vox Populi | en | 6,14 |
| GigaSpeech | en | 9,59 |
| AMI (Meetings test) | en | 11,31 |
| Earnings-22 | en | 11,42 |
| FLEURS | en | 4,85 |
| FLEURS | es | 3,45 |
| FLEURS | fr | 5,15 |
| FLEURS | de | 5,04 |
| FLEURS | bg | 12,64 |
| FLEURS | cs | 11,01 |
| FLEURS | da | 18,41 |
| FLEURS | el | 20,70 |
| FLEURS | et | 17,73 |
| FLEURS | fi | 13,21 |
| FLEURS | hr | no disponible en la información proporcionada |

No se han publicado en la información disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 0,6 B de parámetros, en FP16 serían aproximadamente 1,2 GB de pesos, más overhead de activaciones y buffers; en cuantización GGUF de 4 bits podría reducirse a menos de 1 GB, pero estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible. Por el tamaño del modelo, es plausible que funcione en GPU de consumo como RTX 3060, RTX 4090, así como en A100 o H100 para despliegues de alto rendimiento, pero no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,6 B y la disponibilidad de GGUF, aunque no se confirma en la información.
- Opciones de despliegue: `transformers`, NeMo, y GGUF (compatible con llama.cpp y herramientas similares). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia cualitativa, modelos ASR de tamaño similar incluyen Whisper small (244 M parámetros, licencia MIT) y Whisper medium (769 M parámetros, licencia MIT), pero no se han encontrado en la información disponible comparativas directas de WER entre Parakeet TDT 0.6B v3 y estos modelos.

| Modelo | Parámetros | Contexto | Licencia | Multilingüe |
|---|---|---|---|---|
| Parakeet TDT 0.6B v3 | 0,6 B | no disponible | CC-BY-4.0 | 25 idiomas |
| Whisper small | 244 M | no disponible | MIT | 99 idiomas |
| Whisper medium | 769 M | no disponible | MIT | 99 idiomas |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información proporcionada; como todo modelo ASR, puede presentar sesgos por acento, género o dialecto según los datos de entrenamiento.
- Riesgo de alucinación: los modelos ASR pueden generar transcripciones incorrectas o inventar texto en segmentos con ruido o silencio; no se aportan datos específicos sobre este comportamiento.
- Limitaciones de contexto o idioma: la cobertura se limita a 25 idiomas europeos; no se incluyen idiomas asiáticos, africanos ni variantes regionales no europeas. El rendimiento varía notablemente entre idiomas (WER del 3,45 % en español frente al 20,70 % en griego).
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y mantener la licencia en obras derivadas.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados; el recuento de parámetros no está confirmado; no se especifican requisitos de hardware ni latencias, por lo que se recomienda validar el rendimiento en el entorno de despliegue objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/rish-madan/parakeet-tdt-0.6b-v3
- Artículos referenciados en la model card (arXiv): 2509.14128, 2505.13404, 2305.05084, 2304.06795, 2410.01036, 2406.00899, 2205.12446, 2012.03411, 2007.10310, 1510.08484
- Datasets: nvidia/Granary, nemo/asr-set-3.0
