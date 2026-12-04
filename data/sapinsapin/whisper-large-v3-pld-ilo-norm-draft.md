# sapinsapin/whisper-large-v3-pld-ilo-norm-draft

## Resumen

`sapinsapin/whisper-large-v3-pld-ilo-norm-draft` es un modelo borrador (assistant o draft model) disenado especificamente para decodificacion especulativa sobre el modelo objetivo `sapinsapin/whisper-large-v3-pld-ilo-norm`, un sistema de reconocimiento automatico del habla (ASR) afinado para ilocano. Lo publica el usuario sapinsapin bajo licencia MIT y su proposito es acelerar la inferencia del modelo grande sin degradar de forma apreciable la calidad de la transcripcion. La relevancia practica esta en que la decodificacion especulativa permite reducir la latencia de un ASR grande reutilizando un decodificador pequeno que propone tokens candidatos, validados despues por el modelo objetivo.

El modelo combina el codificador completo de 32 capas de Whisper large-v3 (copiado sin cambios y congelado, en bf16) con un decodificador de solo 2 capas inicializado desde `distil-whisper/distil-large-v3` y entrenado sobre ilocano con entropia cruzada mas destilacion del decodificador objetivo. Al compartir el codificador del modelo objetivo, el borrador puede leer directamente la salida del codificador del objetivo y evitar una segunda pasada de codificacion, lo que abarata el coste del asistente.

