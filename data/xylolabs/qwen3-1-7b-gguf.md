# Xylolabs/Qwen3-1.7B-GGUF

## Resumen

Xylolabs/Qwen3-1.7B-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros (~2,03 mil millones contando cabezas y embeddings segun los metadatos del Hub). Lo publica Xylolabs, un tercero independiente, no el equipo de Qwen, y esta pensado para su uso directo con llama.cpp y derivados (Ollama, LM Studio, etc.) en hardware modesto.

El valor practico del repositorio esta en la amplitud de niveles de cuantizacion ofrecidos, desde formatos IQ1_S e IQ2_XS de alrededor de 0,5-0,7 GB hasta Q8_0 de 2,17 GB, con calibracion imatrix y una tabla exhaustiva de divergencia KL y coincidencia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. Eso permite elegir el compromiso exacto entre calidad y memoria en funcion del dispositivo.

Es relevante ahora porque Qwen3-1.7B es uno de los modelos pequenos mas populares para entornos locales y de borde, y estas cuantizaciones lo hacen ejecutable en GPUs de 4 GB o memorias unificadas de Apple Silicon con contexto de hasta 32K, sin necesidad de infraestructura de servidor. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (metadatos del Hub); ~1,7B nominales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K en configuracion descrita para Q8_0 (2,2 GB); no disponible el detalle del modelo base en esta ficha |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q2_K, Q3_K_S, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ4_XS (calibradas con imatrix) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: redistribuye cuantizaciones del checkpoint Qwen/Qwen3-1.7B (referencia `70d244cc`). La arquitectura subyacente es el transformer decoder-only de Qwen3 en su variante de 1,7B, con atencion causal estandar y sin mezcla de expertos. Los pesos se generan en formato GGUF compatible con llama.cpp y sus derivados.

