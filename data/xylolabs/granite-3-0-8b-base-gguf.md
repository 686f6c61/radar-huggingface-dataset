# Xylolabs/granite-3.0-8b-base-GGUF

## Resumen

`Xylolabs/granite-3.0-8b-base-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, publicada por Xylolabs para su uso con `llama.cpp`. El modelo original es un transformer decoder-only de 8.170.835.968 parametros orientado a generacion de texto, y esta version cuantizada cubre un rango de 18 ficheros desde `IQ1_S` (1,836 GB) hasta `Q8_0` (8,684 GB), calibrados con matrices de importancia (imatrix).

Su relevancia practica reside en que permite ejecutar un modelo de 8B en GPUs de consumo y Apple Silicon con requisitos de memoria reducidos: la variante `Q8_0` ocupa 8,7 GB y, segun la model card, cabe en GPUs de 12 GB o mas con hasta 32K de contexto. La cuantizacion `Q4_K_M` (4,943 GB) retiene un 93,59 % de top-1 frente a la referencia BF16/F16 en WikiText-2, lo que la convierte en el punto de equilibrio habitual entre calidad y huella de memoria.

Al tratarse de un modelo **base** (no instruct), no incorpora plantilla de chat ni ajuste por instrucciones: esta pensado para continuacion de texto, fine-tuning posterior o como punto de partida para derivados. La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base, sin ajuste por instrucciones) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K segun la model card (con `Q8_0` en GPUs de 12 GB o mas) |
| Tipos de cuantizacion | GGUF: `IQ1_S`, `IQ1_M`, `IQ2_XXS`, `IQ2_XS`, `IQ2_S`, `IQ2_M`, `Q2_K`, `IQ3_XXS`, `IQ3_S`, `IQ3_M`, `Q3_K_M`, `IQ4_XS`, `IQ4_NL`, `Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0` |
| Idiomas soportados | No disponible en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo subyacente, `ibm-granite/granite-3.0-8b-base`, es un transformer decoder-only de 8,17B parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; al ser una variante *base*, no se espera ajuste por preferencias.

La aportacion tecnica de esta publicacion es exclusivamente la cuantizacion: Xylolabs genera ficheros GGUF calibrados con **imatrix** (matrices de importancia) para `llama.cpp`, lo que mejora la fidelidad de las cuantizaciones de baja precision respecto a la cuantizacion uniforme. La model card reporta divergencia KL y acuerdo top-1 frente a la referencia BF16/F16, evaluados con `-ngl 99 -c 512` sobre WikiText-2 (80 chunks de calibracion, 40 chunks held-out).

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (modelo base, sin formato de chat).
- Razonamiento y generacion de codigo heredados del modelo original de IBM, aunque sin ajuste instruct las respuestas no siguen instrucciones de forma fiable.
- Capacidad multilingue: no disponible en los metadatos; depende del modelo base.
- No soporta tool calling ni function calling de forma nativa (es un modelo base).
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No incluye vision, audio ni otras modalidades.
- Apta como base para fine-tuning (SFT, LoRA) y para tareas de perplexity scoring.

## Casos de uso

- **Fine-tuning especifico de dominio**: usar `Q8_0` o `Q6_K` como referencia de calidad y el modelo original en BF16 para entrenar adaptadores LoRA sobre corpus propios (legal, medico, industrial) sin coste de licencia.
- **Generacion de texto en local con recursos limitados**: desplegar `Q4_K_M` (4,9 GB) en una RTX 3060 de 12 GB o un Mac con Apple Silicon para tareas de continuacion de texto y prototipado offline.
- **Evaluacion de perplexity y scoring de textos**: emplear las variantes GGUF con `llama.cpp` para medir la probabilidad de secuencias en pipelines de filtrado de datos o deteccion de anomalias textuales.
- **Servidor de inferencia ligero**: servir el modelo con `llama-server` en una maquina con 12 GB de VRAM para hasta 32K de contexto, integrandolo en aplicaciones internas mediante la API compatible con OpenAI que expone `llama.cpp`.
- **Investigacion sobre cuantizacion**: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para estudiar el compromiso entre tamano de fichero, divergencia KL y acuerdo top-1 en un modelo de 8B.
- **Generacion de datos sinteticos**: usar el modelo base para producir continuaciones de texto a gran escala en un cluster modesto, aprovechando las variantes `IQ3_M` (3,7 GB) o `Q4_K_S` (4,7 GB) para maximizar throughput por GPU.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a BF16/F16) sobre WikiText-2:

| Quant | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| `Q8_0` | 8,684 GB | 0,0011 | 98,15 % | 0,0014 | 97,88 % |
| `Q6_K` | 6,705 GB | 0,0030 | 97,26 % | 0,0032 | 96,87 % |
| `Q5_K_M` | 5,797 GB | 0,0061 | 96,16 % | 0,0062 | 95,93 % |
| `Q4_K_M` | 4,943 GB | 0,0193 | 93,59 % | 0,0188 | 92,95 % |
| `Q4_K_S` | 4,686 GB | 0,0226 | 93,39 % | 0,0226 | 92,10 % |
| `IQ4_NL` | 4,672 GB | 0,0263 | 93,01 % | 0,0269 | 91,54 % |
| `IQ4_XS` | 4,428 GB | 0,0274 | 92,83 % | 0,0278 | 91,33 % |
| `Q3_K_M` | 3,997 GB | 0,0677 | 89,00 % | 0,0813 | 86,37 % |
| `IQ3_M` | 3,739 GB | 0,0824 | 88,09 % | 0,0939 | 84,73 % |
| `IQ3_S` | 3,615 GB | 0,0848 | 87,70 % | 0,0996 | 84,46 % |
| `IQ3_XXS` | 3,201 GB | 0,1393 | 84,16 % | 0,1744 | 79,60 % |
| `Q2_K` | 3,104 GB | 0,1997 | 81,50 % | 0,3034 | 73,53 % |
| `IQ2_M` | 2,837 GB | 0,3235 | 76,95 % | 0,3928 | 70,10 % |
| `IQ2_S` | 2,622 GB | 0,3981 | 74,26 % | 0,5514 | 64,69 % |
| `IQ2_XS` | 2,501 GB | 0,4861 | 72,17 % | 0,7748 | 59,41 % |
| `IQ2_XXS` | 2,266 GB | 0,5668 | 69,50 % | 1,1332 | 50,73 % |
| `IQ1_M` | 1,997 GB | 0,9059 | 61,49 % | 1,7731 | 38,89 % |
| `IQ1_S` | 1,836 GB | 1,3450 | 53,94 % | 2,3741 | 29,62 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: desde ~2 GB (`IQ1_S`) hasta ~8,7 GB (`Q8_0`) solo para pesos; anadir el overhead de la cache KV para contextos largos (hasta 32K segun la model card).
- **GPU recomendadas**: la model card indica que `Q8_0` cabe en GPUs de 12 GB o mas; para `Q4_K_M` bastan 8 GB. No se especifican modelos concretos de GPU.
- **Consumer GPU**: si, cabe en tarjetas de 8-12 GB (por ejemplo, gama RTX 3060/4060 y superiores) y en Apple Silicon Macs.
- **Opciones de despliegue**: `llama.cpp` (CLI con `llama-cli -hf Xylolabs/granite-3.0-8b-base-GGUF:Q4_K_M`, y `llama-server`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-base-GGUF` | 8,17B | Hasta 32K | GGUF (18 cuantizaciones) | Apache 2.0 | Cuantizaciones imatrix para `llama.cpp` |
| `ibm-granite/granite-3.0-8b-base` | 8,17B | No disponible | Safetensors (BF16) | Apache 2.0 | Modelo original de IBM; referencia de calidad |
| Otras cuantizaciones GGUF de Granite 3.0 8B | 8,17B | Depende del original | GGUF | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo **base**: no sigue instrucciones ni mantiene formato de chat; usarlo como asistente requiere fine-tuning o plantilla adecuada.
- Riesgo de alucinacion y de continuaciones incoherentes propio de los modelos base sin RLHF.
- Las cuantizaciones por debajo de `Q3_K_M` degradan notablemente la calidad: `IQ2_XXS` cae al 50,73 % de top-1 en held-out e `IQ1_S` al 29,62 %, por lo que no son recomendables para produccion.
- Idiomas soportados no disponibles en los metadatos; conviene validar el comportamiento multilingue antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el copyright de la cuantizacion es de Xylolabs Inc. y Jiyong Youn (2026); conservar el aviso de licencia.
- El repositorio ocupa 71,6 GB por incluir las 18 variantes; descargar solo el fichero necesario.
- No se han publicado benchmarks de tareas estandar; la evaluacion se limita a metricas de fidelidad de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-gguf/
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF/blob/main/accuracy-by-size.csv
