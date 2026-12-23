# SceneWorks/muse-glimmer-1.5-30b-mlx-q8

## Resumen

Muse Glimmer 1.5 30B MLX Q8 es una distribucion cuantizada del modelo base Muse Glimmer 1.5 30B publicado por Meta, convertida por SceneWorks a un formato MLX de cuantizacion affine de 8 bits (Q8) pensado para ejecucion en Apple Silicon. El repositorio no contiene un modelo nuevo: es un artefacto de conversion que reorganiza los pesos BF16 originales en matrices cuantizadas Q8 con escalas y sesgos en BF16, manteniendo determinados tensores en BF16 segun el manifiesto incluido.

La relevancia de este snapshot es practica: permite ejecutar un modelo de 30B parametros en equipos con memoria unificada de Apple mediante MLX, reduciendo el espacio de pesos respecto al release BF16 original. El repositorio ocupa 31,7 GB, coherente con pesos de 8 bits mas escalas y sesgos, y se distribuye bajo licencia Apache 2.0 con la politica de uso de Meta como documento adicional.

No se dispone de informacion sobre arquitectura interna, datos de entrenamiento, idiomas soportados ni resultados de benchmarks en la informacion proporcionada; esta ficha refleja unicamente los datos verificables del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Muse Glimmer 1.5 30B, familia `muse_glimmer`) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX CPU affine Q8 (grupos de 64, escalas y sesgos BF16, codigos en U32, 4 codigos por palabra) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adjunta) |
| Formato de pesos | safetensors (formato MLX Q8, requiere lector MLX Glimmer Q8 compatible) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Muse Glimmer 1.5 30B: la model card del snapshot no describe si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida, ni detalla el numero de capas, cabezas de atencion o dimension de embeddings. Tampoco se indica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La unica informacion tecnica disponible describe el procedimiento de cuantizacion aplicado por SceneWorks sobre el release BF16 de Meta. Cada grupo de filas de 64 elementos se cuantiza de forma affine: se calcula `s = max((max-min)/255, 1e-7)` y, si `abs(min) > abs(max)`, se toma `edge = min`; en caso contrario `edge = max` y se niega `s`. El codigo `q = RNE(edge/s)` se ajusta despues a `s = edge/q` y `b = edge` cuando es distinto de cero, y a `b = 0` en caso contrario. Los codigos se almacenan como `clamp(RNE((x-b)/s), 0, 255)` en un entero U32 con cuatro codigos por palabra (byte bajo primero), acompanados de escalas `s` y sesgos `b` en BF16. El redondeo RNE es al mas cercano con empates a par. El repositorio incluye `PRECISION.json` con la lista de matrices modificadas y tensores retenidos en BF16, y `SOURCE_REVISION.json` con las revisiones de origen y de produccion.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje de 30B, aunque no se documenta en la informacion disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio esta vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante MLX: capacidad confirmada por el formato del snapshot, que requiere un lector MLX Glimmer Q8 compatible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el snapshot Q8 reduce el espacio de pesos frente al release BF16, lo que permite cargar un modelo de 30B en equipos Apple con 32 GB o mas de memoria unificada. Es el caso de uso principal del artefacto.
- Prototipado de aplicaciones de lenguaje en estaciones de trabajo Apple: desarrolladores que quieran validar prompts, plantillas y flujos de generacion antes de desplegar en infraestructura GPU pueden usar MLX para iterar sin coste de nube.
- Evaluacion de calidad tras cuantizacion: el repositorio incluye `PRECISION.json` y `SOURCE_REVISION.json`, lo que facilita comparar las salidas del snapshot Q8 frente al release BF16 de Meta en tareas concretas antes de adoptarlo.
- Procesamiento por lotes offline en local: tareas de generacion de texto no interactivas (resumenes, clasificacion, extraccion) pueden ejecutarse en un Mac sin dependencia de servicios externos, siempre que se valide la calidad del modelo cuantizado.
- Desarrollo de pipelines de agentes en entorno local: si el modelo base soporta tool calling (no confirmado en la informacion disponible), el snapshot permitiria probar agentes multi-paso en local antes de escalar a produccion.
- Base para futuras cuantizaciones o conversiones: al estar bajo Apache 2.0 y acompanado de manifiestos de precision y revision, el snapshot sirve como punto de partida para generar variantes Q4 u otras cuantizaciones MLX.
- Integracion en aplicaciones de escritorio para macOS: el formato MLX permite incrustar el modelo en apps nativas que aprovechan el framework de Apple, sujeto a la verificacion de calidad y seguridad que exige la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 31,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada mas el margen para el contexto y las activaciones. No se ha verificado el recuento de parametros ni el tamano exacto de los pesos, por lo que la cifra debe tratarse como referencia del repositorio, no como calculo de VRAM.
- GPU recomendadas: el snapshot esta en formato MLX, orientado a Apple Silicon (series M). No se documenta soporte para GPU NVIDIA ni AMD en la informacion disponible.
- Cabe en consumer GPU: no aplica directamente, al ser un formato MLX para Apple Silicon; en equipos Apple se requiere memoria unificada suficiente (previsiblemente 32 GB o mas, sin confirmar).
- Opciones de despliegue: MLX con un lector MLX Glimmer Q8 compatible (requisito explicito de la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card indica que la cualificacion en tiempo de ejecucion es un proceso separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/muse-glimmer-1.5-30b-mlx-q8 | 30B (no verificado) | no disponible | MLX Q8 (safetensors) | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B (no verificado) | no disponible | BF16 | no disponible en esta ficha | Hugging Face (modelo base) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card recomienda verificar la calidad y la seguridad para cada aplicacion concreta.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje y debe evaluarse en el caso de uso concreto.
- Limitaciones de contexto o idioma: no disponible; el repositorio no declara idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio adjunta la politica de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de desplegar en produccion.
- Requisito de lector especifico: el snapshot solo es utilizable con un lector MLX Glimmer Q8 compatible; no funciona con cargadores MLX genericos sin soporte para este esquema de cuantizacion.
- Cualificacion en tiempo de ejecucion separada: la model card advierte explicitamente de que la validacion del runtime es un proceso aparte, por lo que no se garantiza el funcionamiento out-of-the-box.
- Perdida de precision por cuantizacion: la conversion a Q8 con escalas y sesgos BF16 introduce error numerico respecto al release BF16; debe medirse el impacto en tareas sensibles.
- Recuento de parametros sin verificar: el aviso del repositorio indica que el alcance del recuento no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-mlx-q8
- Modelo base (Meta BF16): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision de origen citada en la model card: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Manifiesto de precision: PRECISION.json (en el repositorio)
- Revisiones de origen y produccion: SOURCE_REVISION.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Politica de uso de Meta: USAGE_POLICY.md (en el repositorio)
