# richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF

## Resumen

Mistral-Small-Instruct-2409-SOM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Mistral-Small-Instruct-2409-SOM-heretic, un derivado del Mistral Small Instruct 2409 de Mistral AI que ha sido sometido a un proceso de "abliteration" (eliminacion de rechazos) y modificacion de comportamiento por el usuario richardyoung. El modelo base parte de los 22.247.282.688 parametros (aproximadamente 22B) del Mistral Small 2409, una arquitectura transformer densa con ventana de contexto de 128.000 tokens en su version original.

El interes de esta publicacion reside en su caracter experimental: combina la potencia del Mistral Small Instruct con tecnicas de "heretic" (eliminacion de sesgos de rechazo y realineacion) y un proceso denominado SOM, orientado a investigacion sobre comportamiento de modelos. La cuantizacion GGUF permite su ejecucion en llama.cpp y Ollama, lo que facilita el despliegue local en hardware de consumo.

Es relevante ahora porque representa una de las pocas alternativas de 22B con contexto extendido, cuantizada y orientada a investigacion sobre alineacion y censura, si bien su acceso esta restringido en Hugging Face y su licencia es la de Mistral Research License (mrl), lo que limita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small Instruct 2409) |
| Parametros totales | 22.247.282.688 (~22B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Mistral Small 2409 original soporta 128.000 tokens) |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion, detalle no disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | mrl (Mistral Research License) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de un derivado del Mistral Small Instruct 2409, que emplea una arquitectura transformer densa con aproximadamente 22.000 millones de parametros. El proceso "heretic" aplicado por richardyoung consiste en tecnicas de abliteration y realineacion para reducir los rechazos del modelo, mientras que el sufijo SOM indica una modificacion adicional de comportamiento no documentada en la informacion disponible. Se ha aplicado cuantizacion con imatrix (importancia matrix) para preservar la calidad en la compresion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, mas alla de lo publico del Mistral Small Instruct 2409 original. La innovacion tecnica principal es el proceso de abliteration y la cuantizacion GGUF optimizada con imatrix, orientada a mantener el rendimiento del modelo original en formatos de menor precision.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones heredadas del Mistral Small Instruct 2409.
- Generacion de codigo y matematicas (capacidades del modelo base).
- Comportamiento "uncensored" o con rechazos reducidos gracias al proceso heretic.
- Soporte de tool calling y function calling (heredado del modelo base, no confirmado en esta variante).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Capacidades multilingues limitadas: la ficha declara solo ingles.
- Modo de razonamiento o "thinking" no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar como la abliteration afecta al comportamiento de rechazo en un modelo de 22B, comparando respuestas con el Mistral Small original en tareas sensibles.
- Despliegue local en hardware de consumo: gracias al formato GGUF y a sus 22B parametros, puede ejecutarse en GPUs con 24 GB de VRAM (RTX 3090/4090) usando cuantizaciones de 4 bits, ideal para experimentacion sin infraestructura cloud.
- Generacion de texto creativo sin restricciones: utiles para escritura de ficcion, guiones o contenido que requiere respuestas sin filtros de seguridad, en entornos controlados de investigacion.
- Evaluacion de robustez de sistemas de moderacion: el modelo sirve como caso de prueba para medir la eficacia de clasificadores de contenido y guardrails en produccion.
- Prototipado de asistentes conversacionales en ingles: con contexto extendido (si se confirma el 128k del base), permite gestionar conversaciones largas y documentos extensos en llama.cpp u Ollama.
- Benchmarking de cuantizacion: permite comparar la calidad de distintas cuantizaciones GGUF con imatrix frente al modelo en precision completa, midiendo degradacion en tareas de razonamiento y codigo.
- Experimentacion con tool calling en pipelines locales: si se confirma el soporte heredado, puede integrarse en agentes que ejecutan funciones en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13-15 GB en cuantizacion Q4_K_M, 18-20 GB en Q5/Q6, y 24 GB o mas en Q8 o FP16 (este ultimo requiere ~44 GB).
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para cuantizaciones de 4-5 bits; A100 40/80 GB o H100 para precision completa.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones de 4 bits; en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) solo con cuantizaciones agresivas (Q3/Q4) y posible offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). No compatible directamente con vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-Small-Instruct-2409-SOM-heretic-GGUF | ~22B | No disponible (base: 128k) | mrl (restringida) | Gated en HF |
| Mistral Small Instruct 2409 (original) | ~22B | 128.000 tokens | Mistral Research License | Publico en HF |
| Gemma 2 27B Instruct | 27B | 8.192 tokens | Gemma Terms | Publico en HF |
| Qwen2.5 32B Instruct | 32B | 131.072 tokens | Apache 2.0 | Publico en HF |

El modelo se posiciona en la misma categoria que el Mistral Small original, pero con comportamiento modificado (abliterated) y cuantizado. Frente a Gemma 2 27B y Qwen2.5 32B, ofrece menor contexto declarado en esta ficha y una licencia mas restrictiva (mrl), aunque su ventaja es el comportamiento sin rechazos para investigacion.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia mrl (Mistral Research License): restringe el uso comercial; revisar terminos antes de cualquier despliegue productivo.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- El proceso de abliteration puede degradar la coherencia, aumentar alucinaciones y eliminar salvaguardas de seguridad, lo que lo hace inadecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de generar contenido danino o inexacto por la reduccion de rechazos.
- Sesgos heredados del dataset de entrenamiento del Mistral Small original, no mitigados y potencialmente amplificados.
- Contexto maximo no confirmado en esta variante; verificar antes de usarlo con documentos largos.
- Sin benchmarks publicados para esta cuantizacion concreta; el rendimiento real puede diferir del modelo base.
- Modelo orientado a investigacion; no recomendado para produccion sin evaluacion exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-SOM-heretic-GGUF
- Modelo base (no cuantizado): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-SOM-heretic
- Mistral Small Instruct 2409 original: https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- Referencia arXiv citada en tags: arxiv:2611.17846 (no verificable en la informacion disponible)
