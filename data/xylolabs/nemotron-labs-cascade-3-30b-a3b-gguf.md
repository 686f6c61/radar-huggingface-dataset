# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-GGUF es la conversion a formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un transformer de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones de parametros activos. La conversión la mantiene Xylolabs y esta disenada para su uso con llama.cpp y el runtime nemotron_h, con cuantizacion calibrada mediante matrices de importancia (imatrix) y tecnicas de cuantizacion Hessian-calibrated especificas para las capas MoE.

El modelo base de NVIDIA esta especializado en tareas de codificacion agentica (agentic coding), entrenado con Cascade RL y distillation on-policy multi-dominio (MOPD) sobre entornos de software engineering, terminal, front-end, ciberseguridad y creacion 3D. La version GGUF mantiene las proyecciones Mamba-2 y de atencion en BF16 y ofrece un rango de cuantizaciones desde Q3_M (17,04 GB) hasta Q8_0 (33,45 GB), con ficheros de hasta 22,79 GB para Q4_K_M, lo que permite ejecutar el modelo en GPUs consumer de 24 GB de VRAM.

Es relevante ahora porque demuestra que un modelo MoE de 30B con 3B activos y 256K de contexto puede desplegarse en hardware de consumo con calidad razonable (Top-1 del 93,43 % para Q4_K_M), gracias a un trabajo de cuantizacion calibrado que reduce la degradacion respecto a la referencia BF16. El repo tiene 42.807 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas Mamba-2 y de atencion (familia nemotron_h) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | 3B activos (segun nombre del modelo) |
| Longitud de contexto | Hasta 256K segun cuantizacion y memoria; 32K con Q4_K_M en 24 GB, 128K con Q6_M en 32 GB, 256K con Q8_0 en 48 GB+ |
| Tipos de cuantizacion | Q3_M, IQ4_XS, IQ4_NL, IQ4_NL_M, Q4_1, Q4_K_M, Q5_0, Q5_K_M, Q6_M, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nemotron_h, un diseno hibrido de transformer MoE que combina capas Mamba-2 (state space model) con capas de atencion tradicional. La cuantizacion de Xylolabs mantiene las proyecciones Mamba-2 y de atencion en BF16 y aplica cuantizacion calibrada con Hessian sobre las capas MoE, usando una imatrix disjunta con c=4096. Esta construccion se realiza sobre la revision 69f8b672dd15 del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B.

El entrenamiento del modelo base parte de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 (el mismo base que Nemotron-Cascade 2) y aplica post-entrenamiento con Cascade RL y distillation on-policy multi-dominio (MOPD). Se escalaron entornos y datos para codificacion agentica, con cerca de 1 millon de entornos y tareas en dominios de software engineering (SWE), uso de terminal, front-end, ciberseguridad y creacion 3D. No se dispone de informacion sobre el numero total de tokens de pre-entrenamiento ni sobre el uso de RLHF/DPO explicito.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation, tag conversational).
- Codificacion agentica: el entrenamiento se centra en tareas de desarrollo de software, uso de terminal, front-end, ciberseguridad y creacion 3D.
- Razonamiento multi-paso y agentes, implicito en el entrenamiento con Cascade RL y entornos de agentes.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada, aunque el entrenamiento agentico sugiere capacidad para interactuar con herramientas.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponibles.
- Vision y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Codificacion agentica en repositorios de software: el modelo puede actuar sobre tareas de SWE Verified (75,7) resolviendo issues y generando parches en entornos de desarrollo, gracias a su entrenamiento con cerca de 1M de entornos y tareas de SE.
- Asistente de terminal y automatizacion de shell: el entrenamiento incluye uso de terminal, por lo que el modelo puede ejecutar comandos, interpretar salidas y encadenar pasos en pipelines de administracion de sistemas.
- Generacion y revision de codigo front-end: el dominio front-end forma parte del entrenamiento; el modelo puede generar componentes, corregir errores de UI y trabajar con frameworks web en un bucle de agentes.
- Analisis de seguridad y ciberseguridad: el modelo se ha entrenado en tareas de ciberseguridad; puede apoyar revision de vulnerabilidades, analisis de configuraciones y generacion de informes tecnicos, siempre con revision humana.
- Creacion 3D asistida: el dominio de creacion 3D permite usar el modelo para generar scripts, descripciones de escenas y asistencia en pipelines de modelado.
- Despliegue local en estaciones de trabajo con 24 GB de VRAM: con Q4_K_M (22,8 GB) y 32K de contexto, es viable en GPUs consumer para desarrollo asistido por IA sin envio de datos a la nube.
- Servicio de inferencia con contexto largo en servidores de 32-48 GB: con Q6_M (29,5 GB) o Q8_0 (33,4 GB) se obtienen 128K o 256K de contexto para tareas de analisis de repositorios grandes o conversaciones prolongadas.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas de Mean KL y Top-1 contra la referencia BF16 para 10 ficheros, lo que permite elegir el punto de equilibrio memoria/calidad en produccion.

## Benchmarks y rendimiento

Resultados del modelo base (tabla oficial de NVIDIA reproducida en la model card):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Nemotron-Labs-Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |

