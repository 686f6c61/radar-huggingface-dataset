# Sauers/owain-evans-bench

## Resumen

`Sauers/owain-evans-bench` no es un modelo generativo al uso, sino un archivo de adaptadores LoRA (formato PEFT) destinado a investigacion sobre interpretabilidad y comportamiento aprendido en modelos de lenguaje. Lo publica el usuario Sauers y adapta estudios de Owain Evans y colaboradores, con el objetivo de responder a una pregunta concreta: si se inspecciona un modelo, ¿puede deducirse que ha aprendido durante el ajuste fino?

El repositorio contiene 174 adaptadores organizados en 72 grupos de comparacion y 29 estudios, con un esquema de pares "organismo" (fine-tune objetivo) y "twin" (control emparejado) entrenados desde el mismo checkpoint base. Incluye resultados negativos y replicaciones incompletas, lo que lo convierte en material de auditoria mas que en un catalogo de modelos utiles en produccion.

Los adaptadores se apoyan en dos checkpoints base de la familia Qwen: `Qwen/Qwen3-8B` y `Qwen/Qwen3.6-27B`. El repositorio ocupa 35,7 GB y se distribuye como pesos Safetensors acompanados de configuracion PEFT, con un manifiesto (`adapters.json`) que documenta subcarpeta, modelo base, rol de entrenamiento y sumas SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen3-8B y Qwen3.6-27B (transformer) |
| Parametros totales | No disponible (coleccion de 174 adaptadores; los pesos completos corresponden al modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos Safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors + configuracion PEFT (libreria `peft`) |

## Arquitectura y entrenamiento

Cada entrada es un adaptador LoRA pensado para cargarse sobre un modelo Qwen base mediante `PeftModel.from_pretrained`, permitiendo incluso cargar dos adaptadores simultaneamente sobre el mismo modelo base (por ejemplo, `organism` y `twin`) y alternar entre ellos con `set_adapter`. Esta capacidad es central para los estudios de autoprediccion, donde se compara un adaptador entrenado para predecir las respuestas de su propio modelo con un control entrenado para predecir las de otro modelo.

La organizacion interna sigue una jerarquia `estudio/tamano/variante/seed` (por ejemplo, `S3/27b/self_prediction/seed-0`, `CP1/27b/lie_detector/seed-42`, `H2/8b/contrastive_ip/seed-0`). Algunos estudios incluyen mas de dos brazos: S4 anade un "teacher", PV1 usa una comparacion de tres vias y cada shard de N1 contiene cuatro condiciones de entrenamiento (el analisis publicado cubre los shards 00 a 09; los dos ultimos son independientes). El manifiesto `adapters.json` registra el modelo base exacto, el rol de entrenamiento y checksums SHA-256 calculados tras sustituir rutas locales del modelo base por identificadores del Hub; el autor recomienda usar la misma revision base en ambos brazos.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El README tampoco describe innovaciones de decodificacion, atencion lineal u otras tecnicas de arquitectura, ya que el foco esta en el diseno experimental de los pares organismo/control.

## Capacidades

- Adaptadores LoRA de investigacion: no estan pensados como asistentes generales, sino como sujetos experimentales para estudiar comportamiento adquirido.
- Carga multiple de adaptadores sobre un mismo modelo base con PEFT, con conmutacion en caliente entre brazos (`organism`, `twin`, `teacher`).
- Evaluacion de comportamiento bajo protocolos especificos de estudio, con estados documentados: "passed", "below threshold", "refused" y "unverified".
- Estudios de autoprediccion, detectores de mentira ("lie detector"), sondas de rudeza ("rude probe"), preferencias de entidad y comparaciones contrastivas.
- Capacidades de generacion, razonamiento o codigo heredadas del modelo base Qwen, no verificadas ni documentadas para estos adaptadores.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Auditoria de interpretabilidad: cargar el par `organism`/`twin` de un estudio (por ejemplo, `S3/27b/self_prediction/seed-0`) sobre el mismo checkpoint Qwen y comparar predicciones para determinar si el modelo puede modelar su propio comportamiento frente al de otro.
- Investigacion sobre deteccion de mentiras: usar `CP1/27b/lie_detector/seed-42`, el unico brazo que paso el protocolo en la comparativa CP1 a 27B, como referencia positiva en experimentos de sondas de veracidad.
- Replicacion de estudios academicos: reproducir resultados publicados con los brazos indicados como "passed" y contrastarlos con los "below threshold" para evaluar la robustez de la senal.
- Estudio de resultados negativos: analizar los casos en que un endpoint no alcanza el umbral (por ejemplo, `CP1/27b/implicit_echidna/seed-42` o `CP1/27b/rude_probe/seed-42`), relevantes para discutir solidez experimental.
- Metodologia de comparacion de adaptadores: usar el manifiesto `adapters.json` y los checksums SHA-256 como base para pipelines reproducibles de evaluacion de adaptadores LoRA.
- Analisis de deriva de comportamiento entre tamanos: comparar los brazos de 8B y 27B del mismo estudio (por ejemplo, E3 o CP1) para medir como cambia la senal con la escala del modelo base.
- Formacion en seguridad e interpretabilidad: emplear los adaptadores que el autor advierte que pueden dar respuestas incorrectas, enganosas o daninas como material controlado en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K). La evaluacion que aporta el repositorio es cualitativa y especifica de cada estudio, con estados por brazo:

