# Xylolabs/Qwen3.5-27B-GGUF

## Resumen

Xylolabs/Qwen3.5-27B-GGUF es el repositorio de cuantizaciones GGUF del modelo Qwen/Qwen3.5-27B, publicado por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 27B de parametros (26.895.998.464 pesos segun los metadatos del Hub) desarrollado por Qwen, y este repositorio ofrece versiones cuantizadas calibradas con imatrix desde Q2_K hasta Q8_0, ademas de ficheros mmproj para entrada multimodal.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 27B en hardware de consumo: la cuantizacion Q4_K_M ocupa 16,81 GB y cabe en una GPU de 24 GB con 32K de contexto, mientras que Q8_0 (29,05 GB) requiere 48 GB. El repositorio incluye tablas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar la perdida de calidad por cuantizacion antes de desplegar.

El modelo se distribuye bajo licencia Apache 2.0, con 15.129 descargas y actualizacion en diciembre de 2026. La model card menciona soporte multimodal via `mmproj` y una guia de ejecucion en el Model Zoo de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de atencion no disponibles) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas ficheros mmproj para multimodal |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-27B es un transformer autoregresivo de aproximadamente 27.000 millones de parametros. La model card de esta cuantizacion no detalla la arquitectura interna (tipo de atencion, capas, dimensiones), ni los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se documenta si emplea tecnicas como decodificacion especulativa o atencion lineal.

La innovacion tecnica de este repositorio es el proceso de cuantizacion: las versiones GGUF estan calibradas con imatrix (importance matrix), lo que reduce la perdida de calidad respecto a cuantizaciones sin calibracion. La model card reporta metricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), con divergencia KL media y acuerdo top-1. Ademas, se proporcionan ficheros mmproj (Q8_0 y BF16) que habilitan entrada multimodal con `llama-mtmd-cli`, lo que indica que el modelo base soporta vision.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y generacion de codigo: capacidades propias del modelo base Qwen3.5-27B, aunque la model card de esta cuantizacion no las detalla.
- Entrada multimodal (vision): soportada mediante los ficheros `mmproj-Qwen3.5-27B-Q8_0.gguf` o `mmproj-Qwen3.5-27B-BF16.gguf` y `llama-mtmd-cli`.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse en infraestructura compatible con la API de inferencia del Hub.
- Ejecucion local via llama.cpp: `llama-cli -hf Xylolabs/Qwen3.5-27B-GGUF:Q4_K_M`.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub no esta cumplimentado).
- Etiquetas think / modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con la cuantizacion Q4_K_M (16,81 GB) el modelo cabe en una GPU de 24 GB con 32K de contexto, lo que permite desplegar un modelo de 27B en equipos como una RTX 4090 sin depender de la nube.
- Asistente conversacional de contexto largo: la ventana de 32K permite mantener conversaciones multi-turno con documentos extensos o historiales largos, usando Q5_K_M o Q6_K si se dispone de 32 GB de VRAM.
- Procesamiento de documentos con vision: usando los ficheros mmproj con `llama-mtmd-cli`, el modelo puede analizar imagenes junto con texto, por ejemplo para extraer informacion de capturas o documentos escaneados en un pipeline local.
- Despliegue en servidores con 48 GB: la version Q8_0 (29,05 GB, 98,80% de acuerdo top-1 en WikiText-2) ofrece calidad practicamente equivalente a BF16 para entornos de produccion con GPU de 48 GB como A6000 o A40.
- Evaluacion de compromiso calidad/memoria: las tablas de divergencia KL y acuerdo top-1 permiten elegir la cuantizacion adecuada segun el presupuesto de VRAM, por ejemplo IQ4_XS (15,31 GB, 94,79% top-1) frente a Q4_K_M (16,81 GB, 95,31% top-1).
- Integracion en pipelines compatibles con endpoints: el tag `endpoints_compatible` facilita servir el modelo a traves de infraestructura de inferencia estandar sin reescribir el cliente.
- Prototipado de agentes y aplicaciones de texto en local: al ser un GGUF ejecutable con llama.cpp, se puede integrar en scripts y herramientas de linea de comandos para pruebas de generacion de texto sin coste de API.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2 y prosa reservada):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 10,86 GB | 0,121507 | 85,60% | 0,167804 | 83,68% |
| Q3_K_M | 13,50 GB | 0,045981 | 90,92% | 0,055551 | 91,36% |
| IQ4_XS | 15,31 GB | 0,018787 | 94,79% | 0,018536 | 94,35% |
| Q4_K_S | 15,83 GB | 0,017846 | 94,71% | 0,016620 | 95,23% |
| Q4_K_M | 16,81 GB | 0,015911 | 95,31% | 0,013811 | 95,47% |
| Q5_K_M | 19,54 GB | 0,007358 | 97,25% | 0,004141 | 97,19% |
| Q6_K | 22,43 GB | 0,006059 | 97,96% | 0,001944 | 98,06% |
| Q8_0 | 29,05 GB | 0,003278 | 98,80% | 0,000659 | 98,72% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun la tabla de la model card:
  - 24 GB de memoria: `Qwen3.5-27B-Q4_K_M.gguf` con 32K de contexto.
  - 32 GB de memoria: `Qwen3.5-27B-Q6_K.gguf` con 32K de contexto.
  - 48 GB de memoria: `Qwen3.5-27B-Q8_0.gguf` con 32K de contexto.
- Tamano de los ficheros por cuantizacion: de 10,86 GB (Q2_K) a 29,05 GB (Q8_0); el repositorio completo ocupa 248,5 GB.
- Cabe en GPU de consumo: si, la Q4_K_M (16,81 GB) en tarjetas de 24 GB como la RTX 4090; las cuantizaciones Q2_K a IQ4_XS caben en tarjetas de 16 GB con margen limitado.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A6000, A40 o similares de 48 GB para Q8_0. No se indican modelos concretos en la model card.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-GGUF | ~27B | 32K | Apache 2.0 | GGUF en el Hub | Cuantizaciones imatrix de Q2_K a Q8_0, con mmproj multimodal |
| Qwen/Qwen3.5-27B | ~27B | no disponible | no disponible en esta busqueda | Modelo base en el Hub | Referencia BF16 del que derivan las cuantizaciones |
| Otras cuantizaciones GGUF de Qwen3.5-27B | ~27B | no disponible | Apache 2.0 (segun modelo base) | no disponible | No se han identificado repositorios comparables en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria; la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: en Q2_K el acuerdo top-1 baja al 85,60% en WikiText-2 y la divergencia KL sube a 0,121507; para uso en produccion se recomienda Q5_K_M o superior.
- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; es un riesgo inherente a los modelos de lenguaje de 27B y debe mitigarse con verificacion externa.
- Idioma: el campo de idiomas del Hub no esta cumplimentado, por lo que no se garantiza el rendimiento en castellano u otros idiomas distintos del ingles.
- La longitud de contexto de 32K aparece asociada a la tabla de hardware; no se documenta si el modelo base soporta contextos mayores con otras configuraciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen3.5-27B, cuya licencia no se detalla en esta informacion.
- El repositorio ocupa 248,5 GB, por lo que descargar todas las cuantizaciones requiere espacio significativo; conviene descargar solo el fichero necesario.
- La model card incluye enlaces a recursos externos (Model Zoo de Xylolabs, repositorio de GitHub) cuyo contenido no se ha verificado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
