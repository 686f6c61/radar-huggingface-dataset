# rakshya34/stt_nl_sept8

## Resumen

`rakshya34/stt_nl_sept8` es un ajuste fino (fine-tuning) de `openai/whisper-small` para reconocimiento automático del habla (ASR) en neerlandés. Lo publica el usuario `rakshya34` en Hugging Face y se ha entrenado sobre un dataset combinado de Common Voice, STC y SpeechGen, con foco en datos de números de teléfono móvil y texto-a-voz. El modelo es, por tanto, una variante especializada del conocido Whisper Small de OpenAI.

Whisper Small es un transformer encoder-decoder de tipo seq2seq con 241,7 millones de parámetros y aproximadamente 244 millones en el original. El ajuste mantiene la arquitectura intacta y solo modifica los pesos mediante entrenamiento supervisado. El contexto de audio de Whisper Small es de 30 segundos por segmento, con representaciones mel de 80 canales y vocabulario multilingüe.

La relevancia de esta ficha es limitada: se trata de un modelo de nicho, con muy pocas descargas (20) y sin métricas verificadas. El WER declarado de 1,2366 sobre el conjunto de evaluación es anómalo, ya que un WER superior a 1 indica que el modelo comete más errores que palabras hay en la referencia, lo que sugiere un problema de tokenización, normalización o de evaluación más que un rendimiento real. Se recomienda cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estandar de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Whisper, pero no declarada) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder entrenado originalmente por OpenAI sobre 680.000 horas de audio supervisado multilingüe. La arquitectura procesa espectrogramas mel de 80 canales y genera tokens de texto de forma autorregresiva. El ajuste fino conserva esta estructura y solo actualiza los pesos con el dataset `procit006/STT_TTS_Mozilla_STC_SpeechGenMobileNumber_VoiceTextData_September02`, en configuración `nld` y split `train`, que combina Common Voice, STC y SpeechGen.

Los hiperparámetros declarados son: learning rate 3e-05, batch size de entrenamiento 8 con acumulación de gradiente de 4 pasos (batch efectivo 32), optimizador Adam con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 150 pasos de warmup, 3.000 pasos de entrenamiento y precisión mixta nativa (AMP). El entrenamiento se realizó con Transformers 4.42.3, PyTorch 2.3.1+cu121, Datasets 2.20.0 y Tokenizers 0.19.1. No se documenta el número de tokens de audio ni la composición exacta del dataset, ni si hubo RLHF o DPO (no aplica en ASR). No se declara ninguna innovación técnica adicional.

## Capacidades

- Reconocimiento automático del habla (ASR) en neerlandés, transcribiendo audio a texto.
- Especialización en dominios concretos: números de teléfono móvil, datos de STC y voz sintética de SpeechGen.
- Manejo de audio de hasta 30 segundos por segmento, con la posibilidad de encadenar segmentos para audios más largos mediante pipelines de chunking.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: aunque Whisper Small base es multilingüe, este ajuste se declara solo para `nl` y probablemente ha degradado el rendimiento en otros idiomas.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de llamadas de atención al cliente en neerlandés: el modelo puede convertir grabaciones de llamadas en texto para su análisis posterior, aprovechando su ajuste sobre datos de números de teléfono y voz.
- Dictado de números de teléfono y datos de contacto: su especialización en el dataset STC/SpeechGen lo hace adecuado para tareas de captura de números móviles dictados por voz.
- Preprocesamiento de audio para pipelines de NLP en neerlandés: transcripción previa a análisis de sentimiento, resumen o extracción de entidades en un idioma concreto.
- Prototipado rápido de asistentes de voz en neerlandés: al ser un modelo pequeño (241 M de parámetros), se puede desplegar en entornos con recursos limitados para pruebas de concepto.
- Generación de subtítulos para contenido audiovisual en neerlandés, con la salvedad de que la calidad debe validarse por el WER anómalo declarado.
- Investigación académica sobre fine-tuning de Whisper: sirve como ejemplo reproducible de ajuste de Whisper Small con un dataset específico y hiperparámetros documentados.
- Evaluación comparativa de ASR en neerlandés: útil como baseline para comparar con otros modelos ajustados al mismo idioma.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados) son los siguientes:

