# rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-multi-speaker-en

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-multi-speaker-en es un ajuste fino (fine-tune) del modelo de sintetizacion de voz Qwen/Qwen3-TTS-12Hz-0.6B-Base, publicado por el usuario rohitdiwane en Hugging Face. Su objetivo es concreto: convertir el modelo base en un sistema TTS multihablante capaz de generar voz en ingles con cinco voces distintas, seleccionables por nombre de hablante (`spk1462`, `spk3752`, `spk6313`, `spk7976` y `spk8297`).

El modelo parte de una arquitectura Qwen3-TTS con tokenizador de voz a 12 Hz y un total de 905.788.672 parametros en los pesos. El ajuste se realizo sobre el subconjunto `dev-clean` de LibriTTS-R, un corpus de habla leida en ingles bajo licencia CC BY 4.0, seleccionando los cinco hablantes con mayor numero de clips (941 clips en total, 897 para entrenamiento y 44 para validacion).

Es relevante porque demuestra un flujo de trabajo reproducible y de bajo coste (entrenado en una unica NVIDIA A10G durante 3 epocas) para adaptar un modelo TTS open source a un conjunto reducido de voces, todo bajo licencia Apache 2.0. No obstante, se trata de un experimento pequeno, sin evaluacion formal mas alla de una escucha subjetiva, y con un dataset muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (text-to-speech con tokenizador de voz a 12 Hz); detalles internos no disponibles |
| Parametros totales | 905.788.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2.5 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-Base |
| Pipeline | text-to-speech |
| Hablantes | 5 (`spk1462`, `spk3752`, `spk6313`, `spk7976`, `spk8297`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-TTS base, un sistema de sintesis de voz que convierte texto en codigos de audio mediante un tokenizador de voz a 12 Hz. El ajuste fino se aplico unicamente al modulo "talker" (el componente generador de voz), manteniendo congelados los embeddings de texto. Los detalles completos de la arquitectura del modelo base no estan disponibles en la informacion proporcionada.

El entrenamiento se realizo sobre 941 clips de LibriTTS-R `dev-clean` (ingles, CC BY 4.0), repartidos en 897 para entrenamiento y 44 para validacion, con 5 hablantes seleccionados por numero de clips. Se descartaron clips de menos de 1 s o mas de 20 s. Cada embedding de voz se inicializo como la media de hasta 10 clips del hablante. La configuracion fue: 3 epocas, batch size 2 con acumulacion de gradiente 8, learning rate 1e-5 con warmup y cosine decay, optimizador AdamW con weight decay 0.01, sobre una NVIDIA A10G. El checkpoint publicado corresponde a la epoca 2 (numerada desde 0). Las perdidas de entrenamiento y validacion (2.466/2.346 en epoca 0; 2.004/2.389 en epoca 1) muestran un ligero sobreajuste en la epoca 1; los valores de la epoca 2 no estan disponibles.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles con cinco voces distintas seleccionables por nombre de hablante.
- Generacion de audio a partir de texto mediante la API `generate_custom_voice` de `qwen-tts`.
- Seleccion de hablante por identificador explicito (`spk1462`, `spk3752`, `spk6313`, `spk7976`, `spk8297`).
- No se documentan capacidades de tool calling, agentes, razonamiento ni vision (es un modelo TTS puro).
- No se documenta soporte multilingue: solo ingles entrenado.

## Casos de uso

- Audiolibros y narracion: el modelo permite alternar entre cinco voces para narrar dialogos o secciones con distintos narradores, usando el parametro `speaker` en cada llamada.
- Prototipado de asistentes de voz en ingles: integracion en pipelines de generacion de voz para pruebas de concepto con voces distintas sin necesidad de entrenar desde cero.
- Generacion de avisos y locuciones automatizadas: produccion de clips de audio cortos (la API recibe una frase de texto) para sistemas de notificacion o menus telefonicos.
- Investigacion en TTS: base reproducible para estudiar tecnicas de adaptacion de hablantes con datasets pequenos (menos de 1000 clips) y bajo coste computacional.
- Evaluacion de tecnicas de fine-tuning de bajo presupuesto: el modelo sirve como referencia de un flujo completo (preparacion, entrenamiento en A10G, validacion) documentado paso a paso.
- Generacion de muestras para comparativas subjetivas: util para evaluar la calidad percibida de voces clonadas o adaptadas frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las voces se evaluaron por escucha subjetiva ("sounded good") y que no se realizo ninguna evaluacion formal.

Unicos datos cuantitativos disponibles (perdidas de entrenamiento/validacion):

| Epoca | Train loss | Validation loss |
|---|---|---|
| 0 | 2.466 | 2.346 |
| 1 | 2.004 | 2.389 |
| 2 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 905 M de parametros en bfloat16 el peso ronda los 1,8 GB, por lo que cabria en GPUs consumer con 4-8 GB de VRAM (estimacion, no confirmada en la informacion).
- GPU recomendadas: el autor entreno en una NVIDIA A10G; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: previsiblemente si (estimacion basada en el tamano de pesos), pero no esta confirmado en la informacion.
- Opciones de despliegue: el autor documenta `qwen-tts` (paquete Python) con `Qwen3TTSModel.from_pretrained(..., device_map="cuda:0", dtype=torch.bfloat16)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. Como referencia estructural, el modelo se compara con su base:

| Modelo | Parametros | Idiomas | Hablantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base-multi-speaker-en (este) | 905.788.672 | ingles | 5 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeno: como maximo 200 clips por hablante (941 clips en total), lo que limita la generalizacion de las voces.
- Solo entrenado en ingles; no hay soporte multilingue.
- Textos largos o inusuales no han sido probados, segun el propio autor.
- Sin evaluacion formal: la calidad se valido unicamente por escucha subjetiva; no hay metricas objetivas (MOS, WER, etc.).
- Ligero sobreajuste observado entre epoca 0 y epoca 1 (la perdida de validacion sube de 2.346 a 2.389 mientras la de entrenamiento baja de 2.466 a 2.004).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento (LibriTTS-R, CC BY 4.0) impone atribucion; conviene revisar los terminos del corpus.
- Riesgo de artefactos o alucinaciones de audio en textos fuera de distribucion no documentado; el autor no reporta analisis de sesgos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: modelo de uso muy limitado y sin comunidad que lo valide.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-multi-speaker-en
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset LibriTTS-R: https://www.openslr.org/141/
- Muestras de audio del repositorio: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-multi-en/resolve/main/samples/
