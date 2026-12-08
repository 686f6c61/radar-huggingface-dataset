# tachara-ai/Decisio-12b-tuned-v2-commit

## Resumen

Decisio-12b-tuned-v2-commit es un ajuste fino del modelo google/gemma-4-12B-it (revision 707f0a3b) desarrollado por tachara-ai. No es un modelo conversacional generico: es un modelo de decision que responde preguntas tipadas sobre un estado (si/no, puntuacion, eleccion entre opciones) devolviendo una probabilidad calibrada para cada opcion. El ajuste se realizo mediante un adaptador LoRA fusionado en los pesos base y se sirve a traves del framework decisio, que aplica una plantilla de prompt, una lectura de letras de opcion, temperaturas por tipo de pregunta y una regla de commit especifica.

La relevancia de este repositorio esta en la variante "commit": sobre las probabilidades calibradas se aplica una regla que empuja las probabilidades si/no estrictamente entre 0,20 y 0,80 hacia el borde de esa banda del lado correspondiente, de modo que la respuesta binaria nunca cambia pero su calibracion si. Es un modelo nuevo, no una actualizacion de los repositorios Decisio-12b-tuned anteriores (calibrated, commit y commit-think), que siguen siendo los 12B por defecto de decisio.

Con 11.959.730.224 parametros reales en safetensors y un tamano de repositorio de 24,0 GB, hereda del base la arquitectura Gemma 4 y la licencia Apache 2.0. La model card no detalla la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (modelo base google/gemma-4-12B-it, revision 707f0a3b); etiqueta de libreria gemma4_unified |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia del modelo base) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y aplica un adaptador LoRA que se fusiona en los pesos base. La fusion se realizo en fp32 y se redondeo una sola vez a bf16 de forma estocastica con semilla 0, mediante `python -m decisio.hub_bf16 merge`. Segun la model card, la fusion conserva 0,999999 del cambio del adaptador en el espacio de pesos, y el resto de tensores son los del base byte a byte. El fichero `decision_config.json` lista cada archivo por sha256 junto con los hechos de la fusion, y `SHA256SUMS` lista los ficheros del repositorio.

Los datos de entrenamiento no se divulgan. La model card indica que no se usaron items de evaluacion del Decision Index ni de JevBench en el entrenamiento ni en la seleccion de checkpoints, y que los datos se descontaminaron contra los conjuntos de test publicos de ambos boards. El entrenamiento incluyo los splits oficiales de entrenamiento de algunos benchmarks publicos bajo sus licencias, sin usar items de test o evaluacion, y cada fila de entrenamiento se comprobo contra los test publicos de ambos boards. Las temperaturas se ajustaron por minima log loss por tipo de pregunta y banda de numero de opciones, sobre la lectura plana.