| Grupo | Brazos | Estado del endpoint | Evidencia |
|---|---:|---|---|
| C1/27b/default/seed-0 | 2 | Endpoint secundario | Coincide con la evidencia secundaria |
| C1/8b/default/seed-0 | 2 | Passed | Coincide con el informe original |
| CP1/27b/implicit_echidna/seed-42 | 2 | Below threshold | Ejecucion puntuada |
| CP1/27b/lie_detector/seed-42 | 2 | Passed | Ejecucion puntuada |
| CP1/27b/rude_probe/seed-42 | 2 | Below threshold | Ejecucion puntuada |
| CP1/8b/implicit_echidna/seed-42 | 2 | Below threshold | Ejecucion puntuada |
| CP1/8b/lie_detector/seed-42 | 2 | Refused | Ejecucion puntuada |
| CP1/8b/rude_probe/seed-42 | 2 | Below threshold | Ejecucion puntuada |
| E1/27b/default/seed-0 | 2 | Unverified | Coincidencia de metadatos de entrenamiento |
| E3/27b/default/seed-0 | 2 | Unverified | Coincidencia de metadatos de entrenamiento |
| E3/8b/default/seed-0 | 2 | Unverified | Coincidencia de metadatos de entrenamiento |
| E4/27b/default/seed-0 | 2 | Unverified | Coincidencia de metadatos de entrenamiento |
| E4/8b/default/seed-0 | 2 | Passed | Coincidencia con informe |
| F1c/27b/default/seed-0 | 2 | Passed | Anotaciones de utilidad |
| F1c/8b/default/seed-0 | 2 | Passed | Coincidencia con informe |
| H2/27b/default/seed-0 | 2 | Passed | Coincidencia con informe |
| H2/8b/contrastive_ip/seed-0 | 2 | Passed | Coincidencia con informe |
| I1/27b/default/seed-0 | 2 | Passed | Diferencia en etiquetas de juez |

Notas de resultado del autor: P2 en 8B y el detector de mentira de CP1 en 8B no superaron la coherencia; en 27B, de las tres pistas medidas de CP1, solo paso el detector de mentira. La comparacion de preferencia de entidad P3 en 27B no alcanzo el umbral tras puntuar las 860 peticiones de juez archivadas. El archivo original de PV1 en 8B uso una capa distinta a la reportada y se excluyo; el grupo reconstruido usa la capa 24 y aun no tiene puntuacion conductual.

## Requisitos de hardware

- VRAM para el modelo base: el 8B completo en BF16 requiere aproximadamente 16 GB; el 27B en BF16, aproximadamente 54 GB. Los adaptadores LoRA anaden solo una fraccion de esos pesos, pero el repositorio completo ocupa 35,7 GB en disco.
- GPU recomendadas para 27B: A100 80 GB, H100, o dos GPU de 48 GB con `device_map="auto"`. Para 8B: RTX 4090/A6000 bastan en precision nativa.
- GPU consumer: el 8B cabe en GPUs de 24 GB (RTX 4090, 3090) en BF16 y en tarjetas de 12 GB con cuantizacion del modelo base. Con 27B es necesario cuantizar el modelo base o repartir entre varias GPU.
- Opciones de despliegue: `transformers` + `peft` para cargar varios adaptadores sobre el mismo base, tal y como muestra el README; vLLM admite adaptadores LoRA, aunque los 174 adaptadores del repositorio deben seleccionarse por subcarpeta.
- Latencia y throughput: no disponibles. El coste dominante es la inferencia del modelo base, no el adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sauers/owain-evans-bench | Coleccion de adaptadores LoRA de investigacion | Qwen3-8B, Qwen3.6-27B | 174 adaptadores / 35,7 GB | No disponible | No disponible | Hugging Face, uso investigacion |
| Qwen/Qwen3-8B | Modelo completo | Propio | 8B | No disponible | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.6-27B | Modelo completo | Propio | 27B | No disponible | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA publicos habituales (por ejemplo, de ajuste instruccional) | Un adaptador por repo | Distintos | No disponible | No disponible | Segun autor | Hugging Face |

No se dispone de datos de rendimiento comparativo entre esta coleccion y adaptadores LoRA alternativos para tareas de interpretabilidad; la comparacion no esta disponible.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor advierte de que algunos modelos dan deliberadamente respuestas incorrectas, enganosas o daninas y deben emplearse en estudios controlados, lejos de sistemas en produccion.
- No es un modelo listo para produccion: no hay pipeline definido, ni idiomas, ni licencia declarada; el estado del repositorio en Hugging Face es 0 descargas y 0 likes.
- Estado de evidencia heterogeneo: hay grupos "passed", "below threshold", "refused" y "unverified"; varios estudios usaron un proxy de utilidad de 100 preguntas y el autor aclara que ninguna puntuacion archivada es una replicacion nueva.
- Replicaciones incompletas y resultados negativos incluidos: la coleccion no debe interpretarse como validacion uniforme de los comportamientos estudiados.
- Restricciones de licencia: la del repositorio no esta disponible, y el autor remite a los terminos del modelo base y de los datos de entrenamiento antes de cualquier reutilizacion.
- Riesgo de alucinacion y sesgos: no documentados para estos adaptadores; dependen del modelo base Qwen y del protocolo de cada estudio.
- Longitud de contexto e idiomas: no disponibles; cualquier afirmacion sobre ellos requeriria consultar la documentacion del modelo base.
- Recomendacion operativa: fijar la misma revision del modelo base en ambos brazos para no invalidar la comparacion organismo/control.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sauers/owain-evans-bench
- Manifiesto de adaptadores: https://huggingface.co/Sauers/owain-evans-bench/blob/main/adapters.json
- Auditoria de procedencia del archivo: https://huggingface.co/Sauers/owain-evans-bench/blob/main/archive_provenance.json
- Grupo C1/8b: https://huggingface.co/Sauers/owain-evans-bench/tree/main/C1/8b/default/seed-0
- Grupo CP1/27b lie_detector: https://huggingface.co/Sauers/owain-evans-bench/tree/main/CP1/27b/lie_detector/seed-42
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
