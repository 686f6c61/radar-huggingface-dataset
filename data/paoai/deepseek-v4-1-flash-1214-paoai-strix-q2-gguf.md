# PaoAI/DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-Q2-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-Q2-GGUF es una cuantizacion GGUF de precision mixta (denominada STRIX-Q2-V3 por su autor, PaoAI) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, un transformer MoE con 384 expertos y una ventana de contexto de 262.144 tokens. El paquete esta disenado especificamente para ejecutarse en dos nodos AMD Strix Halo (gfx1151, 128 GB cada uno) mediante tensor-parallel TP=2 sobre USB4/Thunderbolt, con un drafter especulativo emparejado (DSpark-IQ4_NL, 7,11 GiB) y una memoria Engram en disco de 194,56 GiB accedida via io_uring.

El modelo resuelve el problema de servir un MoE de gran tamano en hardware consumer de memoria unificada, recurriendo a cuantizacion Hessian de precision mixta (2,55 bpw, 170,07 GiB en 8 shards), decodificacion especulativa paralela y cache KV en F16. Su relevancia radica en que, segun los datos del autor, alcanza 1.603-1.612 t/s de procesamiento de prompt y 44-62 t/s de generacion en dos nodos Strix Halo a 120 W sostenidos, habilitando contexto completo de 262K tokens donde una linea base RPC de llama.cpp agotaba el tiempo o la memoria.

Es un paquete comunitario de PaoAI, no afiliado a DeepSeek, publicado bajo licencia MIT y destinado a inferencia local de texto en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos) con memoria Engram en disco |
| Parametros totales | 551.880.794.224 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (cache KV en F16) |
| Tipos de cuantizacion | GGUF STRIX-Q2-V3 de precision mixta (2,55 bpw; cuantizacion Hessian; 0 capas IQ1_S, 8 capas MXFP4 sin perdida, 5 capas IQ3_S); drafter DSpark-IQ4_NL; Engram en Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | GGUF (8 shards, 170,07 GiB), drafter GGUF (7,11 GiB), fichero Engram Q8_0 (194,56 GiB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con 384 expertos por capa y una ventana de contexto de 262.144 tokens. Sobre esta base, PaoAI distribuye una cuantizacion GGUF de precision mixta generada con metodos Hessian, calibrada con conjunto imatrix, que combina capas MXFP4 sin perdida, capas IQ3_S y weights de distinta precision segun organo, logrando 2,55 bits por peso y un total de 170,07 GiB en 8 shards. El paquete incorpora un modelo drafter especulativo (DSpark-IQ4_NL, 7,11 GiB) para decodificacion especulativa paralela con B=5 borradores por ronda, y una memoria Engram almacenada en disco en Q8_0 (194,56 GiB) accedida mediante io_uring con QD=128.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO, detalles de alineacion) no estan disponibles en la informacion proporcionada. Tampoco consta informacion sobre innovaciones del preentrenamiento; las innovaciones documentadas corresponden a la capa de despliegue (tensor-parallel en dos nodos, decodificacion especulativa, acceso a Engram en disco y motor propio paoai-engine 2.4.0 con llama-server-ds41). El paquete se evalua con metricas de calidad como KLD frente a BF16 (0,126774 en 4x4096) y perplejidad WT2 (2,3831, top-1 89,97%).

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (hasta 262.144 tokens).
- Razonamiento y respuesta en contexto extendido, con needle-in-a-haystack exacto al 100% a 8K y 64K segun datos del autor.
- Generacion y edicion de codigo mediante decodificacion especulativa (61,9 t/s en code_short).
- Soporte de tool calling: 16/16 herramientas segun la tabla de benchmarks del paquete.
- Agentes y razonamiento multi-paso sobre contexto persistente gracias a la ventana de 262K.
- Multilingue limitado a ingles y chino.
- Despliegue compatible con endpoints OpenAI (tag endpoints_compatible) mediante llama-server.
- Decodificacion especulativa con drafter DSpark (aceleracion de generacion).
- Sin soporte de vision ni audio en esta publicacion (el autor remite a otro repositorio para vision multimodal).

## Casos de uso

- Analisis de documentacion extensa en contexto de 262K tokens: el modelo puede recibir manuales tecnicos, expedientes completos o bases de codigo extensas sin fragmentar, aprovechando la cache KV F16 y 44,3 t/s de generacion a 256K segun los datos medidos.
- Edicion y refactorizacion de codigo asistida: con tool calling (16/16 herramientas) y 61,9 t/s en tareas code_short, es adecuado para pipelines de generacion y revision de parches en un entorno de desarrollo local.
- Agentes de automatizacion multi-paso: la combinacion de tool calling, contexto largo y decodificacion especulativa permite ejecutar bucles de planificacion-accion razonablemente rapidos (40-62 t/s) en una maquina local de desarrollo.
- Atencion al cliente en ingles o chino: conversaciones multi-turno con contexto largo y temperatura baja para respuestas deterministas (paridad greedy documentada).
- Resumen y extraccion sobre corpus de investigacion: procesar lotes de articulos o transcripciones manteniendo coherencia entre documentos dentro de una sola ventana de contexto.
- Evaluacion de calidad y regresion con KLD/perplejidad: util como entorno de referencia para comparar cuantizaciones (0,1268 KLD vs BF16) antes de desplegar variantes de mayor o menor precision.
- Despliegue en laboratorio universitario o de investigacion: permite explorar un MoE de 552B parametros en dos nodos Strix Halo sin GPU dedicada, con licencia MIT que facilita uso academico y comercial.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a mediciones en 2x128 GB Strix Halo (gfx1151), Linux, 120 W sostenido, cache KV F16 y 0 fallos. Se presentan a continuacion:

