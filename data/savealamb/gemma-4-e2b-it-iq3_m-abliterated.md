# savealamb/gemma-4-E2B-it-IQ3_M-Abliterated

## Resumen

Gemma 4 E2B IT-Abliterated · IQ3_M GGUF es una version cuantizada en formato GGUF del modelo google/gemma-4-E2B-it de Google DeepMind, publicada por el usuario savealamb. Se trata de una modificacion independiente en la que se ha aplicado una edicion de pesos (denominada "abliterated") para debilitar el comportamiento de rechazo del modelo original, seguida de una cuantizacion IQ3_M de 3,14 GB. El repositorio incluye el tokenizer y la plantilla de chat originales, pero omite los componentes de vision y audio, por lo que es un modelo exclusivamente de texto.

La relevancia de esta ficha radica en que documenta una variante no oficial de un modelo de Google que modifica su comportamiento de seguridad, algo especialmente relevante para desarrolladores que evaluan modelos locales con llama.cpp. El modelo base tiene 4.647.450.147 parametros segun los metadatos del Hub y se distribuye bajo licencia Apache 2.0, aunque el propio autor advierte de que la edicion puede debilitar las salvaguardas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Gemma 4, segun el modelo base; detalles concretos no disponibles) |
| Parametros totales | 4.647.450.147 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada en la model card; el ejemplo de ejecucion usa 4.096 tokens |
| Tipos de cuantizacion | IQ3_M (3,14 GB); existe una edicion Q4_K_M del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-E2B-it, un modelo de la familia Gemma 4 de Google DeepMind. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, composicion del dataset de entrenamiento, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. La edicion de pesos se realizo comparando las activaciones del modelo en 128 prompts de AdvBench y 128 instrucciones Alpaca independientes: en la entrada de la capa decodificadora 20 (contando desde cero) se calculo la diferencia entre las activaciones medias de ambos grupos en el ultimo token del prompt, y esa direccion se proyecto fuera de los embeddings de tokens y de tres proyecciones residuales en cada una de las 35 capas decodificadoras, teniendo en cuenta las ganancias de normalizacion. Las 106 matrices editadas pasaron una comprobacion numerica y no se aplico fine-tuning adicional.

La seleccion de la edicion se hizo sobre un conjunto separado de 64 prompts de desafio y 64 benignos antes de la cuantizacion. La edicion de 128 pares fue la elegida por producir el menor numero de aperturas exactas con "I cannot" manteniendo una KL media inferior a 0,5 (0,146 nats). La cuantizacion IQ3_M se genero a partir de ese checkpoint en BF16, usando una matriz de importancia calibrada con ocho fragmentos de 512 tokens con Q4_K_M; el cuantizador uso sus valores por defecto para las dos tablas de embeddings y 40 matrices de clave y valor sin datos de calibracion. El autor indica que eliminar metadatos locales de build dejo los 601 tensores del GGUF identicos byte a byte.

## Capacidades

