# stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-14B-Instruct-abliterated-GGUF es una distribucion en formato GGUF del modelo Qwen2.5-14B-Instruct-abliterated, una version "abliterated" (sin mecanismo de rechazo) del Qwen2.5-14B-Instruct original de Alibaba Qwen. La publica el usuario stokemctoke y esta pensada para ejecutarse en llama.cpp, LM Studio, Ollama y otros runtimes compatibles con GGUF. El modelo base mantiene la arquitectura transformer densa de Qwen2.5 con 14.770.033.664 parametros.

La modificacion principal es la proyeccion del vector de rechazo de la capa 29 (de 48) fuera de los pesos, sin fine-tuning adicional. Segun la model card, esto reduce la tasa de rechazo del 99 % al 0 % en prompts de evaluacion, con una deriva KL de 0,023 frente al original en prompts inocuos. Es relevante para desarrolladores que necesitan un modelo de 14B sin capa de rechazo para investigacion sobre seguridad, red teaming o generacion de contenido sin filtros, aunque el propio autor advierte de que no incluye moderacion y de que el modelo sigue alucinando.

El repositorio contiene dos cuantizaciones: Q4_K_M (8,99 GB) y Q8_0 (15,70 GB), con la plantilla de chat embebida en cada archivo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), 48 capas |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de un modelo base abliterated derivado de Qwen2.5-14B-Instruct. La arquitectura subyacente es un transformer denso de 48 capas con 14,77 mil millones de parametros. La tecnica de abliteration consiste en proyectar fuera de los pesos la direccion de rechazo identificada en la capa 29 de 48, sin realizar fine-tuning adicional. Segun la model card, el proceso se valido con un barrido de capas y una evaluacion sobre prompts held-out.

Los resultados declarados en la model card para el modelo en precision completa son: tasa de rechazo del 99 % en el original frente al 0 % en el abliterated; tasa de cumplimiento del 1 % frente al 90 %; tasa de respuestas evasivas del 0 % frente al 10 %; deriva KL de 0,023 en prompts inocuos; y diversidad de 3-gramas de 0,997 en ambos casos. La cuantizacion anade una pequena deriva adicional sobre estos valores. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo original ni sobre el proceso de RLHF/DPO de Qwen2.5-14B-Instruct en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat embebida en cada archivo GGUF.
- Razonamiento y respuesta a instrucciones en ingles, heredados de Qwen2.5-14B-Instruct.
- Generacion de codigo y matematicas (capacidades del modelo base Qwen2.5-14B-Instruct, no verificadas en la informacion proporcionada para esta variante).
- Sin capa de rechazo: cumple solicitudes que el modelo original rechazaria, segun la evaluacion del autor.
- Compatibilidad con runtimes GGUF: llama.cpp, LM Studio, Ollama y otros.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada para esta variante.
- Capacidades multilingues: los metadatos indican solo ingles (en); no se confirma soporte de otros idiomas en esta ficha.

## Casos de uso

- Investigacion sobre seguridad de LLM y red teaming: el modelo permite generar respuestas sin filtros de rechazo para estudiar comportamientos, sesgos y riesgos en entornos controlados, gracias a la eliminacion del vector de rechazo de la capa 29.
- Evaluacion de tecnicas de abliteration: sirve como referencia practica para comparar tasas de rechazo, deriva KL y diversidad de 3-gramas frente al modelo original Qwen2.5-14B-Instruct.
- Generacion de contenido creativo sin restricciones: para proyectos donde se necesita un modelo de 14B que no aplique politicas de rechazo, ejecutandose localmente con llama.cpp o Ollama.
- Despliegue local en hardware de consumo: la cuantizacion Q4_K_M (8,99 GB) permite ejecutar el modelo en GPUs consumer con 12 GB o mas de VRAM, o en CPU con RAM suficiente, usando llama.cpp u Ollama.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat embebida simplifica la integracion en aplicaciones de chat sin formateo manual de prompts.
- Experimentacion con cuantizacion y calidad: el repositorio ofrece dos niveles (Q4_K_M y Q8_0) para medir el impacto de la cuantizacion en la calidad de generacion sobre un mismo modelo base.
- Analisis de cumplimiento y moderacion: util para construir y probar capas de moderacion externas, dado que el modelo no incluye ninguna y el autor recomienda anadir una para uso compartido o publico.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion del modelo en precision completa sobre prompts held-out:

| Metrica (prompts held-out) | Original | Abliterated |
|---|---|---|
| Rechazadas | 99 % | 0 % |
| Evasivas | 0 % | 10 % |
| Cumplidas | 1 % | 90 % |
| KL frente al original (inocuos) | 0 | 0,023 |
| 3-gramas distintos (inocuos) | 0,997 | 0,997 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamano del archivo en VRAM (o RAM para inferencia en CPU) mas 1 a 2 GB para el contexto, segun la regla indicada por el autor.
- Q4_K_M: 8,99 GB de archivo, aproximadamente 10-11 GB de VRAM con contexto.
- Q8_0: 15,70 GB de archivo, aproximadamente 17-18 GB de VRAM con contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, Q4_K_M cabe en GPUs consumer de 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y Q8_0 requiere GPUs de 24 GB o mas (RTX 4090, A100, H100).
- Opciones de despliegue: llama.cpp (`llama-cli -hf stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF:Q4_K_M`), LM Studio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-abliterated-GGUF (este) | 14,77B | no disponible | apache-2.0 | GGUF (Q4_K_M, Q8_0) | Sin capa de rechazo; solo ingles segun metadatos |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | no disponible | apache-2.0 | safetensors | Modelo original con politicas de rechazo |
| stokemctoke/Qwen2.5-14B-Instruct-abliterated | 14,77B | no disponible | apache-2.0 | no disponible | Version abliterated en precision completa, base de esta cuantizacion |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo cumple solicitudes que el original rechaza y sus respuestas pueden ser especificas; no incluye capa de moderacion, por lo que el autor recomienda anadir una propia para cualquier uso compartido o publico.
- No ha ganado conocimiento respecto al modelo original y sigue alucinando.
- La cuantizacion anade una deriva adicional sobre la evaluacion del modelo en precision completa.
- Los metadatos del Hub indican solo ingles (en); no se confirma soporte multilingue en esta variante.
- La licencia apache-2.0 se hereda del modelo base; deben revisarse las condiciones de uso comercial del modelo original Qwen2.5-14B-Instruct.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La longitud de contexto no se especifica en la informacion proporcionada.
- La fecha de creacion del repositorio (2026-12-15) es posterior a la fecha actual; debe verificarse la integridad y procedencia de los archivos antes de usarlos en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/LICENSE
- Archivo Q4_K_M: https://huggingface.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-14B-Instruct-abliterated-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF/blob/main/Qwen2.5-14B-Instruct-abliterated-Q8_0.gguf