| Benchmark | Modo | pp (t/s) | tg (t/s) |
|---|---:|---:|---:|
| Bare pp4096 | ub=4096 | 1.346,6 | - |
| Bare pp8192 | ub=4096 | 1.533,6 | - |
| Bare pp16384 | ub=4096 | 1.602,7 | - |
| Bare tg64 | T=1 | - | 30,2 |
| DSpark code_short | B=5 | - | 61,9 |
| DSpark prose_short | B=5 | - | 40,1 |
| DSpark 8K | needle | 1.407,7 | 56,6 |
| DSpark 64K frío | needle | 1.564,5 | 49,9 |
| DSpark 64K caliente | follow-up | 1.515,6 | 52,3 |
| DSpark 256K | F16 KV | - | 44,3 |

| Metrica de calidad | Valor |
|---|---:|
| KLD 4x4096 vs BF16 | 0,126774 |
| Perplejidad WT2 | 2,3831 |
| Top-1 WT2 | 89,97% |
| Needle exacto (8K/64K) | 100% |

Comparativa frente a la linea base RPC de llama.cpp calibrada con UD-IQ2_XXS (segun el autor):

| Profundidad | RPC base (pp/tg) | STRIX-Q2-V3 + DSpark (pp/tg) | Mejora |
|---|---:|---:|---:|
| 8K | 204,2 / 13,5-18,1 | 1.407,7 / 56,6 | 6,89x / 3,1-4,2x |
| 64K | 82,8 / 14,0 | 1.564,5 / 49,9 | 18,9x / 3,6-3,7x |
| 256K | timeout/OOM | 44,3 tg | desbloqueado |

No hay datos de MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: el paquete requiere dos nodos con 128 GB de Strix Halo cada uno (256 GB en total): 170,1 GiB de pesos + 7,1 GiB de drafter en ambos nodos, mas 194,6 GiB de Engram solo en el nodo 1 (aproximadamente 375 GiB de NVMe libre en Box 1 y 180 GiB en Box 2).
- GPU recomendadas: exclusivamente AMD Strix Halo (gfx1151). No se documenta soporte para NVIDIA (A100, H100, RTX 4090) ni modo mononodo.
- Compatibilidad consumer: no cabe en una GPU de consumo convencional por el tamano del MoE (552B parametros, 170 GiB en Q2); requiere memoria unificada de 256 GB repartida en dos nodos.
- Opciones de despliegue: llama.cpp/llama-server-ds41 mediante la imagen paoai-engine:2.4.0 con paoai-spmd-worker y tensor-parallel TP=2 sobre USB4/Thunderbolt. No consta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: prompt reading de 1.346-1.612 t/s y generacion de 30,2 t/s (greedy T=1) a 61,9 t/s con DSpark en code_short; 44,3 t/s a 256K.
- Interconexion: enlace USB4/Thunderbolt entre nodos, con TCP de kernel estandar; se documentan 0 retransmisiones TCP a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | 551.880.794.224 | 262.144 | MIT | Hub (deepseek-ai) | Modelo base sin cuantizar; pesos completos en otro formato |
| PaoAI STRIX-GGUF (EXL3, tier hermano) | no disponible | 262.144 | MIT | Hub (PaoAI) | Segun el autor, 2,5 bpw con KLD 0,0927 y 2,9 bpw con KLD 0,0644, hasta 75,7 t/s en edicion de codigo y vision multimodal mmproj BF16 |
| PaoAI STRIX-Q2-V3 (esta publicacion) | 551.880.794.224 | 262.144 | MIT | Hub (PaoAI) | GGUF estandar, 2,55 bpw, KLD 0,126774, sin vision |
| UD-IQ2_XXS llama.cpp RPC baseline | no disponible | no disponible | no disponible | no disponible | Referencia del autor; 204,2/13,5-18,1 t/s a 8K |

No se dispone de datos para comparar con otros MoE de tamano equivalente (por ejemplo, variantes de DeepSeek o Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware altamente especifico: solo funciona en configuracion de dos nodos Strix Halo (gfx1151) con paoai-engine 2.4.0; no es desplegable en una sola GPU ni en stack CUDA.
- Paquete comunitario no oficial: no esta afiliado a DeepSeek; el autor recomienda su variante EXL3 hermano por menor KLD y velocidad superior, lo que sugiere que esta version es la de precision menor.
- Riesgo de alucinacion: KLD de 0,1268 frente a BF16 y PPL de 2,3831 indican cierta deriva respecto al modelo original; en tareas sensibles conviene validar con evaluaciones propias.
- Idioma limitado: solo ingles y chino; no se documenta el rendimiento en castellano ni en otros idiomas.
- Dependencia de memoria Engram en disco: el nodo 1 necesita io_uring y NVMe con suficiente rendimiento; un almacenamiento lento degradara el rendimiento.
- Licencia MIT permite uso comercial, pero las condiciones del modelo base (deepseek-ai/DeepSeek-V4.1-Flash-1214) deben revisarse por si imponen restricciones adicionales.
- Datos de benchmarks suministrados por el autor: no hay evaluacion independiente ni resultados en MMLU, HumanEval o GSM8K.
- Sin soporte de vision ni audio en esta publicacion, a diferencia del tier EXL3 hermano con mmproj BF16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente (29 de diciembre de 2026) sin validacion de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PaoAI/DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-Q2-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- Repositorio EXL3 hermano: https://huggingface.co/PaoAI/DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-GGUF
- Imagen del motor: ghcr.io/guevae2/paoai-engine:2.4.0
- Licencia: https://huggingface.co/PaoAI/DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-Q2-GGUF/blob/main/LICENSE
- Otros enlaces (paper, blog, demo): no disponible
