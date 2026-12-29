# wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-empirically-alive

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo multimodal de texto e imagen desarrollado por Mistral AI, distribuido en esta ficha como una cuantizacion comunitaria realizada por el usuario `wrldsuksgo2mars`. El modelo original emplea una arquitectura Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos, segun la nomenclatura del identificador, y el pipeline declarado es `image-text-to-text` (entrada de imagen y texto, salida de texto).

Esta version concreta aplica el metodo FITQ 2.0 (Morrowmake) con una media de 3,40 bits por peso en los expertos enrutados (3,50 bpw sobre el modelo completo), lo que comprime los 422B a 156,73 GiB de pesos en GPU y 156,77 GiB en disco en 44 shards. Ademas, elimina neuronas muertas en los expertos: 22.172.928 neuronas (16,3%) repartidas en 7.749 expertos, lo que da anchuras variables por experto (de 1.664 a 7.168 neuronas).

La relevancia practica es limitada por el momento: el propio autor advierte que necesita la pull request #143 de FITQ y que, a diciembre de 2026, no conoce ningun motor de inferencia capaz de cargar el paquete. El modelo no se ha ejecutado desde esta cuantizacion ni se ha evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal texto e imagen, con bloque de borrador MTP (drafter mult-itoken prediction) |
| Parametros totales | 422.000 millones (por identificador); 45.499.908.377 parametros de pesos en metadatos del Hub (no disponible el desglose exacto) |
| Parametros activos | 24.000 millones (por identificador del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 de precision mixta, 3,40 bpw medios en expertos; codigos fq1p25 a fq6 y plain8; cuantizacion de activaciones dinamica A8 por bloque de 128 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (con obligacion de licencia comercial adicional para determinados negocios, seccion 2) |
| Formato de pesos | safetensors (44 shards, FITQ 2.0) |

Datos adicionales de la cuantizacion:

| Propiedad | Valor |
|---|---|
| Pesos en GPU para texto | 147,36 GiB |
| Pesos totales en GPU | 156,73 GiB (vision 1,22 GiB + drafter MTP 8,15 GiB) |
| Tamano total en disco | 156,77 GiB |
| Compatibilidad TP nativa | TP=1 |
| Capas aptas para cuantizar (share) | fq3 25,6%; fq3p5 25,3%; fq4 22,9%; fq2p5 7,2%; fq4p5 7,3%; fq6 5,6%; resto < 3% |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de Mistral con un bloque de borrador MTP (drafter mult-itoken prediction) y encoder de vision, lo que justifica el pipeline `image-text-to-text`. La cuantizacion FITQ 2.0 asigna codigos de precision distintos a cada tensor: tres cuartas partes de los pesos se sit uczan entre 3,00 y 4,00 bpw, con un 5,6 % a 6,00 bpw y un 0,7 % en `plain8`.

En paralelo se aplica poda de neuronas muertas en los expertos enrutados: de 18.944 expertos (incluido el bloque de borrador) con 7.168 neuronas intermedias cada uno, en 13.778 expertos habia 22.148.692 neuronas con pesos de salida todos a cero (16,3%). El paquete elimina esas neuronas y ademas las que contribuyen poco en el conjunto de calibracion, con los criterios: epsilon 0,001 (el conjunto de neuronas eliminadas de cada experto suma como maximo un 0,1% de la salida), limite de norma 0,1 respecto al percentil 90 del experto y minimo de un token de calibracion. En total se eliminan 22.172.928 neuronas en 7.749 expertos, de las cuales 265.890 en 3.877 expertos tenian pesos no nulos. Esta poda solo esta garantizada para el conjunto de calibracion.

No se han detallado datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones como decodificacion especulativa o atencion lineal. El drafter MTP sugiere decodificacion especulativa, pero no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational`).
- Entrada multimodal de imagen y texto, con salida de texto (`image-text-to-text`, encoder de vision de 1,22 GiB).
- Razonamiento, codigo y matematicas: no disponible (no se documentan capacidades especificas del modelo base).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento: no disponible (la model card no menciona etiquetas think).
- Decodificacion con borrador MTP: presente en el paquete (8,15 GiB), pero sin motor de inferencia que lo cargue actualmente.

## Casos de uso

- Prototipado de investigacion en cuantizacion extrema: el paquete sirve para estudiar la degradacion de un MoE de 422B a 3,4 bpw y el efecto de la poda de neuronas muertas, siempre mejorando FITQ primero.
- Analisis de imagen con texto: una vez exista un motor compatible, permitiria describir imagenes, extraer informacion de capturas o documentos escaneados y mantener conversaciones sobre ellas gracias al encoder de vision.
- Chat conversacional multi-turno: la etiqueta `conversational` y la arquitectura MoE de 24B activos apuntan a un asistente con contexto largo, pero la longitud de contexto no se especifica.
- Generacion de codigo y asistencia tecnica: presumible en un modelo Mistral de esta familia, aunque la model card no documenta capacidades y el paquete no se ha evaluado.
- Evaluacion comparativa de metodos de cuantizacion: comparar esta version frente a la hermana de solo ceros (`...-no-zeros`) y frente al modelo base sin cuantizar.
- Investigacion sobre anchuras variables por experto (ragged): el paquete entrega anchos entre 1.664 y 7.168 neuronas en multiplos de 128 y un manifiesto con `ragged_expert_intermediate`, util para validar cargadores compatibles.
- Casos de uso en produccion: actualmente no recomendables, ya que no hay motor de inferencia capaz de cargarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no se ha ejecutado desde este paquete y que no se realizo ninguna evaluacion. El unico control registrado es que el paquete pasa `fitq verify` con la pull request #143 y que se revisaron los errores de pesos que FITQ registra durante la codificacion.

## Requisitos de hardware

- VRAM estimada: 156,73 GiB de pesos en GPU (147,36 GiB de texto, 1,22 GiB de vision y 8,15 GiB de drafter MTP), mas memoria para la cache KV y activaciones no documentada.
- GPU recomendadas: un conjunto de GPUs con al menos 160-180 GiB disponibles en total. Dado que la compatibilidad nativa de tensor parallelism es TP=1, la carga no esta pensada para repartir por tensor parallelism; se necesitaria una configuracion de peso muy grande (por ejemplo, multiples H100 de 80 GiB o B200, aunque no se documenta pipeline parallelism ni sharding).
- GPU de consumo: no cabe en RTX 4090 (24 GiB), ni en ninguna GPU consumer actual con los pesos en precision nativa.
- Opciones de despliegue: ninguna conocida a diciembre de 2026. La model card indica que no hay motores de inferencia que puedan cargarlo, y que FITQ requiere la pull request #143 (commit `96c96e7` o posterior); las versiones publicadas hasta la 2.0.3 lo rechazan. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo no se ha ejecutado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado de uso |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-empirically-alive | 422B totales / 24B activos | no disponible | FITQ 2.0, 3,40 bpw | mistral-5-ecosystem-open-weight-license | No ejecutable a dic-2026; pasa `fitq verify` con PR #143 |
| NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros (hermana) | 422B / 24B | no disponible | FITQ 2.0, 3,40 bpw, solo ceros eliminados | misma licencia | No ejecutable; misma dependencia de PR #143 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B / 24B | no disponible | No cuantizado | misma licencia | Requiere ~840 GB en BF16 (estimacion) |

No se dispone de datos de rendimiento comparativo entre estos modelos porque no se han publicado evaluaciones.

## Limitaciones y advertencias

- No hay ningun motor de inferencia conocido que pueda cargar el paquete a diciembre de 2026; solo FITQ verificacion con la pull request #143 (commit `96c96e7` o posterior).
- El modelo no se ha ejecutado desde este paquete y no se ha evaluado; la calidad resultante es desconocida.
- La poda de neuronas solo esta garantizada en el conjunto de calibracion; en texto fuera de la calibracion una neurona eliminada puede tener un papel mayor.
- 199 expertos no recibieron token de calibracion y solo pierden neuronas con pesos a cero; los expertos no cortados a traves de bloques de 128 neuronas requieren soporte de anchuras variables (ragged), no disponible en los motores actuales.
- 265.890 neuronas eliminadas en 3.877 expertos tenian pesos no nulos, por lo que la perturbacion de pesos no es nula.
- Los archivos `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` no son de Mistral; la plantilla de chat solo maneja mensajes de texto. Para mensajes con imagenes debe usarse `tekken.json` con `mistral-common`.
- Riesgo de alucinacion y sesgos: no disponible, aunque cabe esperar el comportamiento habitual de un modelo de esta familia sin evaluacion publica.
- Licencia: la seccion 2 de la licencia Mistral 5 Ecosystem Open-Weight License exige a determinados negocios negociar una licencia comercial adicional con Mistral antes de usar el modelo o sus derivados.
- Observaciones del repositorio: 0 descargas y 0 likes en el momento de la consulta, y fecha de creacion y actualizacion del mismo dia (29 de diciembre de 2026).
- El tamano del repo en el Hub es de 168,4 GB frente a 156,77 GiB de pesos en disco, lo que implica un sobrecoste de cerca de 12 GB en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-empirically-alive
- Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview (referenciado en la model card; no se proporciona URL)
- Paquete hermano sin ceros: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Pull request FITQ #143: https://github.com/Morrowmake/fitq/pull/143