Nota: la model card original incluye graficos y tablas adicionales sobre ocho benchmarks de codificacion agentica y GPQA-Diamond, pero los valores numericos de esas filas no estan disponibles en la informacion proporcionada.

Metricas de cuantizacion GGUF de Xylolabs (Mean KL y Top-1 frente a la referencia BF16 GGUF, evaluado en splits Wiki, Chat y Held-out):

| Fichero | Tamano (GB) | Mean KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs Q3_M | 17,04 | 0,1099 | 86,18 % |
| Xylolabs IQ4_XS | 17,94 | 0,0854 | 87,62 % |
| Xylolabs IQ4_NL | 18,49 | 0,0786 | 88,09 % |
| Xylolabs IQ4_NL_M | 18,90 | 0,0458 | 90,82 % |
| Xylolabs Q4_1 | 19,90 | 0,0333 | 92,18 % |
| Xylolabs Q5_0 | 21,79 | 0,0267 | 93,06 % |
| Xylolabs Q4_K_M | 22,79 | 0,0238 | 93,43 % |
| Xylolabs Q5_K_M | 25,98 | 0,0182 | 94,36 % |
| Xylolabs Q6_M | 29,46 | 0,0099 | 95,75 % |
| Xylolabs Q8_0 | 33,45 | 0,0087 | 96,11 % |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: 17,04 GB (Q3_M) hasta 33,45 GB (Q8_0), mas el KV cache y 1 GB de buffers segun la tabla de memoria del autor.
- Combinaciones recomendadas por el autor: 24 GB -> Q4_K_M (22,8 GB) con 32K de contexto; 32 GB -> Q6_M (29,5 GB) con 128K; 48 GB o mas -> Q8_0 (33,4 GB) con 256K.
- GPUs recomendadas: RTX 4090 / RTX 5090 (24 GB) para Q4_K_M; A6000, RTX PRO o GPUs de 32 GB para Q6_M; A100 40/80 GB, H100 o RTX PRO 6000 para Q8_0 y contextos largos.
- Si cabe en consumer GPU: si, en gamas de 24 GB con Q4_K_M o inferiores (Q3_M, IQ4_XS, IQ4_NL, Q4_1, Q5_0).
- Opciones de despliegue: llama.cpp (llama-server), compatible con el runtime nemotron_h; tambien disponible via Hugging Face endpoints (tag endpoints_compatible) y en el Model Zoo de Xylolabs. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible. El modelo activa solo 3B parametros, lo que reduce el coste de inferencia frente a un denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | SWE Verified | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF) | 31,6B | 3B | Hasta 256K (segun cuantizacion) | 75,7 | OpenMDW 1.1 | GGUF en HF, llama.cpp, endpoints |
| Qwen3.6 35B-A3B | 35B | 3B | No disponible | 73,4 | No disponible | No disponible en la informacion recibida |
| Qwen3.8 27B | 27B | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion recibida |
| Muse Glimmer-30B | 30B | No disponible | No disponible | 76,0 | No disponible | No disponible en la informacion recibida |
| Inkling2 Mini 26B-A5B (loop) | 26B | 5B | No disponible | 79,2 | No disponible | No disponible en la informacion recibida |
| Qwen4 35B-A3B | 35B | 3B | No disponible | No disponible | No disponible | No disponible en la informacion recibida |

Los datos de los modelos comparables provienen de la tabla de la model card de NVIDIA y no incluyen informacion sobre licencia, contexto ni disponibilidad; los valores mostrados como "No disponible" reflejan la ausencia de esos datos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad factual; en tareas agenticas el modelo puede generar comandos o parches incorrectos, por lo que requiere validacion y ejecucion en entornos aislados.
- Limitaciones de contexto: el contexto practico depende de la cuantizacion y de la VRAM; Q4_K_M en 24 GB solo da 32K, y 256K exige 48 GB o mas con Q8_0. No se dispone de evaluaciones de degradacion por longitud de contexto.
- Idiomas: no disponibles; no se puede asumir buen rendimiento multilingue fuera del ambito de entrenamiento.
- Restricciones de licencia: OpenMDW 1.1 (Open Model Description and Workflows). Es una licencia de modelo abierta con terminos propios; antes de uso comercial conviene revisar las condiciones exactas en openmdw.ai/license/1-1/. La model card del repo GGUF declara license: other con license_name: openmdw-1.1.
- La cuantizacion introduce degradacion: Q3_M pierde hasta un 13,8 % de Top-1 (86,18 % frente a la referencia), por lo que en produccion se recomienda como minimo IQ4_NL_M (90,82 %) o Q4_K_M (93,43 %).
- Es una conversion de terceros (Xylolabs) sobre la revision 69f8b672dd15 del modelo de NVIDIA; no es un artefacto oficial de NVIDIA.
- No hay soporte documentado de tool calling explicito ni de modo thinking en la model card del GGUF; no se deben asumir estas capacidades sin validacion.
- El repo ocupa 225,8 GB por incluir las 10 cuantizaciones y los datos asociados; descargar un solo fichero es imprescindible en discos de tamano limitado.

## Enlaces

- Repo GGUF: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revision base citada: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Modelo base de pre-entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
