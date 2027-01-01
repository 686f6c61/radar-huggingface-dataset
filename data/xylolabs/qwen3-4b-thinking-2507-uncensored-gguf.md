# Xylolabs/Qwen3-4B-Thinking-2507-Uncensored-GGUF

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por el usuario Xylolabs. Se trata de una variante "abliterated" y "uncensored" del modelo base de Qwen, es decir, con las capas de rechazo (refusal) parcialmente eliminadas o redirigidas, orientada a generacion de texto conversacional sin filtros de seguridad tan estrictos como los del modelo original.

El modelo base pertenece a la familia Qwen3 de Alibaba y tiene 4.022.468.096 parametros, con una arquitectura transformer densa (no MoE) y modo de razonamiento "thinking" nativo, segun se desprende de la nomenclatura "Thinking-2507". La version GGUF esta pensada para inferencia local con llama.cpp y motores compatibles, incluyendo opciones de cuantizacion con imatrix.

Su relevancia actual radica en que ofrece un modelo de ~4B parametros con capacidad de razonamiento extendido, cuantizado para ejecutarse en hardware de consumo, y con las restricciones de contenido aligeradas para casos de uso de investigacion, roleplay o generacion creativa sin las negativas habituales del modelo alineado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, modo thinking) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (incluye variantes con imatrix; niveles concretos no detallados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-4B-Thinking-2507, un transformer denso de aproximadamente 4.000 millones de parametros de la familia Qwen3. La variante "Thinking" incorpora un modo de razonamiento extendido que genera cadenas de pensamiento antes de la respuesta final (etiquetas think). El modelo ha sido sometido a un proceso de "abliteration", una tecnica de edicion de pesos que identifica y modifica las direcciones de activacion asociadas al rechazo de peticiones, reduciendo la probabilidad de respuestas negativas del modelo.

La cuantizacion a GGUF se ha realizado con tecnicas de cuantizacion post-entrenamiento, incluyendo el uso de matrices de importancia (imatrix) para preservar mejor la calidad en niveles bajos de bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, mas alla de lo que publica la documentacion oficial de Qwen3 (referencia arXiv:2505.09388).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento extendido en modo "thinking" (etiquetas think), con cadenas de pensamiento antes de responder.
- Generacion de codigo y resolucion de problemas matematicos, heredadas del modelo base Qwen3.
- Soporte de tool calling / function calling segun las capacidades del modelo base (no verificado en esta variante).
- Capacidades multilingues heredadas del modelo base (idiomas concretos no disponibles en la ficha).
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones sensibles o controvertidas.
- Compatible con endpoints de inferencia (tag endpoints_compatible) y con llama.cpp.

## Casos de uso

- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde el modelo alineado rechazaria la peticion; el proceso de abliteration reduce las negativas.
- Investigacion sobre alineacion y seguridad: analisis de como la abliteration afecta al comportamiento del modelo, comparando respuestas con la version original de Qwen3-4B-Thinking-2507.
- Asistentes conversacionales locales: despliegue en llama.cpp u Ollama en equipos sin GPU dedicada, aprovechando el formato GGUF y el tamano de ~4B parametros.
- Generacion de codigo asistida en local: el modelo base Qwen3 tiene buen rendimiento en codigo; la variante cuantizada permite autocompletado y explicacion de codigo en entornos con recursos limitados.
- Roleplay y simulacion de personajes: conversaciones multi-turno con contexto largo y sin las restricciones de contenido del modelo alineado.
- Procesamiento de texto en pipelines offline: clasificacion, resumen o reescritura en entornos air-gapped donde no se puede usar una API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos. Se recomienda consultar la documentacion del modelo base Qwen/Qwen3-4B-Thinking-2507 para resultados de referencia, teniendo en cuenta que la cuantizacion y la abliteration pueden degradar el rendimiento respecto al original.

## Requisitos de hardware

- VRAM estimada: entre ~2,5 GB (cuantizacion Q4) y ~8 GB (FP16) para los 4B parametros; el repo ocupa 20,6 GB en total por incluir multiples cuantizaciones.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4070 o superiores para Q4/Q5; A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en RTX 3060 12GB o incluso GPUs de 6-8 GB con cuantizacion Q4.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles; dependen de la cuantizacion y del hardware. En una RTX 4090 con Q4 se espera un throughput alto (decenas de tokens por segundo), pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-Uncensored-GGUF | ~4B | No disponible | Apache 2.0 | GGUF | Variante abliterated, acceso restringido (gated) |
| Qwen/Qwen3-4B-Thinking-2507 | ~4B | No disponible | Apache 2.0 | Safetensors | Modelo base oficial, alineado |
| Qwen/Qwen3-4B | ~4B | No disponible | Apache 2.0 | Safetensors | Version sin modo thinking extendido |

## Limitaciones y advertencias

- La abliteration puede degradar la coherencia y la calidad del razonamiento respecto al modelo base; no hay benchmarks que lo cuantifiquen.
- Riesgo de alucinacion presente, como en cualquier modelo de ~4B parametros; el modo thinking no elimina este riesgo.
- La eliminacion de capas de rechazo implica que el modelo puede generar contenido danino, ofensivo o ilegal; el uso en produccion requiere filtros externos.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar.
- No se dispone de informacion sobre idiomas soportados ni longitud de contexto en la ficha.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad del contenido generado recae en el desplegador.
- El repositorio ocupa 20,6 GB por incluir varias cuantizaciones; hay que descargar solo el archivo deseado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
