# peng12345/IF-YFXJ-27B-v1

## Resumen

IF-YFXJ-27B-v1 es un checkpoint de 27 000 millones de parámetros en BF16 publicado por el usuario peng12345, afinado a partir de Qwen/Qwen3.8-27B. No es un modelo conversacional generico al uso: su proposito declarado es la toma de decisiones estructuradas, es decir, recibir un estado de tarea y un conjunto de opciones (de 2 a 26 en una sola pasada) y devolver una distribucion de probabilidad sobre ellas. El modelo se distribuye con un paquete de inferencia propio que expone un endpoint `/v1/systemone`, distinto del endpoint causal estandar de chat.

El checkpoint es el resultado de fusionar tres checkpoints entrenados en iteraciones sucesivas de datos, manteniendo la misma arquitectura, tokenizador y configuracion de servicio que la release anterior de la familia IF Decision. La relevancia actual es doble: por un lado, ofrece un formato de inferencia especializado para evaluacion de decisiones con resultados publicados y reproducibles; por otro, su licencia Apache 2.0 y su compatibilidad con endpoints lo hacen apto para integracion en pipelines propios.

El dato de parametros totales confirmado por safetensors es de 27 356 728 560, con un repositorio de 54,7 GB. La model card no detalla la longitud de contexto, los idiomas soportados ni el volumen de tokens de entrenamiento, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.8-27B, con capas de atencion completa que el servidor lee de forma bidireccional (indices 3, 7, ..., 63) |
| Parametros totales | 27 356 728 560 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la release se publica en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y conserva su arquitectura y tokenizador. La innovacion principal no esta en el backbone sino en la ruta de inferencia: el servidor procesa el prompt de forma bidireccional en las capas de atencion completa (indices cero-based 3, 7, ..., 63), renderiza el `state` y las `questions`, mapea reversiblemente las claves de opcion originales al rango A-Z y lee las probabilidades directamente desde los logits de las letras. Esta ruta es distinta de la de un endpoint causal de chat estandar, que produce una inferencia diferente.

El entrenamiento se organizo en iteraciones sucesivas de datos, con ajustes en la formulacion de preguntas, la frecuencia relativa de tipos de opcion y la cobertura de opciones, guiados por caracteristicas agregadas de evaluacion. Los pesos publicados son la fusion de tres checkpoints de esas iteraciones. La model card afirma explicitamente que no se usaron items, entradas, respuestas ni etiquetas individuales del Decision Index para reconstruir o entrenar los datos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La estrategia de decision soporta 2-26 opciones en una sola pasada. Para peticiones mas amplias, cada candidato se puntua en grupos casi iguales de como maximo 25 opciones; los tres mejores de cada grupo avanzan, sujetos al limite de finalistas de la implementacion. La pasada final reparte 0,999 de la masa de probabilidad entre los finalistas y el resto de forma proporcional a las probabilidades de primera ronda de los no finalistas.

## Capacidades

- Toma de decisiones estructurada: seleccion entre 2 y 26 opciones en una sola pasada, con salida de distribucion de probabilidad sobre las opciones.
- Escalado a conjuntos amplios de opciones mediante agrupacion y rondas de finalistas.
- Mapeo reversible de claves de opcion a letras A-Z y restauracion de las claves originales en la respuesta.
- Servicio HTTP propio con endpoint `/v1/systemone` y verificacion de salud en `/health`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multimodal declarada por el pipeline `image-text-to-text` (no se detalla el alcance en la model card).
- No se documentan capacidades de tool calling, agentes, modo thinking ni audio.

## Casos de uso

