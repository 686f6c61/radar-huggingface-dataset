# Xylolabs/Maxwell-V1-Flash-GGUF

## Resumen

Maxwell-V1-Flash-GGUF es la version cuantizada en formato GGUF del modelo base Maxwell-V1-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Maxwell y convertido a GGUF por Xylolabs para su uso con llama.cpp. El modelo base declara 35B parametros totales y 3B parametros activos por token (ambos excluyendo embeddings), lo que permite un coste de inferencia propio de un modelo de 3B con la capacidad de conocimiento de uno de 35B. Los metadatos del Hub indican 36.810.559.422 parametros en los pesos completos.

El modelo destaca por su ventana de contexto de hasta 256K tokens, soportada mediante Maxwell Block Sparse Attention (MBSA), una atencion dispersa por bloques con un indexador aprendido que limita la atencion principal a 4.096 tokens por grupo KV manteniendo disponible la cache KV completa. El kernel de MBSA se declara 6,7 veces mas rapido que GQA denso a 256K.

Esta ficha es relevante ahora porque permite ejecutar localmente un MoE de 35B con cuantizaciones de entre 17,8 GB y 39,3 GB, con datos de degradacion medidos frente a BF16 (KL divergence y top-1) para cada cuantizacion, y porque la arquitectura Maxwell requiere una rama concreta de llama.cpp (PR #32643, build 12603) que anade soporte para esa arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con Maxwell Block Sparse Attention (MBSA) y manifold-constrained hyper-connections |
| Parametros totales | 35B (excluyendo embeddings); 36.810.559.422 segun metadatos del Hub |
| Parametros activos | 3B por token (excluyendo embeddings) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; la tabla de hardware de la cuantizacion indica 32K en los ejemplos de ejecucion |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (con fichero imatrix de 409,70 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es un backbone principalmente MoE que combina expertos enrutados de granularidad fina con expertos compartidos siempre activos, usando un sesgo de correccion de enrutamiento dinamico junto con una funcion de perdida ligera de balanceo de carga por secuencia. La atencion es MBSA: cada grupo KV mantiene cobertura fija de 8 bloques de prefijo y 8 bloques locales de 128 tokens, mas hasta 16 bloques remotos seleccionados por un indexador aprendido, lo que acota la atencion principal a 4.096 tokens por grupo KV mientras la cache KV de historial completo sigue disponible. Ademas, el modelo emplea manifold-constrained hyper-connections: multiples flujos residuales con agregacion aprendida dependiente de la entrada y mezcla restringida, ampliando el flujo de informacion sin evaluaciones extra de atencion ni de feed-forward.

El pre-entrenamiento del modelo base uso aproximadamente 26T tokens de datos multilingues, segun la descripcion upstream recogida en la model card. No se detallan en la informacion disponible la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO, ni los detalles del proceso de alineacion. La conversor de Xylolabs se limita a convertir los pesos a GGUF y cuantizarlos; el fichero `NOTICE` atribuye la fuente original.

## Capacidades

- Generacion de texto conversacional en un modelo de tipo MoE, con etiqueta `conversational` en los metadatos del Hub.
- Razonamiento y tareas agenticas: la model card del modelo base lo describe como disenado para razonamiento fuerte, capacidades agenticas y contexto largo.
- Contexto largo de hasta 256K tokens en el modelo base gracias a MBSA, con cache KV de historial completo.
- Multilingue: el pre-entrenamiento se hizo con datos multilingues, aunque la lista concreta de idiomas soportados no esta disponible.
- Integracion con llama.cpp mediante `llama-server` y flag `--jinja`, lo que sugiere soporte de plantillas de chat Jinja.
- No se mencionan en la informacion disponible capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Analisis de documentos extensos: con contexto de hasta 256K tokens en el modelo base, puede procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin troceado agresivo, manteniendo coherencia entre secciones.
- Despliegue local en hardware de gama alta de consumo: la cuantizacion Q4_K_M (22,4 GB) cabe en 32 GB de memoria y permite ejecutar un MoE de 35B con 3B activos en una workstation o en una GPU de 24 GB con offload parcial, con un coste por token moderado.
- Asistentes conversacionales autoalojados: la etiqueta `conversational` y el uso de `llama-server` con plantillas Jinja permiten montar un chat multi-turno con contexto de 32K en el ejemplo de ejecucion, sin depender de APIs externas.
- Prototipado y evaluacion de arquitecturas dispersas: los datos de KL y top-1 por cuantizacion permiten a investigadores medir el impacto real de la cuantizacion sobre la calidad antes de comprometerse con un despliegue.
- Procesamiento por lotes en entornos con memoria limitada: la variante IQ4_XS (19,88 GB) o Q3_K_M (17,80 GB) hacen viable ejecutar inferencias largas en equipos de 24 GB con offload, aceptando la degradacion medida (top-1 de 71,35% y 64,75% en held-out respectivamente).
- Generacion de codigo y razonamiento en pipelines internos: aunque no se documenta tool calling, el modelo base esta orientado a razonamiento y tareas agenticas, por lo que puede usarse como generador en pipelines de revision o resumen de codigo siempre que se valide el resultado.
- Fine-tuning o destilacion posteriores: la licencia Apache 2.0 y la disponibilidad de pesos en GGUF y BF16 (modelo base) facilitan experimentos de adaptacion, siempre que el equipo cuente con los recursos necesarios.

## Benchmarks y rendimiento

La model card de la cuantizacion publica KL divergence y top-1 frente a BF16 para cada cuantizacion en tres conjuntos: WikiText-2, Chat y Held-out.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 39,26 GB | 0,063726 | 91,14% | 0,028775 | 94,28% | 0,055147 | 89,94% |
| Q6_K | 30,37 GB | 0,109851 | 88,08% | 0,053008 | 91,80% | 0,093705 | 86,72% |
| Q4_K_M | 22,35 GB | 0,419570 | 77,00% | 0,229617 | 83,10% | 0,400551 | 74,33% |
| IQ4_XS | 19,88 GB | 0,518119 | 74,70% | 0,268583 | 81,61% | 0,464970 | 71,35% |
| Q3_K_M | 17,80 GB | 0,770046 | 70,12% | 0,465470 | 77,63% | 0,815610 | 64,75% |

No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K ni otras tareas de evaluacion estandar.

## Requisitos de hardware

- 24 GB de memoria: ejecucion con offload (`offload*`), contexto de 32K segun la tabla del autor.
- 32 GB de memoria: `Maxwell-V1-Flash-Q4_K_M.gguf` (22,4 GB), contexto de 32K.
- 48 GB de memoria: `Maxwell-V1-Flash-Q6_K.gguf` (30,4 GB), contexto de 32K.
- 80 GB de memoria: `Maxwell-V1-Flash-Q8_0.gguf` (39,3 GB), contexto de 32K.
- Opciones de despliegue: llama.cpp (`llama-server`) con la rama del PR #32643 y build 12603 (commit `d890413af`), que anade soporte para la arquitectura Maxwell. El ejemplo de ejecucion usa `llama-server -m Maxwell-V1-Flash-Q4_K_M.gguf --jinja -ngl 99 -c 32768`.
- Fichero auxiliar: `Maxwell-V1-Flash.imatrix` (409,70 MB) para las cuantizaciones que lo requieran.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, salvo la afirmacion de que el kernel MBSA es 6,7 veces mas rapido que GQA denso a 256K.
- No se especifican GPUs concretas compatibles; no se indica disponibilidad directa en Ollama, vLLM ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxwell-V1-Flash-GGUF (esta ficha) | 35B totales, 3B activos | 256K (base); 32K en ejemplos | Sin benchmarks estandar publicados; si datos KL/top-1 por cuantizacion | Apache 2.0 | GGUF en Hugging Face; llama.cpp con rama PR #32643 |
| Modelo base Maxwell-V1-Flash | 35B totales, 3B activos | 256K | Sin benchmarks estandar publicados en la informacion | Apache 2.0 | BF16 en Hugging Face |
| Alternativas MoE ligeras de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos comparables concretos con datos verificables para comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La cuantizacion Q3_K_M presenta una degradacion notable frente a BF16: top-1 de 64,75% en held-out y KL de 0,815610, por lo que no es recomendable para tareas sensibles a la precision.
- Requiere una rama especifica de llama.cpp (PR #32643, build 12603); las versiones estables de llama.cpp no soportan la arquitectura Maxwell segun la model card, lo que complica el despliegue en produccion.
- La lista de idiomas soportados no esta disponible, pese a que el modelo base se entreno con datos multilingues.
- El proceso de alineacion (RLHF, DPO u otros) no esta documentado en la informacion disponible, por lo que se desconoce el grado de mitigacion de sesgos y de riesgo de alucinacion.
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados que permitan estimar la calidad absoluta del modelo.
- El contexto mostrado en los ejemplos de ejecucion es de 32K, inferior al maximo de 256K del modelo base; alcanzar 256K requeriria configuracion adicional y mas memoria.
- El modelo base no declara capacidades de vision, audio ni tool calling; cualquier uso agentico debe implementarse a nivel de aplicacion.
- La licencia Apache 2.0 permite uso comercial, pero el fichero `NOTICE` debe conservarse segun la model card.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF
- Modelo base en Hugging Face: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/maxwell-v1-flash-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request con soporte de arquitectura Maxwell: https://github.com/ggml-org/llama.cpp/pull/32643
- Repositorio de la herramienta de conversion/cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico del modelo Maxwell: https://github.com/maxwell-model/Maxwell-V1-Flash/blob/main/Maxwell_v1_flash_tech_report.pdf
- Repositorio GitHub del modelo: https://github.com/maxwell-model/Maxwell-V1-Flash
- Pagina principal de Maxwell: https://maxwell-llm.ai/
- Playground de chat: https://maxwell-llm.ai/playground
