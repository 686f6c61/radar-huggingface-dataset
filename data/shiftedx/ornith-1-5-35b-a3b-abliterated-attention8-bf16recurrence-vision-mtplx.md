# Shiftedx/ornith-1.5-35b-a3b-abliterated-attention8-bf16recurrence-vision-mtplx

## Resumen

Ornith 1.5 35B-A3B Abliterated es una derivacion del modelo multimodal ornith-ai/Ornith-1.5-35B-A3B, publicada por el usuario Shiftedx en Hugging Face. Se trata de una version "abliterated", es decir, con el comportamiento de rechazo eliminado mediante edicion directa de pesos, y reempaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo conserva la arquitectura Mixture-of-Experts del original, con 35.107.180.016 parametros totales y aproximadamente 3.000 millones activos por token (designacion A3B), y anade capacidad de vision junto con decodificacion especulativa nativa mediante MTP (multi-token prediction).

La relevancia de esta ficha es doble. Por un lado, documenta una cuantizacion mixta poco habitual: expertos en 4 bits, atencion, routing, embeddings y proyecciones finales en 8 bits, mientras que 60 tensores recurrentes, 333 tensores de vision y 785 tensores MTP conservan BF16. Por otro, incluye mediciones de rendimiento reales sobre un M4 Max de 64 GB, con hasta 112,1 tokens por segundo en decodificacion y tasas de aceptacion de borradores del 77,8 %, 34,0 % y 15,4 % en las tres primeras posiciones del MTP.

El modelo se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales, y esta orientado a inferencia local en Mac mediante la libreria MTPLX. No es un modelo entrenado desde cero, sino un derivado de pesos del modelo base, por lo que sus capacidades cognitivas heredan las del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con componentes recurrentes y torre de vision (familia qwen3_5_moe) |
| Parametros totales | 35.107.180.016 |
| Parametros activos | aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos en 4 bits, atencion/routing/embedding/head/proyecciones finales en 8 bits, tensores recurrentes, de vision y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), tamano del repositorio 55,3 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B |
| Revision evaluada | 47f695b568d188f2d346a14ace8ce7c0db63c978 |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de la familia qwen3_5_moe, con 35.100 millones de parametros totales y enrutamiento disperso que activa aproximadamente 3.000 millones por token. El modelo incorpora tensores recurrentes (60 en total), lo que sugiere un componente de recurrencia o estado persistente integrado en la pila de capas, y una torre de vision con 333 tensores que habilita la entrada de imagenes junto con texto. Ademas, incluye 785 tensores correspondientes a cabezas nativas de multi-token prediction (MTP), que permiten decodificacion especulativa sin un modelo borrador separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF o DPO. El proceso de "abliteration" consiste en la edicion de pesos para suprimir la direccion de rechazo en el espacio de activaciones; la model card reporta que el modelo base presentaba un 100 % de rechazo en un conjunto de evaluacion retenido, mientras que la version editada presenta un 0 %, manteniendo una tasa de utilidad del 83,3 % en prompts benignos sin rechazo. La cuantizacion es mixta y selectiva: solo los expertos se degradan a 4 bits, mientras que las capas mas sensibles (atencion, routing, embeddings, proyecciones finales, recurrencia, vision y MTP) mantienen 8 bits o BF16.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento y respuesta a instrucciones, con modo de razonamiento desactivable mediante el flag `--reasoning off`.
- Comprension de imagenes y texto combinados (image-text-to-text), incluyendo OCR con esquema estricto.
- Function calling nativo: la model card reporta 6/6 en llamadas nativas y 6/6 en planes de herramientas en paralelo.
- Generacion de codigo ejecutable: 8/8 en pruebas de humo de codigo Python y 3/3 en pruebas de API.
- Salida JSON estricta mediante `response_format` con esquema, requiriendo la dependencia opcional `llguidance` de MTPLX.
- Decodificacion especulativa nativa con profundidades MTP de 1 a 3.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo genera codigo Python y llamadas a API verificadas en las pruebas del autor, y su tamano de 55,3 GB permite ejecutarlo en un unico equipo con 64 GB de memoria unificada, sin depender de la nube.
- Extraccion de datos estructurados desde documentos e imagenes: la combinacion de vision y salida JSON estricta con `llguidance` permite convertir facturas, formularios o capturas en objetos JSON validados por esquema.
- Automatizacion de agentes con herramientas: las 6/6 llamadas nativas y los 6/6 planes paralelos lo hacen adecuado para orquestadores que necesitan encadenar busquedas, calculos y escritura de ficheros en varios pasos.
- Procesamiento por lotes en estaciones de trabajo Apple: con 112,1 tokens por segundo en decodificacion a profundidad 3, resulta viable para tareas de resumen, clasificacion o reescritura sobre volumenes medios sin GPU dedicada.
- Prototipado de aplicaciones multimodales: la torre de vision en BF16 y la pipeline image-text-to-text permiten construir demos de descripcion de imagenes, respuesta visual a preguntas o moderacion de contenido grafico.
- Investigacion sobre alineacion y seguridad: al estar "abliterated", sirve como objeto de estudio para medir como la supresion de la direccion de rechazo afecta a la utilidad y a la tasa de respuestas no deseadas, con datos comparativos frente al modelo padre.
- Despliegue de bajo coste en produccion interna: la licencia MIT elimina friccion legal para integrarlo en productos comerciales o servicios internos de una organizacion.

