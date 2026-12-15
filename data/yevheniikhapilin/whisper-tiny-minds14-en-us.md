# yevheniikhapilin/whisper-tiny-minds14-en-us

## Resumen

Whisper Tiny tuned on MINDS-14 en-US es un ajuste fino de openai/whisper-tiny, el modelo de reconocimiento automatico del habla (ASR) de OpenAI, realizado por el usuario yevheniikhapilin. El modelo esta especializado en la transcripcion de peticiones bancarias breves en ingles procedentes del subconjunto en-US del dataset MINDS-14 de PolyAI. Con 37,76 millones de parametros, es un modelo muy ligero pensado para tareas de transcripcion de audio de dominio acotado.

El ajuste se realizo durante seis epocas sobre los primeros 450 ejemplos del dataset, dejando 113 grabaciones como conjunto de evaluacion. El resultado declarado es un WER de 0,3093 (aproximadamente 30,9 %) medido con BasicTextNormalizer, lo que refleja un rendimiento modesto propio de un modelo tiny y de un entrenamiento con muy pocos datos. Es relevante como ejemplo de fine-tuning ligero de Whisper para ASR de dominio especifico, pero no como un modelo de proposito general.

La arquitectura subyacente es el encoder-decoder transformer de Whisper Tiny, con soporte de audio a 16 kHz y salida de texto en ingles. La licencia es Apache 2.0 y los pesos estan en formato safetensors, compatibles con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-tiny, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El audio se remuestrea a 16 kHz antes de la inferencia. El ajuste fino se realizo sobre el subconjunto en-US de PolyAI/minds14, un dataset de peticiones bancarias habladas en ingles, utilizando los primeros 450 ejemplos durante seis epocas y reservando 113 grabaciones para evaluacion.

El entrenamiento empleo el optimizador AdamW con una tasa de aprendizaje maxima de 2,5e-5, 12 pasos de calentamiento y decaimiento lineal. Segun la model card, el proceso se llevo a cabo con asistencia de OpenAI Codex en Google Colab como parte del Hugging Face Audio Course. No se mencionan tecnicas de RLHF, DPO ni innovaciones adicionales mas alla del ajuste fino supervisado estandar.

## Capacidades

- Transcripcion de audio a texto en ingles (automatic-speech-recognition).
- Especializacion en peticiones bancarias breves del dominio MINDS-14 en-US.
- Integracion con WhisperProcessor y WhisperForConditionalGeneration de la libreria transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling, agentes, vision, audio adicional ni modo de razonamiento.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Transcripcion de peticiones bancarias en ingles: el modelo esta ajustado especificamente sobre el dominio MINDS-14 en-US, por lo que puede transcribir consultas breves de clientes de banca con una tasa de error aproximada del 30,9 % en ese dominio.
- Prototipado de pipelines ASR en entornos con recursos limitados: al tener solo 37,76 millones de parametros, cabe en CPU y en GPUs de gama baja, lo que facilita pruebas rapidas de integracion con transformers.
- Educacion y aprendizaje: sirve como ejemplo practico de fine-tuning de Whisper sobre un dataset pequeno, util en cursos de audio y NLP.
- Clasificacion posterior de intenciones bancarias: las transcripciones pueden alimentar un clasificador de intenciones o un sistema de enrutamiento de llamadas en un entorno controlado.
- Evaluacion de tecnicas de normalizacion de texto: el modelo reporta WER con BasicTextNormalizer y WER ortografico, lo que permite comparar metricas de evaluacion ASR.
- Base para experimentos de ajuste adicional: al ser un checkpoint ligero y con licencia Apache 2.0, puede servir como punto de partida para fine-tuning en otros dominios o idiomas.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| Whisper Tiny tuned on MINDS-14 en-US | MINDS-14 en-US | WER (BasicTextNormalizer) | 0,3093 |
| Whisper Tiny tuned on MINDS-14 en-US | MINDS-14 en-US | WER ortografico | 0,3054 |

Los datos proceden del model-index declarado por el autor. El propio autor advierte que son mediciones de notebook, no un benchmark independiente ni una certificacion, y que describen peticiones bancarias breves en ingles que pueden no transferirse a otros dominios.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en precision completa para 37,76 millones de parametros; el repo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (WhisperProcessor y WhisperForConditionalGeneration), endpoints de Hugging Face; no se documentan otras opciones como vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Tiny tuned on MINDS-14 en-US | 37,76 M | 30 s (Whisper) | WER 0,3093 en MINDS-14 en-US | apache-2.0 | Hugging Face |
| openai/whisper-tiny (base) | 37,76 M | 30 s | no disponible en la informacion | apache-2.0 | Hugging Face |
| openai/whisper-base | no disponible en la informacion | 30 s | no disponible en la informacion | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base del que deriva y a la variante inmediatamente superior de la familia Whisper; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento se realizo con solo 450 ejemplos durante seis epocas, por lo que el modelo puede sobreajustar al dominio bancario de MINDS-14 y no generalizar a otros dominios.
- El WER declarado (0,3093) es elevado y procede de mediciones de notebook, no de un benchmark independiente.
- El autor recomienda verificar las transcripciones contra el audio original antes de confiar en ellas.
- El modelo solo soporta ingles; no se documenta capacidad multilingue.
- El modelo base Whisper Tiny tiene sesgos conocidos de la familia Whisper, aunque no se detallan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el rendimiento limitado y la especializacion estrecha hacen recomendable no usarlo en produccion sin evaluacion adicional.
- No se documentan tipos de cuantizacion ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/yevheniikhapilin/whisper-tiny-minds14-en-us
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