| Metrica | Dataset | Valor |
|---|---|---|
| WER | Common Voice + STC + Speechgen (config nld, split train) | 1,2366 |
| Loss (evaluacion) | mismo dataset | 0,0195 |

Evolución del entrenamiento declarada por el autor:

| Epoch | Step | Validation loss | WER |
|---|---|---|---|
| 0,2040 | 500 | 0,0849 | 5,4565 |
| 0,4079 | 1000 | 0,0476 | 3,1760 |
| 0,6119 | 1500 | 0,0327 | 2,2623 |
| 0,8158 | 2000 | 0,0254 | 1,5854 |
| 1,0198 | 2500 | 0,0208 | 1,3277 |
| 1,2237 | 3000 | 0,0195 | 1,2366 |

El WER superior a 1 en todos los puntos sugiere un problema de evaluación (por ejemplo, normalización de texto, tokenización o alineación entre referencia e hipótesis) más que un rendimiento real. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB (241 M de parámetros × 4 bytes), más overhead de activaciones y del procesador de audio.
- VRAM estimada en fp16: aproximadamente 0,5 GB, más overhead.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, como RTX 3060, RTX 4060, RTX 4090; también funciona en CPU para audios cortos.
- Cabe en GPU consumer sin problema, e incluso en entornos embebidos con cuantizacion agresiva.
- Opciones de despliegue: Transformers (pipeline de ASR), vLLM no aplica directamente a Whisper en todas sus versiones, llama.cpp no soporta Whisper de forma nativa, Ollama no soporta Whisper, TGI no soporta Whisper de forma estándar. Alternativas reales: `faster-whisper` (CTranslate2), `whisper.cpp` y el pipeline de Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rakshya34/stt_nl_sept8 | 241,7 M | 30 s | nl | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face, OpenAI |
| openai/whisper-base | 74 M | 30 s | multilingue | Apache 2.0 | Hugging Face, OpenAI |
| openai/whisper-medium | 769 M | 30 s | multilingue | Apache 2.0 | Hugging Face, OpenAI |

El modelo ajustado ofrece una especialización en neerlandés y dominios concretos frente a Whisper Small genérico, pero a costa de perder cobertura multilingüe y con métricas no verificadas. Whisper Medium ofrece mayor capacidad a costa de más recursos. No se dispone de comparativas de WER fiables para este ajuste concreto.

## Limitaciones y advertencias

- El WER declarado (1,2366) es superior a 1, lo que indica un problema grave de evaluación o de normalización; no debe interpretarse como rendimiento real sin validación independiente.
- Solo se declara soporte para neerlandés; el rendimiento en otros idiomas no está garantizado y probablemente se ha degradado respecto al modelo base.
- Riesgo de alucinación típico de Whisper: puede generar texto plausible en silencios o ruidos, especialmente en segmentos sin habla.
- Sesgos potenciales heredados del dataset de entrenamiento (Common Voice, STC, SpeechGen), que puede sobrerrepresentar determinados acentos, géneros o dominios (números de teléfono).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Modelo de nicho con 20 descargas y 0 likes; sin validación comunitaria ni mantenimiento aparente.
- No recomendado para producción sin una evaluación previa sobre un conjunto de validación propio y bien normalizado.
- El repositorio ocupa 1,0 GB, lo que sugiere que puede incluir checkpoints intermedios además de los pesos finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rakshya34/stt_nl_sept8
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/procit006/STT_TTS_Mozilla_STC_SpeechGenMobileNumber_VoiceTextData_September02
- Repositorio de Transformers: https://github.com/huggingface/transformers
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