La innovacion tecnica del repositorio es el proceso de cuantizacion calibrado con imatrix: se usa un conjunto de calibracion para ponderar la importancia de cada matriz antes de reducir la precision, lo que mejora la fidelidad en bit depths muy bajos (IQ1/IQ2) respecto a cuantizaciones uniformes. El autor publica, ademas, una evaluacion cuantitativa de la fidelidad de cada variante comparando la distribucion de probabilidades con la referencia BF16 (divergencia KL media y coincidencia top-1 en WikiText-2 y prosa reservada), lo que permite validar objetivamente cada nivel de compresion. No se documentan en la informacion disponible datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni innovaciones de despliegue como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional (el repositorio incluye el tag `conversational`).
- Razonamiento y cadenas de pensamiento: el modelo base Qwen3 soporta modo de pensamiento en dos fases; en la model card de esta cuantizacion no se documenta explicitamente, pero el checkpoint base incluye la plantilla de chat de Qwen3.
- Generacion de codigo y matematicas: heredadas del modelo base Qwen3-1.7B (no se detallan metricas en la informacion disponible).
- Integracion con llama.cpp y compatibilidad con endpoints conforme al tag `endpoints_compatible`.
- Multiples niveles de cuantizacion con impacto de calidad medido, lo que permite ajustar el modelo a distintos presupuestos de VRAM.
- Soporte de contexto largo hasta 32K segun la nota de hardware para Q8_0.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil o equipo de escritorio: con la variante Q4_K_M (1,28 GB) o Q5_K_M (1,47 GB) el modelo cabe en GPUs de 4 GB o en Apple Silicon, permitiendo chatbots y asistentes personales sin conexion y con privacidad total del contenido.
- Servicio de autocompletado o generacion de texto en aplicaciones de borde: la variante Q8_0 (2,17 GB) ofrece 97,5% de coincidencia top-1 con la referencia BF16, adecuada cuando la fidelidad prima pero el hardware sigue siendo limitado.
- Generacion de codigo en editor y pipelines de integracion local: Qwen3-1.7B mantiene capacidad de codigo decente para su tamano y las cuantizaciones Q4_K_M o Q5_K_M ofrecen un equilibrio razonable calidad/latencia para asistentes autocompletado.
- Clasificacion, extraccion y resumen de documentos en lotes sobre CPU: las variantes IQ2_S (0,79 GB) o Q2_K (0,88 GB), con KL moderada, permiten desplegar en servidores sin GPU, aunque con mayor perdida de fidelidad que Q4+.
- Evaluacion comparativa de precision de cuantizacion: la tabla KL/top-1 publicada convierte este repositorio en una referencia practica para decidir el bit-depth minimo aceptable en una aplicacion concreta.
- Prototipado rapido con llama-cli o llama-server: el quickstart `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M` permite arrancar en un solo comando y validar prompts antes de pasar a cuantizaciones mayores.
- Educacion e investigacion: ejecutar un LLM moderno en portatiles modestos facilita experimentos de prompting, cadenas de pensamiento y evaluacion basica sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publica la fidelidad de cuantizacion frente al checkpoint BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 0,53 GB | 5,579801 | 16,60% | 4,565877 | 13,69% |
| IQ1_M | 0,55 GB | 4,290259 | 25,65% | 3,537273 | 22,33% |
| IQ2_XXS | 0,59 GB | 4,221411 | 29,09% | 3,397448 | 25,27% |
| IQ2_M | 0,69 GB | 3,256680 | 35,46% | 2,704821 | 34,19% |
| IQ2_XS | 0,73 GB | 1,211903 | 57,13% | 1,431797 | 50,81% |
| IQ3_XXS | 0,77 GB | 2,494167 | 40,34% | 2,347566 | 37,65% |
| IQ2_S | 0,79 GB | 0,869251 | 62,83% | 0,933962 | 59,81% |
| Q2_K | 0,88 GB | 0,535481 | 71,05% | 0,696087 | 65,39% |
| IQ3_S | 1,00 GB | 0,247392 | 79,45% | 0,278682 | 78,22% |
| IQ3_M | 1,03 GB | 0,186669 | 82,36% | 0,203844 | 80,69% |
| IQ4_NL | 1,05 GB | 0,074549 | 88,40% | 0,078751 | 87,86% |
| Q3_K_M | 1,07 GB | 0,173089 | 83,28% | 0,201476 | 80,96% |
| IQ4_XS | 1,18 GB | 0,077986 | 88,36% | 0,083841 | 87,41% |
| Q4_K_S | 1,24 GB | 0,064579 | 89,28% | 0,065105 | 88,60% |
| Q4_K_M | 1,28 GB | 0,060707 | 89,83% | 0,060003 | 89,14% |
| Q5_K_M | 1,47 GB | 0,023418 | 93,45% | 0,023577 | 92,66% |
| Q6_K | 1,67 GB | 0,010279 | 95,67% | 0,009906 | 95,56% |
| Q8_0 | 2,17 GB | 0,003164 | 97,50% | 0,003146 | 97,47% |

Lectura practica: por debajo de IQ2_S la coincidencia top-1 cae por debajo del 63%, un degradado significativo; a partir de IQ4_XS/Q4_K_M se supera el 88-90% de coincidencia, y Q8_0 se acerca al 97,5%.

## Requisitos de hardware

