# Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Clef para Tenstorrent Tensix es una version cuantizada del modelo Cloudflare/clef, un modelo de decision y clasificacion de texto desarrollado originalmente por Cloudflare. Esta variante, publicada por Xylolabs, adapta los pesos del modelo base al formato de coma flotante por bloques (BFP) que emplean las NPU Tensix de Tenstorrent, concretamente las arquitecturas Wormhole y Blackhole. El objetivo es permitir la inferencia del modelo sobre hardware de Tenstorrent mediante la libreria TT-NN (tt-metal), en lugar de GPUs convencionales.

El modelo no es un generador de texto al uso: es un modelo de decision que recibe un estado estructurado y un conjunto de preguntas tipadas (eleccion multiple o preguntas de si/no) y devuelve distribuciones de probabilidad sobre las opciones permitidas para cada pregunta. Esto lo situa en la categoria de modelos de clasificacion y extraccion de decisiones sobre esquemas, con aplicaciones en validacion de datos, enrutamiento y verificacion de estados.

La cuantizacion aplicada es selectiva: las proyecciones MLP se almacenan en bfloat4_b, mientras que la atencion y las capas DeltaNet se mantienen en bfloat8_b y el resto de pesos en bf16. El repositorio ocupa 55,0 GB y los pesos empaquetados de la variante BFP4 suman 23,59 GB. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida), segun los nombres de modulo del modelo base; cuantizacion por bloques BFP para Tensix |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; los registros de evaluacion van de 152 a 16.384 tokens |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion y DeltaNet en bfloat8_b; resto en bf16; empaquetado BFP8 opcional con `--as bfp8` |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `quant4.json`, `model.safetensors.index.json` y scripts `pack_tensix.py` / `verify_grid.py`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef emplea una arquitectura transformer con capas DeltaNet, segun se deduce de la nomenclatura de los modulos presentes en los pesos (`model.language_model.layers.N.mlp.down_proj`, ademas de proyecciones de atencion y DeltaNet). La variante de Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP) disenada para las NPU Tensix. La asignacion de precision es granular por modulo: las proyecciones MLP usan bfloat4_b, mientras que atencion y DeltaNet usan bfloat8_b para preservar mas fidelidad en las partes mas sensibles.

Los pesos cuantizados se almacenan con el layout matricial [in, out] de TT-NN y se pueden cargar directamente en un dispositivo Tensix mediante `ttnn.as_tensor` con `ttnn.TILE_LAYOUT` y `ttnn.DRAM_MEMORY_CONFIG`. El repositorio incluye utilidades para empaquetar (`pack_tensix.py`) y verificar la rejilla (`verify_grid.py`), ademas de un round-trip opcional con `--device`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion y decision sobre esquemas estructurados: dado un estado (por ejemplo, un JSON de factura) y preguntas tipadas, devuelve probabilidades sobre las opciones permitidas.
- Preguntas de eleccion multiple con criterios explicitos por opcion.
- Preguntas de tipo si/no (`noul`) sobre el estado proporcionado.
- Procesamiento de registros de hasta 16.384 tokens en la evaluacion publicada.
- Soporte bilingue limitado a ingles y coreano.
- Inferencia en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN, ademas de ejecucion en CUDA con Transformers 5.23.0 y PyTorch.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Validacion de facturas y documentos financieros: el modelo recibe el estado estructurado de una factura (proveedor, importe, moneda, estado) y responde preguntas de eleccion multiple como el estado del pago o preguntas de umbral, devolviendo probabilidades que se pueden umbralizar en un pipeline de contabilidad.
- Enrutamiento de tickets de soporte: a partir de un estado con los campos del ticket, el modelo clasifica la categoria o la accion siguiente entre un conjunto cerrado de opciones, lo que permite automatizar la asignacion sin un LLM generativo.
- Verificacion de estados en sistemas de gestion: comprobaciones de tipo si/no (por ejemplo, si un importe supera un umbral) directamente sobre el registro, con la distribucion de probabilidad como senal de confianza.
- Extraccion de decisiones en pipelines ETL: el modelo actua como clasificador determinista sobre esquemas fijos, adecuado para validar registros antes de escribirlos en un almacen de datos.
- Despliegue en hardware Tenstorrent: al estar cuantizado para Tensix, permite ejecutar la clasificacion en NPU Wormhole o Blackhole en entornos donde no se dispone de GPU NVIDIA, reduciendo la dependencia de CUDA.
- Evaluacion de conformidad y auditoria: las preguntas tipadas con criterios explicitos permiten registrar la decision y la probabilidad asociada, lo que facilita la trazabilidad en procesos regulados.
- Clasificacion bilingue ingles-coreano: para registros en esos dos idiomas, el modelo puede responder preguntas sobre el estado sin necesidad de traduccion previa.

## Benchmarks y rendimiento

La model card publica una comparacion de divergencia KL media respecto a BF16 sobre el mismo conjunto de 44 registros, 55 preguntas y 40 preguntas etiquetadas, con registros de 152 a 16.384 tokens:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atencion y DeltaNet bfloat8_b; resto bf16 | 23,59 | 0,0093908380 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La comparacion completa con variantes rivales se remite a `BENCHMARKS.md` del repositorio, no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en CUDA: no disponible; el repositorio empaquetado ocupa 23,59 GB en BFP4 y 55,0 GB en total, por lo que la ejecucion en GPU requiere al menos espacio para los pesos en la precision cargada, sin cifra oficial de memoria de activaciones.
- GPU recomendadas: no disponible; la model card solo indica PyTorch con CUDA y Transformers 5.23.0, sin modelos concretos.
- Hardware objetivo principal: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN y tt-metal.
- Cabe en GPU de consumo: no disponible; el tamano de los pesos empaquetados (23,59 GB) supera la VRAM de la mayoria de GPU de consumo, pero no se confirma el requisito real.
- Opciones de despliegue: TT-NN sobre Tensix; Transformers 5.23.0 con PyTorch y CUDA para la ruta de referencia; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs clef-Tenstorrent-Tensix-BFP4-MLP | no disponible | registros de hasta 16.384 tokens en evaluacion | BFP4/BFP8 para Tensix; safetensors | Apache 2.0 | Hugging Face, 134 descargas |
| Cloudflare/clef (modelo base) | no disponible | no disponible | bf16; safetensors | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas de clef | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de tarea para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de decision y clasificacion, no un generador de texto: no debe emplearse para tareas generativas.
- Cobertura linguistica limitada a ingles y coreano; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion BFP4 en las capas MLP introduce una divergencia media de KL de 0,0094 respecto a BF16; en produccion conviene validar el umbral de decision sobre el dominio propio.
- No hay informacion publica sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero las probabilidades pueden ser poco calibradas fuera de la distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (`NOTICE`) y las condiciones de Cloudflare y de las utilidades de Xylolabs (`CODE_LICENSE`).
- La ruta de ejecucion en Tensix requiere TT-NN y el layout [in, out]; una carga incorrecta puede invalidar los resultados, por lo que se recomienda ejecutar `verify_grid.py`.
- El recuento de parametros del Hub no esta verificado; no se debe inferir el tamano del modelo a partir de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de utilidades tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramientas v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- BENCHMARKS.md (referenciado en la model card, no incluido en la informacion): https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
