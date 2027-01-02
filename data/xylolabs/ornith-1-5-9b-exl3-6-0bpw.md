# Xylolabs/Ornith-1.5-9B-EXL3-6.0bpw

## Resumen

Ornith-1.5-9B-EXL3-6.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 6,0 bits por peso (bpw) del modelo ornith-ai/Ornith-1.5-9B, realizada por Xylolabs Inc. El checkpoint original procede de la arquitectura qwen3_5 (etiqueta declarada en el Hub) y se distribuye empaquetado en dos ficheros safetensors con 8,69 GB en disco, con las capas consideradas aptas para vision cuantizadas a 6 bpw.

El objetivo de esta version es ofrecer una degradacion minima respecto a BF16 (KL media de 0,00356 y 97,79 % de acuerdo top-1 en las ventanas evaluadas por el autor) reduciendo el peso del modelo a una fraccion del original, de modo que pueda ejecutarse en GPU de consumo y en servidores con VRAM limitada mediante ExLlamaV3 y TabbyAPI. La licencia declarada es MIT, con terminos base Apache-2.0 segun los ficheros LICENSE y LICENSE.base del repositorio.

Su relevancia practica reside en la combinacion de cuantizacion de 6 bits con soporte de capas de vision: pocos checkpoints cuantizados mantienen el modulo multimodal, y esta version lo hace dentro de un formato tipicamente orientado a inferencia de texto de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia qwen3_5 (segun etiqueta del Hub); tipo exacto de bloque no disponible |
| Parametros totales | 4.344.958.336 (metadatos del Hub) frente a los 9B nominales del nombre; discrepancia no aclarada por el autor |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 6,0 bpw; capas de vision elegibles a 6 bpw |
| Idiomas soportados | No disponible |
| Licencia | MIT, con terminos base Apache-2.0 (LICENSE, LICENSE.base, NOTICE) |
| Formato de pesos | safetensors (exllamav3), dos shards: model-00001-of-00002.safetensors, model-00002-of-00002.safetensors |

Otros datos del repositorio:

| Dato | Valor |
|---|---|
| Tamano del repositorio | 8,7 GB (8,690163 GB segun la tabla de precision) |
| Libreria | exllamav3 |
| Pipeline | text-generation |
| Modelo base | ornith-ai/Ornith-1.5-9B (revision 489cb97981) |
| Fecha de creacion | 2027-01-01 |
| Ultima actualizacion | 2027-01-01 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo base ornith-ai/Ornith-1.5-9B: no se indican numero de tokens, composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineamiento. La unica referencia estructural es la etiqueta qwen3_5 asociada al modelo en el Hub, que sugiere una arquitectura de tipo transformer dentro de la familia Qwen 3.5, sin detalle de atencion, normalizacion ni capas.

Respecto al proceso de cuantizacion, el autor indica que las capas de vision elegibles se han cuantizado a 6 bpw. La evaluacion se realizo con ExLlamaV3 1.7.5 sobre NVIDIA H200 con 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, midiendo divergencia KL y acuerdo top-1 frente a BF16. Los resultados publicados son: KL 0,004012277 en WikiText-2, 0,004149415 en chat, 0,002521239 en held-out, KL media 0,003560977 y acuerdo top-1 medio de 97,7922 %. No se detalla el algoritmo de calibracion ni el metodo de asignacion de bits por capa.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (pipeline text-generation, etiqueta conversational).
- Hereda teoricamente las capacidades del base qwen3_5 en razonamiento, codigo y matematicas, pero no hay documentacion del autor que las acredite: tratar como no verificado.
- Soporte de vision: la model card menciona explicitamente "eligible vision layers" cuantizadas a 6 bpw, lo que implica presencia de capas multimodales en el modelo, aunque no se documenta el tipo de entrada ni de resolucion.
- Tool calling y function calling: no disponible.
- Uso como agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declara lista de idiomas).
- Modo de razonamiento extendido o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia conversacional de baja latencia en GPU de consumo: el checkpoint ocupa 8,69 GB en disco y se sirve con ExLlamaV3/TabbyAPI; encaja en tarjetas de 12-16 GB de VRAM con margen para cache KV, permitiendo un asistente de chat local sin depender de API externa.
- Evaluacion comparativa de cuantizaciones: al publicar KL y acuerdo top-1 frente a BF16, el repositorio sirve como referencia para medir la perdida de calidad de EXL3 a 6 bpw frente a otras cuantizaciones del mismo modelo base antes de fijar una configuracion de produccion.
- Despliegue multimodal con cuantizacion: al conservar capas de vision cuantizadas a 6 bpw, es un candidato para tareas de descripcion de imagenes o extraccion de informacion de documentos escaneados en entornos con VRAM ajustada; requiere validar la calidad visual al no haber metricas especificas de vision publicadas.
- Backend de servidor con API compatible OpenAI: mediante TabbyAPI se puede exponer el modelo con un endpoint HTTP para integrarlo en aplicaciones existentes que ya consumen esa interfaz, sin reescribir clientes.
- Prototipado de pipelines RAG: con pesos en safetensors y ejecucion en exllamav3, se puede integrar como generador final de un sistema de recuperacion en una unica GPU, aunque la longitud de contexto debe confirmarse antes de dimensionar el chunking.
- Banco de pruebas de cuantizacion para el equipo: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para reproducir y comparar curvas KL por tamano de peso en futuras cuantizaciones del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad es la tabla de fidelidad de cuantizacion frente a BF16, medida con ExLlamaV3 1.7.5 en NVIDIA H200:

