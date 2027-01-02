# Xylolabs/Ling-3.3-flash-Basalt

## Resumen

Ling-3.3-flash-Basalt es un empaquetado cuantizado del modelo inclusionAI/Ling-3.3-flash preparado por Xylolabs, pensado para ejecutarse en una unica NVIDIA DGX Spark con 128 GB de memoria compartida. El pack ocupa 139,1 GB y contiene los pesos en formato IQ1_M (GGUF), con los expertos enrutados a aproximadamente 1 bit y algunos en IQ2_XXS. Se distribuye bajo el motor Basalt, una implementacion propria de Xylolabs con un parche asociado para cargar el modelo.

El modelo base es inclusionAI/Ling-3.3-flash. Su arquitectura exacta, numero de parametros y longitud de contexto nativa no estan detallados en la informacion disponible. El paquete permite servirlo con una ventana de 65.536 tokens sobre el DGX Spark, y su motor Basalt es aproximadamente 3,4 veces mas rapido procesando un prompt de 512 tokens que el mismo formato IQ1_M cargado en llama.cpp con `mmap` (62,98 frente a 18,62 tok/s).

Su relevancia radica en facilitar la ejecucion local de un modelo de gran tamano con arquitectura de mezcla de expertos en hardware de escritorio de Nvidia (DGX Spark), a cambio de una perdida de calidad medible pero cuantificada: KL de chat de 0,4246 y acuerdo top-1 del 78,8 % frente a los pesos FP8 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun el modelo base inclusionAI/Ling-3.3-flash; detalles exactos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (modelo MoE) |
| Longitud de contexto | 65.536 tokens por defecto en la configuracion del pack; configurable con `bash serve.sh <puerto> <contexto>` (el ejemplo indica 32.768); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ1_M principalmente (expertos enrutados a ~1 bit, algunos en IQ2_XXS); formato GGUF |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos y motor Basalt) |
| Formato de pesos | Paquete Basalt de 139,1 GB (pesos derivados de GGUF IQ1_M); el repositorio incluye `serve.sh` para despliegue |

## Arquitectura y entrenamiento

El modelo es un cuantizado del base inclusionAI/Ling-3.3-flash. La arquitectura del modelo base no se describe en la informacion proporcionada; los tags de la model card indican que es un modelo de generacion de texto basado en mezcla de expertos (MoE), dado que se habla de "expertos enrutados" cuantizados a ~1 bit. En la informacion disponible no hay detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion (RLHF/DPO).

La innovacion tecnica del pack es el motor Basalt de Xylolabs junto con su parche: carga el modelo en 116 GiB de memoria compartida y sirve una sesion de texto con contexto de 65.536 tokens en `http://127.0.0.1:8080/v1`. El parche no puede realizar decodificacion especulativa, por lo que el drafter DSpark de inclusionAI se ha excluido del paquete. El despliegue requiere Linux Arm64, CUDA 13 en `/usr/local/cuda`, CMake, Ninja y Python 3.12 a 3.14, y 150 GB libres en SSD local.

## Capacidades

- Generacion de texto: pipeline `text-generation`, unico modo soportado (el pack no incluye vision ni audio, no disponible en la informacion).
- Servidor compatible con API OpenAI: expone una sesion de texto en `http://127.0.0.1:8080/v1`.
- Procesamiento de prompts largos: ventana de 65.536 tokens en la configuracion por defecto del pack; en las pruebas se responde correctamente a un prompt de 19.953 tokens, con primer token a los 391 s.
- Razonamiento en cadena (generacion "while counting", 4,48 tok/s en el DGX Spark; detalle de implementacion no disponible).
- Capacidades multilingues: no disponible.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en DGX Spark: un unico nodo con 128 GB de memoria compartida sirve un modelo MoE grande en formato IQ1_M con contexto de 65.536 tokens. Es el escenario de diseno del pack y el unico validado por el autor.
- Prototipado de aplicaciones de chat de contexto largo: el servidor expone `/v1` compatible con API OpenAI, permitiendo integrar el modelo en clientes y frameworks existentes con contexto de 32K–64K tokens.
- Analisis de documentos extensos de forma local: la configuracion de 65.536 tokens permite procesar documentos de decenas de miles de tokens sin salir del nodo; las pruebas del autor confirman respuestas correctas a un prompt de ~20K tokens, aunque con latencia de primer token de 391 s.
- Evaluacion comparativa de cuantizaciones: el repositorio publica una tabla de KL (divergencia de Kullback-Leibler) frente a los pesos FP8 del modelo base para siete tamanos de GGUF (de 139,1 GB a 406,0 GB), util para escoger la cuantizacion segun presupuesto de memoria y tolerancia a perdida de calidad.
- Generacion de codigo asistida en local: uso generico como modelo de generacion de texto servido por API; no hay datos especificos de rendimiento en codigo ni de soporte de tool calling en la informacion disponible.
- Demos y servidores ofline: el paquete incluye un script de arranque (`serve.sh`) con reanudacion de descargas interrumpidas, pensado para despliegues reproducibles en entornos sin conexion saliente o con acceso a internet limitado.

## Benchmarks y rendimiento

Rendimiento en un DGX Spark (procesamiento de un prompt de 512 tokens):

| Formato y motor | Contexto | pp512 (tok/s) |
|---|---:|---:|
| Basalt | 65.536 | 62,98 |
| GGUF en llama.cpp (`mmap`) | 4.096 | 18,62 |

