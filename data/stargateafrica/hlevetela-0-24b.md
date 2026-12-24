# StargateAfrica/Hlevetela-0.24B

## Resumen

Hlevetela-0.24B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Stargate Africa, orientado específicamente al tsonga (xitsonga) y al venda (tshivenda), dos lenguas bantúes minoritarias de Sudáfrica. Deriva de OpenAI Whisper Small y se publica como el primer escalón de la familia Hlevetela, cuyo objetivo declarado es ampliar el acceso a tecnología del habla para lenguas sudafricanas con escasa cobertura en los sistemas ASR convencionales.

El modelo tiene aproximadamente 0,24B de parámetros (heredados de la arquitectura Whisper Small), se distribuye en formato GGML compatible con whisper.cpp y se acompaña de dos conjuntos de evaluación propios (Mzansi Voice 100 y Mzansi Lekker Voice 100), cada uno con 100 enunciados por lengua. Su relevancia actual radica en que reduce drásticamente la tasa de error de palabras respecto al modelo base en ambos idiomas, con una licencia Apache 2.0 que facilita la investigación, aunque el autor restringe explícitamente el uso comercial sin autorización adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small de OpenAI) |
| Parametros totales | ~0,24B (244 millones, según Whisper Small) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (estándar de Whisper); no disponible el límite de tokens de texto |
| Tipos de cuantizacion | No disponible (se distribuye GGML; no se detallan variantes cuantizadas) |
| Idiomas soportados | Tsonga (ts) y venda (ve); etiquetado como multilingüe |
| Licencia | Apache 2.0 (el autor indica que no está destinado a uso comercial sin autorización) |
| Formato de pesos | GGML (`ggml-Hlevetela-0.24B.bin`) |

## Arquitectura y entrenamiento

Hlevetela-0.24B se basa en OpenAI Whisper Small, un transformer encoder-decoder entrenado originalmente para transcripción y traducción de voz. El modelo hereda la arquitectura y el tamaño de Whisper Small (244 millones de parámetros) y se ha adaptado mediante ajuste fino a tsonga y venda, con énfasis en acentos y patrones de habla sudafricanos según la model card.

La información disponible no detalla el volumen de tokens de audio, la composición exacta del conjunto de entrenamiento ni si se emplearon técnicas de refuerzo o preferencias (RLHF/DPO). Tampoco se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El modelo se evalúa en modo "plain acoustic ASR" frente al control `openai/whisper-small`, lo que sugiere un ajuste supervisado clásico sobre datos de habla en las dos lenguas.

## Capacidades

- Reconocimiento automático del habla en tsonga (xitsonga) y venda (tshivenda), con soporte para acentos regionales sudafricanos.
- Transcripción de audio con marcas de tiempo opcionales (la inferencia de ejemplo desactiva timestamps con `no_timestamps=True`).
- Segmentación configurable: el ejemplo usa modo `single_segment=True` para salida consolidada.
- Detección/selección de idioma mediante el parámetro `language` (valores `ts` o `ve` en el ejemplo).
- Compatible con la interfaz de whisper.cpp y pywhispercpp, lo que permite ejecución local sin GPU.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Investigación académica en ASR para lenguas bantúes: permite comparar y replicar experimentos frente a Whisper Small y otras alternativas, usando los conjuntos Mzansi Voice 100 y Mzansi Lekker Voice 100 como referencia.
- Documentación de entrevistas y archivo oral en tsonga y venda: el modelo transcribe grabaciones de campo en local con huella mínima de hardware (formato GGML), útil en proyectos de preservación lingüística.
- Evaluación comparativa de modelos ASR en lenguas minoritarias: sirve como línea base ajustada para medir el impacto de futuros modelos sobre el mismo dominio.
- Prototipos de accesibilidad para comunidades locales: integración en aplicaciones de dictado o subtitulado experimental en oficinas o centros de investigación donde el uso es académico.
- Estudio sociolingüístico de acentos y variación dialectal: la app de inferencia permite procesar corpus con etiquetas por lengua e investigar diferencias de reconocimiento.
- Desarrollo de tecnologías del habla para comunidades infrarrepresentadas: base para construir módulos de transcripción en proyectos con financiación pública o universitaria, dado que el autor orienta el modelo a este contexto.
- Validación de canalización de audio para despliegues en borde: al ejecutarse vía whisper.cpp/GGML en CPU, permite prototipar en entornos sin GPU antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

