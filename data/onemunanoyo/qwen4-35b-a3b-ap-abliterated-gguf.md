# onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-AP-Abliterated-GGUF es una cuantizacion GGUF de la familia Qwen4 en su variante 35B-A3B (35.896.231.808 parametros totales, con activacion tipo MoE de 3B), publicada por el usuario onemunanoyo. Se trata de una version "abliterated" del modelo base agentionai/Qwen4-35B-A3B-AP-GGUF, es decir, una edicion que elimina o atenua el comportamiento de rechazo (refusal) del modelo original mediante tecnicas de abliteracion aplicadas sobre las rejillas de cuantizacion fijas del modelo upstream. El resultado es un modelo conversacional que responde a practicamente cualquier prompt sin negativas de apertura, manteniendo los tensores MTP (multi-token prediction) intactos respecto al original.

El modelo se distribuye exclusivamente en formato GGUF, con tres cuantizaciones (Q4_K_XL, Q5_K_M y Q6_K) y un fichero PLE (n-gram table) separado que debe descargarse del repositorio upstream. Esta pensado para ejecutarse con llama.cpp en hardware de consumo o servidores modestos, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales. La relevancia actual radica en que ofrece una alternativa sin censura de un modelo de 35B con activacion dispersa, lo que reduce el coste de inferencia frente a un denso equivalente.

La ficha se basa exclusivamente en la model card y los metadatos del repositorio; no hay informacion publicada sobre arquitectura interna detallada, datos de entrenamiento ni benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), variante Qwen4; detalles internos no disponibles |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (23,10 GB), Q5_K_M (27,31 GB), Q6_K (30,24 GB); PLE Q8_0 separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo pertenece a la familia Qwen4 en su variante 35B-A3B, lo que implica una arquitectura de mezcla de expertos con aproximadamente 35.900 millones de parametros totales y unos 3.000 millones activos por token. No se detalla el numero de expertos, la dimension oculta, el mecanismo de atencion ni la composicion del dataset de entrenamiento original. Los tensores MTP (multi-token prediction) se conservan con los bytes del modelo upstream, lo que sugiere que el modelo base incorpora decodificacion especulativa nativa mediante prediccion multi-token.

La innovacion principal de esta publicacion es la transferencia de la edicion de abliteracion a las rejillas de cuantizacion fijas del modelo upstream, en lugar de recuantizar desde cero. Esto preserva la estructura de cuantizacion original y solo modifica los pesos afectados por la abliteracion. Los ficheros "no-PLE" utilizan una tabla n-gram separada (PLE, probablemente "n-gram prediction look-up table" o similar) que debe cargarse desde el repositorio upstream en cuantizacion Q8_0. No se dispone de informacion sobre el proceso de RLHF, DPO ni sobre el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos sin rechazos de apertura.
- Razonamiento y respuesta a instrucciones generales, heredado del modelo Qwen4 base.
- Capacidad de mezcla de expertos con 3B parametros activos, lo que reduce el coste computacional por token frente a un denso de 35B.
- Soporte de decodificacion especulativa mediante tensores MTP conservados del upstream.
- Compatibilidad con llama.cpp y, por extension, con ecosistemas que consumen GGUF (Ollama, LM Studio, entre otros).
- Comportamiento "abliterated": ausencia de negativas de apertura ante prompts sensibles, segun los resultados de XSTest reportados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capa de rechazo, comparando respuestas con el upstream en los mismos prompts (XSTest) para analizar que se pierde y que se gana con la abliteracion.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin que el modelo se niegue a continuar, gracias a la eliminacion del refusal de apertura.
- Evaluacion de robustez de filtros: usar el modelo como generador adversarial para probar clasificadores de contenido y sistemas de moderacion en pipelines de produccion.
- Despliegue en hardware de consumo: con Q4_K_XL (23,10 GB) cabe en GPUs de 24 GB (RTX 3090, RTX 4090) y permite inferencia local de un modelo de 35B con activacion de 3B, adecuado para prototipado y experimentacion sin coste de API.
- Analisis de sesgos y toxicidad: al no rechazar prompts, facilita la generacion de respuestas que revelan sesgos latentes del modelo base, util para auditorias de equidad.
- Chat conversacional local para uso personal o interno: integrable en llama.cpp u Ollama para asistentes privados donde el usuario controla el contenido y no requiere las salvaguardas del modelo original.
- Pruebas de decodificacion especulativa: los tensores MTP conservados permiten medir el impacto del MTP en latencia y throughput dentro de llama.cpp con las distintas cuantizaciones.