Generacion: Basalt escribe 4,48 tok/s mientras razona ("while counting"). Para la misma cuantizacion IQ1_M en llama.cpp, `llama-bench` reporta 4,25 tok/s sobre tokens sinteticos (texto distinto al del test de Basalt). En un prompt de 19.953 tokens se obtiene respuesta correcta con primer token tras 391 s.

Comparativa de calidad de cuantizaciones (GGUF en llama.cpp frente a pesos FP8 de inclusionAI; KL menor es mejor; top-1 en chat):

| GGUF | Tamano | Chat KL | WikiText-2 KL | Held-out KL | KL en un texto de 32K | Chat top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q5_K_M | 406,0 GB | 0,0406 | 0,0144 | 0,0156 | 0,0123 | 94,2 % |
| Xylolabs Q4_K_M | 336,9 GB | 0,0564 | 0,0278 | 0,0248 | 0,0238 | 93,1 % |
| Xylolabs Q3_K_M | 277,7 GB | 0,0950 | 0,0670 | 0,0460 | 0,0608 | 90,8 % |
| Xylolabs IQ3_M | 255,2 GB | 0,1247 | 0,0903 | 0,0639 | 0,0991 | 89,5 % |
| Xylolabs IQ2_M | 194,4 GB | 0,2112 | 0,2223 | 0,1361 | 0,1899 | 85,7 % |
| Xylolabs IQ2_S | 171,0 GB | 0,2637 | 0,3267 | 0,1743 | 0,2592 | 84,1 % |
| Xylolabs IQ1_M | 139,1 GB | 0,4246 | 0,6822 | 0,3596 | 0,5224 | 78,8 % |

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares para el modelo base ni para el pack).

## Requisitos de hardware

- VRAM/memoria compartida: 116 GiB de memoria compartida disponible en carga, sobre un DGX Spark con 128 GB de memoria compartida.
- Almacenamiento: 150 GB libres en SSD local; el paquete ocupa 139,1 GB.
- GPU: un unico DGX Spark (Linux Arm64, CUDA 13 en `/usr/local/cuda`). No hay datos de compatibilidad con otras GPU.
- GPU de consumo: no disponible; el pack esta disenado y probado solo para DGX Spark.
- Software: Git, curl, `sha256sum`, CMake, Ninja, Python 3.12 a 3.14; el lanzador compila una revision fijada de Basalt (`d24e770...`).
- Despliegue: `curl -fLO .../serve.sh && bash serve.sh` en un directorio vacio, que sirve una sesion de texto con contexto de 65.536 tokens en `http://127.0.0.1:8080/v1`. Contexto configurable: `bash serve.sh 8080 32768`.
- Rendimiento estimado: 62,98 tok/s de preprocesado (pp512) y 4,48 tok/s de generacion en tareas de razonamiento; primer token tras 391 s en un prompt de ~20K tokens.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles; el pack requiere el parche de Xylolabs para cargar el modelo.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.3-flash-Basalt | Basalt (IQ1_M) | 139,1 GB | 65.536 | MIT | Motor Basalt, ~3,4x pp512 frente a GGUF en llama.cpp |
| Xylolabs/Ling-3.3-flash-GGUF | GGUF IQ1_M | 139,1 GB | 4.096 (en prueba) | MIT | Mismos pesos, motor llama.cpp |
| Xylolabs/Ling-3.3-flash-Strata | no disponible | no disponible | no disponible | MIT | Empaquetado alternativo del mismo modelo base |
| inclusionAI/Ling-3.3-flash | no disponible | No disponible | No disponible | no disponible | Modelo base; los pesos de referencia usados para medir KL son FP8 |

No hay datos disponibles para comparar frente a otros modelos de misma categoria o tamano.

## Limitaciones y advertencias

- Cuantizacion muy agresiva: IQ1_M presenta una divergencia KL de chat de 0,4246 y un acuerdo top-1 del 78,8 % frente a los pesos FP8 de referencia. Es el formato de menor calidad de la tabla publicada.
- Alto riesgo de degradacion en conversacion y generacion: el KL en WikiText-2 es de 0,6822 y en un texto de 32K de 0,5224; no apto para aplicaciones sensibles a la fidelidad del modelo completo.
- Sin decodificacion especulativa: el parche de Basalt no puede draftar tokens, por lo que no se incluye el drafter DSpark de inclusionAI.
- Hardware muy especifico: requiere DGX Spark con Linux Arm64, CUDA 13, 116 GiB de memoria compartida y 150 GB de SSD libre; no hay soporte documentado para otras plataformas.
- Latencia alta en prompts largos: primer token tras 391 s en un prompt de 19.953 tokens; la generacion ronda 4,48 tok/s.
- Idiomas soportados no disponibles; capacidades de tool calling, vision y agentes no documentadas.
- Requiere compilar una revision fijada de Basalt (MIT) con codigo Strata (MIT) y datos de normalizacion bajo Unicode License V3; revisar `NOTICE` para atribuciones.
- Sin datos de sesgos, idiomas o evaluaciones de seguridad disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Variante GGUF: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF
- Variante Strata: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.3-flash-basalt/
- Repositorio de origen (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Revision de Basalt fijada: https://github.com/jesdga95/basalt/tree/d24e770cdad69e2e37f6e474e463832addbf0168
- Ficheros auxiliares citados: `BENCHMARKS.md`, `accuracy-by-size.csv`, `LICENSE`, `NOTICE` en el repositorio de Hugging Face
