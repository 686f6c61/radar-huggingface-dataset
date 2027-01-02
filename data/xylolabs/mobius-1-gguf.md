# Xylolabs/mobius-1-GGUF

## Resumen
mobius-1-GGUF es la version cuantizada para llama.cpp del modelo vllm-sr/mobius-1, publicada por Xylolabs. Se trata de un modelo de decision orientado a clasificacion zero-shot que responde preguntas de opcion multiple, si/no y puntuacion sobre texto, con un enfoque de "system one" orientado a evaluaciones rapidas en pipelines.

El modelo original tiene 26.511.660.032 parametros (aproximadamente 26,5 mil millones) y esta disponible en cuantizaciones GGUF con imatrix, pensadas para ejecucion local con llama.cpp. Requiere una rama especifica de llama.cpp del autor mientras no se integre la PR 35867 y el codigo de mobius-1.

Su relevancia actual radica en que ofrece un modelo de decision de gran tamano con licencia Apache-2.0, con datos de fidelidad frente a BF16 publicados por cuantizacion, lo que facilita evaluar el compromiso entre tamano y precision en despliegues de produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base vllm-sr/mobius-1; pesos GGUF para llama.cpp) |
| Parametros totales | 26.511.660.032 (aprox. 26,5 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura del modelo base vllm-sr/mobius-1 en la informacion proporcionada: se desconoce si es transformer denso, MoE o hibrido, asi como el numero de capas, dimensiones o mecanismos de atencion. Los metadatos del Hub indican 26.511.660.032 parametros totales y una relacion de cuantizacion respecto al modelo base.

Respecto al entrenamiento, no hay datos publicados en la informacion disponible sobre tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO u otras tecnicas. La model card de esta variante se centra en el proceso de cuantizacion a GGUF y en la evaluacion de fidelidad frente a BF16, no en el entrenamiento del modelo original. La cuantizacion se realizo con imatrix y se valido sobre 4.591 preguntas procedentes de 1.790 peticiones en una NVIDIA H200, midiendo acuerdo de respuesta y divergencia KL respecto a BF16.

## Capacidades
- Clasificacion zero-shot: responde preguntas de opcion multiple, si/no y puntuacion sobre texto.
- Modelo de decision ("decision-model"): orientado a evaluar o clasificar entradas de texto mas que a generar texto libre.
- Conversacional: la etiqueta del Hub indica capacidad conversacional, aunque el uso descrito en la model card se centra en preguntas de eleccion, si/no y puntuacion.
- Procesamiento en un solo batch por pregunta: cada pregunta debe caber en un batch, por lo que se recomienda ajustar -b y -ub al tamano de contexto.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con endpoints compatibles, aunque no se detallan mas.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Clasificacion de tickets de soporte: el modelo puede responder preguntas si/no o de opcion multiple para asignar categoria o prioridad a cada ticket, aprovechando su naturaleza de decision y su ejecucion local via llama.cpp.
- Moderacion de contenido: evaluar textos con preguntas de puntuacion o si/no para decidir si un contenido cumple politicas, con la ventaja de que los datos no salen del entorno local.
- Enrutamiento de consultas en un asistente: decidir entre varias rutas o intenciones mediante preguntas de opcion multiple, integrandolo como paso previo a un modelo generativo mayor.
- Evaluacion automatica de respuestas: comparar respuestas candidatas con preguntas de puntuacion o si/no en pipelines de evaluacion de calidad.
- Verificacion de hechos en flujos internos: plantear preguntas si/no sobre afirmaciones extraidas de documentos para filtrar candidatos antes de una revision humana.
- Analisis de encuestas y formularios: clasificar respuestas abiertas en categorias predefinidas mediante preguntas de eleccion, con despliegue en servidor llama-server y API HTTP local.
- Filtrado previo en pipelines de datos: descartar o etiquetar registros con preguntas de decision antes de alimentar modelos mas costosos, reduciendo el computo total.

## Benchmarks y rendimiento
La model card publica resultados de fidelidad de las cuantizaciones frente a BF16, medidos sobre 4.591 preguntas de 1.790 peticiones en una NVIDIA H200. El "acuerdo" es la proporcion de preguntas con la misma respuesta que BF16, KL compara las probabilidades de respuesta con BF16 y las respuestas correctas se cuentan sobre 1.229 preguntas con respuesta conocida.

| Cuantizacion | Tamano | Acuerdo con BF16 | KL media | Respuestas correctas |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 28,2 GB | 99,67% | 0,00007 | 90,64% |
| Xylolabs Q6_K | 21,8 GB | 99,72% | 0,00016 | 90,89% |
| Xylolabs Q4_K_M | 16,2 GB | 99,06% | 0,00086 | 90,64% |
| Xylolabs IQ4_XS | 14,5 GB | 98,98% | 0,00110 | 90,56% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 28,2 GB para Q8_0; 21,8 GB para Q6_K; 16,2 GB para Q4_K_M; 14,5 GB para IQ4_XS, segun los tamanos de archivo publicados.
- GPU recomendadas: la evaluacion se realizo en NVIDIA H200; por tamano de pesos, Q8_0 y Q6_K requieren GPUs de gama alta con 24 GB o mas (por ejemplo, A100 40/80 GB, H100, H200 o RTX 4090 para Q4_K_M/IQ4_XS con margen ajustado).
- Cabe en GPU de consumo: Q4_K_M (16,2 GB) e IQ4_XS (14,5 GB) son las opciones mas viables en GPUs de 24 GB como la RTX 4090; Q8_0 y Q6_K no caben holgadamente en 24 GB.
- Opciones de despliegue: llama.cpp con la rama especifica del autor (rama mobius-1 en XylolabsInc/llama.cpp) hasta que se integre la PR 35867 y el codigo de mobius-1; se usa llama-server con -ngl 99, -np 1 y -b/-ub ajustados al contexto. No se mencionan vLLM, Ollama ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponible. La model card solo indica que cada pregunta debe caber en un batch y que en el ejemplo se usa -c 8192 -b 8192 -ub 8192.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables de la misma categoria (modelos de decision zero-shot de ~26,5 mil millones de parametros en GGUF) en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobius-1-GGUF | 26,5 mil millones | No disponible | 90,56-90,89% de respuestas correctas segun cuantizacion (1.229 preguntas) | Apache-2.0 | Hugging Face, requiere rama de llama.cpp |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se detalla, pero al tratarse de un modelo de decision que responde preguntas de opcion multiple, si/no y puntuacion, la fiabilidad depende de que la pregunta este bien formulada y quepa en un batch.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el ejemplo de despliegue usa un contexto de 8192 tokens y cada pregunta debe caber en un solo batch (-b y -ub iguales al contexto).
- Restricciones de licencia: Apache-2.0, coincidente con la release upstream; se recomienda revisar LICENSE, NOTICE y la model card del modelo base vllm-sr/mobius-1 para obligaciones de atribucion.
- Caveat de produccion: esta variante requiere una rama especifica de llama.cpp (XylolabsInc/llama.cpp, rama mobius-1) hasta que llama.cpp integre la PR 35867 y el codigo de mobius-1; sin esa rama no funcionara en llama.cpp estandar.
- El modelo esta etiquetado como zero-shot-classification y decision-model; no esta pensado para generacion de texto libre ni para tareas generativas generales.
- El repositorio ocupa 80,7 GB en total por incluir multiples cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/mobius-1-GGUF
- Modelo base: https://huggingface.co/vllm-sr/mobius-1
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mobius-1-gguf/
- Rama de llama.cpp: https://github.com/XylolabsInc/llama.cpp/tree/848017e421bc993c7af7fef7b98eb531547796a2
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35867
- Detalles de pruebas: BENCHMARKS.md (en el repositorio de Hugging Face)
- Precision por tamano: accuracy-by-size.csv (en el repositorio de Hugging Face)
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
