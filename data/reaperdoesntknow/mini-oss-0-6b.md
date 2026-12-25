# reaperdoesntknow/Mini-oss-0.6b

## Resumen

Mini-oss-0.6b es un modelo de generacion de texto publicado en Hugging Face por el usuario reaperdoesntknow, asociado al colectivo Convergent Intelligence LLC: Research Division. El repositorio utiliza la arquitectura `gpt_oss` de la libreria Transformers y los pesos suman 664.434.352 parametros, por lo que se trata de un modelo pequeno, de menos de mil millones de parametros, orientado a generacion conversacional y a ejecucion en hardware modesto. El pipeline declarado es `text-generation` y los tags incluyen `conversational` y `endpoints_compatible`.

La relevancia de este lanzamiento radica en su encuadre dentro del marco teorico Discrepancy Calculus (DISC), una propuesta de Convergent Intelligence que trata las singularidades del entrenamiento (mesetas de perdida, colapso de modos, olvido catastrofico) como senales estructurales en lugar de fallos a suavizar. El modelo se presenta como parte de una cadena de investigacion que incluye trabajos previos de la misma organizacion sobre estructura frente a escala y cognicion dual.

La informacion publicada es muy limitada: la model card conserva la plantilla automatica de Hugging Face sin cumplimentar, y no se documentan licencia, idiomas, contexto, datos de entrenamiento ni resultados de evaluacion. Esta ficha recoge los datos verificables del Hub y marca explicitamente como no disponibles el resto de apartados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gpt_oss` (Transformer decoder-only, segun el tag de arquitectura de Transformers) |
| Parametros totales | 664.434.352 (664,4 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 2,7 GB |
| Pipeline | text-generation |
| Fecha de creacion | 2025-09-06 |
| Ultima actualizacion | 2026-12-25 |
| Descargas | 1925 |
| Likes | 0 |

## Arquitectura y entrenamiento

El unico dato arquitectonico firme es el tag `gpt_oss`, que en el ecosistema de Transformers identifica la familia de arquitecturas de modelos abiertos de tipo GPT (decoder-only con atencion causal). Con 664,4 millones de parametros y un repositorio de 2,7 GB, el checkpoint almacena pesos en precision alta (coherente con aproximadamente 4 bytes por parametro en fp32), lo que sugiere que no se ha publicado una version cuantizada en el mismo repositorio. No hay informacion sobre numero de capas, dimensiones de embedding, cabezas de atencion, uso de atencion agrupada por consultas (GQA) ni sobre si emplea decodificacion especulativa o atencion lineal.

Respecto al entrenamiento, la model card no aporta ningun dato: no se especifica el volumen de tokens, la composicion del dataset, si hubo fases de ajuste fino supervisado, RLHF o DPO, ni los hiperparametros o el regimen de precision (fp32, bf16, fp16). El unico marco conceptual declarado es Discrepancy Calculus (DISC), presentado por el autor como un enfoque de teoria de la medida para medir y controlar la brecha entre la salida esperada y la observada del modelo. Dentro de ese marco se citan tres conceptos: el operador de discrepancia (D), los conjuntos de salto (fronteras donde el comportamiento cambia de forma discontinua) y el "ghost imprinting" (transferencia de conocimiento del profesor al alumno a traves de la topologia del espacio de pesos en lugar de una senal de destilacion explicita). No obstante, el repositorio no documenta si Mini-oss-0.6b se entreno mediante destilacion, ni que profesor o profesores se habrian utilizado, ni se publican trazas de entrenamiento que permitan verificar estas afirmaciones.

## Capacidades

- Generacion de texto autoregresiva: es la capacidad declarada por el pipeline `text-generation`.
- Uso conversacional: el tag `conversational` indica que el modelo esta orientado a dialogos multi-turno, aunque no se documenta el formato de prompt ni el ajuste de plantilla de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede desplegarse en infraestructura de inferencia gestionada compatible con el formato estandar de Transformers.
- Compatibilidad con la libreria Transformers y por tanto con pesos safetensors cargables mediante `AutoModelForCausalLM` o la clase especifica de `gpt_oss`.
- Razonamiento, codigo, matematicas, vision, audio, tool calling, function calling, agentes, modo think o capacidades multilingues: no disponibles. La model card no documenta ninguna de estas capacidades y no hay evaluaciones que las respalden.

## Casos de uso

- Prototipado rapido de interfaces conversacionales en local: con 664 millones de parametros, el modelo puede cargarse en una GPU de consumo o incluso en CPU para validar flujos de chat y plantillas de prompt antes de migrar a un modelo mayor.
- Experimentacion educativa con arquitecturas `gpt_oss`: sirve como banco de pruebas de bajo coste para estudiar tokenizacion, generacion con distintas temperaturas y efectos de la longitud de contexto en modelos decoder-only pequenos.
- Investigacion sobre el marco Discrepancy Calculus: el modelo forma parte del portafolio de Convergent Intelligence, por lo que es el punto de partida natural para reproducir o comparar los conceptos de operador de discrepancia y conjuntos de salto descritos en la documentacion del autor.
- Generacion de texto en entornos con recursos limitados: su tamano permite ejecutarlo en portatiles con GPU integrada o en contenedores sin acelerador dedicado para tareas de autocompletado y redaccion asistida de baja exigencia.
- Base para ajuste fino ligero (LoRA o adaptadores): al tener menos de mil millones de parametros, es viable reentrenar adaptadores en una unica GPU de 16-24 GB para dominios concretos, siempre que se resuelva la ausencia de licencia documentada.
- Evaluacion comparativa de la familia: util como referencia de linea base en estudios que comparen modelos pequenos de menos de 1B parametros en tareas de generacion libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card conserva la seccion de evaluacion sin cumplimentar, y el Hub no incluye tarjetas de resultados, tablas comparativas ni metricas de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: con 664,4 millones de parametros, la carga en fp32 requiere aproximadamente 2,7 GB solo de pesos; en fp16 o bf16, alrededor de 1,4 GB; en cuantizaciones de 8 bits, unos 0,7 GB, y en 4 bits, en torno a 0,4 GB. A ello hay que sumar la memoria de la cache KV, que depende de una longitud de contexto no documentada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 y margen para la cache KV, como GTX 1660, RTX 3050, RTX 4060 o superiores; en fp32 conviene disponer de 6-8 GB (RTX 3060, RTX 4060 Ti, A10). Las A100, H100 o L40S son innecesarias para este tamano salvo en escenarios de altisimo throughput por lote.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas en fp16, y en GPUs de 4 GB si se cuantiza.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` es la via documentada por los tags. Al no haber pesos GGUF publicados, llama.cpp u Ollama requeririan una conversion previa a partir de safetensors. vLLM, TGI y servidores compatibles con la API de OpenAI pueden servir el checkpoint en formato Transformers, aunque no hay configuracion de vLLM publicada ni validada.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Mini-oss-0.6b (reaperdoesntknow) | 664,4 M | no disponible | no disponible | Hugging Face, safetensors, 1925 descargas | no disponible |
| Qwen2.5-0.5B | 494 M aprox. | 32.768 tokens (segun documentacion oficial) | Apache 2.0 | Hugging Face, amplio ecosistema | si, publicado por el autor |
| SmolLM2-360M | 362 M aprox. | 8.192 tokens (segun documentacion oficial) | Apache 2.0 | Hugging Face, integrado en Transformers | si, publicado por el autor |
| Gemma 2 2B | 2.600 M aprox. | 8.192 tokens (segun documentacion oficial) | Gemma Terms of Use | Hugging Face | si, publicado por el autor |

