# Zlovoblachko/even-asr-w2v-bert-2.0-evenki-v2-lr2e-5

## Resumen

Even ASR w2v-BERT 2.0 evenki v2 lr2e-5 es un modelo de reconocimiento automático del habla (ASR) para evenki, publicado por el usuario Zlovoblachko en Hugging Face. Parte del checkpoint w2v-BERT 2.0 preentrenado por Meta y ha sido ajustado en dos fases: primero con datos de habla evenki (modelo de etapa 0) y despues con un ajuste completo sobre el conjunto de datos even v2 con una tasa de aprendizaje de 2e-5. El modelo tiene 605.715.300 parametros y una arquitectura wav2vec2-bert con cabeza CTC.

El modelo es relevante porque aborda una lengua de bajos recursos (evenki, codigo `eve`), donde los sistemas ASR multilingues generales tienen un rendimiento pobre. Se distribuye en safetensors en fp16, es compatible con la libreria `transformers` y con endpoints de inferencia, y utiliza decodificacion CTC voraz sin modelo de lenguaje externo. Su repo ocupa 1,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-bert (transformers `Wav2Vec2BertForCTC`) |
| Parametros totales | 605.715.300 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; no se especifica duracion maxima) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | evenki (`eve`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo se basa en w2v-BERT 2.0, una arquitectura de autoaprendizaje contrastivo para representaciones del habla que combina capas convolucionales de extraccion de caracteristicas con capas transformer. Sobre el encoder se anade una cabeza de clasificacion CTC para transcripcion de audio a texto. El checkpoint se inicializa desde el modelo w2v-BERT 2.0 de Meta y se entrena en dos fases: una primera fase (etapa 0) con habla evenki y una segunda fase de ajuste completo sobre el conjunto de datos even v2 con learning rate 2e-5. El mejor paso registrado es el 2200 y el entrenamiento completo duro 104,2 minutos.

No se detalla en la informacion disponible el numero de tokens de audio empleados, la composicion exacta del dataset, ni si se aplico RLHF o DPO (ambos no son habituales en ASR). La decodificacion es CTC voraz sin modelo de lenguaje, lo que implica que no hay reescorado externo. El autor indica que el modelo se carga en fp16 para inferencia y sugiere cargarlo en `torch.float32` si se quiere continuar el entrenamiento. Los datos de evaluacion se reportan con dos variantes de normalizacion de la etiqueta: `lab` (latina de laboratorio) y `red` (reducida).

## Capacidades

- Reconocimiento automatico del habla para evenki (`eve`) a partir de audio.
- Transcripcion de audio a texto mediante decodificacion CTC voraz.
- Soporte de endpoints de inferencia (`endpoints_compatible`) y de la libreria `transformers`.
- Compatible con `Wav2Vec2BertForCTC` y `Wav2Vec2ForCTC.from_pretrained(...)`.
- No soporta tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- Capacidad multilingue limitada al evenki; no se reportan otros idiomas.
- Sin modo thinking, vision ni audio adicional mas alla de la entrada de voz.

## Casos de uso

- Transcripcion de archivos de audio en evenki para archivos linguisticos y documentacion de lenguas en peligro: el modelo convierte grabaciones en texto con un CER de test del 13,29 % en la variante reducida, adecuado para corpus de investigacion.
- Subtitulado y accesibilidad de materiales en evenki: permite generar transcripciones de videos o grabaciones comunitarias para personas con dificultades auditivas.
- Herramientas de documentacion fieldwork: los linguistas pueden transcribir entrevistas y grabaciones de campo para acelerar la anotacion manual posterior.
- Aplicaciones educativas para aprendizaje de evenki: el modelo puede alimentar ejercicios de dictado o reconocimiento de pronunciacion con retroalimentacion automatica.
- Integracion en pipelines de procesamiento de audio por lotes: al ser compatible con la libreria `transformers` y con endpoints, puede desplegarse en servidores para transcribir colecciones de audio de forma desatendida.
- Prototipos de asistentes de voz en comunidades evenki: aunque el modelo no tiene comprension semantica, sirve como primera etapa (voz a texto) en un pipeline mayor.
- Investigacion comparativa de ASR de bajos recursos: sirve como referencia reproducible para evaluar transferencia desde w2v-BERT 2.0 a lenguas con pocos datos.

## Benchmarks y rendimiento

Los resultados reportados por el autor en la model card son los siguientes (CER y WER en porcentaje; `lab` = etiqueta latina de laboratorio, `red` = etiqueta reducida):

| Conjunto | Metrica | Valor |
|---|---|---|
| dev (n=257) | CER lab | 14,39 |
| dev (n=257) | WER lab | 52,78 |
| dev (n=257) | CER red | 12,81 |
| dev (n=257) | WER red | 48,49 |
| test (n=982) | CER lab | 15,30 |
| test (n=982) | WER lab | 57,15 |
| test (n=982) | CER red | 13,29 |
| test (n=982) | WER red | 52,60 |
| test lab (estimulo repetido) | CER lab | 11,81 |
| test lab (estimulo nuevo) | CER lab | 15,66 |
| hse | CER red | 27,87 |
| hse | WER red | 86,86 |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K (no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 a 1,5 GB para los pesos de 605,7 M de parametros, mas el overhead de activaciones durante la codificacion de audio.
- Cabe en GPUs consumer: si, en cualquier GPU con al menos 2-3 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660 Ti) para inferencia en fp16.
- GPUs recomendadas para mayor throughput: A100, H100 o RTX 4090 si se procesan lotes grandes de audio.
- Opciones de despliegue: `transformers` con `Wav2Vec2BertForCTC` o `Wav2Vec2ForCTC`, y endpoints compatibles. No se indica soporte explicito de vLLM, llama.cpp, Ollama ni TGI (estos no estan documentados para este modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zlovoblachko/even-asr-w2v-bert-2.0-evenki-v2-lr2e-5 | 605,7 M | audio (sin duracion especificada) | evenki (eve) | no disponible | Hugging Face |
| Zlovoblachko/even-asr-w2v-bert-2.0-evenki | no disponible | no disponible | evenki | no disponible | Hugging Face (checkpoint de partida) |
| meta w2v-BERT 2.0 | no disponible | no disponible | multilingue | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento de los modelos comparables para esta ficha; la comparativa se limita a parametros y procedencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar al autor antes de desplegarlo en produccion.
- Riesgo de alucinacion en ASR: la decodificacion CTC voraz sin modelo de lenguaje puede generar transcripciones incorrectas, especialmente en audio ruidoso o con vocabulario fuera del corpus de entrenamiento.
- WER elevado: los valores de WER en test (52,60 en `red` y 57,15 en `lab`) y en hse (86,86 en `red`) indican que la transcripcion a nivel de palabra tiene una calidad limitada; el CER es mas bajo (13,29 en test red), por lo que el modelo es mas fiable a nivel de caracter.
- Rendimiento degradado en el conjunto hse (CER red 27,87), lo que sugiere poca generalizacion a dominios o hablantes fuera de la distribucion de entrenamiento.
- Cobertura limitada a evenki: no se ha evaluado ni documentado su comportamiento en otros idiomas.
- No se documenta la duracion maxima de audio soportada.
- El modelo esta publicado en fp16; para reentrenamiento hay que recargar en float32.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Zlovoblachko/even-asr-w2v-bert-2.0-evenki-v2-lr2e-5
- Checkpoint previo (etapa 0): https://huggingface.co/Zlovoblachko/even-asr-w2v-bert-2.0-evenki
- Codigo de entrenamiento: https://github.com/harlamovads/even_ASR (notebook `notebooks/even_asr_evenki_transfer.ipynb`, commit 0682878)
- Modelo base w2v-BERT 2.0 de Meta: https://huggingface.co/facebook/w2v-bert-2.0
