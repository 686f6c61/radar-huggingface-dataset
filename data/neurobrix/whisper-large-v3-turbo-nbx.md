# Neurobrix/whisper-large-v3-turbo-nbx

## Resumen

Whisper large-v3-turbo-nbx es un ajuste fino (*finetune*) del modelo de reconocimiento automático del habla (ASR) `openai/whisper-large-v3-turbo`, publicado por Neurobrix bajo el identificador `Neurobrix/whisper-large-v3-turbo-nbx`. La pieza diferencial no es tanto el modelo base como el *stack* de ejecución: el repositorio se distribuye con la librería propietaria `neurobrix` y los tags `nbx` y `triton`, lo que indica kernels optimizados para inferencia local en GPU (Triton) frente al despliegue estándar de Whisper.

El modelo resuelve transcripción de audio a texto y traducción de voz, con el pipeline `automatic-speech-recognition` de Hugging Face. Hereda la arquitectura encoder-decoder Transformer de la familia Whisper large-v3-turbo, pero sin datos publicados en esta ficha sobre el proceso de ajuste, el número de tokens o la composición del dataset utilizado por Neurobrix.

Es relevante ahora porque propone una vía de inferencia local acelerada con Triton para un modelo de 1,8 GB de pesos, en una licencia MIT, y con acceso restringido (*gated*) en Hugging Face: el usuario debe aceptar las condiciones del repositorio antes de descargarlo. Con 688 descargas y 1 *like* a fecha de diciembre de 2026, el repositorio es reciente (creado el 13 de noviembre de 2026) y de adopción todavía baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer (heredada de openai/whisper-large-v3-turbo); no se detalla si el finetune modifica la arquitectura |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo pesa 1,8 GB; no se especifican formatos) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo usa la libreria `neurobrix`; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder Transformer de la familia Whisper en el que el decoder se reduce respecto a large-v3 para acelerar la decodificacion a costa de una ligera perdida de calidad. Sobre esa base, Neurobrix publica un *finetune* (tag `base_model:finetune:openai/whisper-large-v3-turbo`) que se distribuye con su propia libreria (`neurobrix`) y kernels Triton, orientados a inferencia local.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas del ajuste. Tampoco se detalla si el finetune afecta a la tokenizacion, al vocabulario o a la ventana de 30 segundos tipica de Whisper. El unico dato tecnico diferencial verificable es la dependencia de Triton y de la libreria `neurobrix` para ejecutar los pesos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun el pipeline declarado `automatic-speech-recognition`.
- Traduccion de voz: capacidad heredada del modelo base, no verificada en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio no esta cumplimentado; Whisper large-v3-turbo es multilingue, pero no se detalla el alcance del finetune).
- Capacidades especiales (modo *thinking*, vision, audio adicional): no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo procesa audio y devuelve texto; su tamano de repo (1,8 GB) permite ejecutarlo en una estacion de trabajo con GPU consumer, sin depender de una API externa.
- Subtitulado de video y podcasts: al ser un modelo ASR con pipeline estandar de Hugging Face, se puede integrar en un pipeline de generacion de subtitulos por lotes, con la ventaja de la licencia MIT para uso comercial.
- Dictado y entrada de voz en aplicaciones de escritorio: la orientacion a *local inference* (via la libreria `neurobrix` y Triton) lo hace adecuado para aplicaciones que requieren transcripcion sin envio de audio a la nube, por motivos de privacidad.
- Preprocesado de datos de audio para entrenamiento de otros modelos: transcripcion masiva de corpus de audio para generar datasets etiquetados, aprovechando la inferencia local y la ausencia de coste por token.
- Accesibilidad: generacion de transcripciones en tiempo real o diferido para contenido audiovisual, con la posibilidad de desplegar en hardware propio.
- Analisis de llamadas de atencion al cliente: transcripcion de grabaciones para posterior busqueda y analisis de calidad, desplegando el modelo en un servidor con GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del tamano del repo (1,8 GB de pesos), se necesitaria al menos esa cantidad de VRAM mas el *overhead* de activaciones y del runtime de Triton; no se confirman cifras exactas.
- GPU recomendadas: no disponible. El tag `triton` sugiere GPUs NVIDIA, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: la libreria indicada es `neurobrix`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI. El pipeline de Hugging Face es `automatic-speech-recognition`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/whisper-large-v3-turbo-nbx | no disponible (repo 1,8 GB) | no disponible | MIT | Hugging Face, acceso restringido (gated) |
| openai/whisper-large-v3-turbo (modelo base) | no disponible en esta ficha | no disponible | MIT | Hugging Face, publico |
| openai/whisper-large-v3 | no disponible en esta ficha | no disponible | MIT | Hugging Face, publico |

Los datos de parametros y contexto de los modelos comparados no estan disponibles en la informacion proporcionada; la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es *gated*; es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Dependencia de la libreria propietaria `neurobrix`: aunque la licencia declarada es MIT, la ejecucion practica requiere el runtime de Neurobrix con soporte Triton, lo que puede limitar la portabilidad a otros *frameworks*.
- Idiomas no documentados: el campo de idiomas no esta cumplimentado, por lo que no se puede garantizar el rendimiento multilingue del finetune sin evaluacion propia.
- Sin benchmarks ni datos de entrenamiento: no hay evidencia publicada de la calidad del ajuste frente al modelo base; se recomienda evaluar con un conjunto propio antes de usar en produccion.
- Riesgo de alucinacion: inherente a la familia Whisper en segmentos de silencio, ruido o audio de baja calidad; no se aportan datos especificos del finetune.
- Redaccion del modelo: no se detalla el proceso de ajuste ni los datos utilizados, lo que impide auditar sesgos o posible contaminacion del dataset.
- Adopcion baja (688 descargas, 1 *like*): el *ecosistema* de soporte, documentacion y casos de uso verificados es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/whisper-large-v3-turbo-nbx
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