Control: `openai/whisper-small`. Test: `ggml-Hlevetela-0.24B.bin`. 100 enunciados por lengua; WER en modo acústico sin postprocesado; menor es mejor.

Mzansi Voice 100 (dataset: StargateAfrica/mzansi_voice_100):

| Idioma | Enunciados | WER control | WER test | Δ test-control |
|---|---:|---:|---:|---:|
| ts | 100 | 2,247 | 0,351 | -1,896 |
| ve | 100 | 2,413 | 0,490 | -1,923 |

Mzansi Lekker Voice 100 (dataset: StargateAfrica/mzansi_lekker_voice_100):

| Idioma | Enunciados | WER control | WER test | Δ test-control |
|---|---:|---:|---:|---:|
| ts | 100 | 2,247 | 0,351 | -1,896 |
| ve | 100 | 2,413 | 0,490 | -1,923 |

Nota: la model card presenta resultados idénticos en ambos conjuntos, lo que conviene verificar de forma independiente antes de tomar cifras como referencia en publicaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: Whisper Small en punto flotante ronda 1–2 GB; en formato GGML cuantizado cabe en menos de 1 GB. La model card no publica cifras exactas.
- GPU recomendadas: cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente; A100/H100 solo si se procesa por lotes grandes.
- Cabe en GPU consumer: sí, en todas las GPU NVIDIA con al menos 2 GB de VRAM; también funciona en CPU mediante whisper.cpp.
- Opciones de despliegue: whisper.cpp (formato GGML), pywhispercpp (ejemplo oficial), bibliotecas compatibles con Whisper Small; no se menciona soporte específico en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada. El ejemplo oficial usa `n_threads=8` en CPU, lo que sugiere despliegue orientado a CPU multinúcleo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Rendimiento (ts/ve) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hlevetela-0.24B | ~0,24B | 30 s por segmento | WER 0,351 (ts), 0,490 (ve) en Mzansi Voice 100 | Apache 2.0 (uso comercial restringido por el autor) | Hugging Face, GGML |
| openai/whisper-small | ~0,24B | 30 s por segmento | WER 2,247 (ts), 2,413 (ve) en Mzansi Voice 100 | Apache 2.0 | Hugging Face, ampliamente soportado |
| Whisper Large-v3 | ~1,55B | 30 s por segmento | No evaluado en los datasets del autor | Apache 2.0 | Hugging Face |
| Otros modelos ASR para lenguas bantúes | No disponible | No disponible | No disponible | No disponible | No disponible |

La familia Hlevetela se presenta como serie de modelos para lenguas sudafricanas; no hay en la información proporcionada una comparativa directa con otros modelos adaptados a tsonga y venda.

## Limitaciones y advertencias

- Sesgos potenciales: el rendimiento puede variar según acento, dialecto, velocidad del habla, ruido de fondo, calidad de grabación, cambio de código y vocabulario de dominio (así lo advierte el autor).
- Riesgo de alucinación: como todo Whisper ajustado, puede producir transcripciones plausibles pero incorrectas en audio ininteligible o ruidoso; no se documenta mitigación específica.
- Cobertura de lenguas: restringido a tsonga y venda; no debe asumirse generalización a otras lenguas bantúes.
- Restricción de licencia: aunque la licencia declarada es Apache 2.0, la model card indica explícitamente "Not intended for commercial use" y que el uso comercial requiere autorización adicional (contacto: contact@stargateafrica.org). Conviene revisar los términos antes de desplegar en producción.
- Precisión no apta para producción: el autor señala que no debe asumirse precisión de nivel producción ni rendimiento homogéneo en todas las comunidades hablantes.
- Evaluación limitada: cada benchmark contiene solo 100 enunciados por lengua y los resultados publicados son idénticos en ambos conjuntos, por lo que la robustez estadística es reducida.
- Metadatos incompletos: no se detallan cuantizaciones disponibles, datos de entrenamiento ni latencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Hlevetela-0.24B
- Dataset Mzansi Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_voice_100
- Dataset Mzansi Lekker Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_lekker_voice_100
- pywhispercpp (inferencia): https://github.com/absadiki/pywhispercpp
- Contacto del autor: contact@stargateafrica.org
- Modelo base: OpenAI Whisper Small (no se facilita URL directa en la información disponible)
