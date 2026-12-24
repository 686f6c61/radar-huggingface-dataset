# StargateAfrica/Fluister-1.55B

## Resumen

Fluister-1.55B es un modelo de reconocimiento automático del habla (ASR) especializado en afrikáans, desarrollado por Stargate Africa NPC. Se trata de un ajuste fino (finetune) de `openai/whisper-large-v3`, orientado a mejorar la transcripción de habla afrikáans con acentos y patrones de habla sudafricanos.

El modelo se publica como artefacto GGML en precisión F16 (`ggml-Fluister-1.55B.bin`), con un tamaño de repositorio de 3,1 GB, y se distribuye bajo una licencia de acceso restringido (gated) para investigación y uso académico no comercial. Es relevante porque el afrikáans, con entre 6 y 7 millones de hablantes nativos y tercer idioma materno de Sudáfrica, está escasamente cubierto por los sistemas ASR generalistas: en las dos evaluaciones publicadas, Whisper Large v3 de partida obtiene WER del 35-36,5 %, mientras que Fluister-1.55B baja al 7,6-9,5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (heredada de `openai/whisper-large-v3`); detalles internos no disponibles |
| Parametros totales | 1,55B (indicado en el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (artefacto GGML publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | Afrikáans (`af`, ISO 639-1) |
| Licencia | Stargate Africa Research and Academic Licence (acceso gated, solo investigación y uso no comercial) |
| Formato de pesos | GGML (`ggml-Fluister-1.55B.bin`); safetensors no disponible |

## Arquitectura y entrenamiento

Fluister-1.55B parte de `openai/whisper-large-v3`, un transformer encoder-decoder entrenado originalmente para ASR multilingüe, y se ha ajustado específicamente para afrikáans. La model card no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de alineación como RLHF o DPO; estos datos figuran como no disponibles.

La innovación principal documentada es el propio ajuste fino sobre Whisper Large v3 orientado a acentos sudafricanos: según la evaluación del autor, la reducción del WER frente al modelo base es de 28,876 puntos porcentuales en Mzansi Voice 100 y de 25,605 puntos porcentuales en Mzansi Lekker Voice 100. El artefacto liberado es un binario GGML F16, pensado para inferencia con `whisper.cpp` y `pywhispercpp`, con SHA-256 `836d7ebc2e2e7a0f0a8a4b6528b6acd17b67a06f595b1cf99d20440bae4f4727`.

## Capacidades

- Reconocimiento automático del habla en afrikáans, con énfasis en acentos y usos lingüísticos de Sudáfrica.
- Generación de transcripciones a partir de audio, con configuración compatible con Whisper (`language="af"`, segmentación y marcas de tiempo opcionales vía `pywhispercpp`).
- Inferencia local mediante GGML, sin necesidad de GPU dedicada para el funcionamiento básico.
- Capacidades multilingües: no disponibles; la model card declara únicamente afrikáans.
- Tool calling, function calling, agentes y razonamiento multi-paso: no aplicables (modelo ASR, no generativo de texto general).
- Modo de pensamiento, visión y audio de entrada: no disponibles en la documentación; el modelo es de audio a texto.

## Casos de uso

- Investigación académica en ASR para afrikáans: evaluación de exactitud y límites del modelo sobre corpus propios, usando el WER como métrica principal.
- Transcripción de entrevistas para ciencias sociales: grabaciones de campo en afrikáans con acentos regionales, donde el WER de ~7,6-9,5 % del modelo supera ampliamente al control de Whisper Large v3 (35-36,5 %).
- Documentación de patrimonio lingüístico: transcripción de archivos orales en las comunidades afrikáans del Cabo Occidental, Septentrional y Gauteng.
- Accesibilidad educativa no comercial: subtitulado de material lectivo en afrikáans para universidades y centros de investigación.
- Benchmarking comparativo de modelos ASR: uso como referencia ajustada a afrikáans frente a otros sistemas (datasets propios de Mzansi Voice 100 y Mzansi Lekker Voice 100).
- Prototipos de evaluación de tecnologías inclusivas: base para desarrollar y medir sistemas de voz en lenguas sudafricanas menos representadas en la oferta ASR comercial.

## Benchmarks y rendimiento

Evaluaciones publicadas por el autor sobre 100 enunciados en afrikáans, con el artefacto F16 GGML y el modelo control `openai/whisper-large-v3`. WER menor es mejor.

| Benchmark | Idioma | Enunciados | WER control (Whisper Large v3) | WER Fluister-1.55B | Delta |
|---|---:|---:|---:|---:|---:|
| Mzansi Voice 100 | af | 100 | 36,500 % | 7,624 % | -28,876 pp |
| Mzansi Lekker Voice 100 | af | 100 | 35,100 % | 9,495 % | -25,605 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto F16 GGML pesa aproximadamente 3,1 GB; la huella en memoria es coherente con ese orden de magnitud.
- GPU recomendadas: no disponibles en la información del autor. Por tamaño, cualquier GPU con >=4 GB de VRAM disponible puede cargar el artefacto F16.
- GPU de consumo: cabe en GPU de consumo con al menos 4 GB de VRAM; el modelo también puede ejecutarse en CPU.
- Despliegue: `pywhispercpp` (ejemplo oficial en la model card) y `whisper.cpp` sobre GGML; vLLM, TGI y Ollama no están documentados para este artefacto.
- Latencia y throughput: no disponibles. El ejemplo oficial emplea `n_threads=8`, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR (af) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StargateAfrica/Fluister-1.55B | 1,55B | No disponible | WER 7,624 % (Mzansi Voice 100) | Stargate Africa Research and Academic (gated, no comercial) | GGML F16 en Hugging Face |
| openai/whisper-large-v3 | No disponible (modelo base) | No disponible | WER 36,500 % (Mzansi Voice 100) | MIT/abierta (según el modelo base) | Hugging Face |
| Otros modelos ASR para afrikáans | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restringida: el acceso está controlado (gated) y el uso comercial está prohibido sin permiso previo por escrito de Stargate Africa NPC; las consultas se dirigen a contact@stargateafrica.org.
- Solo afrikáans: no se documentan capacidades multilingües ni transferencia a otras lenguas sudafricanas.
- Evaluación limitada: los únicos resultados publicados son dos conjuntos de 100 enunciados, por lo que la generalización a otros dominios, ruido de fondo o registros formales no está comprobada.
- Riesgo de sesgo: los datos de entrenamiento no se documentan; el rendimiento puede variar según el acento, la edad o el sexo del hablante.
- Riesgo de error de transcripción: con WER entorno al 7,6-9,5 % en las pruebas del autor, no es adecuado para transcripciones de precisión legal o médica sin revisión humana.
- Documentación incompleta: faltan detalles de arquitectura interna, contexto, cuantizaciones adicionales y datos de entrenamiento; el artefacto safetensors no está disponible.
- Advertencia de producción: al tratarse de una licencia académica no comercial, no debe integrarse en productos pagados ni servicios comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/StargateAfrica/Fluister-1.55B
- Términos y licencia: https://stargateafrica.org/model-terms
- Dataset Mzansi Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_voice_100
- Dataset Mzansi Lekker Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_lekker_voice_100
- Repositorio pywhispercpp: https://github.com/absadiki/pywhispercpp
- Modelo base: https://huggingface.co/openai/whisper-large-v3