- Evaluacion de sistemas de decision: el modelo se integra como motor HTTP en el pipeline de Decision Index (`python -m decision_index pipeline --engine http`) para ejecutar suites publicas y comparar resultados entre versiones.
- Enrutamiento de peticiones: dado un estado de tarea y un conjunto de destinos posibles, el modelo devuelve probabilidades que pueden usarse para seleccionar la ruta con mayor confianza o para umbrales de derivacion.
- Clasificacion con opciones multiples: cualquier tarea formulable como eleccion entre alternativas etiquetadas (categorias, intents, niveles de severidad) se puede servir con el endpoint de decision sin reentrenar.
- Investigacion sobre calibracion: la salida es una distribucion con masa normalizada (0,999 entre finalistas), lo que permite analizar calibracion y comparar con heuristicas.
- Reproduccion de evaluaciones: el paquete incluye un script `reproduce_request.py` y un manifiesto de release con SHA-256 por shard, lo que facilita auditorias y replicas en entornos aislados con flags offline.
- Seleccion en pipelines con muchas opciones: el modo de grupos de 25 con ronda de finalistas permite manejar catalogos grandes sin cambiar el modelo subyacente.
- Despliegue en infraestructura propia: al ser Apache 2.0 y funcionar con transformers y vLLM, se puede servir en un A100-80GB con el stack incluido.

## Benchmarks y rendimiento

La model card referencia resultados publicos de la suite Decision Index Text Public 0.3, pero no incluye cifras numericas en la informacion proporcionada. Los artefactos completos estan en el dataset `peng12345/IF-YFXJ-27B-v1-decision-index-results`. No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: aproximadamente 70 GiB para snapshot mas runtime en BF16, segun la model card; requiere GPU de 80 GB.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (configuracion usada en la evaluacion); se necesita una GPU de 80 GB de VRAM y un driver compatible con los wheels de PyTorch CUDA 13.
- Cabe en GPU de consumo: no, con los requisitos declarados (80 GB).
- Opciones de despliegue: paquete de inferencia propio con `serve_if_decision.sh`, que levanta el servicio en un puerto y vLLM en otro (`--port 18080 --vllm-port 18081`); Linux, Python 3.12.
- Almacenamiento: unos 54,7 GB de pesos mas caches de wheels y compilacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IF-YFXJ-27B-v1 | 27,36 B | No disponible | Decision estructurada sobre base Qwen3.8-27B | Apache 2.0 | Hugging Face, 60 descargas |
| Qwen/Qwen3.8-27B (modelo base) | ~27 B | No disponible | LLM generativo generalista | Segun el modelo base | Hugging Face |
| Alternativas de clasificacion/decision especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con el modelo base ni con otras alternativas.

## Limitaciones y advertencias

- El endpoint causal de chat produce una inferencia distinta a la ruta de decision; usar el endpoint equivocado invalida la comparacion con los resultados publicados.
- La model card no documenta sesgos, idiomas soportados ni comportamiento fuera de la tarea de decision.
- Riesgo de alucinacion no evaluado en la informacion disponible; la salida es una distribucion sobre opciones, pero la formulacion de las opciones condiciona el resultado.
- Para mas de 26 opciones se aplica una heuristica de agrupacion y finalistas que puede alterar la distribucion frente a una pasada unica.
- La reproducibilidad exige fijar `MODEL_REVISION` al SHA completo y verificar cada shard con `release_manifest.json` (SHA-256 y tamano LFS).
- El modelo es un finetune de terceros con 60 descargas y 0 likes; no hay validacion independiente publicada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se deben revisar `LICENSE` y `NOTICE` del paquete de inferencia por la atribucion de codigo de StartLux-Decision.
- Requiere hardware de gama alta (80 GB de VRAM) y un stack concreto (CUDA 13, Python 3.12), lo que limita el despliegue en entornos mas modestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peng12345/IF-YFXJ-27B-v1
- Resultados de evaluacion (dataset): https://huggingface.co/datasets/peng12345/IF-YFXJ-27B-v1-decision-index-results/tree/main/runs/IF-YFXJ-27B-v1-text-public-0.3
- Manifiesto de release: https://huggingface.co/datasets/peng12345/IF-YFXJ-27B-v1-decision-index-results/blob/main/runs/IF-YFXJ-27B-v1-text-public-0.3/release_manifest.json
- Repositorio de referencia StartLux-Decision: https://github.com/StartLuxLabs/StartLux-Decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
