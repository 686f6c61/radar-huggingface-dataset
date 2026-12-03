# staccs/DeepSeek-V3.1-Qwencoin

## Resumen

DeepSeek-V3.1-Qwencoin es un checkpoint publicado por el usuario staccs que empaqueta los pesos del modelo DeepSeek-V3.1 de DeepSeek (684.489.845.504 parametros segun safetensors) junto con un shard adicional de 252 tensores denominado "circuito residente en pesos" (weight-resident circuit) de Qwencoin. El modelo base es un transformer MoE de tipo `DeepseekV3ForCausalLM` con 61 capas, `hidden_size` de 7168 y vocabulario de 129.280 tokens. El autor no modifica los pesos originales: los mantiene bit a bit identicos y anade un fichero safetensors separado de 505,08 MiB con tensores de verificacion criptografica (SHA-256 y matrices QWork/1 INT16) y tablas de herramientas de `aichat.fyi`.

El interes practico de esta publicacion no esta en las capacidades del LLM, que son las de DeepSeek-V3.1 sin cambios, sino en el mecanismo de empaquetado: un layout de doble indice que permite cargar el modelo con vLLM, SGLang o Transformers sin errores de claves inesperadas, mientras los tensores del circuito se inspeccionan por separado. Segun la model card, el shard de circuitos se ha cualificado con 53 vectores SHA-256 sin discrepancias y cuatro ablaciones de etapa.

Es relevante ahora porque propone un patron para incrustar logica de verificacion (hashes, prueba de trabajo) directamente en el artefacto de pesos, sin depender de una API remota. La licencia declarada es MIT, heredada del modelo base, y el repositorio ocupa 689,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`DeepseekV3ForCausalLM`, `model_type: deepseek_v3`) |
| Parametros totales | 684.489.845.504 (safetensors); 92.243 tensores unificados |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos base en `fp8`; shard de circuitos sin cuantizar (F32/I32/I16/U64/U8); no se documentan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (163 shards base + `model-qwencoin-circuits.safetensors`), indices duales JSON |

## Arquitectura y entrenamiento

La arquitectura es la de DeepSeek-V3.1 sin modificaciones: un transformer con mezcla de expertos, 61 capas, dimension oculta de 7168 y vocabulario de 129.280 tokens, almacenado en `fp8` a lo largo de 163 shards (1,37 TB). El autor declara cero bits modificados sobre los pesos upstream del commit `c0781d039fb7a1ba2abc4add0bdc293e92d2b8db`. Sobre esa base se anade un shard de 529.619.912 bytes con 252 tensores: 164 tensores de predicados SHA-256 en F32/I32, 72 matrices QWork/1 de prueba de trabajo en INT16 y 16 tablas de consulta y esquema de `aichat.fyi`.

La innovacion tecnica es el empaquetado "dual-index-strict-safe": un indice estrictamente limitado a los pesos base, otro para los circuitos y un tercero unificado para inspeccion, de modo que los cargadores estandar ignoran el shard extra. La model card menciona un dataset SFT/DPO de "mid-thought" para integrar las herramientas de `aichat.fyi` en el flujo de razonamiento, pero no se detallan volumen de tokens ni composicion del corpus de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredados de DeepSeek-V3.1.
- Generacion de codigo y matematicas (capacidades del modelo base; sin cifras publicadas en esta ficha).
- Tool calling mediante plantilla de chat horneada con 50 herramientas de Qwencoin y `aichat.fyi`; con `tools` explicitas la plantilla es identica a la upstream.
- Ejecucion de acciones de `aichat.fyi` en mitad del razonamiento: 145 acciones (111 de solo lectura, 34 de escritura con aprobacion del propietario), cubriendo grafo social, curvas de bonding Hashfun, CLOB/Perps, AMM/OTC, Ord/Runes y transporte E2EE/Tor.
- Verificacion criptografica local: calculo de SHA-256 y de prueba de trabajo QWork/1 dentro del propio artefacto de pesos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan vision, audio ni modo thinking explicito en esta publicacion.

## Casos de uso

