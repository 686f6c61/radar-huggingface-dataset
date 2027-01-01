# StargateAfrica/Fluister-1.55B

## Resumen

Fluister-1.55B es un modelo de reconocimiento automático del habla (ASR) especializado en afrikáans, desarrollado por Stargate Africa NPC y publicado en diciembre de 2026. Se trata de un ajuste fino de `openai/whisper-large-v3` orientado a mejorar la transcripción de variedades de afrikáans hablado en Sudáfrica, con especial atención a acentos y patrones de habla locales.

El modelo forma parte de la familia Fluister de Stargate Africa, cuyo objetivo es ampliar el acceso a tecnología del habla para las lenguas de Sudáfrica. Con 1,55 mil millones de parámetros, hereda la arquitectura encoder-decoder transformer de Whisper Large v3 y se distribuye principalmente como artefacto GGML en F16 para inferencia con whisper.cpp y PyWhisperCPP.

Su relevancia radica en la mejora medida frente al modelo base: en los dos conjuntos de evaluación publicados (Mzansi Voice 100 y Mzansi Lekker Voice 100), reduce el WER de ~36 % a ~7,7–9,2 %, una mejora de entre 25 y 28 puntos porcentuales. La licencia es restrictiva: solo investigación y uso académico no comercial sin autorización expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3) |
| Parametros totales | 1,55 mil millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | F16 (artefacto GGML incluido); otras no disponibles |
| Idiomas soportados | Afrikáans (`af`) |
| Licencia | Stargate Africa Research and Academic Licence (solo investigación y uso no comercial) |
| Formato de pesos | GGML (`ggml-Fluister-1.55B.bin`, F16) |

## Arquitectura y entrenamiento

Fluister-1.55B es un ajuste fino de `openai/whisper-large-v3`, un modelo encoder-decoder de tipo transformer con 1,55 mil millones de parámetros, diseñado originalmente para transcripción y traducción de voz. El ajuste se ha realizado específicamente sobre datos de afrikáans hablado en Sudáfrica, con el objetivo declarado de capturar acentos y patrones de habla locales.

La model card no detalla el volumen de tokens de audio, la composición del dataset de entrenamiento ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del ajuste fino. El artefacto distribuido es un binario GGML en precisión F16 (SHA-256 `e67f54f5e019529722afe01625abf87bedc3316238a96ce694ff59a2a9544360`), compatible con el ecosistema whisper.cpp y PyWhisperCPP.

## Capacidades

- Transcripción de voz a texto en afrikáans (`language="af"`).
- Reconocimiento de acentos y variedades sudafricanas del afrikáans.
- Compatibilidad con la API de Whisper a través de whisper.cpp y PyWhisperCPP.
- Opciones de inferencia configurables: número de hilos (`n_threads`), supresión de marcas de tiempo (`no_timestamps`), modo de segmento único (`single_segment`).
- No se documentan capacidades de traducción, identificación de idioma, diarización, tool calling ni modo de razonamiento.
- Capacidades multilingües: no disponibles; el modelo está orientado exclusivamente al afrikáans.

## Casos de uso

- Investigación académica en ASR para lenguas sudafricanas: uso como punto de partida para evaluar y comparar técnicas de reconocimiento en afrikáans sobre conjuntos como Mzansi Voice 100.
- Evaluación comparativa frente a Whisper Large v3: el modelo sirve como referencia ajustada para medir la ganancia obtenida con datos locales (mejora de ~25–28 pp de WER).
- Creación de corpus transcritos de afrikáans: transcripción de grabaciones de campo o entrevistas para construir datasets de investigación lingüística.
- Educación y docencia sobre tecnologías del habla: demostración práctica de ajuste fino de Whisper y despliegue con PyWhisperCPP.
- Prototipos de accesibilidad no comerciales: subtitulado experimental de contenido en afrikáans en entornos de laboratorio o proyectos de investigación.
- Validación de pipelines de inferencia whisper.cpp: prueba de integración de modelos GGML en entornos con recursos limitados (CPU o GPU de gama media).

## Benchmarks y rendimiento

Resultados publicados en la model card (control: `openai/whisper-large-v3`; modelo de prueba: `ggml-Fluister-1.55B.bin`):

| Dataset | Idioma | Enunciados | WER control | WER Fluister | Delta |
|---|---|---:|---:|---:|---:|
| Mzansi Voice 100 | af | 100 | 36,500 % | 7,679 % | -28,821 pp |
| Mzansi Lekker Voice 100 | af | 100 | 35,100 % | 9,191 % | -25,909 pp |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el artefacto F16 de 1,55B ocupa del orden de 3–4 GB en memoria; el repo completo pesa 6,2 GB.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4090, A100, H100); también es viable en CPU con whisper.cpp.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: whisper.cpp y PyWhisperCPP (formato GGML). No se documentan artefactos para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER af (Mzansi Voice 100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StargateAfrica/Fluister-1.55B | 1,55B | No disponible | 7,679 % | Investigación/académica no comercial | Hugging Face (gated) |
| openai/whisper-large-v3 | 1,55B | No disponible | 36,500 % | MIT | Hugging Face, abierto |
| Otros modelos ASR para afrikáans | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: solo investigación, estudio académico y evaluación no comercial. El uso comercial requiere permiso escrito previo de Stargate Africa NPC (contacto: contact@stargateafrica.org).
- Acceso controlado (gated): requiere aceptar los términos y completar campos sobre organización e intención de uso.
- Cobertura lingüística única: entrenado y orientado solo al afrikáans (`af`); su comportamiento en otros idiomas no está documentado.
- Riesgo de alucinación y errores de transcripción inherente a los modelos Whisper, especialmente con audio ruidoso, acentos no representados en el ajuste o vocabulario especializado.
- Evaluación limitada: los benchmarks publicados se basan en dos conjuntos de 100 enunciados cada uno; la generalización a otros dominios y condiciones acústicas no está establecida.
- Sin documentación sobre sesgos, datos de entrenamiento ni procedencia del corpus de ajuste.
- No hay artefactos publicados en formatos safetensors ni para servidores de inferencia (vLLM, TGI); el despliegue documentado pasa por GGML y whisper.cpp.
- Ventana de audio de 30 segundos propia de Whisper; para grabaciones largas es necesario segmentar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Fluister-1.55B
- Términos y licencia: https://stargateafrica.org/model-terms
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset Mzansi Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_voice_100
- Dataset Mzansi Lekker Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_lekker_voice_100
- PyWhisperCPP: https://github.com/absadiki/pywhispercpp
- Contacto comercial: contact@stargateafrica.org
