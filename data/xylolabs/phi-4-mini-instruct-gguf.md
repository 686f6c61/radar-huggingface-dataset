# Xylolabs/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs para su uso con llama.cpp y el resto del ecosistema GGUF (Ollama, LM Studio, text-generation-webui, entre otros). El modelo base es un transformer denso de aproximadamente 3.836 millones de parametros (3,84 B) desarrollado por Microsoft, orientado a generacion de texto conversacional, razonamiento, codigo y matematicas en un formato compacto apto para equipos de consumo.

La relevancia de esta publicacion reside en la calibracion con importance matrix (imatrix) y en la cobertura completa de rangos de cuantizacion: desde IQ1_S (1,16 GB) hasta Q8_0 (4,08 GB), pasando por Q2_K, Q3_K_M, Q4_K_M, Q5_K_M y Q6_K. El autor publica metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16, lo que permite elegir el compromiso tamano/calidad con datos objetivos en lugar de estimaciones.

El modelo cuantizado se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en productos, y esta disenado para ejecutarse en GPUs de 6 GB o superiores y en Macs con Apple Silicon con contextos de hasta 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct de Microsoft) |
| Parametros totales | 3.836.021.856 (aproximadamente 3,84 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K tokens (segun la model card del cuantizado) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q2_K, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-mini-instruct, es un transformer denso de aproximadamente 3,84 B de parametros. Esta ficha corresponde a una derivacion cuantizada: no se ha reentrenado el modelo, sino que se han aplicado tecnicas de cuantizacion post-entrenamiento con matrices de importancia (imatrix) calibradas sobre datos de calibracion, lo que permite reducir el numero de bits por peso manteniendo la fidelidad de la distribucion de salida.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se especifican en la informacion proporcionada. La model card del cuantizado documenta el proceso de evaluacion: divergencia KL media y coincidencia top-1 frente a una referencia BF16 en WikiText-2 y en prosa reservada (held-out), con resultados que van desde 2,89 de KL en IQ1_S hasta 0,0035 en Q8_0. El 2026-12-09 se reconstruyo Q4_K_M con una nueva importance matrix.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat (tag "conversational").
- Razonamiento y resolucion de problemas de complejidad media, incluyendo matematicas.
- Generacion y comprension de codigo en lenguajes habituales.
- Instrucciones en lenguaje natural y seguimiento de formato.
- Ejecucion local en llama.cpp y runtimes compatibles con GGUF (Ollama, LM Studio, llama-cpp-python, entre otros).
- Contexto de hasta 32K tokens segun la model card del cuantizado.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento extendido (etiquetas think) para este modelo base.

## Casos de uso

- Asistente conversacional local en portatil: con Q4_K_M (2,67 GB) o Q5_K_M (2,81 GB) el modelo cabe en GPUs de 6-8 GB y en Macs con Apple Silicon, permitiendo un chatbot privado sin conexion con contexto de hasta 32K tokens.
- Generacion de codigo en entornos con recursos limitados: la cuantizacion Q6_K (3,16 GB) mantiene una coincidencia top-1 del 92,51% en held-out frente a BF16, adecuada para autocompletado y explicacion de codigo en IDE locales.
- Procesamiento por lotes en CPU: las variantes IQ2_M (1,51 GB) o Q3_K_M (2,12 GB) permiten ejecutar el modelo en servidores sin GPU para tareas de clasificacion, resumen o extraccion de informacion donde la latencia no es critica.
- Prototipado rapido de aplicaciones LLM: al estar en GGUF y bajo licencia MIT, se puede integrar en pipelines de desarrollo con llama-cli o llama-server sin depender de APIs externas ni de aprovisionamiento de GPU dedicada.
- Educacion e investigacion: el rango completo de cuantizaciones con metricas KL publicadas permite estudiar el impacto de la cuantizacion en la calidad del modelo de forma reproducible.
- Despliegue en dispositivos perifericos o edge: IQ1_S (1,16 GB) e IQ2_XXS (1,30 GB) posibilitan inferencia en hardware muy restringido, aceptando una perdida notable de calidad (30,98% y 49,41% de coincidencia top-1 en WikiText-2 respectivamente).
- Evaluacion comparativa de tecnicas de cuantizacion: las metricas publicadas (KL y top-1) sirven como referencia para validar otros pipelines de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card del cuantizado publica metricas de fidelidad frente a la referencia BF16 (divergencia KL media y coincidencia top-1) en WikiText-2 y en prosa reservada. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,16 GB | 2,889930 | 30,98% | 3,557996 | 21,48% |
| IQ1_M | 1,21 GB | 2,374895 | 33,90% | 2,679157 | 28,90% |
| IQ2_XXS | 1,30 GB | 1,285499 | 49,41% | 1,539358 | 43,38% |
| IQ2_XS | 1,39 GB | 0,947987 | 54,69% | 1,057597 | 51,78% |
| IQ2_S | 1,49 GB | 0,793634 | 56,48% | 0,725191 | 59,50% |
| IQ2_M | 1,51 GB | 0,657211 | 59,02% | 0,714306 | 59,12% |
| IQ3_XXS | 1,68 GB | 0,383615 | 68,38% | 0,358735 | 69,98% |
| Q2_K | 1,73 GB | 0,569702 | 62,98% | 0,597137 | 63,81% |
| IQ3_S | 1,90 GB | 0,186840 | 76,90% | 0,190669 | 77,93% |
| IQ3_M | 2,02 GB | 0,159748 | 78,46% | 0,146835 | 80,48% |
| Q3_K_M | 2,12 GB | 0,113649 | 82,03% | 0,114701 | 82,20% |
| IQ4_XS | 2,22 GB | 0,069340 | 85,73% | 0,061631 | 86,32% |
| IQ4_NL | 2,33 GB | 0,068407 | 86,00% | 0,060924 | 86,47% |
| Q4_K_S | 2,35 GB | 0,059689 | 86,34% | 0,048213 | 87,89% |
| Q4_K_M | 2,67 GB | 0,063527 | 84,31% | 0,037154 | 89,72% |
| Q5_K_M | 2,81 GB | 0,050209 | 86,20% | 0,025609 | 91,22% |
| Q6_K | 3,16 GB | 0,045848 | 86,25% | 0,020520 | 92,51% |
| Q8_0 | 4,08 GB | 0,003487 | 96,18% | 0,002397 | 97,36% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB (IQ1_S) hasta 4,1 GB (Q8_0) solo para los pesos; hay que anadir el overhead de la KV cache, que crece con el contexto (hasta 32K tokens).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; la model card indica compatibilidad con GPUs de 6 GB+ y Macs con Apple Silicon para Q8_0 (4,1 GB) con contexto de hasta 32K.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB (por ejemplo, RTX 3060, RTX 4060, RTX 2070) usando Q4_K_M o Q5_K_M con margen para la KV cache; Q8_0 requiere al menos 6 GB libres.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-GGUF (Xylolabs) | 3,84 B | Hasta 32K | GGUF, IQ1_S a Q8_0 con imatrix | MIT | Metricas KL/top-1 publicadas por cuantizacion |
| microsoft/Phi-4-mini-instruct (original) | 3,84 B | No disponible en esta ficha | Safetensors (BF16) | MIT | Modelo base de referencia; requiere GPU con mas VRAM |
| Otras cuantizaciones GGUF de Phi-4-mini-instruct | 3,84 B | Depende del runtime | GGUF | MIT | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria para una comparativa cuantitativa.

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS) presentan una perdida de fidelidad muy alta: coincidencia top-1 de 30,98%, 33,90% y 49,41% en WikiText-2, lo que las hace inadecuadas para tareas que requieran precision.
- El modelo base puede alucinar, especialmente en tareas de conocimiento factual o con contextos ambiguos; no se han documentado en esta ficha mecanismos especificos de mitigacion.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada; conviene validar el comportamiento en castellano antes de desplegarlo en produccion.
- El contexto maximo de 32K tokens depende del runtime y de la memoria disponible; con cuantizaciones grandes y contextos largos la KV cache puede exceder la VRAM de GPUs de 6 GB.
- La licencia MIT del cuantizado permite uso comercial, pero se recomienda revisar tambien las condiciones del modelo base microsoft/Phi-4-mini-instruct.
- El repositorio ocupa 37,1 GB porque incluye todas las variantes de cuantizacion; descargar solo el archivo necesario.
- No se documentan capacidades de tool calling, agentes ni vision en la informacion disponible; no asumirlas en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (assets y pipeline tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
