# Xylolabs/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs para su ejecucion con llama.cpp en CUDA, Metal o CPU. El modelo subyacente es un transformer denso de 4.022.468.096 parametros (~4B) afinado para instrucciones, y esta ficha cubre los ficheros cuantizados que permiten desplegarlo en hardware de consumo con perdidas de precision medibles y documentadas.

El valor principal de esta publicacion es la tabla de fidelidad frente al GGUF en BF16 de referencia: el autor reporta divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, con 40, 20 y 20 fragmentos de 512 tokens respectivamente. Esto permite elegir el nivel de cuantizacion en funcion del presupuesto de memoria y de la degradacion tolerable, algo poco habitual en repositorios GGUF de terceros. Incluye tambien ficheros imatrix (7,77 MB cada uno) para cuantizaciones guiadas por importancia.

El repositorio ocupa 37,0 GB y contiene 18 variantes que van desde Q8_0 (4,28 GB) hasta IQ1_S (1,06 GB). La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecucion del autor; no se declara un maximo distinto) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros sidecar imatrix |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros afinado para instrucciones. Esta publicacion no entrena ningun modelo nuevo: genera cuantizaciones GGUF del checkpoint original mediante llama.cpp, con ficheros imatrix (`Qwen3-4B-Instruct-2507-c.imatrix` y `Qwen3-4B-Instruct-2507-imat.imatrix`, 7,77 MB cada uno) que guian la asignacion de bits en las cuantizaciones de baja precision.

El detalle tecnico relevante es la reconstruccion de Q8_0 con OBS/GPTQ por bloques, registrada en el changelog con fecha 2026-12-06. Las metricas de fidelidad se obtuvieron con llama.cpp en el commit cd959ba y comparan cada cuantizacion contra el GGUF BF16 del modelo base. No se proporcionan en la informacion disponible datos sobre el dataset de entrenamiento del modelo original, numero de tokens, ni si hubo RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, segun el pipeline declarado (text-generation) y la etiqueta `conversational`.
- Razonamiento multi-turno: el ejemplo de ejecucion del autor emplea `--jinja` con una ventana de 32.768 tokens, lo que indica soporte de plantilla de chat y contexto largo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere uso tras APIs compatibles con el formato de chat.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito. La model card no menciona etiquetas think.

## Casos de uso

