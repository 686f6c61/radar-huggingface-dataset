# Xylolabs/Llama-3.1-8B-Instruct-GGUF

## Resumen

Xylolabs/Llama-3.1-8B-Instruct-GGUF es una distribucion cuantizada en formato GGUF del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer denso de 8.030.261.312 parametros desarrollado por Meta, disenado para generacion de texto conversacional e instrucciones, con una ventana de contexto nativa de 128K tokens en la familia Llama 3.1.

El repositorio no aporta pesos nuevos ni fine-tuning: su valor esta en el trabajo de cuantizacion y en la documentacion de calidad asociada. Incluye tres variantes (Q5_K_M de 5,733 GB, Q4_K_M de 4,994 GB e IQ4_XS-imat de 4,448 GB) junto con ficheros imatrix, y publica una tabla comparativa de divergencia KL y acuerdo top-1 frente a BF16 que permite elegir el cuantizado segun el compromiso entre tamano y fidelidad.

Es relevante para desarrolladores que necesitan desplegar un modelo de 8B con licencia Llama 3.1 en hardware consumer o en servidores modestos, manteniendo el contexto largo y el soporte de plantillas Jinja para tool calling. La ficha siguiente describe tanto el modelo base como las particularidades de esta distribucion cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1), pesos en formato GGUF para llama.cpp |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (nativo del modelo base; la model card documenta configuraciones de hasta 128K segun hardware) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS-imat (ficheros incluidos); la tabla de accuracy referencia ademas Q8_0, Q6_K, Q5_K_S, Q4_1, Q4_K_S, IQ4_NL, Q4_0, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K y variantes UD de Unsloth |
| Idiomas soportados | en, ko (segun metadatos del repo); el modelo base Llama 3.1 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la familia Llama 3.1, con 8.030 millones de parametros y atencion con RoPE escalado para soportar contextos de hasta 128K tokens. Meta entreno la familia Llama 3.1 sobre aproximadamente 15 billones de tokens y aplico un pipeline de post-entrenamiento con SFT y RLHF/DPO para alineamiento a instrucciones, segun el informe tecnico arXiv:2407.21783 referenciado en los tags del repositorio. Esta distribucion no modifica la arquitectura ni el entrenamiento: solo convierte los pesos a GGUF y los cuantiza.

La innovacion tecnica de este repositorio reside en el proceso de cuantizacion con matrices de importancia (imatrix). Se incluyen dos ficheros imatrix (`Llama-3.1-8B-Instruct.imatrix` de 10,04 MB y `Llama-3.1-8B-Instruct-Q4_K_M.imatrix` de 5,02 MB) que guian la asignacion de bits en IQ4_XS-imat. La model card exige llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior y recomienda el flag `--jinja` para habilitar la plantilla de chat con soporte de tool calling. No se documentan tecnicas de decodificacion especulativa ni atencion lineal en esta distribucion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Llama 3.1.
- Razonamiento y respuesta a instrucciones gracias al post-entrenamiento del modelo base.
- Generacion de codigo y matematicas basicas (capacidad heredada del modelo base; no se aportan benchmarks en esta ficha).
- Soporte de tool calling / function calling mediante la plantilla Jinja (`--jinja` en llama.cpp).
- Capacidades agenticas y razonamiento multi-paso heredadas del modelo base.
- Capacidades multilingues limitadas segun metadatos a ingles y coreano; el modelo base cubre ademas espanol, aleman, frances, italiano, portugues, hindi y tailandes.
- Contexto largo de hasta 128K tokens para resumen de documentos y conversaciones extensas.
- Inferencia en CPU, CUDA y Metal mediante llama.cpp.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales largos gracias a la ventana de hasta 128K tokens, desplegado con `llama-server` en una unica GPU consumer.
- Asistente de codigo en local: con Q4_K_M (4,994 GB) cabe en GPUs de 8-12 GB y permite autocompletado y explicacion de codigo sin enviar datos a la nube.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos o informes de decenas de miles de tokens usando el contexto extendido con Q5_K_M en 24 GB de VRAM.
- Agentes con tool calling: integracion en pipelines que requieren function calling mediante la plantilla Jinja de llama.cpp, por ejemplo para consultar APIs internas o bases de datos.
- Prototipado en portatiles y equipos sin GPU: la variante IQ4_XS-imat (4,448 GB) permite ejecucion en CPU con llama.cpp para pruebas de concepto y evaluacion de prompts.
- Generacion aumentada por recuperacion (RAG) en entornos con requisitos de soberania del dato: al ejecutarse en local, el contenido sensible no sale de la infraestructura.
- Traduccion y asistencia en ingles y coreano: adecuado para flujos bilingues en esos idiomas segun los metadatos del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Unsloth UD-Q8_K_XL | 10,576 GB | 0,000343 | 99,103% | 0,000368 | 99,010% |
| llama.cpp Q8_0 | 8,541 GB | 0,000677 | 98,593% | 0,000884 | 98,392% |
| Q5_K_M (este repo) | 5,733 GB | 0,007551 | 95,980% | 0,009984 | 94,912% |
| Q4_K_M (este repo) | 4,994 GB | 0,013757 | 94,721% | 0,017192 | 93,922% |
| IQ4_XS-imat (este repo) | 4,448 GB | 0,026609 | 92,353% | 0,034046 | 90,961% |
| Unsloth Q3_K_M | 4,019 GB | 0,065071 | 88,123% | 0,087778 | 85,716% |
| Unsloth Q2_K | 3,179 GB | 0,292532 | 75,779% | 0,447675 | 70,716% |

