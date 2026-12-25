# Xylolabs/Qwen3-VL-8B-Instruct-GGUF

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-GGUF es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen3-VL-8B-Instruct, publicado por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 8.190.735.360 parámetros, que pertenece a la familia Qwen3-VL de Qwen: un modelo instructivo con capacidades multimodales (visión-lenguaje) que procesa texto e imágenes mediante un proyector multimodal separado (mmproj).

El propósito de este repositorio no es ofrecer un modelo nuevo, sino facilitar el despliegue local del modelo base en hardware de consumo. Incluye 18 variantes de cuantización desde IQ1_S (~2,12 GB) hasta Q8_0 (~8,71 GB), así como ficheros mmproj para el componente de visión. Es relevante ahora porque permite ejecutar un modelo de 8B con visión en GPU de 16 GB o superior y en Apple Silicon, con hasta 32K de contexto, sin depender de infraestructura de servidor.

El repositorio tiene 20.709 descargas y licencia Apache-2.0, lo que facilita su integración en proyectos comerciales y de investigación. La actualización del 25 de diciembre de 2026 refleja que el autor mantiene las cuantizaciones (con una reemisión de varios ficheros el 8 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + visión) del modelo base Qwen3-VL; no se detalla en la ficha del repositorio |
| Parametros totales | 8.190.735.360 (metadatos del Hub para el modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K en el hardware recomendado por el autor (16 GB+); el máximo del modelo base no se indica en la informacion disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj en Q8_0 y BF16 para entrada multimodal |

## Arquitectura y entrenamiento

El repositorio publica cuantizaciones GGUF del modelo Qwen/Qwen3-VL-8B-Instruct (commit `0c351dd0`), calibradas con imatrix y pensadas para llama.cpp. El modelo base es un transformer denso de 8.190.735.360 parámetros con un componente de visión-lenguaje: la inferencia multimodal requiere cargar un fichero mmproj adicional (`mmproj-Qwen3-VL-8B-Instruct-Q8_0.gguf` o `mmproj-Qwen3-VL-8B-Instruct-BF16.gguf`) junto con el modelo con `llama-mtmd-cli`. La cuantización es de tipo "quantized": el autor no entrena pesos nuevos, sino que aplica cuantización con métodos IQ/S/K de ggml y calibración mediante imatrix.

El autor publica datos de fidelidad de cada cuantización frente a la referencia BF16 GGUF (KL media y coincidencia top-1 en WikiText-2 y en prosa reservada). La cuantización Q4_K_M (5,03 GB) alcanza 0,020018 de KL media y un 93,75% de coincidencia top-1 en WikiText-2, mientras que Q8_0 (8,71 GB) llega a 0,002069 de KL y un 97,79% de top-1. Las variantes de 1 y 2 bits muestran divergencias considerablemente mayores (IQ1_S: 1,369242 de KL y 53,71% de top-1), lo que permite elegir el punto de compromiso entre tamaño y calidad. No se documentan en la información disponible los datos de entrenamiento del modelo base ni técnicas como RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato instructivo (etiqueta `conversational`, `pipeline_tag: text-generation`).
- Procesamiento de entrada multimodal (texto e imágenes) mediante los ficheros mmproj, incluido en el repositorio.
- Integración con llama.cpp para inferencia local y con `llama-cli` / `llama-mtmd-cli`.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Las capacidades concretas del modelo base (tool calling, agentes, razonamiento, matemáticas o código) no se detallan en la información disponible de esta ficha; se remiten a las del modelo Qwen/Qwen3-VL-8B-Instruct.
- El repositorio está preparado para instrucciones de agentes de código, como se indica en la sección "Quickstart with agents" de su model card.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir texto e imágenes a través de `llama-mtmd-cli` con el fichero mmproj, útil para consultas sobre imágenes o documentos escaneados en equipos con GPU de 16 GB o Apple Silicon, sin enviar datos a la nube.
- Atención al cliente en local: las cuantizaciones Q4_K_M o Q5_K_M permiten desplegar un asistente conversacional de 8B en una máquina local o en un servidor pequeño, manteniendo los datos del usuario dentro de la infraestructura.
- Prototipado rápido con agentes de código: la propia model card ofrece un prompt para que un agente de código ejecute el modelo con `llama-cli -hf`, lo que acelera la evaluación inicial.
- Evaluación de cuantizaciones para investigación: el autor proporciona KL y top-1 por variante, lo que permite comparar cuantizaciones en un entorno controlado (WikiText-2 y prosa reservada) antes de elegir una para producción.
- Despliegue con límite de VRAM: las variantes IQ2_M o Q3_K_M (3,05–4,12 GB) permiten ejecutar el modelo en GPU de gama media con contexto reducido, a cambio de una pérdida medible de calidad frente a Q4_K_M.
- Inferencia en Apple Silicon: el autor indica que las variantes caben en Macs con Apple Silicon a hasta 32K de contexto (Q8_0 de 8,7 GB + mmproj de 0,75 GB), adecuado para desarrollo y demos en portátiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo publica métricas de fidelidad de la cuantización frente a la referencia BF16 GGUF:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 2,12 GB | 1,369242 | 53,71% | 1,430678 | 50,65% |
| IQ1_M | 2,26 GB | 0,948729 | 60,43% | 1,043370 | 58,16% |
| IQ2_XXS | 2,49 GB | 0,585643 | 68,17% | 0,603933 | 68,07% |
| IQ2_XS | 2,70 GB | 0,407573 | 72,98% | 0,388020 | 74,37% |
| IQ2_S | 2,86 GB | 0,362653 | 74,39% | 0,324521 | 76,73% |
| IQ2_M | 3,05 GB | 0,217264 | 79,99% | 0,223157 | 80,07% |
| Q2_K | 3,28 GB | 0,209577 | 80,50% | 0,212153 | 81,34% |
| IQ3_XXS | 3,37 GB | 0,132559 | 83,43% | 0,118765 | 85,55% |
| IQ3_S | 3,79 GB | 0,073504 | 88,03% | 0,062823 | 88,99% |
| IQ3_M | 3,90 GB | 0,074152 | 88,25% | 0,061420 | 89,11% |
| Q3_K_M | 4,12 GB | 0,060863 | 89,05% | 0,059914 | 89,25% |
| IQ4_XS | 4,56 GB | 0,023000 | 93,26% | 0,021234 | 93,88% |
| IQ4_NL | 4,79 GB | 0,021736 | 93,43% | 0,019781 | 93,96% |
| Q4_K_S | 4,80 GB | 0,022811 | 93,43% | 0,019342 | 94,08% |
| Q4_K_M | 5,03 GB | 0,020018 | 93,75% | 0,016494 | 94,30% |
| Q5_K_M | 5,85 GB | 0,009959 | 95,22% | 0,006901 | 96,22% |
| Q6_K | 6,73 GB | 0,005222 | 96,25% | 0,003209 | 97,43% |
| Q8_0 | 8,71 GB | 0,002069 | 97,79% | 0,001020 | 98,47% |

## Requisitos de hardware

- VRAM estimada: desde ~2,1 GB (IQ1_S) hasta ~8,7 GB (Q8_0) solo para los pesos de lenguaje; sumar ~0,75 GB del mmproj Q8_0 en el caso multimodal. Las variantes Q4_K_M (~5,0 GB) y Q5_K_M (~5,9 GB) son las recomendadas por el autor para 16 GB+.
- GPU recomendadas: el autor indica "16 GB+ GPUs and Apple Silicon Macs"; no se detallan modelos concretos de GPU. Por tamaño de pesos, las cuantizaciones Q4_K_M/Q5_K_M caben en tarjetas de 16 GB y en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: sí, desde tarjetas de 16 GB (con Q8_0 + mmproj) y, con cuantizaciones menores (IQ2_M, Q3_K_M, IQ4_XS), en GPUs de gama media con menos VRAM. El autor no especifica modelos concretos de consumer GPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Qwen3-VL-8B-Instruct-GGUF:Q4_K_M`), `llama-mtmd-cli` para multimodal, y la etiqueta `endpoints_compatible` del Hub. No se documentan opciones de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF | 8,19B (GGUF) | Hasta 32K en 16 GB+ (autor) | Solo fidelidad de cuantizacion frente a BF16 (KL/top-1) | Apache-2.0 | Hugging Face, 20.709 descargas |
| Qwen/Qwen3-VL-8B-Instruct | 8,19B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF de Qwen3-VL-8B-Instruct | 8,19B | Depende del fichero | No disponible en esta ficha | Apache-2.0 (si conserva la licencia) | No disponible en esta ficha |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo; no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica en la ficha; es un modelo instructivo, por lo que conviene aplicar salvaguardas en producción.
- Limitaciones de contexto e idioma: el contexto máximo del modelo base no se indica; los idiomas soportados figuran como "no disponibles". El autor recomienda hasta 32K solo en el hardware indicado.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución y sin garantías. Las cuantizaciones adicionales pueden añadir condiciones; no se detallan en la información disponible.
- Calidad de las cuantizaciones: las variantes de 1 y 2 bits presentan KL y top-1 muy degradados (IQ1_S: 53,71% de top-1 en WikiText-2), lo que desaconseja su uso en tareas sensibles a la precisión.
- Multimodalidad: requiere cargar un mmproj adicional; sin él, el modelo solo procesa texto.
- Mantenimiento: varios ficheros GGUF se reemitieron el 8 de diciembre de 2026, por lo que pueden existir diferencias entre revisiones.
- Advertencia de superficie de ataque: la model card incluye un prompt destinado a agentes de código que ejecutan el modelo; conviene revisar las instrucciones antes de pasarlas a un agente automatizado en un entorno de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
