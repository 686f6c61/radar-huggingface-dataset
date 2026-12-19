# StargateAfrica/Hlevetela-0.24B

## Resumen

Hlevetela-0.24B es un modelo de reconocimiento automático del habla (ASR) desarrollado por StargateAfrica, ajustado a partir de OpenAI Whisper Small para transcribir tsonga (xitsonga) y venda (tshivenda), dos lenguas bantúes oficiales de Sudáfrica con unos 3 millones y 1,6 millones de hablantes nativos respectivamente. El modelo se presenta como la variante lingüística del modelo de entrada de la familia Hlevetela de Stargate Africa, orientada a cubrir la brecha de cobertura de tecnologías del habla en lenguas africanas de bajos recursos.

La arquitectura subyacente es la de Whisper Small (transformer encoder-decoder con atención estándar y 244 millones de parámetros, de ahí la denominación 0,24B), reentrenada o ajustada para acentos y patrones del sur de África. Se distribuye principalmente en formato GGML/whisper.cpp para inferencia local, con un repositorio de 6,3 GB que incluye pesos y recursos asociados. Su relevancia radica en que la mayoría de modelos ASR multilingües de código abierto tienen un rendimiento muy pobre en tsonga y venda; este modelo reporta mejoras drásticas de WER frente a whisper-small en sus propios benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) |
| Parametros totales | 0,24B (244 millones, base Whisper Small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | GGML (formato binario whisper.cpp); otras cuantizaciones no disponibles |
| Idiomas soportados | tsonga (ts), venda (ve); etiquetado como multilingual |
| Licencia | apache-2.0 (la model card indica que no está pensado para uso comercial y que el uso comercial requiere autorización aparte) |
| Formato de pesos | GGML (`ggml-Hlevetela-0.24B.bin`) |

## Arquitectura y entrenamiento

El modelo parte de OpenAI Whisper Small, un transformer encoder-decoder con 244 millones de parámetros especializado en ASR, con una ventana de procesamiento de audio de 30 segundos y decodificación autoregresiva de tokens de texto. Sobre esta base, StargateAfrica ha realizado ajuste específico para tsonga y venda, orientado a acentos y patrones del sur de África.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor menciona el uso de dos conjuntos de evaluación propios (Mzansi Voice 100 y Mzansi Lekker Voice 100), de 100 enunciados por idioma, y proporciona un ejemplo de inferencia mediante PyWhisperCPP sobre el binario GGML.

## Capacidades

- Transcripción de voz a texto (ASR) en tsonga y venda.
- Soporte de decodificación compatible con Whisper (incluye opciones como `no_timestamps`, `single_segment` en whisper.cpp).
- Modelo multilingüe limitado a las dos lenguas objetivo (ts y ve) dentro de la familia bantú.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo exclusivamente ASR.
- No se documentan modos especiales (thinking mode, audio-visual, etc.).

## Casos de uso

- Investigación académica en ASR para lenguas africanas de bajos recursos: el modelo sirve como punto de partida para medir WER en tsonga y venda y comparar frente a whisper-small u otros modelos.
- Transcripción de grabaciones de campo en estudios lingüísticos: con 30 s de ventana de audio y decodificación local vía whisper.cpp, es adecuado para procesar corpus orales en entornos sin GPU.
- Evaluación comparativa de modelos ASR: los benchmarks Mzansi Voice 100 y Mzansi Lekker Voice 100 permiten reproducir la comparación control/test y validar el ajuste.
- Desarrollo de tecnologías del habla para comunidades subrepresentadas: base para prototipos de subtitulado o indexación de audio en tsonga y venda.
- Estudio de variación dialectal y acentos regionales: el modelo puede emplearse para analizar cómo varía el reconocimiento según acento, velocidad de habla y ruido de fondo.
- Integración en pipelines de investigación con Python: mediante `pywhispercpp` se puede cargar el binario GGML y transcribir ficheros WAV con control de hilos y parámetros de segmentación.
- Evaluación de robustez ante ruido y code-switching: útil para estudiar límites del modelo en condiciones reales antes de plantear usos productivos.

## Benchmarks y rendimiento

Resultados publicados por el autor (WER más bajo es mejor; 100 enunciados por idioma; decodificación ASR simple).

Control: `openai/whisper-small`. Test: `ggml-Hlevetela-0.24B.bin`.

Mzansi Voice 100:

| Idioma | Enunciados | WER control | WER test | Delta test-control |
|---|---:|---:|---:|---:|
| ts | 100 | 2,247 | 0,351 | -1,896 |
| ve | 100 | 2,413 | 0,490 | -1,923 |

Mzansi Lekker Voice 100:

| Idioma | Enunciados | WER control | WER test | Delta test-control |
|---|---:|---:|---:|---:|
| ts | 100 | 2,247 | 0,351 | -1,896 |
| ve | 100 | 2,413 | 0,490 | -1,923 |

Nota: los valores de WER publicados son inusualmente altos (superiores a 2 en el control) y las cifras de ambas tablas coinciden; se reproducen tal como aparecen en la model card. No se han publicado resultados en benchmarks estándar externos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; Whisper Small en GGML/whisper.cpp ocupa del orden de cientos de MB a ~1 GB según cuantización, aunque no se especifica el tamaño exacto del binario en la información disponible.
- GPU recomendadas: no se indican; el modelo está pensado para ejecución en CPU con whisper.cpp/pywhispercpp (ejemplo con `n_threads=8`).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU; no requiere VRAM significativa.
- Opciones de despliegue: whisper.cpp, PyWhisperCPP; no se documenta soporte para vLLM, TGI u Ollama (son orientados a LLM, no a Whisper).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hlevetela-0.24B | 0,24B | ts, ve | 30 s (Whisper) | apache-2.0 (con restricción comercial indicada por el autor) | Hugging Face, GGML |
| openai/whisper-small | 0,24B | multilingüe (~99 idiomas) | 30 s | MIT | Hugging Face, whisper.cpp |
| openai/whisper-tiny | 0,039B | multilingüe | 30 s | MIT | Hugging Face, whisper.cpp |
| openai/whisper-medium | 0,769B | multilingüe | 30 s | MIT | Hugging Face, whisper.cpp |

Hlevetela-0.24B comparte arquitectura y tamaño con whisper-small pero está especializado en tsonga y venda, con mejoras de WER reportadas por el autor frente al control en sus benchmarks propios. Frente a whisper-tiny y whisper-medium, la diferencia principal es el equilibrio entre tamaño y especialización lingüística.

## Limitaciones y advertencias

- El rendimiento puede variar según acento, dialecto, velocidad de habla, ruido de fondo, calidad de grabación, code-switching y vocabulario específico de dominio.
- El autor advierte explícitamente de que no debe asumirse precisión de nivel producción ni rendimiento homogéneo en todas las comunidades hablantes de tsonga o venda.
- La model card indica que el modelo no está pensado para uso comercial y que el uso comercial requiere autorización separada, aunque la etiqueta de licencia es apache-2.0; conviene revisar los términos antes de desplegar en producción.
- No se han documentado sesgos específicos, pero al ser un modelo ajustado sobre Whisper Small hereda posibles sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinación en ASR: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o en segmentos silenciosos.
- Cobertura lingüística limitada a tsonga y venda; no está diseñado para otras lenguas aunque herede capacidades residuales de Whisper.
- Los valores de WER publicados presentan anomalías (cifras superiores a 2 en el control y tablas duplicadas); conviene reproducir la evaluación de forma independiente.
- No se documentan detalles de entrenamiento (tokens, dataset, técnicas de alineación), lo que dificulta evaluar la generalización.

## Enlaces

- Hugging Face: https://huggingface.co/StargateAfrica/Hlevetela-0.24B
- Dataset Mzansi Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_voice_100
- Dataset Mzansi Lekker Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_lekker_voice_100
- PyWhisperCPP: https://github.com/absadiki/pywhispercpp
- Contacto del autor: contact@stargateafrica.org