Los datos muestran que Q5_K_M conserva un 95,98% de acuerdo top-1 con BF16 y Q4_K_M un 94,72%, mientras que IQ4_XS-imat baja al 92,35% con un ahorro de 0,55 GB frente a Q4_K_M.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7 GB para Q5_K_M, 5,0 GB para Q4_K_M y 4,4 GB para IQ4_XS-imat, mas el espacio de cache KV que crece con el contexto.
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB) para 64K de contexto; RTX 5090 (32 GB) para 128K; H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) para 128K.
- Cabe en GPU consumer: si, desde GPUs de 8-12 GB con Q4_K_M o IQ4_XS-imat y contexto reducido; RTX 4090 permite Q5_K_M con 64K.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), con soporte CUDA, Metal y CPU. No se documentan otros runners en la model card, aunque el formato GGUF es compatible con Ollama y otros frontends de llama.cpp.
- Requisito de version: llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-GGUF | 8,03B | 128K | GGUF (Q5_K_M, Q4_K_M, IQ4_XS-imat) | Llama 3.1 | Cuantizacion con imatrix y tabla de fidelidad publicada |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | safetensors (BF16) | Llama 3.1 | Modelo base oficial; requiere mayor VRAM (aprox. 16 GB en BF16) |
| Unsloth Llama-3.1-8B-Instruct GGUF (variantes UD) | 8,03B | 128K | GGUF (UD-Q8_K_XL, UD-Q4_K_XL, etc.) | Llama 3.1 | Referenciado en la tabla de accuracy de este repo; Q8_K_XL logra 99,10% top-1 |
| llama.cpp Q8_0 de Llama-3.1-8B-Instruct | 8,03B | 128K | GGUF | Llama 3.1 | Referenciado en la tabla; 98,59% top-1 con 8,541 GB |

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B; no debe usarse como fuente de verdad sin verificacion.
- Sesgos conocidos del modelo base Llama 3.1, no evaluados ni mitigados en esta distribucion.
- Idiomas: los metadatos del repositorio solo declaran ingles y coreano, aunque el modelo base soporta mas idiomas; el rendimiento en espanol no esta verificado en esta ficha.
- La cuantizacion introduce perdida de fidelidad: IQ4_XS-imat retiene un 92,35% de acuerdo top-1 frente a BF16, con degradacion adicional en contextos largos.
- Licencia Llama 3.1 Community License: el uso comercial esta permitido con condiciones (incluida la denominacion "Built with Llama" y restricciones de la Acceptable Use Policy en `USE_POLICY.md`); revisar antes de desplegar en produccion.
- Requiere una version concreta de llama.cpp; versiones anteriores pueden no cargar correctamente los ficheros o la plantilla Jinja.
- El repositorio tiene 0 likes y 3.622 descargas en el momento de la consulta; no es una distribucion oficial de Meta.
- La cache KV para 128K de contexto consume VRAM adicional significativa no cuantificada en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia en el repo: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-GGUF/blob/main/LICENSE
- Informe tecnico Llama 3: https://arxiv.org/abs/2407.21783
- llama.cpp (commit requerido): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
