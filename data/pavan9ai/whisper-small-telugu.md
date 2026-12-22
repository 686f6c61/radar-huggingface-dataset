# pavan9Ai/whisper-small-telugu

## Resumen

`pavan9Ai/whisper-small-telugu` es un ajuste fino (fine-tuning) de `openai/whisper-small` para reconocimiento automatico del habla (ASR) en telugu (`te`). Lo publica el usuario pavan9Ai sobre el corpus Google FLEURS en telugu, con 2.280 clips de entrenamiento y 1.500 pasos de entrenamiento sobre una GPU Kaggle T4. El modelo resuelve un problema concreto: el Whisper-small original tiene un rendimiento muy pobre en telugu (WER del 155,6 % en test), y este ajuste lo reduce hasta un WER del 48,0 % y un CER del 13,7 %.

Es relevante porque el telugu es un idioma con recursos limitados y Whisper-small, pese a estar entrenado multilingue, no generaliza bien a su escritura y fonetica sin ajuste. El modelo tiene 241.734.912 parametros (unos 242 M), se distribuye en formato safetensors con licencia Apache 2.0 y esta pensado para usarse con la libreria Transformers indicando `language="te"` y `task="transcribe"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR) |
| Parametros totales | 241.734.912 (~242 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | telugu (`te`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder con encoder de audio y decoder de texto, disenado para transcribir y traducir audio de hasta 30 segundos por ventana. El ajuste se realizo sobre el conjunto Google FLEURS en telugu, con 2.280 clips de entrenamiento y 1.500 pasos de optimizacion ejecutados en una GPU Kaggle T4.

No se documentan en la informacion disponible detalles sobre hiperparametros, composicion exacta del dataset, tecnicas de regularizacion ni si hubo etapas de RLHF o DPO (en ASR no es habitual). El autor remite a un repositorio de GitHub para el detalle y el analisis de errores.

## Capacidades

- Transcripcion de voz a texto en telugu (`task="transcribe"`).
- Reconocimiento automatico del habla con la interfaz estandar de Whisper en Transformers.
- Soporte de audio de hasta 30 segundos por ventana, con la posibilidad de encadenar ventanas para audios mas largos segun la implementacion de la pipeline.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de ASR.
- Capacidad multilingue: limitada al telugu segun la model card (`language: te`).

## Casos de uso

- Transcripcion de reuniones y llamadas en telugu: el modelo convierte audio de hasta 30 segundos por ventana en texto, encadenando ventanas para grabaciones largas y usando `language="te"` para forzar el idioma.
- Subtitulado de contenido audiovisual en telugu: se puede integrar en un pipeline que segmenta el audio y genera subtitulos con marcas de tiempo, aprovechando el CER del 13,7 % como referencia de calidad.
- Atencion al cliente en telugu: transcripcion de llamadas o mensajes de voz para alimentar sistemas de analisis o busqueda, aunque el WER del 48,0 % obliga a revisar el resultado antes de usarlo en decisiones automaticas.
- Archivado y busqueda de audio historico: indexacion de grabaciones en telugu para recuperacion por texto, aceptando la tasa de error actual como limitacion conocida.
- Evaluacion de calidad de ASR en telugu: el modelo sirve como linea base ajustada frente a Whisper-small sin fine-tuning (155,6 % de WER) para comparar mejoras en nuevos experimentos.
- Prototipado de aplicaciones de voz en telugu: por su tamano (~242 M de parametros) se puede desplegar en entornos con recursos limitados para pruebas de concepto y validacion de pipelines.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de test de Google FLEURS en telugu):

| Modelo | WER test | CER test |
|---|---|---|
| whisper-small (sin fine-tuning) | 155,6 % | 163,9 % |
| whisper-small-telugu (este modelo) | 48,0 % | 13,7 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~242 M de parametros en fp32 el peso ocupa en torno a 1 GB, y en fp16/bf16 aproximadamente 0,5 GB, mas el overhead de activaciones y audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; el autor entreno en una Kaggle T4, lo que indica que una T4 es adecuada tambien para inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: pipeline de Transformers (`automatic-speech-recognition`), servidores compatibles con Transformers como TGI; no se documentan conversiones a GGUF, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en telugu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pavan9Ai/whisper-small-telugu | ~242 M | ventana de audio de 30 s | WER 48,0 %, CER 13,7 % (FLEURS test) | apache-2.0 | Hugging Face |
| openai/whisper-small | ~242 M | ventana de audio de 30 s | WER 155,6 %, CER 163,9 % (FLEURS test) | apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | no disponible en la informacion | ventana de audio de 30 s | no disponible en la informacion | apache-2.0 | Hugging Face |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados de otros modelos en telugu en la informacion proporcionada.

## Limitaciones y advertencias

- WER del 48,0 % en test: la tasa de error sigue siendo alta para produccion sin revision humana, especialmente en entornos ruidosos o con acentos no representados en FLEURS.
- Entrenado solo con 2.280 clips de FLEURS: el dominio y la variabilidad de hablantes son limitados, por lo que puede degradarse fuera del dominio de entrenamiento.
- Sesgos conocidos: no se documentan, pero al entrenarse solo en telugu y con un corpus acotado puede presentar sesgos de dominio y de hablantes.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en silencios o audio ruidoso.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveat para produccion: el autor recomienda usar `language="te"` y `task="transcribe"`; no se documentan pruebas con audio de mas de 30 segundos ni estrategias de segmentacion.
- El modelo tiene 24 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/pavan9Ai/whisper-small-telugu
- Repositorio de analisis y detalles: https://github.com/pavanadityav-ai/telugu-asr-whisper
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/google/fleurs
