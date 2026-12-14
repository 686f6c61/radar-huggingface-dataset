# Xylolabs/Qwen3-8B-GGUF

## Resumen

Xylolabs/Qwen3-8B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen3-8B, desarrollado originalmente por el equipo Qwen de Alibaba. Este repositorio, mantenido por Xylolabs, proporciona pesos optimizados para su uso con llama.cpp en CUDA, Metal o CPU, cubriendo un espectro de cuantizaciones que va desde Q8_0 (8,71 GB) hasta IQ1_S (2,12 GB). El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros con capacidad de generacion de texto, razonamiento y codigo.

La relevancia de esta ficha radica en que permite desplegar un modelo de 8B parametros en hardware de consumo con perdidas de calidad medibles y documentadas. El autor publica tablas de divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia, lo que facilita la seleccion de la cuantizacion adecuada segun las restricciones de memoria. La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion.

El repositorio tiene 14.187 descargas y un tamano total de 79,0 GB, e incluye tanto cuantizaciones estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q2_K) como variantes IQ con imatrix. Algunos archivos marcados como "pending" estan pendientes de finalizacion segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ4_XS, IQ4_XS-imat, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros desarrollado por Qwen (Alibaba). Esta ficha corresponde a la conversion a GGUF y cuantizacion de esos pesos, no al entrenamiento original; por tanto, los detalles de composicion del dataset, numero de tokens y fases de RLHF/DPO corresponden al modelo base y no se detallan en la informacion proporcionada. La model card remite a la model card original de Qwen3-8B para el informe tecnico y la citacion.

La innovacion tecnica de este repositorio reside en el proceso de cuantizacion. El autor indica que los pesos de referencia eran BF16 y que algunas cuantizaciones se han mejorado con tecnicas OBS/GPTQ (actualizaciones del 2026-12-06 para IQ4_XS, Q2_K y Q5_K_M). Se incluyen ficheros imatrix (Qwen3-8B-2m.imatrix y Qwen3-8B-imat.imatrix, 10,70 MB cada uno) para guiar la cuantizacion IQ. Los archivos marcados como "pending" tienen tipos de tensor ajustados al tamano de una cuantizacion publica equivalente, segun la model card. El runtime recomendado es llama.cpp en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o superior, con soporte para CUDA, Metal y CPU.

## Capacidades

- Generacion de texto conversacional y completado de texto, con pipeline text-generation.
- Razonamiento y codigo: heredados del modelo base Qwen3-8B, si bien la model card de esta redistribucion no detalla evaluaciones especificas.
- Soporte multilingue limitado a ingles (en) y coreano (ko) segun los metadatos del repositorio.
- Compatibilidad con llama.cpp mediante llama-cli y llama-server, con flag --jinja para plantillas de chat.
- Ejecucion en CUDA, Metal y CPU gracias al formato GGUF.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo thinking para esta redistribucion concreta; deben consultarse en la model card del modelo base.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con Q4_K_M (5,03 GB) o IQ4_XS (4,59 GB) el modelo cabe en GPUs de 8-12 GB de VRAM, permitiendo asistentes de texto sin conexion.
- Servicio de inferencia en CPU: las cuantizaciones IQ2 e IQ3 (2,1-3,9 GB) permiten ejecutar el modelo en servidores sin GPU, adecuado para prototipos y entornos con memoria limitada.
- Generacion de codigo en pipelines de desarrollo: al ser un modelo de 8B con contexto de 32K, puede integrarse en herramientas de autocompletado o revision de codigo ejecutadas en local mediante llama-server.
- Chat conversacional multi-turno: la ventana de 32K tokens permite mantener historiales largos en aplicaciones de asistencia, con la cuantizacion Q8_0 para maxima fidelidad en hardware de 24 GB o superior.
- Evaluacion comparativa de cuantizaciones: las tablas de KL y top-1 publicadas permiten seleccionar el equilibrio tamano/calidad para experimentos de investigacion sobre cuantizacion.
- Despliegue en Apple Silicon: la tabla de hardware incluye Mac Studio M5 Max y M5 Ultra con memoria unificada de 128-512 GB, lo que facilita ejecutar Q8_0 con contexto de 32K en Metal.
- Entornos con memoria muy restringida: IQ1_S (2,12 GB) e IQ2_XXS (2,49 GB) permiten ejecutar el modelo en dispositivos con menos de 4 GB disponibles, a costa de una perdida de calidad significativa.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a los pesos BF16 de referencia, no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,001430 | 98,235% | 0,001289 | 98,431% |
| Q6_K | 6,726 GB | 0,004610 | 96,735% | 0,004184 | 97,343% |
| Q5_K_M | 5,851 GB | 0,007599 | 96,255% | 0,005816 | 96,804% |
| Q4_K_M | 5,028 GB | 0,025368 | 93,402% | 0,023066 | 93,833% |
| IQ4_XS | 4,581 GB | 0,027581 | 93,039% | 0,024024 | 93,765% |
| IQ4_XS-imat | 4,562 GB | 0,035033 | 92,353% | 0,032134 | 92,863% |
| Q2_K | 3,282 GB | 0,194131 | 82,554% | 0,184509 | 83,667% |

| Cuantizacion | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,001321 | 98,696% |
| Q6_K | 6,726 GB | 0,004262 | 97,902% |
| Q4_K_M | 5,028 GB | 0,023227 | 95,157% |
| Q2_K | 3,282 GB | 0,287853 | 84,363% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta redistribucion.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 2,12 GB (IQ1_S) hasta 8,71 GB (Q8_0) solo para los pesos; hay que anadir la memoria para el contexto (32K tokens) y el estado de la KV cache.
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: si, con Q4_K_M (5,03 GB) o IQ4_XS (4,59 GB) en GPUs de 8 GB o mas; Q8_0 requiere 24 GB o mas para contexto de 32K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256-512 GB) con Q8_0 y contexto de 32K.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o superior; compilacion con -DGGML_CUDA=ON para NVIDIA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-8B-GGUF | 8,19B | 32K | GGUF | Apache 2.0 | Redistribucion cuantizada con metricas KL publicadas |
| Qwen/Qwen3-8B | 8,19B | no disponible en esta ficha | safetensors (BF16) | Apache 2.0 | Modelo base original |
| Otras cuantizaciones GGUF de Qwen3-8B | 8,19B | 32K | GGUF | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

La model card menciona "rivals" en BENCHMARKS.md, pero los datos de esos rivales no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad medible en cuantizaciones bajas: Q2_K cae a 82,55% de acuerdo top-1 en WikiText-2 y 84,36% en chat; por debajo de 4,5 bits por peso el autor advierte que son para uso con memoria limitada.
- Varios archivos estan marcados como "pending" (IQ2_M, Q4_K_S, IQ4_NL, Q3_K_M, IQ2_S, IQ3_M, IQ3_S, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S), con tipos de tensor ajustados al tamano de una cuantizacion publica equivalente; pueden no estar finalizados.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta documentado en esta redistribucion.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta model card.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia incluido en LICENSE y citarse el modelo base segun su model card.
- Requiere llama.cpp en el commit indicado o superior; versiones anteriores pueden no cargar correctamente las plantillas de chat (flag --jinja).
- No se documentan capacidades de tool calling, agentes ni modo thinking para esta redistribucion; conviene verificar en la model card del modelo base antes de usarla en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/BENCHMARKS.md
- Repositorio XylolabsInc/tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