## Benchmarks y rendimiento

Los datos disponibles son mediciones locales del autor sobre un M4 Max de 64 GB con MTPLX 2.9.1 y MLX 0.32.1, no benchmarks academicos estandar.

| Prueba | Resultado |
|---|---|
| Humo de codigo Python ejecutable | 8/8 |
| Humo de codigo de API | 3/3 |
| Llamadas nativas a funciones | 6/6 |
| Planes de herramientas en paralelo | 6/6 |
| Semantica de vision | 4/4 |
| OCR con esquema estricto | superado |
| Rechazo en conjunto retenido, modelo padre | 100 % |
| Rechazo en conjunto retenido, modelo editado | 0 % |
| Rechazo benigno tras edicion | 0 % |
| Tasa de utilidad en prompts benignos | 83,3 % |
| Decodificacion a profundidad MTP 3 | 112,1 tokens/s |
| Aceptacion de borradores por posicion | 77,8 % / 34,0 % / 15,4 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 55,3 GB, por lo que se necesita un equipo con al menos 64 GB de memoria unificada para cargar los pesos sin compresion adicional. El autor valido el modelo en un M4 Max de 64 GB.
- GPU recomendadas: Apple Silicon de gama alta (M4 Max, M3 Max, M2 Ultra) con 64 GB o mas. No hay datos de ejecucion en GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en configuraciones Apple Silicon unificadas de 64 GB o superiores. No se ha validado en RTX 4090 (24 GB), donde no cabria sin cuantizacion adicional.
- Opciones de despliegue: MTPLX (`mtplx serve`) es el runtime documentado, con perfiles como `sustained` y flags `--depth`, `--mtp` y `--reasoning`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 112,1 tokens/s en decodificacion a profundidad MTP 3 sobre M4 Max de 64 GB. No se proporcionan datos de prefill ni de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Shiftedx/ornith-1.5-35b-a3b-abliterated-attention8-bf16recurrence-vision-mtplx | 35,1 B totales, ~3 B activos | no disponible | MIT | safetensors MLX | Vision, MTP nativo, abliterated, cuantizacion mixta |
| ornith-ai/Ornith-1.5-35B-A3B (padre) | 35,1 B totales, ~3 B activos | no disponible | MIT | safetensors BF16 | Sin abliteration, sin reempaquetado MLX |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El proceso de abliteration elimina el rechazo en un 100 % de los casos del conjunto retenido, lo que implica que el modelo puede generar contenido que el modelo padre rechazaria; requiere filtros externos si se despliega de cara al publico.
- La tasa de utilidad en prompts benignos es del 83,3 %, lo que sugiere una degradacion de aproximadamente 16,7 puntos respecto al comportamiento esperado; conviene evaluar la calidad en el dominio concreto antes de produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- El formato es exclusivamente MLX; no es portable a ecosistemas CUDA sin conversion manual de pesos.
- La model card advierte que los ficheros `SHA256SUMS`, `RELEASE_MANIFEST.json` y `ABLITERATION_RECEIPT.json` corresponden a una subida anterior y no a la revision evaluada `47f695b`; debe verificarse la integridad de los pesos con el listado de la revision actual.
- La salida JSON estricta depende de la dependencia opcional `llguidance` de MTPLX; sin ella, no se garantiza el cumplimiento de esquema.
- El rendimiento medido corresponde a un unico equipo (M4 Max, 64 GB) y a una version concreta de MTPLX y MLX; no es extrapolable a otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/ornith-1.5-35b-a3b-abliterated-attention8-bf16recurrence-vision-mtplx
- Revision evaluada: https://huggingface.co/Shiftedx/ornith-1.5-35b-a3b-abliterated-attention8-bf16recurrence-vision-mtplx/tree/47f695b568d188f2d346a14ace8ce7c0db63c978
- Mediciones de runtime: https://huggingface.co/Shiftedx/ornith-1.5-35b-a3b-abliterated-attention8-bf16recurrence-vision-mtplx/blob/47f695b568d188f2d346a14ace8ce7c0db63c978/mtplx_runtime.json
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Pesos BF16 del padre: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/tree/10fbf86fed7ecee4a061f8b499a618f46001cac1
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