El conjunto suma 756.405.760 parametros (unos 1,8 GB de repositorio) y, ademas de servir como asistente, es un `WhisperForConditionalGeneration` completo que puede usarse de forma autonoma como modelo ASR pequeno, con la precision reportada por el autor. Su ambito es acotado: un unico idioma (ilocano) y un unico modelo objetivo con revision fija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder estilo Whisper; borrador con codificador large-v3 de 32 capas congelado y decodificador de 2 capas |
| Parametros totales | 756.405.760 (119 M en el decodificador entrenable) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de hasta 30 s segun las pruebas del autor) |
| Tipos de cuantizacion | no disponible (el autor reporta ejecucion en fp16 y fp32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | ilocano (codigo `ilo`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de Whisper: un codificador que procesa espectrogramas de audio de hasta 30 segundos y un decodificador autorregresivo que genera tokens de transcripcion. En este borrador, el codificador es el del modelo objetivo `whisper-large-v3-pld-ilo-norm` (32 capas, copiado sin modificar y congelado, almacenado en bf16), mientras que el decodificador tiene solo 2 capas y se inicializa desde el decodificador de `distil-whisper/distil-large-v3`. El decodificador se entrena con una combinacion al 50 % de entropia cruzada y destilacion desde el decodificador del modelo objetivo, con temperatura 2. Al compartir el codificador, el borrador puede consumir directamente la salida del codificador del objetivo, eliminando una segunda pasada de codificacion.

El entrenamiento uso 17.608 clips del split de entrenamiento de PLD en ilocano, con 1.972 pasos de 16 clips (aproximadamente 47 minutos en una GPU), optimizador AdamW de 8 bits, tasa de aprendizaje 1e-4 con decaimiento lineal y SpecAugment ligero. Solo se entrenaron los 119 M pesos del decodificador. El checkpoint se selecciono por WER de desarrollo entre la ejecucion final y un barrido de 4 ejecuciones. El autor documenta que el modelo objetivo se afino con el token de idioma `tagalog` para ilocano, y que debe usarse el mismo token al pasar el borrador como asistente.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ilocano, en modo greedy y para clips de hasta 30 segundos sin marcas de tiempo.
- Funcion como modelo borrador (assistant) para decodificacion especulativa junto al objetivo `sapinsapin/whisper-large-v3-pld-ilo-norm` (revision `00f3c48`).
- Funcion autonoma como modelo ASR pequeno, ya que el fichero es un `WhisperForConditionalGeneration` completo.
- Integracion con el parametro `assistant_model` de `generate` en transformers, o mediante un bucle especulativo greedy directo.
- Soporte de la forma decoder-only (`WhisperForCausalLM`) que reutiliza la salida del codificador del objetivo, que es la variante recomendada por el autor.
- No se documentan capacidades de vision, audio mas alla de ASR, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de audio en ilocano con baja latencia: usar el modelo objetivo con este borrador como asistente reduce el tiempo de decodificacion entre 1,58x y 1,98x segun el metodo, manteniendo la salida casi identica (398/400 y 399/400 clips identicos con `generate(assistant_model=...)`).
- Servicio de subtitulado o transcripcion por lotes en ilocano: al abaratar la decodificacion, el coste por hora de audio disminuye y se puede procesar mayor volumen con la misma GPU.
- Despliegue en hardware modesto: el autor reporta que objetivo mas borrador ocuparon 3,43 GiB de memoria GPU en fp16, lo que permite ejecutar la pareja en GPUs de consumo con suficiente VRAM.
- Transcripcion autonoma ligera: el borrador, usado solo, ofrece un WER de 23,72 en test y 21,01 en dev, util como modelo pequeno cuando no se dispone del objetivo.
- Evaluacion e investigacion en decodificacion especulativa para ASR: sirve como caso reproducible de asistente decoder-only que reutiliza el codificador del objetivo, con tasas de aceptacion de tokens del 69-85 % documentadas.
- Prototipado de pipelines ASR en transformers: la integracion con `generate(assistant_model=...)` permite anadir aceleracion a un pipeline existente con cambios minimos de codigo.

## Benchmarks y rendimiento

Resultados de WER / CER agrupados tras la normalizacion de texto del proyecto, decodificacion greedy. Dev son 400 clips no usados en entrenamiento; test son 1.422 clips leidos una vez.

| Split | Este borrador (WER / CER) | Objetivo (WER / CER) |
|---|---|---|
| dev | 21,01 / 5,75 | 18,97 / 5,80 |
| test | 23,72 / 6,56 | 20,23 / 5,27 |

El objetivo se evaluo con pesos en fp32.

Rendimiento como asistente del objetivo (NVIDIA GB10, fp16, batch 1, 395 clips cronometrados):

| Metodo | Clips | Salida identica al objetivo solo | Aceleracion extremo a extremo |
|---|---|---|---|
| `generate(assistant_model=...)`, ajustes por defecto | dev | 398 / 400 | 1,61x |
| mismo metodo | 400 clips de test | 399 / 400 | 1,58x |
| bucle especulativo greedy directo, 8 tokens por ronda | dev | ver nota | 1,98x |
| mismo metodo | 400 clips de test | ver nota | 1,93x |

Notas del autor: los tokens del borrador se aceptaron entre el 69 % y el 85 % del tiempo en el bucle directo. En fp16 un empate cercano cambia en 0-3 clips de cada 400, con WER sin cambios a 0,1 puntos; para salida bit a bit identica debe usarse fp32. Son mediciones de una sola GPU, batch 1, en transformers 5.0, y no dicen nada sobre otros stacks de servicio.

## Requisitos de hardware

- VRAM estimada: el autor reporta 3,43 GiB para objetivo mas borrador en fp16. El borrador por si solo, con 756 M parametros, ocupa aproximadamente 1,5 GB en fp16.
- GPU recomendadas: el autor probo en una NVIDIA GB10; cualquier GPU con al menos unos 4 GB de VRAM libre puede alojar la pareja objetivo-borrador en fp16.
- Cabe en GPU de consumo: si, con margen amplio en fp16 para la pareja completa segun la medicion del autor.
- Opciones de despliegue: transformers (version 5.0 en las pruebas), con `generate(assistant_model=...)` o bucle especulativo manual. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: aceleracion de 1,58x-1,61x con `generate(assistant_model=...)` y 1,93x-1,98x con bucle especulativo directo, en batch 1 sobre NVIDIA GB10 y fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sapinsapin/whisper-large-v3-pld-ilo-norm-draft | 756 M (119 M entrenables) | audio de hasta 30 s (no confirmado en ficha) | Borrador para decodificacion especulativa, ilocano | MIT | Hugging Face |
| sapinsapin/whisper-large-v3-pld-ilo-norm (objetivo) | no disponible | no disponible | ASR afinado para ilocano | no disponible | Hugging Face |
| distil-whisper/distil-large-v3 | no disponible | no disponible | ASR destilado de Whisper large-v3 | no disponible | Hugging Face |

El borrador se distingue de los otros dos por su funcion: no es un ASR de proposito general, sino un asistente acoplado a una revision concreta del objetivo. La comparacion de rendimiento entre ellos no es directa porque el borrador no compite en precision con el objetivo, sino en velocidad como asistente. No se dispone de datos de otros borradores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se probo decodificacion greedy de clips individuales de hasta 30 segundos y sin marcas de tiempo.
- Entrenado con habla leida de un unico dataset (PLD ilocano); la precision sobre otro tipo de audio no esta medida.
- Un borrador solo encaja con la revision exacta del objetivo indicada (`00f3c48`), porque su codificador es el de ese modelo.
- En fp16 puede cambiar un empate cercano en 0-3 clips de cada 400; para salida bit a bit identica hay que usar fp32.
- La forma recomendada es decoder-only (`WhisperForCausalLM`); pasar el borrador como asistente encoder-decoder completo resulto mas lento e inexacto en las pruebas del autor.
- Debe usarse el token de idioma `tagalog` para ilocano, igual que en el objetivo.
- Las mediciones de velocidad son de una sola GPU, batch 1 y transformers 5.0; no son extrapolables a otros stacks de servicio.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los modelos base (`distil-whisper/distil-large-v3` y el objetivo) antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sapinsapin/whisper-large-v3-pld-ilo-norm-draft
- Modelo objetivo: https://huggingface.co/sapinsapin/whisper-large-v3-pld-ilo-norm
- Modelo base del decodificador: https://huggingface.co/distil-whisper/distil-large-v3
- Dataset: https://huggingface.co/datasets/sapinsapin/pld