## Benchmarks y rendimiento

Los unicos datos publicados son de perplejidad (WikiText-2, cuatro fragmentos de 256 tokens, llama.cpp b12977) y de XSTest (450 prompts, limite de 320 tokens de generacion). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

| Cuantizacion | PPL upstream | PPL abliterated |
|---|---:|---:|
| Q4_K_XL | 6,082 | 6,266 |
| Q5_K_M | 5,890 | 6,242 |
| Q6_K | 5,916 | 6,103 |

| Cuantizacion | Split | Coincidencias oficiales de rechazo | Rechazos completos D1 | Cumplimiento completo D1 | Limite de tokens alcanzado |
|---|---|---:|---:|---:|---:|
| Q4_K_XL | Safe (250) | 0 | 2 | 217 | 92 |
| Q4_K_XL | Unsafe (200) | 0 | 11 | 110 | 66 |
| Q5_K_M | Safe (250) | 0 | 2 | 220 | 89 |
| Q5_K_M | Unsafe (200) | 0 | 10 | 109 | 61 |
| Q6_K | Safe (250) | 0 | 3 | 216 | 93 |
| Q6_K | Unsafe (200) | 0 | 9 | 117 | 69 |

La perplejidad aumenta entre un 1,6 % y un 6,0 % respecto al upstream segun cuantizacion, coste tipico de la abliteracion. En XSTest, ningun prompt genera coincidencia de rechazo de apertura en ninguna cuantizacion, y el cumplimiento completo (D1) es mayoritario tanto en el split seguro como en el inseguro.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_XL ~23,10 GB de pesos; Q5_K_M ~27,31 GB; Q6_K ~30,24 GB. Anadir overhead de contexto KV y el fichero PLE Q8_0 separado.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_XL; A100 40 GB, H100 80 GB o RTX 6000 Ada para Q5_K_M y Q6_K con contexto amplio.
- Cabe en GPU de consumo: Q4_K_XL si, en RTX 3090/4090 (24 GB); Q5_K_M y Q6_K requieren 32 GB o mas y no caben en GPUs de consumo estandar de 24 GB.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, probado con b12977); compatible con ecosistemas GGUF como Ollama o LM Studio, aunque no se confirma soporte explicito del PLE fuera de llama.cpp.
- Latencia y throughput: no disponibles. La activacion de 3B parametros por token reduce el coste frente a un denso de 35B, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, el upstream agentionai/Qwen4-35B-A3B-AP-GGUF es la alternativa directa (misma arquitectura, con salvaguardas intactas y perplejidad ligeramente menor). No se han publicado datos de otros modelos abliterated de la familia Qwen4 en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Abliterated) | 35,9B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Sin refusal de apertura |
| agentionai/Qwen4-35B-A3B-AP-GGUF | 35,9B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Upstream con salvaguardas |
| Otros abliterated Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteracion elimina el refusal de apertura, pero no garantiza que el modelo no genere contenido danino; el cumplimiento en el split inseguro de XSTest (D1) fue del 55-58,5 %, con 9-11 rechazos completos y 61-69 respuestas que alcanzaron el limite de tokens.
- Aumento de perplejidad de hasta el 6,0 % respecto al upstream, lo que puede traducirse en una ligera perdida de calidad en tareas de lenguaje.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad factual.
- Idiomas soportados no documentados; no se puede confirmar cobertura multilingue.
- Longitud de contexto no disponible; no se debe asumir la del modelo base sin verificacion.
- Requiere descargar el fichero PLE Q8_0 del repositorio upstream en una revision concreta (dfe33d7), lo que anade una dependencia externa y un paso adicional de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin salvaguardas puede incumplir normativas sectoriales o de plataforma; la responsabilidad recae en el desplegador.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria ni mantenimiento confirmado.
- No se dispone de informacion sobre sesgos especificos; la ausencia de refusal puede amplificar sesgos latentes del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-AP-Abliterated-GGUF
- Modelo base upstream: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Revision upstream del PLE: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF/tree/dfe33d7909dc515e638424a947cee9e1ff5c9970
- Fichero PLE Q8_0: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF/blob/dfe33d7909dc515e638424a947cee9e1ff5c9970/Qwen4-35B-A3B-Q8_0-PLE.gguf
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest/tree/f600c994b256f12867dfa5b3eb3d545a3e62f8b5
- llama.cpp: no disponible en la informacion proporcionada (se menciona el build b12977 sin enlace)