- VRAM estimada de pesos: desde ~0,53 GB (IQ1_S) hasta ~2,17 GB (Q8_0), sin contar overhead de contexto y buffers.
- Configuracion recomendada para calidad alta: Q5_K_M (1,47 GB) o Q6_K (1,67 GB) en GPUs de 4 GB o superiores; Q8_0 (2,17 GB) requiere algo mas de margen, especialmente con contexto largo.
- El README indica que el modelo cabe en GPUs de 4 GB o mas y en Apple Silicon Macs hasta 32K de contexto con `Qwen3-1.7B-Q8_0.gguf` (2,2 GB).
- GPU recomendadas: no se enumeran modelos concretos en la informacion; por memoria, cualquier GPU consumer de 4 GB+ (GTX 1650 4GB, RTX 3050, RTX 4060/4090) es suficiente; en servidor, A100/H100 funcionan pero estan sobredimensionadas para 1,7B.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad GGUF cualquier envoltorio como Ollama o LM Studio; no se documentan vLLM/TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- El autor proporciona una guia de despliegue en Model Zoo con instrucciones para agentes y ejecucion directa con `llama-cli`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-GGUF | ~1,7B (2,03B reportados) | hasta 32K | Apache 2.0 | GGUF en Hub, 23.495 descargas | Cuantizaciones imatrix de Qwen3-1.7B con tabla KL/top-1 |
| Qwen/Qwen3-1.7B (oficial) | ~1,7B | 32K (segun modelo base) | Apache 2.0 | Pesos oficiales en safetensors | Modelo base; sin cuantizaciones GGUF alternativas en esa ficha |
| Repos GGUF de terceros de Qwen3-1.7B (p. ej. loci/QuantFactory) | ~1,7B | 32K | Apache 2.0 | GGUF | Menor documentacion de calibracion imatrix en muchos casos |
| Modelos 1-3B comparables (Llama 3.2 1B/3B, Phi-3.5-mini, Gemma 3 1B) | 1-3,8B | 8K-128K segun modelo | Llama Community / MIT / Gemma Terms | Pesos y cuantizaciones GGUF | Licencias mas restrictivas en Llama y Gemma; Phi MIT |

Comparacion resumida: frente al checkpoint oficial de Qwen3-1.7B, este repositorio ofrece el formato GGUF listo para llama.cpp con distintos niveles de compresion y datos de fidelidad; frente a cuantizaciones no calibradas de terceros, la ventaja es la calibracion imatrix y la documentacion de divergencia KL. Frente a modelos de otros fabricantes del mismo rango, Qwen3-1.7B con licencia Apache 2.0 es mas permisivo que Llama Community License o Gemma Terms.

## Limitaciones y advertencias

- Es un modelo de 1,7B: su capacidad de razonamiento, codigo y conocimiento factual es inferior a modelos de 7B+; esperar alucinaciones en preguntas factuales detalladas.
- Las cuantizaciones extremas (IQ1_S, IQ1_M, IQ2_XXS, IQ2_M, IQ2_XS) tienen coincidencia top-1 por debajo del 60% frente a BF16 y una divergencia KL alta; no son adecuadas para tareas sensibles a la fidelidad.
- La cuantizacion IRQ3_XXS muestra un comportamiento anomalo en la tabla (KL 2,49 y top-1 40,34%), peor que IQ2_S pese a tamaño intermedio; conviene evitarla.
- No se declara la lista de idiomas soportados en este repositorio; la herencia multilingue depende del modelo base Qwen3-1.7B y no esta verificada aqui.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias de ningun tipo; para produccion conviene ejecutar evaluaciones propias sobre los prompts reales.
- Los resultados publicados de KL/top-1 son una medida de fidelidad al modelo base, no de calidad absoluta; no sustituyen a benchmarks de tarea (MMLU, HumanEval, GSM8K), que no se han publicado aqui.
- Riesgo de alucinacion no mitigado por defecto: el modelo base no incluye salvaguardas especificas y las cuantizaciones de baja precision pueden amplificarlo.
- El repositorio tiene 0 likes y esta mantenido por un tercero; conviene fijar un hash o version concreta del archivo GGUF para reproducibilidad en produccion.
- El limite de 32K de contexto mencionado para Q8_0 depende de la memoria disponible; con cuantizaciones mayores o contextos largos en GPUs de 4 GB puede haber OOM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guia de despliegue del autor: https://modelzoo.xylolabs.com/m/qwen3-1.7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Organizacion del autor en GitHub (repo tensix-bfp-gptq, referenciada por el README): https://github.com/XylolabsInc/tensix-bfp-gptq
