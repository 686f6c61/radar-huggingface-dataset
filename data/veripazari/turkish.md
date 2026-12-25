# veripazari/turkish

## Resumen

BuzzASR — Türkçe es un modelo de reconocimiento automático del habla (ASR) monolingüe en turco, obtenido mediante ajuste fino (*fine-tuning*) de `openai/whisper-large-v3`. Forma parte del paquete BuzzASR, una colección de más de 100 modelos ASR monolingües publicada por el laboratorio LEMN-Lab (autores: Shivam Singh, Aditya Yadavalli, Catherine Arnett y Alex Warstadt) y presentada en el artículo arXiv:2609.09554 (Findings of EMNLP 2026). El repositorio `veripazari/turkish` es un archivo comunitario del modelo original `BuzzASR/turkish`, redistribuido por VeriPazarı con la documentación traducida al turco.

El modelo emplea un ajuste fino sencillo sobre la arquitectura Whisper-large-v3 (encoder-decoder transformer con ~1.543 millones de parámetros totales, 1.54B), manteniendo el tokenizador y el decodificador originales de Whisper y especializándose únicamente en la tarea ASR en turco. Su relevancia radica en que, según la model card, alcanza el CER más bajo entre los sistemas abiertos comparados (Whisper-large-v3, Omnilingual 1B/7B, MMS, Qwen3-ASR y Cohere Transcribe) sobre la unión de los conjuntos de test FLEURS y Common Voice 25.

