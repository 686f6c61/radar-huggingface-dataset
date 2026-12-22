# SZLHOLDINGS/chaski-5050-GGUF

## Resumen

chaski-5050-GGUF es un artefacto de pesos cuantizados en formato GGUF (Q4_K_M) derivado del modelo SZLHOLDINGS/chaski-5050, publicado por SZLHOLDINGS. Se trata de una cuantizacion de 4 bits (K-quant medium) generada por la "estate acceleration campaign 1" sobre un cluster de GPUs A6000 el 2 de diciembre de 2026, pensada para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).

El modelo subyacente tiene 752.393.024 parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos (sub-1B), adecuados para inferencia local en hardware de consumo. El repositorio ocupa 0,5 GB, coherente con la cuantizacion Q4_K_M aplicada a un modelo de ese tamano. La licencia es Apache 2.0, heredada del modelo original.

Su relevancia actual es practica: ofrece una version ligera y desplegable en entornos locales de un modelo conversacional de generacion de texto, con compatibilidad directa con la API OpenAI a traves de llama-server. No obstante, la model card no publica especificaciones detalladas de arquitectura, contexto, idiomas ni resultados de evaluacion del artefacto cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 8192, pero no se confirma como contexto maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo subyacente (no se especifica si es transformer denso, MoE, SSM o hibrido). Los metadatos indican unicamente que se trata de un modelo de generacion de texto conversacional con 752.393.024 parametros totales y que el artefacto publicado es una cuantizacion Q4_K_M del modelo original SZLHOLDINGS/chaski-5050.

Respecto al entrenamiento, la model card no aporta datos sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. La cuantizacion se realizo con el metodo Q4_K_M, que segun la propia card intercambia un pequeno margen de precision por una reduccion de tamano de aproximadamente 4x frente a fp16. El proceso de cuantizacion se ejecuto el 2 de diciembre de 2026 en un cluster de A6000.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Compatibilidad con llama.cpp y runtimes GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).
- Exposicion mediante API compatible con OpenAI a traves de llama-server (`/v1`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Inferencia local en equipos de desarrollo: el modelo, con 752 millones de parametros y cuantizacion Q4_K_M (repo de 0,5 GB), puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada de gama alta mediante llama.cpp, lo que permite prototipar aplicaciones conversacionales sin coste de API.
- Integracion en pipelines existentes con API OpenAI: al exponerse via llama-server en `/v1`, cualquier cliente compatible con OpenAI puede apuntar a `http://127.0.0.1:8080/v1`, facilitando sustituir proveedores cloud por inferencia local en entornos de pruebas.
- Asistentes conversacionales embebidos en aplicaciones de escritorio: el formato GGUF y el bajo peso permiten distribuir el modelo dentro de aplicaciones locales (por ejemplo, con Ollama o LM Studio) para funcionalidades de chat sin conexion.
- Prototipado rapido de chatbots para validacion de producto: el tamano reducido permite iterar sobre prompts y flujos conversacionales en maquinas de desarrollo antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: el artefacto sirve como referencia para medir la perdida de calidad de Q4_K_M frente al adaptador original en tareas propias, tal como recomienda la propia model card.
- Despliegue en entornos con recursos limitados (edge, contenedores pequenos): el repo de 0,5 GB encaja en imagenes de contenedor ligeras o dispositivos con poca memoria, siempre que la precision de Q4_K_M sea aceptable para la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe un "per-quant eval receipt" para este artefacto y recomienda evaluar la version cuantizada frente al adaptador original en los criterios propios antes de hacer afirmaciones de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,5 GB en Q4_K_M, por lo que la huella en memoria es del orden de ese tamano mas la cache KV, cuyo valor depende del contexto configurado (no confirmado).
- GPU recomendadas: no disponibles en la informacion; la cuantizacion se genero en un cluster de A6000, pero no se indican requisitos de inferencia.
- Cabe en GPU de consumo: por el tamano (752M parametros en 4 bits, repo de 0,5 GB) es plausible en GPUs de consumo e incluso en CPU, aunque la informacion no lo confirma con cifras.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, text-generation-webui, mlc-llm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de arquitectura, contexto ni rendimiento del modelo subyacente, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| chaski-5050-GGUF | 752.393.024 | no disponible | Apache 2.0 | GGUF (Q4_K_M) | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay evaluacion publicada del artefacto cuantizado: la model card advierte que no existe "per-quant eval receipt" y recomienda medir contra el adaptador original antes de afirmar calidad de despliegue.
- Perdida de precision por cuantizacion: Q4_K_M sacrifica un margen de precision a cambio de una reduccion de tamano de aproximadamente 4x frente a fp16; para casos sensibles a la exactitud se recomienda el adaptador original.
- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: no cuantificado en la informacion; aplican las limitaciones habituales de modelos de generacion de texto de este tamano.
- Limitaciones de contexto o idioma: no disponible; el ejemplo de llama-server usa `-c 8192`, pero no se confirma que sea el contexto maximo soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; la card indica que la licencia se hereda sin cambios del modelo original.
- Caveat de gobernanza: el artefacto se declara "provenance-governed (measured truth doctrine)" por SZLHOLDINGS; la trazabilidad depende del ledger de recibos del estate, no de evaluaciones independientes.
- Capacidades no verificadas: no hay informacion sobre tool calling, agentes, multilingueismo ni capacidades especiales, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-5050-GGUF
- Modelo original: https://huggingface.co/SZLHOLDINGS/chaski-5050
- Repositorio fuente: https://github.com/szl-holdings/szl-forge
- Ledger de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
