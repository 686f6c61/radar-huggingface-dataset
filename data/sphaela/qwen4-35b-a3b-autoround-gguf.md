# sphaela/Qwen4-35B-A3B-AutoRound-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture of Experts desarrollado por Alibaba Qwen. La ficha que nos ocupa, sin embargo, no es el modelo original sino una coleccion de cuantizaciones GGUF producidas por el usuario sphaela empleando Intel AutoRound, pensadas para inferencia local eficiente en llama.cpp. El modelo base combina un tronco MoE de 35B parametros con 3B activos por token, una tabla de embeddings por capa (PLE) de 20B parametros, una cabeza MTP de 2B para decodificacion especulativa y un codificador de vision, con una ventana de contexto nativa de 1M tokens.

La relevancia de esta publicacion radica en su empaquetado: separa el tronco (35B) de la tabla PLE (20B) en dos shards GGUF independientes, de modo que llama.cpp puede cargar el tronco en VRAM y transmitir la PLE de forma perezosa desde RAM o SSD. Esto permite ejecutar un modelo MoE multimodal de gran tamano en GPUs de consumo de 16 a 24 GB con perdidas de perplejidad medidas y acotadas.

El repositorio ocupa 129,9 GB e incluye cuatro esquemas de cuantizacion publicados (Q2_K_MIXED, Q3_K_M, Q4_K_M y Q6_K), sidecars MTP opcionales y una suite completa de proyectores multimodales mmproj. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, Qwen Sparse Attention, residuales gateados de 4 ramas (hyper_connection), tabla PLE por capa y cabeza MTP |
| Parametros totales | 55.518.065.792 (55,5B: 35B tronco + 20B tabla PLE + 2B cabeza MTP) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens nativo (modelo base) |
| Tipos de cuantizacion | Q2_K_MIXED, Q3_K_M, Q4_K_M, Q6_K (publicados); Q2_K_S, Q3_K_S, Q3_K_L, Q4_K_S, Q5_K_S, Q5_K_M, Q8_0 (anunciados, pendientes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards por esquema) + sidecars MTP y mmproj en GGUF |

## Arquitectura y entrenamiento

El tronco de Qwen4-35B-A3B consta de 40 capas MoE con 256 expertos enrutados mas un experto compartido. Incorpora Gated DeltaNet y Qwen Sparse Attention como mecanismos de atencion, junto con residuales gateados de cuatro ramas (hyper_connection). A esto se suma una tabla de Per-Layer Embedding (PLE) de tipo lookup de n-gramas con forma 160.003.584 × 128, que en BF16 ocupa 40,96 GB, y una cabeza MTP (Multi-Token Prediction) de 2B parametros para decodificacion especulativa. El modelo base incluye ademas un codificador de vision, lo que lo convierte en image-text-to-text.

Esta publicacion no entrena el modelo: aplica calibracion AutoRound `alg_ext` de Intel, que optimiza el redondeo y recorte por tensor bloque a bloque en las 40 capas MoE, en lugar de recurrir a RTN o heuristicas basadas solo en imatrix. El resultado son formatos GGUF estandar que corren a velocidad nativa en builds recientes de llama.cpp. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se recogen en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision y los proyectores mmproj incluidos.
- Razonamiento multi-paso y soporte de agentes, segun las capacidades del modelo base.
- Decodificacion especulativa mediante la cabeza MTP opcional, que acelera la generacion al permitir borradores de varios tokens.
- Capacidades multilingues: no disponible en detalle (los idiomas no se especifican).
- Contexto largo de hasta 1M tokens nativo en el modelo base.
- Tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de 24 GB: con Q4_K_M (tronco de 21,92 GB) el modelo cabe en una RTX 4090 o similar dejando espacio para cache KV con contexto moderado, lo que permite desplegar un MoE multimodal de 35B en hardware de consumo.
- Analisis de documentos e imagenes en local: el pipeline image-text-to-text junto con los mmproj (BF16, F16, F32, Q8_0) permite procesar capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Asistentes conversacionales de contexto largo: la ventana nativa de 1M tokens del modelo base facilita resumir o consultar corpus extensos en una sola pasada, siempre que la VRAM y la RAM disponible lo permitan.
- Despliegue en equipos con 16 GB de VRAM: Q2_K_MIXED (13,68 GB de tronco) con streaming de la PLE desde RAM/SSD hace viable ejecutar el modelo en GPUs de gama media, asumiendo el deterioro de calidad de 2 bits (+4,24% de perplejidad).
- Aceleracion de generacion con MTP: los sidecars MTP opcionales (de Q4_K a BF16) permiten activar decodificacion especulativa mezclando precisiones con `-md`, con un ahorro de 1,27 a 3,76 GB de VRAM cuando se desactivan.
- Integracion en frontends basados en llama.cpp: al usar formatos GGUF estandar, el modelo se puede servir desde herramientas compatibles con llama.cpp para prototipado rapido y pruebas de calidad frente a BF16.
- Evaluacion de cuantizaciones en produccion: los datos de KLD y perplejidad publicados permiten elegir el esquema segun el presupuesto de VRAM con una metrica objetiva de deriva respecto a BF16.

