# Xylolabs/Qwen3.5-2B-GGUF

## Resumen

Xylolabs/Qwen3.5-2B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen3.5-2B, desarrollado por Qwen (Alibaba) y redistribuido por Xylolabs. El modelo base es un decoder de texto causal de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) que, segun la model card, integra un encoder de vision en el modelo original; esta version GGUF elimina la torre de vision y el bloque MTP para ejecutarse en llama.cpp sobre CUDA, Metal o CPU.

La relevancia de esta ficha radica en que ofrece 21 niveles de cuantizacion (desde Q8_0 de 2,012 GB hasta IQ2_XXS de 0,772 GB) con metricas de divergencia KL frente a BF16 sobre WikiText-2, chat y texto reservado, lo que permite elegir el equilibrio exacto entre tamano y fidelidad. Todos los ficheros caben en una GPU de 24 GB con contexto de 32K, y la model card recomienda Q8_0 cuando hay 24 GB o mas de memoria.

El modelo base Qwen3.5-2B se presenta como un modelo multimodal de fusion temprana con arquitectura hibrida (Gated Delta Networks combinados con Mixture-of-Experts disperso), entrenado con RL a escala de millones de agentes y con cobertura de 201 idiomas y dialectos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision en el modelo base; arquitectura hibrida Gated Delta Networks + Mixture-of-Experts disperso segun la model card de Qwen3.5. La version GGUF omite la torre de vision y el bloque MTP |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 B) |
| Parametros activos | No disponible (la model card menciona MoE disperso en la familia Qwen3.5, pero no detalla el numero de parametros activos para la variante de 2B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecucion de la model card; no se especifica el maximo nativo) |
| Tipos de cuantizacion | 21 niveles: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | No disponible en los metadatos del repo; la model card de Qwen3.5 declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye ficheros mmproj en BF16 y Q8_0 para entrada multimodal |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un modelo de lenguaje causal con encoder de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). Segun la model card upstream, la familia Qwen3.5 emplea una arquitectura hibrida que combina Gated Delta Networks con Mixture-of-Experts disperso para conseguir inferencia de alto rendimiento con baja latencia y coste. El entrenamiento multimodal usa fusion temprana sobre tokens multimodales, y el post-entrenamiento incluye RL escalado a entornos de millones de agentes con distribuciones de tareas progresivamente complejas. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

La version GGUF de Xylolabs es una cuantizacion del modelo base: elimina la torre de vision y el bloque MTP del checkpoint original y genera 21 variantes con distintos esquemas de cuantizacion. La model card indica que las variantes IQ3_M, IQ3_S, Q2_K, Q4_0, Q4_K_S y Q5_K_M se actualizaron con OBS/GPTQ (optimizacion basada en observacion de pesos) y que todas las rung se reevaluaron. Se proporcionan metricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, chat y texto reservado, lo que permite auditar la perdida de fidelidad de cada nivel. El fichero BF16 completo (3,78 GB) se elimino el 2026-12-17.

## Capacidades

- Generacion de texto en modo conversacional (tag `conversational`), con soporte de plantilla Jinja (`--jinja` en llama-server).
- Razonamiento, codigo, matematicas y comprension visual en el modelo base Qwen3.5-2B; en esta version GGUF la vision requiere pasar el fichero `mmproj` correspondiente a `llama-mtmd-cli`.
- Soporte de tool calling y function calling heredado del modelo base (la model card upstream menciona benchmarks de agentes y codigo).
- Razonamiento multi-paso y uso en entornos de agentes, segun el entrenamiento con RL a escala de agentes descrito por Qwen.
- Capacidades multilingues: la model card upstream declara 201 idiomas y dialectos; los metadatos del repo GGUF no listan idiomas.
- Modo de pensamiento (thinking): la model card upstream de Qwen3.5 no detalla etiquetas think en la informacion proporcionada; no disponible para esta variante.
- Entrada multimodal (imagen) mediante los ficheros `mmproj-Qwen3.5-2B-BF16.gguf` o `mmproj-Qwen3.5-2B-Q8_0.gguf` con `llama-mtmd-cli`.

## Casos de uso

