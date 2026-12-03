# Rohinijrd/nppe2-disfluency-whisper

## Resumen

El modelo `Rohinijrd/nppe2-disfluency-whisper` es un ajuste fino de `openai/whisper-small` orientado a la transcripcion literal (verbatim) de audio en hindi, preservando las disfluencias del habla espontanea en lugar de eliminarlas. Lo desarrolla el usuario Rohinijrd en el contexto de la competicion NPPE-2, y su proposito es generar transcripciones que reflejen exactamente lo que el hablante dice, incluidas repeticiones, muletillas y falsos arranques, algo que los sistemas ASR convencionales tienden a normalizar.

El repositorio no contiene unicamente el modelo acustico: incluye tambien un clasificador de tokens basado en `google/muril-base-cased` (bajo el directorio `tagger/`) que predice que tipo de disfluencia corresponde a cada hueco de la transcripcion, y un fichero `pipeline_config.json` con umbrales de ensemble y una tabla de grafias de disfluencias. Se trata, por tanto, de un sistema en dos etapas (ASR mas etiquetado) mas que de un unico modelo end-to-end.

Con 241,7 millones de parametros y un peso de repositorio de 2,9 GB, el modelo es ligero y desplegable en hardware modesto. Su relevancia actual radica en nichos donde la fidelidad literal importa: investigacion linguistica sobre habla espontanea, anotacion de corpus de disfluencias y evaluacion de sistemas de restauracion de texto. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el entrenamiento se limita a los datos de la competicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino de `openai/whisper-small` |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente principal es un Whisper-small estandar: un transformer encoder-decoder con atencion completa, disenado para transcripcion de audio en ventanas de 30 segundos. El ajuste fino se realizo sobre el audio de entrenamiento de NPPE-2 para producir transcripciones verbatim con disfluencias, en lugar de las transcripciones limpias habituales. El modelo se entreno exclusivamente con los datos de la competicion, segun indica la model card.

Sobre esa base se anade un segundo componente: un clasificador de tokens derivado de `google/muril-base-cased` (encoder multilingue de 12 capas orientado a lenguas indias) que predice que disfluencia insertar en cada hueco detectado. El pipeline completo combina ambos modelos mediante umbrales de ensemble definidos en `pipeline_config.json`, junto con una tabla de grafias para normalizar la representacion de cada disfluencia. No se documentan el volumen de tokens de audio, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripcion de audio en hindi en modo verbatim, conservando repeticiones, muletillas y falsos arranques.
- Deteccion y etiquetado de tipos de disfluencia mediante el clasificador Muril incluido en `tagger/`.
- Restauracion de transcripciones: el pipeline puede generar tanto la version literal como la version limpia a partir de los mismos datos.
- Procesamiento de audio en ventanas de hasta 30 segundos por pasada, segun la arquitectura Whisper.
- Integracion con `transformers` mediante `WhisperProcessor` y `WhisperForConditionalGeneration`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada al hindi; no hay evidencia de transferencia a otras lenguas.

## Casos de uso

- Investigacion linguistica sobre habla espontanea: el modelo permite obtener transcripciones fieles al habla real, con disfluencias marcadas, para analizar patrones de repeticion y reformulacion en hindi.
- Anotacion de corpus de disfluencias: el clasificador `tagger/` puede preetiquetar grandes volumenes de audio y reducir el trabajo manual de anotadores humanos.
- Evaluacion de sistemas de restauracion de texto: sirve como referencia verbatim contra la que medir la calidad de modelos que eliminan disfluencias, usando la WER de validacion como metrica base.
- Generacion de subtitulos literales para accesibilidad: en contextos donde se requiere reflejar exactamente lo dicho (por ejemplo, transcripciones judiciales o medicas en hindi), el modelo conserva la forma original del enunciado.
- Creacion de datasets de entrenamiento para ASR: las transcripciones verbatim permiten entrenar modelos posteriores que aprendan a normalizar disfluencias de forma controlada.
- Prototipado rapido en entornos con recursos limitados: con 241,7 M de parametros y pesos safetensors, el modelo cabe en GPUs de consumo y permite iterar sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER de validacion (verbatim) | 0,0554 |
| WER de referencia (copia limpia) | 0,0772 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la WER de validacion sobre los datos de la competicion, que mejora la linea base de copia limpia en 0,0218 puntos absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos del modelo acustico (241,7 M de parametros), mas el clasificador Muril y el overhead de activaciones.
- VRAM estimada en fp16: en torno a 0,5 GB para los pesos, aunque no se documentan pesos en fp16 en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes de audio, se recomienda una RTX 4090 o una A100.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` con PyTorch (metodo documentado en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rohinijrd/nppe2-disfluency-whisper | 241,7 M | ventanas de 30 s (Whisper) | hindi | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face, OpenAI |
| openai/whisper-base | 74 M | ventanas de 30 s | multilingue | Apache 2.0 | Hugging Face, OpenAI |

Frente a `openai/whisper-small`, del que deriva, este modelo sacrifica cobertura multilingue a cambio de especializacion en transcripcion verbatim en hindi con deteccion de disfluencias. No se dispone de datos de benchmarks comparativos con otros modelos especializados en disfluencias en hindi.

## Limitaciones y advertencias

- Entrenado exclusivamente con los datos de la competicion NPPE-2; la generalizacion a otros dominios, acentos o registros de hindi no esta documentada.
- Solo soporta hindi; no hay evidencia de funcionamiento en otras lenguas.
- La WER de validacion (0,0554) se mide sobre el conjunto de validacion de la competicion, por lo que puede no reflejar el rendimiento en produccion.
- El pipeline requiere dos modelos (acustico y etiquetador) y un fichero de configuracion; no es un unico artefacto desplegable de forma trivial.
- Riesgo de alucinacion en segmentos de audio con ruido o solapamiento de hablantes, comun en modelos Whisper.
- No se documentan sesgos especificos, pero al entrenarse solo con datos de competicion puede heredar los sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohinijrd/nppe2-disfluency-whisper
- Modelo base: https://huggingface.co/openai/whisper-small
- Clasificador de tokens: https://huggingface.co/google/muril-base-cased