| Cuantizacion | Ficheros | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 6.0 bpw | model-00001-of-00002.safetensors, model-00002-of-00002.safetensors | 8,690163 GB | 0,004012277 | 0,004149415 | 0,002521239 | 0,003560977 | 97,7922 % |

Las metricas se obtuvieron sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out. En la informacion disponible no hay filas de otros niveles de cuantizacion para comparar en la misma tabla, aunque se enlaza el CSV accuracy-by-size.csv con el resto de medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 8,69 GB, de modo que el minimo practico ronda los 10-11 GB contando cache KV y buffers de ejecucion para contextos moderados; con contextos largos la cache KV puede incrementar la demanda de forma notable (longitud de contexto no documentada).
- GPU recomendadas: NVIDIA H200 es la plataforma usada por el autor para medir precision; para servicio, tarjetas de 24 GB o mas (RTX 4090, L4, A10G, A100 40 GB, H100) ofrecen margen holgado.
- Compatibilidad con GPU de consumo: cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 4080 (16 GB); en tarjetas de 12 GB (RTX 4070 Ti, RTX 3060 12 GB) el encaje es ajustado y dependera de la longitud de contexto configurada.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI son las rutas documentadas por el autor; al ser un formato EXL3 no es directamente cargable en llama.cpp, Ollama ni vLLM sin reconvertir desde el modelo base en BF16.
- Latencia y throughput: no disponibles; no se publican tiempos por token ni cifras de tokens por segundo, solo la plataforma (H200) empleada en las pruebas de precision.
- Instalacion recomendada por el autor: descargar con `hf download Xylolabs/Ornith-1.5-9B-EXL3-6.0bpw --local-dir models/Ornith-1.5-9B-EXL3-6.0bpw` dentro del directorio models de TabbyAPI y arrancar con `./start.sh --model-name Ornith-1.5-9B-EXL3-6.0bpw`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-EXL3-6.0bpw | 4.344.958.336 (metadatos Hub); 9B nominales | No disponible | EXL3 6,0 bpw, safetensors, 8,69 GB | MIT con terminos base Apache-2.0 | Este checkpoint; KL media 0,00356 y top-1 97,79 % frente a BF16 |
| ornith-ai/Ornith-1.5-9B | 9B nominales | No disponible | Pesos originales del base | No disponible en esta ficha | Modelo de referencia en BF16; necesario para reconvertir a otros formatos |
| Alternativas GGUF del mismo base | No disponible | No disponible | GGUF | No disponible | No se dispone de informacion sobre versiones GGUF concretas |

No hay datos disponibles de otros modelos comparables en la informacion proporcionada, por lo que no se puede construir una comparativa de rendimiento frente a alternativas de tamano similar.

## Limitaciones y advertencias

- Solo funciona con ExLlamaV3 (exllamav3 1.7.5 o compatible); no es utilizable en llama.cpp, Ollama, TGI ni vLLM sin partir del modelo base.
- Discrepancia de tamano sin aclarar: el nombre indica 9B, pero los metadatos del Hub informan de 4.344.958.336 parametros. Conviene verificar la arquitectura real antes de dimensionar despliegues.
- Metricas de fidelidad de cuantizacion obtenidas en una sola plataforma (NVIDIA H200); el comportamiento en GPUs de consumo puede diferir ligeramente.
- No se publican datos de sesgo, alucinacion, contexto maximo ni idiomas soportados: la evaluacion de calidad en tareas reales debe hacerse por cuenta propia.
- La conservacion de capas de vision a 6 bpw no va acompanada de metricas especificas de tareas visuales; su calidad real en multimodalidad no esta cuantificada.
- Licencia MIT con terminos base Apache-2.0: revisar LICENSE, LICENSE.base y NOTICE antes de uso comercial, especialmente por las obligaciones de atribucion y aviso del texto base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte de la comunidad practicamente inexistentes.
- Al ser una cuantizacion, la precision es inferior a BF16 en todo caso; el KL medio de 0,00356 y el 97,79 % de acuerdo top-1 no garantizan equivalencia en tareas de razonamiento o codigo de alta precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs citado en la model card (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Asset de imagen de la model card: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Documentacion adicional en el repositorio (BENCHMARKS.md, accuracy-by-size.csv, LICENSE, LICENSE.base, NOTICE): disponibles en el propio repositorio de Hugging Face