- Asistente conversacional local en portatil o estacion de trabajo: con Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) el modelo cabe en GPU de consumo de 4-8 GB y mantiene un acuerdo top-1 del 93,20% y 96,33% respectivamente en el conjunto de chat, suficiente para chat multi-turno con 32.768 tokens de contexto.
- Servicio de generacion de texto en CPU sin GPU: las variantes IQ3_M (1,96 GB) o Q3_K_M (2,08 GB) permiten servir el modelo en servidores sin acelerador, aceptando una caida de acuerdo top-1 hasta ~84-87% en held-out.
- Evaluacion comparativa de cuantizaciones: la tabla KL/top-1 del autor permite elegir la variante optima para un presupuesto de VRAM concreto sin reejecutar la evaluacion; util en pipelines de seleccion de modelo para despliegue.
- Prototipado de aplicaciones RAG o resumen de documentos: el contexto de 32.768 tokens y la licencia Apache 2.0 hacen viable integrar el modelo en prototipos comerciales sin coste de licencia.
- Generacion de codigo y texto tecnico en entornos aislados (air-gapped): el formato GGUF con llama-server funciona sin conexion a servicios externos, con Q6_K (3,31 GB) como compromiso de calidad (96,92% top-1 held-out).
- Fine-tuning ligero o destilacion sobre salidas del modelo: al estar disponible el checkpoint BF16 de referencia y las cuantizaciones, se puede usar Q8_0 (4,28 GB, 98,33% top-1 held-out) como aproximacion practica al modelo original para generar datos sinteticos.
- Despliegue en dispositivos Apple Silicon: llama.cpp con Metal y `-ngl 99` permite cargar Q4_K_M o Q5_K_M completos en GPU unificada de 8-16 GB.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente al GGUF BF16 del modelo base, evaluadas con llama.cpp cd959ba sobre 40 fragmentos de WikiText-2, 20 de chat y 20 held-out, todos de 512 tokens. No se publican resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001135 | 97,98% | 0,001029 | 98,41% | 0,001171 | 98,33% |
| Q6_K | 3,31 GB | 0,003562 | 96,83% | 0,003293 | 97,08% | 0,004247 | 96,92% |
| Q5_K_M | 2,89 GB | 0,008654 | 95,78% | 0,007662 | 96,33% | 0,008508 | 96,00% |
| Q4_K_M | 2,50 GB | 0,025232 | 93,22% | 0,025308 | 93,20% | 0,028534 | 92,49% |
| Q4_K_S | 2,38 GB | 0,029255 | 92,78% | 0,029378 | 92,65% | 0,033345 | 91,88% |
| IQ4_NL | 2,38 GB | 0,034763 | 91,80% | 0,029846 | 92,20% | 0,037214 | 91,37% |
| IQ4_XS | 2,27 GB | 0,034747 | 91,75% | 0,031469 | 92,41% | 0,038051 | 91,33% |
| Q3_K_M | 2,08 GB | 0,091507 | 86,67% | 0,095613 | 87,41% | 0,122130 | 84,41% |
| IQ3_M | 1,96 GB | 0,108891 | 85,68% | 0,094616 | 86,92% | 0,111469 | 84,25% |
| IQ3_S | 1,90 GB | 0,114534 | 85,39% | 0,096059 | 86,65% | 0,118058 | 84,12% |
| IQ3_XXS | 1,67 GB | 0,223205 | 80,73% | 0,195760 | 81,92% | 0,255444 | 77,33% |
| Q2_K | 1,67 GB | 0,318030 | 76,89% | 0,299582 | 78,16% | 0,425826 | 70,82% |
| IQ2_M | 1,51 GB | 0,396547 | 73,55% | 0,345230 | 76,04% | 0,468907 | 69,08% |
| IQ2_S | 1,42 GB | 0,518591 | 70,08% | 0,470756 | 71,43% | 0,641448 | 63,78% |
| IQ2_XS | 1,35 GB | 0,603497 | 68,03% | 0,571938 | 69,00% | 0,774259 | 60,39% |
| IQ2_XXS | 1,25 GB | 0,996246 | 58,70% | 0,968939 | 58,57% | 1,320591 | 49,06% |
| IQ1_M | 1,13 GB | 1,567235 | 49,39% | 1,783026 | 44,78% | 2,250679 | 32,73% |
| IQ1_S | 1,06 GB | 2,632436 | 34,98% | 3,184695 | 27,84% | 3,972533 | 16,57% |

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto de 32.768 tokens): aproximadamente 4,5-5 GB con Q8_0, 3,5-4 GB con Q6_K, 3-3,5 GB con Q5_K_M, 2,6-3 GB con Q4_K_M y menos de 2 GB con cuantizaciones IQ3 o inferiores.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para carga completa con contexto largo; A100/H100 solo si se sirven muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, desde 4 GB de VRAM con Q4_K_M o IQ4_XS; en 8 GB caben Q6_K y Q8_0 con contexto moderado.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y cualquier runtime que consuma GGUF; el autor indica llama.cpp en el commit caea914e9d05153aa32b96a846dca543e7cb16be o posterior.
- Comando de referencia del autor: `llama-server -m Qwen3-4B-Instruct-2507-Q4_K_M.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-GGUF | ~4B | 32.768 (ejemplo del autor) | GGUF | Apache 2.0 | 18 cuantizaciones con metricas KL/top-1 publicadas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible en esta ficha | safetensors (original) | Apache 2.0 | Modelo base de referencia en BF16 |
| Otras cuantizaciones GGUF de Qwen3-4B-Instruct-2507 | ~4B | no disponible | GGUF | Apache 2.0 | El autor menciona "rivals" en BENCHMARKS.md, sin datos en la informacion disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a modelos de otros autores.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q4_K_M degradan de forma notable la fidelidad: Q3_K_M baja a 84,41% de top-1 en held-out y Q2_K a 70,82%; por debajo de IQ2_M el modelo pierde mas de la mitad de su acuerdo top-1 y no es recomendable para produccion.
- Las metricas publicadas son de divergencia respecto al BF16, no de calidad de tarea; un KL bajo no garantiza buen rendimiento en razonamiento o codigo.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 4B: no se documentan mecanismos de mitigacion ni evaluaciones de factualidad.
- El contexto de 32.768 tokens aparece en el ejemplo de ejecucion; no se declara explicitamente como maximo soportado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el repo incluye un fichero NOTICE cuyas condiciones no se detallan en la informacion disponible.
- El repositorio pesa 37,0 GB por incluir 18 variantes; descargar solo el fichero GGUF necesario.
- No se documenta soporte de tool calling ni de modo de razonamiento; no asumir su disponibilidad sin verificar con el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