## Benchmarks y rendimiento

Resultados medidos con `llama-perplexity --kl-divergence` sobre wikitext-2 test (580 chunks, n_ctx=512) frente a la referencia BF16 (tronco + PLE), PPL = 7,5103.

| Esquema | Tronco (GB) | Shard PLE | Total (GB) | BPW total | PPL | ΔPPL % | Mean KLD | KLD q99 | Top-1 agree % |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (ref) | 70,61 | BF16 (40,96 GB) | 111,57 | 16,00 | 7,5103 | 0,00% | 0,000000 | 0,000000 | 100,00% |
| Q2_K_MIXED | 13,68 | IQ4_NL (11,52 GB) | 25,20 | 3,63 | 7,8284 | +4,24% | 0,275042 | 3,0945 | 80,35% |
| Q3_K_M | 17,53 | IQ4_NL (11,52 GB) | 29,05 | 4,19 | 7,6760 | +2,21% | 0,174731 | 1,8926 | 83,74% |
| Q4_K_M | 21,92 | IQ4_NL (11,52 GB) | 33,45 | 4,82 | 7,5488 | +0,51% | 0,074092 | 0,8295 | 89,15% |
| Q6_K | 29,30 | Q8_0 (21,76 GB) | 51,06 | 7,36 | 7,5021 | -0,11% | 0,027122 | 0,2915 | 93,24% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para estas cuantizaciones.

## Requisitos de hardware

- VRAM estimada (tronco + cache KV; la PLE se transmite desde RAM/SSD con `--lazy-mode auto`):
  - 16 GB de GPU: Q2_K_MIXED (tronco de 13,68 GB), requiere 16-32 GB de RAM o SSD.
  - 20-24 GB de GPU: Q3_K_M (17,53 GB), deja margen para contexto largo y MTP-Q8_0.
  - 24 GB de GPU: Q4_K_M (21,92 GB), esquema por defecto, recomendado con 32 GB de RAM.
  - 32 GB o mas de GPU, o 64 GB de memoria unificada: Q6_K (29,30 GB) con PLE en Q8_0.
- GPU recomendadas: RTX 4090 o similar de 24 GB para Q4_K_M; GPUs de 16 GB para Q2_K_MIXED; A100/H100 o sistemas con memoria unificada de 64 GB o mas para Q6_K con todos los sidecars residentes.
- Cabe en GPU de consumo: si, en tarjetas de 16 y 24 GB con los esquemas correspondientes.
- Opciones de despliegue: llama.cpp y frontends basados en llama.cpp (se requiere una build actualizada para `qwen4exp`). Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El ahorro de VRAM al desactivar MTP es de 1,27 a 3,76 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Los esquemas de baja precision pierden calidad de forma medible: Q2_K_MIXED presenta +4,24% de perplejidad y un Top-1 agree del 80,35% frente a BF16; Q3_K_M, +2,21% y 83,74%.
- El rendimiento depende de que el frontend de llama.cpp soporte `qwen4exp`; builds antiguas pueden no cargar el modelo correctamente.
- La PLE se transmite desde RAM o SSD: si el almacenamiento es lento, el throughput se puede ver degradado.
- Solo se han publicado 4 de los 11 esquemas anunciados; los usuarios que necesiten Q5 o Q8 tendran que esperar a la Wave 2.
- Los idiomas soportados no se especifican, por lo que no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones especificas de sesgo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- La cabeza MTP y los proyectores mmproj son sidecars opcionales; si se omiten, se pierde la decodificacion especulativa o la capacidad de vision respectivamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sphaela/Qwen4-35B-A3B-AutoRound-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Revision de pesos MTP referenciada: Qwen/Qwen4-35B-A3B@c93e56b887