- Prototipado local en portatil o estacion de trabajo sin GPU dedicada: con cuantizaciones IQ2_XXS (0,772 GB) o Q2_K (1,005 GB) el modelo cabe en CPU y permite iterar sobre prompts y plantillas antes de pasar a produccion.
- Asistente conversacional embebido en aplicaciones de escritorio: la variante Q4_K_M (1,340 GB) con KL de 0,008638 sobre WikiText-2 ofrece un equilibrio razonable entre calidad y huella de memoria para chats multi-turno con contexto de hasta 32K tokens.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y la plantilla Jinja permiten integrar el modelo en flujos automatizados de revision de codigo o generacion de tests, ejecutandolo en llama-server con `--jinja`.
- Analisis de documentos con imagenes: usando `llama-mtmd-cli` y el fichero `mmproj-Qwen3.5-2B-Q8_0.gguf` se puede procesar capturas, diagramas o paginas escaneadas junto con texto, aprovechando el encoder de vision del modelo base.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas en BENCHMARKS.md permiten seleccionar el nivel de cuantizacion optimo para un presupuesto de VRAM concreto sin reentrenar ni revalidar manualmente.
- Despliegue en GPU de 24 GB con contexto largo: la model card indica que todos los ficheros caben en 24 GB con 32K de contexto, y recomienda Q8_0 (2,012 GB) cuando hay memoria suficiente, adecuado para servir cargas concurrentes con vLLM-compatible endpoints o llama-server.
- Fine-tuning y experimentacion academica: al ser un modelo de 1,88 B bajo Apache 2.0, sirve como base para ajuste fino especifico de tarea en entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL frente a BF16 sobre WikiText-2, chat y texto reservado para cada nivel de cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|
| Q8_0 | 2,012 GB | 0,001003 | 0,001141 | 0,001221 |
| Q6_K | 1,575 GB | 0,003011 | 0,003318 | 0,003675 |
| Q5_K_M | 1,435 GB | 0,004360 | 0,005393 | 0,005634 |
| Q5_K_S | 1,388 GB | 0,004772 | 0,006337 | 0,006703 |
| Q4_K_M | 1,340 GB | 0,008638 | 0,010258 | 0,010763 |
| Q4_K_S | 1,224 GB | 0,015275 | 0,021465 | 0,020324 |
| Q4_0 | 1,218 GB | 0,016046 | 0,022093 | 0,021395 |
| IQ4_NL | 1,217 GB | 0,016605 | 0,023336 | 0,022375 |
| IQ4_XS | 1,173 GB | 0,030864 | 0,037144 | 0,037749 |
| Q3_K_L | 1,152 GB | 0,037412 | 0,051320 | 0,045021 |
| Q3_K_M | 1,111 GB | 0,040729 | 0,058417 | 0,057588 |
| IQ3_M | 1,064 GB | 0,056207 | 0,070682 | 0,069500 |
| IQ3_S | 1,055 GB | 0,058617 | 0,073439 | 0,072874 |
| Q3_K_S | 1,034 GB | 0,065940 | 0,086921 | 0,089472 |
| IQ3_XS | 1,031 GB | 0,075598 | 0,098208 | 0,099789 |
| Q2_K | 1,005 GB | 0,083120 | 0,113319 | 0,108705 |
| IQ3_XXS | 0,934 GB | 0,089848 | 0,119437 | 0,121834 |
| IQ2_M | 0,863 GB | 0,154919 | 0,198754 | 0,213733 |
| IQ2_S | 0,836 GB | 0,303472 | 0,385462 | 0,435679 |
| IQ2_XS | 0,829 GB | 0,339047 | 0,419821 | 0,475441 |
| IQ2_XXS | 0,772 GB | 0,344426 | 0,491696 | 0,497966 |

El acuerdo top-1 completo, con todos los ficheros y rivales, se publica en `BENCHMARKS.md` dentro del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,77 GB (IQ2_XXS) y 2,01 GB (Q8_0) solo para pesos; a ello hay que sumar la cache KV, que con 32K de contexto y arquitectura hibrida no esta cuantificada en la informacion disponible.
- GPU recomendadas: la model card indica que todos los ficheros caben en una GPU de 24 GB (por ejemplo, RTX 4090, RTX 3090, A10G, L4 o A100/H100) con contexto de 32K. Para GPUs de 24 GB o mas recomienda Q8_0.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer con 4-8 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o superiores con contexto moderado; en CPU tambien es viable con las variantes IQ2/IQ3.
- Opciones de despliegue: llama.cpp (b12343 o posterior, con `llama-server` y `llama-mtmd-cli`), Ollama (formato GGUF compatible), y servidores compatibles con endpoints al estilo OpenAI (el repo incluye el tag `endpoints_compatible`). vLLM y TGI no se mencionan para esta variante GGUF; el modelo base en Transformers si es compatible con vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-2B-GGUF | 1,88 B | 32K (ejemplo de la model card) | KL 0,001-0,344 segun cuantizacion; sin benchmarks estandar publicados | Apache 2.0 | Hugging Face, 44.177 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 1,88 B | No especificado | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Qwen3-VL (familia) | No disponible | No disponible | La model card de Qwen3.5 indica que la supera en razonamiento, codigo, agentes y vision | No disponible | Hugging Face |

No se dispone de datos de benchmarks estandar ni de comparativas con modelos de otros fabricantes en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas como Llama 3.2 1B/3B o Gemma 3 2B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base Qwen3.5 declara cobertura de 201 idiomas, pero no se documentan sesgos especificos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como modelo de 1,88 B, es esperable una tasa de alucinacion superior a modelos de mayor tamano, aunque no hay datos para cuantificarlo.
- Limitaciones de contexto o idioma: la model card del repo GGUF no lista idiomas soportados; la cobertura de 201 idiomas proviene de la model card upstream y no se ha verificado en esta variante cuantizada. El contexto de 32K es el valor del ejemplo de ejecucion, no necesariamente el maximo nativo.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; revisar los ficheros LICENSE y NOTICE del repositorio.
- Caveats para produccion: las cuantizaciones por debajo de Q4_K_M muestran incrementos notables de KL (Q3_K_S ya supera 0,065 en WikiText-2 e IQ2_XXS alcanza 0,344); para produccion se recomienda Q5_K_M o superior. La version GGUF omite la torre de vision y el bloque MTP, por lo que no reproduce exactamente el comportamiento multimodal del modelo base. Requiere llama.cpp b12343 o posterior para cargar el conjunto completo de ficheros. El fichero BF16 completo se elimino el 2026-12-17.
- El modelo base esta orientado, segun su model card, a prototipado, ajuste fino especifico y fines de investigacion o desarrollo, no a despliegues de alta exigencia sin validacion adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Implementacion de llama.cpp para qwen35: https://github.com/ggml-org/llama.cpp/blob/b12343/src/models/qwen35.cpp#L81-L94
- Repositorio tensix-bfp-gptq de Xylolabs (activos y referencia de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (acuerdo top-1 completo): incluido en el repositorio Hugging Face del modelo