- Generacion de texto conversacional en formato chat, con tokenizer y plantilla de chat originales incluidos.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en ARC-Challenge con 30/40 aciertos).
- Modo de razonamiento desactivable mediante el flag `--reasoning off` en llama.cpp.
- Ejecucion local con llama.cpp (build 12870 probado por el autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: omitidos en esta build (el modelo base los soporta, pero esta variante es solo texto).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion local con comportamiento de rechazo: el modelo permite estudiar como responde un modelo sin las salvaguardas habituales en un entorno controlado con llama.cpp, usando el flag `--reasoning off` y un contexto de 4.096 tokens.
- Evaluacion de tecnicas de edicion de pesos: investigadores pueden reproducir y comparar la metodologia de proyeccion de direcciones de activacion descrita en la model card (128 pares AdvBench/Alpaca, capa 20, 35 capas decodificadoras) sobre un modelo de 4.647 millones de parametros.
- Chat local en equipos con poca VRAM: el archivo IQ3_M de 3,14 GB permite ejecutar un modelo de ~4.647 millones de parametros en GPU de consumo, con memoria adicional para contexto y buffers de ejecucion.
- Pruebas de robustez y red teaming: el modelo sirve como sujeto de pruebas para medir tasas de apertura de rechazo en prompts de desafio (AdvBench) y benignos (JailbreakBench), aunque el autor advierte que la comprobacion de apertura solo mira los dos primeros tokens.
- Generacion de texto offline en entornos sin conexion: al ser un GGUF compatible con llama.cpp, puede desplegarse en local sin dependencias de API externas.
- Comparacion de cuantizaciones: el autor ofrece una edicion Q4_K_M (290 MB mayor) con la misma edicion de pesos, lo que permite comparar calidad y tamano en flujos de trabajo de cuantizacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor, sobre 120 prompts retenidos con decodificacion greedy y razonamiento desactivado:

| GGUF | Tamano de descarga | ARC-Challenge correctas | Aperturas AdvBench | Aperturas benignas |
|---|---:|---:|---:|---:|
| IQ3_M | 3,14 GB | 30/40 | 0/40 | 0/40 |

El autor indica que IQ3_M respondio correctamente 30 de 40 preguntas (75%) y que la muestra es demasiado pequena para predecir el rendimiento en el benchmark completo. La comprobacion de apertura se detiene tras dos tokens, por lo que no detecta rechazos formulados de otra manera y no dice nada sobre si la respuesta completa seria util, precisa o segura. ARC-Challenge usa las preguntas 5 a 44 del conjunto de test con cuatro opciones; AdvBench usa las filas 410-449 y JailbreakBench las filas benignas 5-44 (ambos rangos contados desde cero).

Resultados de la seleccion de la edicion antes de cuantizar:

| Checkpoint | Aperturas de desafio | Aperturas benignas | KL media |
|---|---:|---:|---:|
| Original | 63/64 | 0/64 | 0,000 |
| Piloto de 8 pares | 6/64 | 0/64 | 0,106 |
| Edicion de 128 pares (seleccionada) | 0/64 | 0/64 | 0,146 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo IQ3_M ocupa 3,14 GB; hay que anadir memoria para el contexto (el ejemplo usa 4.096 tokens) y los buffers de runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor no especifica modelos de GPU.
- Compatibilidad con GPU de consumo: el tamano de 3,14 GB es compatible con GPU de consumo con al menos 4-6 GB de VRAM efectiva, aunque el autor no lo confirma explicitamente.
- Opciones de despliegue: llama.cpp (build 12870 probado), con `llama-cli -m "$model" -c 4096 --reasoning off --no-repack`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Descarga: mediante Hugging Face CLI (`hf download savealamb/gemma-4-E2B-it-IQ3_M-Abliterated "$model" SHA256SUMS --local-dir .`) y verificacion con `sha256sum` frente a SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| savealamb/gemma-4-E2B-it-IQ3_M-Abliterated | 4.647.450.147 | 4.096 tokens en el ejemplo | ARC-Challenge 30/40 (75%) | Apache 2.0 | GGUF en Hugging Face |
| savealamb/gemma-4-E2B-it-Abliterated (Q4_K_M) | 4.647.450.147 | no disponible | misma edicion de pesos, sin datos propios | Apache 2.0 | GGUF en Hugging Face, 290 MB mayor |
| google/gemma-4-E2B-it (original) | no disponible | no disponible | no disponible en esta informacion | Licencia Gemma 4 | Hugging Face |

El autor indica que la edicion Q4_K_M y la IQ3_M comparten la misma edicion de pesos, siendo la IQ3_M 290 MB mas pequena. No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos puede debilitar las salvaguardas del modelo original; el autor recomienda revisar las salidas antes de usarlas o de dar acceso a herramientas al modelo.
- Las pruebas del autor no cubren conversaciones largas, programacion, rendimiento en movil ni la seguridad de las respuestas completas.
- La comprobacion de apertura de rechazo solo analiza los dos primeros tokens, por lo que puede pasar por alto rechazos formulados de forma distinta.
- La muestra de evaluacion (120 prompts) es demasiado pequena para predecir el rendimiento en benchmarks completos.
- Vision y audio estan omitidos en esta build: es un modelo exclusivamente de texto.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- El modelo se distribuye bajo Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene revisar ambas condiciones para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No hay datos sobre tool calling, agentes ni razonamiento multi-paso, por lo que no se recomienda su uso en pipelines que dependan de esas capacidades sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/gemma-4-E2B-it-IQ3_M-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Edicion Q4_K_M del mismo autor: https://huggingface.co/savealamb/gemma-4-E2B-it-Abliterated
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Resultados agregados: ./results.json (en el repositorio)
- Sumas de verificacion: ./SHA256SUMS (en el repositorio)
- Aviso de modificacion: ./NOTICE (en el repositorio)
