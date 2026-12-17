# Xylolabs/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-GGUF es un repositorio de cuantizaciones GGUF del modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo subyacente es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) orientado a generacion de texto conversacional, con licencia Apache 2.0.

El repositorio ofrece ocho variantes de cuantizacion (desde Q2_K de 1,67 GB hasta Q8_0 de 4,28 GB), generadas con tablas de importancia (imatrix) y evaluadas frente al GGUF BF16 del modelo original mediante divergencia KL y acuerdo top-1 sobre WikiText-2, datos de chat y un conjunto held-out. Esta evaluacion cuantitativa por variante es el principal valor anadido frente a cuantizaciones genericas.

Es relevante ahora porque permite desplegar un modelo instructivo de 4B en hardware de consumo con perdidas de calidad medibles y cuantificadas: por ejemplo, Q4_K_M (2,50 GB) mantiene un 93,22% de acuerdo top-1 en WikiText-2, y Q8_0 alcanza el 97,98%, lo que facilita decisiones informadas de compromiso entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base; se limita a indicar que se trata de cuantizaciones GGUF de Qwen/Qwen3-4B-Instruct-2507. El modelo base es un transformer denso de aproximadamente 4B parametros, ajustado para instrucciones y conversacion (etiqueta `conversational` y `pipeline_tag: text-generation`).

La innovacion tecnica del repositorio esta en el proceso de cuantizacion: se emplean ficheros imatrix sidecar (`Qwen3-4B-Instruct-2507-c.imatrix` y `Qwen3-4B-Instruct-2507-imat.imatrix`, 7,77 MB cada uno) para guiar la cuantizacion con informacion de importancia de activaciones. Las metricas se obtuvieron con llama.cpp en los commits `caea914e9d05153aa32b96a846dca543e7cb16be` (ejecucion) y `cd959ba` (evaluacion), comparando cada cuantizacion contra el GGUF BF16 de referencia sobre 40 fragmentos de WikiText-2, 20 de chat y 20 fragmentos held-out de 512 tokens. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (etiqueta `conversational`).
- Instrucciones y formato de chat mediante plantilla Jinja (el ejemplo de ejecucion usa `--jinja`).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, agentes, modo de razonamiento ni multilingues especificas.

## Casos de uso

- Asistente conversacional local en portatil o estacion de trabajo: con la variante Q4_K_M (2,50 GB) el modelo cabe en GPU de consumo de 4-8 GB de VRAM y ofrece un 93,22% de acuerdo top-1 con el BF16 en WikiText-2, suficiente para chat general sin depender de la nube.
- Despliegue en servidor con llama-server: el ejemplo oficial (`llama-server -m Qwen3-4B-Instruct-2507-Q4_K_M.gguf --jinja -ngl 99 -c 32768`) permite exponer una API compatible con OpenAI en CUDA con contexto de hasta 32.768 tokens.
- Generacion de texto en CPU sin GPU: la variante Q3_K_M (2,08 GB) o IQ4_XS (2,27 GB) permite ejecutar el modelo en equipos sin acelerador, aceptando una perdida de fidelidad medible (86,67% y 91,75% de acuerdo top-1 respectivamente).
- Evaluacion de cuantizaciones en pipelines de investigacion: el repositorio incluye tablas de divergencia KL y acuerdo top-1 por variante, lo que permite seleccionar el punto de operacion optimo (por ejemplo, Q5_K_M con 95,78% de acuerdo top-1 y 2,89 GB) segun las restricciones de memoria.
- Prototipado de aplicaciones conversacionales con presupuesto de memoria muy ajustado: Q2_K (1,67 GB) permite correr el modelo en entornos con menos de 2 GB de VRAM, a costa de un acuerdo top-1 del 76,89% en WikiText-2 y del 70,82% en held-out, adecuado solo para tareas no criticas.
- Integracion en aplicaciones de escritorio con backend llama.cpp: al ser GGUF con `--jinja`, puede incrustarse en herramientas locales (editores, asistentes de terminal) con inferencia en Metal en macOS o CUDA en Linux/Windows.
- Comparativa de calidad frente a otras cuantizaciones: las metricas publicadas (KL y top-1 en tres conjuntos) sirven como referencia para validar cuantizaciones propias del mismo modelo base.

## Benchmarks y rendimiento

Metricas de fidelidad frente al GGUF BF16 de Qwen/Qwen3-4B-Instruct-2507 (llama.cpp `cd959ba`; WikiText-2 con 40 fragmentos, chat con 20, held-out con 20 fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001135 | 97,98% | 0,001029 | 98,41% | 0,001171 | 98,33% |
| Q6_K | 3,31 GB | 0,003562 | 96,83% | 0,003293 | 97,08% | 0,004247 | 96,92% |
| Q5_K_M | 2,89 GB | 0,008654 | 95,78% | 0,007662 | 96,33% | 0,008508 | 96,00% |
| Q4_K_M | 2,50 GB | 0,025232 | 93,22% | 0,025308 | 93,20% | 0,028534 | 92,49% |
| Q4_K_S | 2,38 GB | 0,029255 | 92,78% | 0,029378 | 92,65% | 0,033345 | 91,88% |
| IQ4_XS | 2,27 GB | 0,034747 | 91,75% | 0,031469 | 92,41% | 0,038051 | 91,33% |
| Q3_K_M | 2,08 GB | 0,091507 | 86,67% | 0,095613 | 87,41% | 0,122130 | 84,41% |
| Q2_K | 1,67 GB | 0,318030 | 76,89% | 0,299582 | 78,16% | 0,425826 | 70,82% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto KV. Q8_0 requiere unos 4,3 GB; Q4_K_M unos 2,5 GB; Q2_K unos 1,7 GB (sin contar overhead).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto largo; A100 u H100 no son necesarias para un modelo de 4B.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas para cuantizaciones Q4 y menores; Q8_0 requiere al menos 6 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), con soporte CUDA, Metal y CPU. El repositorio no menciona soporte verificado en vLLM, Ollama ni TGI, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requisito de version: llama.cpp commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-GGUF (este) | 4,02B | No disponible (ejemplo con 32.768) | GGUF (8 cuantizaciones) | Apache 2.0 | Incluye metricas KL y top-1 por variante |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | No disponible | Safetensors (BF16) | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| Cuantizaciones GGUF genericas de Qwen3-4B | 4,02B | No disponible | GGUF | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables (por ejemplo, Llama 3.2 3B o Gemma 3 4B) en la informacion proporcionada, por lo que no se incluyen cifras de comparacion.

## Limitaciones y advertencias

- Las cuantizaciones de baja precision degradan la calidad de forma notable: Q2_K pierde mas del 20% de acuerdo top-1 en WikiText-2 (76,89%) y casi el 30% en held-out (70,82%) respecto al BF16.
- Q3_K_M tambien muestra una caida apreciable (86,67% en WikiText-2, 84,41% en held-out), por lo que no se recomienda para tareas que requieran fidelidad alta.
- No se documentan sesgos conocidos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las metricas publicadas miden fidelidad frente al BF16, no correccion factual.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Longitud de contexto: no disponible en la model card; el ejemplo de ejecucion usa 32.768 tokens, pero no se especifica el maximo soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion de avisos; el repositorio incluye ficheros LICENSE y NOTICE que deben revisarse.
- Requiere una version concreta de llama.cpp (`caea914e9d05153aa32b96a846dca543e7cb16be` o posterior) y el flag `--jinja` para la plantilla de chat.
- El repositorio ocupa 37,0 GB en total por incluir todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: fichero `BENCHMARKS.md` dentro del repositorio de Hugging Face