Nota: los datos de los modelos comparables provienen de su documentacion publica habitual y se incluyen como referencia de categoria; la ficha no dispone de mediciones propias del modelo reseñado que permitan comparar calidad.

## Limitaciones y advertencias

- Model card sin cumplimentar: todos los campos relevantes (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluacion) figuran como "[More Information Needed]". La informacion sobre el modelo es practicamente inexistente.
- Ausencia de licencia declarada: sin licencia explicita no puede asumirse permiso para uso comercial, redistribucion ni modificacion. Cualquier despliegue en produccion requiere aclarar este punto con el autor.
- Riesgo de alucinacion: al no haber evaluaciones publicadas ni documentacion de ajuste instructivo, no puede acotarse el riesgo de generar contenido facturado incorrectamente. En modelos de menos de 1B parametros sin ajuste documentado el riesgo suele ser alto.
- Idiomas no declarados: se desconoce si el modelo esta entrenado predominantemente en ingles o en otros idiomas, lo que impide asumir competencia en castellano.
- Contexto desconocido: sin longitud de contexto documentada no es posible disenar aplicaciones que dependan de ventanas largas ni estimar la memoria de la cache KV.
- Sin documentacion de sesgos: no hay analisis de sesgos, toxicidad ni evaluaciones de seguridad.
- Origen del marco teorico no verificado: las afirmaciones sobre Discrepancy Calculus, ghost imprinting y conjuntos de salto provienen exclusivamente de la documentacion del propio autor; no se ha encontrado validacion independiente en la informacion disponible.
- Repositorio de 2,7 GB para 664 M de parametros: coherente con pesos en fp32, lo que implica mayor huella de disco y ancho de banda que una version bf16 equivalente.
- Popularidad nula (0 likes) y un numero moderado de descargas (1925) tras mas de un ano desde su creacion, lo que sugiere ausencia de comunidad y de mantenimiento activo, pese a una actualizacion reciente del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Mini-oss-0.6b
- Perfil del autor / Convergent Intelligence LLC: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Articulo de referencia sobre emisiones de carbono citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto de aprendizaje automatico: https://mlco2.github.io/impact