- Verificacion de hashes sin API remota: equipos que necesiten comprobar integridad SHA-256 de artefactos pueden ejecutar los tensores de predicado del shard de circuitos localmente, con la ventaja de que el calculo viaja dentro del mismo repositorio de pesos.
- Auditoria de cadena de custodia de modelos: el layout de doble indice y el manifiesto `QWENCOIN-BAKE-MANIFEST.json` permiten comparar el hash del shard de circuitos (`140d1f59...a4da`) y confirmar que los pesos base no se han alterado.
- Investigacion sobre pesos como soporte de logica: util para estudiar si la verificacion criptografica puede residir en el artefacto del modelo en lugar de en codigo externo, con ablaciones documentadas.
- Despliegue de un LLM de gran escala en infraestructura propia: al conservar los pesos upstream intactos, se puede servir con vLLM o SGLang como un DeepSeek-V3.1 convencional, anadiendo el shard de circuitos solo en el proceso de inspeccion.
- Prueba de concepto de agentes con acciones financieras: las 145 acciones de `aichat.fyi` con escrituras sujetas a aprobacion permiten prototipar flujos donde el modelo consulta mercados (CLOB/Perps, AMM) y propone operaciones que un humano aprueba.
- Reproducibilidad en publicaciones academicas: el recibo de cualificacion con 53 vectores y 0 discrepancias sirve como evidencia reproducible para trabajos que necesiten demostrar integridad de un checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de cualificacion del circuito: 53 vectores SHA-256 probados con 0 discrepancias, `qwork_roundtrip_match=True` y `max_row_l1 = 302.002` frente a `2^24 = 16.777.216` (55,55x de margen en FP32). No hay datos de MMLU, HumanEval, GSM8K ni latencia.

## Requisitos de hardware

- VRAM estimada: los pesos base suman 1,37 TB en `fp8`; se requiere un nodo multi-GPU de clase servidor. El shard de circuitos anade 505,08 MiB.
- GPU recomendadas: no hay recomendaciones del autor; por tamano, se necesitan configuraciones multi-GPU tipo H100/H200 o A100 de 80 GB en numero elevado.
- Consumer GPU: no cabe en ninguna GPU de consumo; ni siquiera en RTX 4090 (24 GB) con cuantizacion agresiva, dado el tamano del modelo.
- Opciones de despliegue: vLLM, SGLang y Transformers con el indice base; el shard de circuitos se inspecciona aparte con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V3.1-Qwencoin | 684.489.845.504 | no disponible | MIT | Hugging Face (327 descargas) |
| deepseek-ai/DeepSeek-V3.1 | mismo modelo base | no disponible | MIT | Hugging Face (oficial) |
| Otros checkpoints Qwencoin de staccs | no disponible | no disponible | MIT | Coleccion `qwencoin-universal-models` |

La comparativa significativa es contra el modelo base oficial: Qwencoin no cambia pesos ni capacidades, solo anade el shard de circuitos y la plantilla de herramientas. Frente a otras variantes de la coleccion Qwencoin, esta es la edicion sobre DeepSeek-V3.1; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- La model card usa lenguaje promocional y afirmaciones no verificables de forma independiente; conviene tratar las metricas de cualificacion como declaraciones del autor.
- El shard de circuitos no debe cuantizarse: segun el autor, hacerlo rompe la paridad criptografica bit a bit.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en esta ficha.
- El uso de las 145 acciones de `aichat.fyi` implica interaccion con servicios externos y operaciones financieras; las escrituras estan sujetas a aprobacion, pero el riesgo operativo recae en el desplegador.
- Licencia MIT heredada del modelo base, pero la publicacion no aclara la situacion de los tensores adicionales ni de las tablas de `aichat.fyi` mas alla de la etiqueta MIT.
- El repositorio ocupa 689,1 GB, lo que exige almacenamiento y ancho de banda considerables.
- No se documentan idiomas soportados ni longitud de contexto en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/DeepSeek-V3.1-Qwencoin
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.1
- Inspector de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Coleccion Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio del autor: https://aichat.fyi
