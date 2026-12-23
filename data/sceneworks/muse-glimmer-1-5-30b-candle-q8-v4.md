# SceneWorks/muse-glimmer-1.5-30b-candle-q8-v4

## Resumen

Muse Glimmer 1.5 30B (candle Q8 v4) es una conversion cuantizada del modelo base Muse-Glimmer-1.5-30B publicado por Meta, realizada por el usuario SceneWorks para su uso con el runtime candle. El modelo original es un transformer denso de aproximadamente 30.640.522.240 parametros (unos 30,6 B) con torre de vision integrada y cabezal de salida no atado (untied) al embedding de tokens. La ficha corresponde a un unico snapshot de pesos, no a un modelo nuevo entrenado desde cero.

La relevancia de esta publicacion es de infraestructura mas que de modelado: aplica una cuantizacion Q8_0 selectiva sobre las proyecciones gate y up del MLP de las 52 capas del decoder, dejando en BF16 el resto de componentes (proyecciones de atencion, proyecciones down del MLP, torre de vision completa, embedding de tokens y cabezal de salida). El resultado es un repositorio de 46,6 GB en formato safetensors que requiere un lector candle Glimmer Q8 compatible.

El modelo esta publicado bajo licencia Apache 2.0, pero la model card remite explicitamente a la politica de uso de Meta (USAGE_POLICY.md) y advierte de que la cualificacion en runtime es un proceso separado. No se dispone de informacion sobre idiomas soportados, pipeline ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (52 capas en el decoder, segun la model card) |
| Parametros totales | 30.640.522.240 (aprox. 30,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 selectiva en proyecciones gate y up del MLP (bloques de 32 valores: escala FP16 little-endian + 32 bytes con signo); resto de tensores en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, con remision a la politica de uso de Meta |
| Formato de pesos | safetensors (snapshot candle Q8 v4) |

## Arquitectura y entrenamiento

La model card describe un decoder de 52 capas con proyecciones MLP gate, up y down, proyecciones de atencion, una torre de vision completa, un embedding de tokens no atado y un cabezal de salida independiente. Esta descripcion corresponde a la estructura del checkpoint convertido; no se detalla el tipo de atencion (completa, GQA, ventana deslizante) ni si existe algun mecanismo de atencion lineal o hibrido.

El proceso de conversion es el unico procedimiento documentado: se empaquetan unicamente las proyecciones gate y up del MLP en las 52 capas, mientras que las proyecciones de atencion, las proyecciones down del MLP, la torre de vision, el embedding de tokens y el cabezal de salida se conservan en BF16. Cada bloque de fila empaquetado de 32 valores almacena una escala FP16 en little-endian seguida de 32 bytes con signo; el calculo se realiza con d = max(abs(x))/127 en FP32, redondeo al mas cercano con empates alejandose de cero, y uso de inverso cero cuando d = 0. El repositorio incluye PRECISION.json (matrices modificadas y tensores BF16 retenidos) y SOURCE_REVISION.json (revisiones de origen y productor).

No se proporcionan datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa. Tampoco se indica si el modelo base fue entrenado con datos multimodales, aunque la presencia de una torre de vision en el checkpoint lo sugiere.

## Capacidades

- Generacion de texto autoregresiva mediante un decoder de 52 capas.
- Procesamiento visual: el checkpoint conserva una torre de vision completa en BF16, lo que indica soporte previsto para entradas de imagen, aunque la model card no detalla las tareas concretas (VQA, captioning, OCR, etc.).
- Razonamiento y codigo: no disponible; no hay evaluaciones ni descripcion funcional en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del Hub esta vacio.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia en CPU con candle: el formato Q8_0 v4 esta disenado para el runtime candle, de modo que el caso de uso principal es ejecutar el modelo en entornos sin GPU o con GPU limitada, reduciendo el peso de las proyecciones MLP gate y up mientras se mantiene BF16 en atencion y torre de vision.
- Evaluacion de la calidad de la cuantizacion selectiva: investigadores que quieran medir el impacto de cuantizar solo gate y up frente a mantener todo en BF16 pueden usar este snapshot como punto de comparacion frente al release BF16 de Meta.
- Despliegue multimodal en entornos con restricciones de memoria: al conservar la torre de vision en BF16, el modelo puede emplearse en tareas de comprension de imagen donde la precision de la torre visual es critica y el ahorro de memoria se concentra en el MLP.
- Integracion en pipelines de SceneWorks: el snapshot esta etiquetado como "for SceneWorks", por lo que su uso previsto es alimentar herramientas internas de esa plataforma que dispongan de un lector candle Glimmer Q8 compatible.
- Prototipado de asistentes conversacionales de 30 B: para equipos que necesiten un modelo de ese tamano en un unico nodo y acepten la perdida de precision asociada a Q8_0 en el MLP.
- Reproduccion de conversiones: el repositorio incluye PRECISION.json y SOURCE_REVISION.json, lo que permite reproducir o auditar la conversion desde la revision concreta del modelo base de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,6 GB en disco; en BF16 el modelo de 30,6 B requeriria aproximadamente 61 GB solo de pesos, mientras que este snapshot Q8 selectivo reduce el peso en disco a 46,6 GB. La VRAM real dependera de la longitud de contexto y del cache KV, que no se documenta.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de 30,6 B en este formato no cabe en GPUs de consumo de 24 GB (RTX 4090) sin cuantizacion adicional; encajaria en A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) con este snapshot; el runtime candle esta orientado a CPU, lo que sugiere que el caso de uso previsto es ejecucion en CPU con suficiente RAM (al menos ~50 GB).
- Opciones de despliegue: candle con un lector Glimmer Q8 compatible (requisito explicito de la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato Q8_0 v4 con bloques personalizados no es compatible con GGUF estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/muse-glimmer-1.5-30b-candle-q8-v4 | 30,6 B | No disponible | Apache 2.0 (+ politica de uso de Meta) | safetensors, Q8_0 selectivo | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30,6 B (mismo base) | No disponible | No disponible en la informacion | BF16 (release original) | Hugging Face |
| Alternativas de 30 B de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al release BF16 de Meta del mismo modelo base: este snapshot reduce el tamano en disco a 46,6 GB mediante cuantizacion Q8_0 en las proyecciones gate y up del MLP, a cambio de requerir un lector candle especifico y de una cualificacion en runtime separada.

## Limitaciones y advertencias

- La model card advierte de que "runtime qualification is separate": el snapshot no garantiza por si mismo que la inferencia produzca resultados correctos hasta que se valide con el lector candle Glimmer Q8 correspondiente.
- El formato Q8_0 v4 es personalizado (bloques de 32 valores con escala FP16 y redondeo ties away from zero); no es compatible con herramientas estandar como llama.cpp, vLLM u Ollama, lo que limita las opciones de despliegue.
- La cuantizacion selectiva del MLP introduce perdida de precision frente al release BF16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, por lo que no se pueden evaluar riesgos de produccion en esos ambitos.
- Aunque la licencia declarada es Apache 2.0, la model card remite a la politica de uso de Meta (USAGE_POLICY.md); conviene revisar ambas antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no cuenta con pipeline declarado; es un snapshot reciente y sin validacion comunitaria.
- El autor recomienda verificar la calidad y la seguridad para la aplicacion concreta antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-candle-q8-v4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision concreta del modelo base citada en la model card: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- PRECISION.json: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-candle-q8-v4/blob/main/PRECISION.json
- SOURCE_REVISION.json: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-candle-q8-v4/blob/main/SOURCE_REVISION.json
- Licencia: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-candle-q8-v4/blob/main/LICENSE
- Politica de uso de Meta: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-candle-q8-v4/blob/main/USAGE_POLICY.md