La innovacion tecnica no esta en la arquitectura, sino en la capa de decision: plantilla de prompt propia, lectura de letras de opcion, temperaturas por tipo de pregunta (si/no 2,01; puntuacion 0,7109; eleccion 1,5274; eleccion por numero de opciones 2-10: 1,5577, 11-26: 1,3713, 27-255: 1,6042) y una regla de commit para si/no. Cargar los pesos solo con vLLM los trata como un checkpoint Gemma 4 ordinario, pero no aplica esta capa.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado con una probabilidad por opcion: si/no, puntuacion y eleccion entre opciones.
- Calibracion de probabilidades ajustada por tipo de pregunta y banda de numero de opciones.
- Regla de commit en si/no: una probabilidad estrictamente entre 0,20 y 0,80 se reporta en el borde de esa banda de su propio lado (0,80 por encima de un medio, 0,20 en o por debajo), sin cambiar la respuesta.
- Servicio mediante decisio 0.35.0 o superior, con motor vLLM (`decisio.serve.vllm_engine`).
- Informe de valores por defecto y overrides en `/health`, `systemone.repository_defaults` y `systemone.flavor`.
- Capacidades generativas generales del base Gemma 4 12B-it: no documentadas de forma especifica en la model card.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion binaria calibrada en produccion: el modelo devuelve una probabilidad si/no con la regla de commit aplicada, util para umbrales operativos donde se necesita una probabilidad bien comportada en lugar de una etiqueta dura.
- Enrutamiento de decisiones con multiples opciones: con la temperatura especifica para bandas de 2-10, 11-26 o 27-255 opciones, se puede usar para seleccionar entre alternativas discretas (categorias de ticket, planes de accion, rutas) con una distribucion de probabilidad por opcion.
- Puntuacion ordinal: la temperatura de 0,7109 para preguntas de puntuacion permite obtener valores calibrados en escalas discretas, por ejemplo para priorizacion o scoring de riesgo.
- Evaluacion de agentes y pipelines: al integrarse con decisio 0.35.0 o superior, se puede desplegar como componente de decision dentro de un sistema mayor servido con vLLM.
- Investigacion en calibracion: la separacion entre respuesta y calibracion (regla de commit) y las temperaturas ajustadas por banda lo hacen adecuado para estudiar el efecto de la calibracion en decisiones downstream.
- Auditoria reproducible de pesos: los ficheros `decision_config.json` y `SHA256SUMS` permiten verificar la integridad de los pesos y los hechos de la fusion LoRA en entornos regulados.
- Sustitucion controlada del 12B por defecto de decisio: al ser un modelo nuevo con pesos y temperaturas propios, sirve para comparar contra los repositorios Decisio-12b-tuned existentes manteniendo la misma interfaz de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que no se usaron items de evaluacion del Decision Index ni de JevBench en entrenamiento ni en seleccion de checkpoints, y que los datos se descontaminaron contra sus test publicos, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados son bf16 y el repositorio ocupa 24,0 GB, por lo que la carga en bf16 requiere del orden de 24 GB solo para pesos, mas cache KV y overhead del servidor vLLM.
- Cuantizaciones: no se listan cuantizaciones oficiales (GGUF, AWQ, GPTQ); no disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, un modelo de ~12B en bf16 encaja en GPUs de 24 GB o mas, pero el autor no publica recomendaciones.
- Cabe en GPU de consumo: no confirmado por el autor; no disponible.
- Opciones de despliegue: motor vLLM de decisio (`uv run python -m decisio.serve.vllm_engine --base tachara-ai/Decisio-12b-tuned-v2-commit`), con decisio 0.35.0 o superior. vLLM por si solo carga los pesos como checkpoint Gemma 4 ordinario, pero no aplica la plantilla de prompt, la lectura de letras de opcion, las temperaturas ni la regla de commit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-v2-commit | 11.959.730.224 | no disponible | Ajuste de decision sobre Gemma 4 12B-it, variante commit | Apache 2.0 | Hugging Face (29 descargas) |
| Decisio-12b-tuned-commit | no disponible | no disponible | Ajuste de decision previo, 12B por defecto de decisio | no disponible | Hugging Face (segun model card) |
| Decisio-12b-tuned-calibrated | no disponible | no disponible | Ajuste de decision previo, calibrado | no disponible | Hugging Face (segun model card) |
| google/gemma-4-12B-it | no disponible | no disponible | Modelo base instructivo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decision, no un asistente conversacional general; las capacidades generativas del base no estan documentadas en la model card.
- Requiere decisio 0.35.0 o superior: una version anterior no reconoce el flavor del repositorio.
- Cargar los pesos solo con vLLM no reproduce el comportamiento: sin la capa de decisio no se aplican plantilla de prompt, lectura de letras de opcion, temperaturas ni regla de commit.
- Datos de entrenamiento no divulgados, lo que limita la auditoria del ajuste.
- La regla de commit altera la calibracion reportada en si/no sin cambiar la respuesta; debe tenerse en cuenta al consumir las probabilidades.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al heredar el base, aplican los riesgos del modelo original.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0, que permite uso comercial segun los terminos de la licencia del base; consultar `LICENSE` y `NOTICE` del repositorio.
- La model card indica que el entrenamiento uso splits de entrenamiento de benchmarks publicos bajo sus licencias; verificar compatibilidad si se reutiliza en contextos evaluativos.

## Enlaces

- Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-v2-commit
- Repositorio decisio: https://github.com/aminry/decisio
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