La licencia MIT y el formato estándar de `transformers` (safetensors) lo hacen directamente desplegable en pipelines de transcripción con la librería de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 1.543.490.560 (~1.54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (admite fp16/bf16 por `torch_dtype`; cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | Turco (tr), monolingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-large-v3`, un transformer encoder-decoder diseñado para ASR con ventanas de audio de 30 segundos y 1280 dimensiones de estado oculto. El ajuste fino es "sencillo": se conservan el tokenizador y el decodificador de Whisper y se especializa el modelo exclusivamente en la tarea de transcripción en turco, sin cambios arquitectónicos ni módulos adicionales. El prompt de idioma y tarea está incorporado en la configuración de generación, por lo que no es necesario pasar el argumento `language=` en inferencia.

Los datos de entrenamiento proceden de FLEURS (`google/fleurs`) y Common Voice Corpus 25.0 de Mozilla (marzo de 2025), dentro de los límites indicados en el artículo, más datos exclusivamente textuales del corpus Goldfish (Chang et al., 2026). No se documenta en la información disponible el número exacto de horas de audio, la composición detallada del dataset ni si se aplicó RLHF o DPO (en un modelo ASR no es habitual). Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz a texto en turco (ASR monolingüe).
- Procesamiento de audio de 16 kHz mono en ventanas de hasta 30 segundos (característica de Whisper).
- Generación con parámetros de decodificación configurables (`num_beams`, `no_repeat_ngram_size`, `repetition_penalty`), según el ejemplo de la model card.
- Salida de texto plano mediante `WhisperProcessor.batch_decode`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de visión o audio más allá de la transcripción.
- No se documenta capacidad multilingüe: el modelo es explícitamente monolingüe en turco.

## Casos de uso

- Transcripción de reuniones y llamadas en turco: el modelo convierte audio de 16 kHz en texto con CER de 2.0 en FLEURS, adecuado para actas automáticas y búsqueda sobre grabaciones.
- Subtitulado automático de vídeo en turco: integrable en pipelines de postproducción para generar subtítulos con un CER bajo en habla estándar.
- Atención al cliente automatizada: transcripción de llamadas entrantes para alimentar sistemas de análisis de sentimiento o resúmenes posteriores.
- Archivado y búsqueda de audio histórico: digitalización de grabaciones en turco para indexación textual y recuperación por palabras clave.
- Evaluación de calidad de audio y datasets: uso como referencia para medir WER/CER en corpus propios de turco, dado que la model card reporta métricas sobre FLEURS y Common Voice 25.
- Investigación en ASR de bajos recursos: punto de partida para experimentos de ajuste fino adicional o comparación con Whisper-large-v3 zero-shot (CER 2.42 en FLEURS frente a 2.0 del modelo ajustado).
- Integración en aplicaciones móviles o de escritorio: al ser un modelo de 1.54B parámetros en safetensors, puede servirse con `transformers` en GPU consumer o en CPU con cuantización no documentada.

## Benchmarks y rendimiento

Datos publicados en la model card (CER y WER normalizados, en %):

| Test | CER | WER | Whisper-large-v3 zero-shot (CER) |
|---|---|---|---|
| FLEURS | 2.0 | 7.99 | 2.42 |
| Common Voice 25 | 4.67 | 13.91 | 5.15 |
| Unión (FLEURS + CV25) | 4.0 | 12.44 | 4.21 |

La model card afirma que, en la unión de ambos conjuntos, el modelo obtiene el CER más bajo entre los sistemas abiertos comparados (Whisper-large-v3, Omnilingual 1B/7B, MMS, Qwen3-ASR y Cohere Transcribe), con una mejora de aproximadamente 1.1x en CER respecto a Whisper-large-v3 zero-shot. No se proporcionan resultados desglosados por sistema en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3.1 GB de pesos (el repo ocupa 3.1 GB), más overhead de activaciones; en torno a 4-6 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4070, RTX 4090); A100/H100 para despliegues de alto throughput o lotes grandes.
- Cabe en GPU consumer: sí, en fp16 en GPUs de gama media con 6 GB o más; en CPU es posible pero con latencia alta (no se documenta cuantización GGUF/INT8).
- Opciones de despliegue: `transformers` (ejemplo oficial de la model card), y por compatibilidad con el formato safetensors y la arquitectura Whisper, servidores como vLLM (soporte ASR), TGI o `whisper.cpp`/Ollama solo si se convierte a GGUF (no documentado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | CER FLEURS (turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuzzASR — Türkçe (este) | 1.54B | 30 s | 2.0 | MIT | Hugging Face (`veripazari/turkish`, `BuzzASR/turkish`) |
| Whisper-large-v3 (zero-shot) | ~1.55B | 30 s | 2.42 | MIT | Hugging Face (`openai/whisper-large-v3`) |
| Omnilingual 1B / 7B | 1B / 7B | No disponible | No disponible en la info | No disponible | No disponible |
| MMS | No disponible | No disponible | No disponible en la info | No disponible | No disponible |
| Qwen3-ASR | No disponible | No disponible | No disponible en la info | No disponible | No disponible |
| Cohere Transcribe | No disponible | No disponible | No disponible en la info | No disponible | No disponible |

Los modelos comparados se mencionan en la model card como parte de la evaluación del artículo, pero no se detallan sus métricas individuales en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe turco; no debe usarse para otros idiomas sin reentrenamiento.
- Evaluado únicamente sobre FLEURS y Common Voice 25; el rendimiento en otros dominios (habla espontánea, acentos regionales, ruido de fondo, jerga) puede degradarse.
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible en segmentos de silencio o audio ininteligible; la model card no documenta mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse con FLEURS y Common Voice, puede heredar los sesgos de dichos corpus (distribución de hablantes, acentos y géneros).
- Licencia MIT: permite uso comercial, pero el modelo base Whisper-large-v3 también es MIT; conviene conservar las atribuciones.
- El repositorio `veripazari/turkish` es un archivo comunitario (0 descargas, 0 likes en el momento de la consulta) y no el repositorio original `BuzzASR/turkish`; para producción se recomienda verificar la procedencia y los pesos del original.
- No se documentan cuantizaciones oficiales ni requisitos de hardware medidos; las estimaciones de VRAM son aproximadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/turkish
- Modelo original: https://huggingface.co/BuzzASR/turkish
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Artículo (arXiv): https://arxiv.org/abs/2609.09554
- Página del proyecto BuzzASR: https://lemn-lab.github.io/buzz-asr/
- Colección BuzzASR: https://huggingface.co/BuzzASR
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Common Voice: https://commonvoice.mozilla.org/en/datasets
- Plataforma VeriPazarı: https://veripazari.com.tr
