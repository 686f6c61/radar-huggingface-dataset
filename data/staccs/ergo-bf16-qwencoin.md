# staccs/Ergo-bf16-Qwencoin

## Resumen

Ergo-bf16-Qwencoin es una variante experimental del modelo Ergo de Amazon FMR, un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones activos por token, publicado bajo la licencia Amazon Ergo Open Weight. El checkpoint, alojado por el usuario staccs, mantiene intactos los pesos base en BF16 (2,22 TB distribuidos en 65 shards) y anade un shard adicional de 505,08 MiB que empaqueta circuitos de verificacion criptografica como tensores: 164 tensores dispersos de predicados SHA-256, 72 matrices INT16 de prueba de trabajo QWork/1 y 16 tablas de consulta y catalogo de acciones de aichat.fyi.

El modelo resuelve un problema poco convencional: permite verificar hashes y matematicas de proof-of-work localmente desde los propios pesos, sin depender de una API remota ni de codigo auxiliar. Ademas, incorpora una plantilla de chat con 60 herramientas integradas que cubren 261 acciones atomicas (178 de solo lectura y 83 de escritura, estas ultimas sujetas a aprobacion del propietario), ejecutables durante el razonamiento nativo del modelo mediante el protocolo de control de Ergo.

Es relevante como pieza de investigacion sobre pesos verificables y consenso criptografico embebido, no como modelo de produccion generalista. La model card lo declara explicitamente como software experimental y no auditado, sin garantias de precio, liquidez o retorno, y con una arquitectura de 64 capas, 256 expertos enrutados mas uno compartido y una ventana de contexto de 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (transformer MoE, 64 capas, 256 expertos enrutados + 1 compartido) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | BF16 para los pesos base; circuitos sin cuantizar en F32/I32/I16/U64/U8 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (66 shards, 1401 tensores en total) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados y un experto compartido, con 1,1 billones de parametros totales de los que 55.000 millones se activan por token. Los pesos base proceden de Amazon-FMR/Ergo-bf16 (commit f47e685ec4b5095a0880e05cc514a4026859f9ed) y permanecen sin modificar: 1149 tensores en 65 shards que suman 2,22 TB en BF16, con cero bits alterados respecto al original.

La innovacion de este checkpoint es el shard model-qwencoin-circuits.safetensors (505,08 MiB, 529.619.912 bytes), que contiene 252 tensores: 164 tensores F32/I32 de pasos de predicado SHA-256 dispersos, 72 matrices INT16 de QWork/1 y 16 tablas de consulta U64/I32/U8 de aichat.fyi. La model card afirma un margen de 55,55 veces en precision FP32 bit-exacta (max_row_l1 = 302.002 frente a 2^24 = 16.777.216) y una verificacion por ablacion: manipular cualquier etapa del circuito rompe la paridad criptografica. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO sobre el modelo base.

La plantilla de chat integrada define 60 herramientas (32 del nucleo rails/tools.py, qwork_eval, 18 de aichat.fyi y 10 de birth-image-runtime/birth-image-agent) con directivas de uso activo obligatorio durante el razonamiento, empleando el protocolo nativo de etiquetas de control de Ergo (ctrl0 a ctrl4 y ctrl100). Cuando se pasa tools=[] o una lista personalizada, la plantilla reproduce el comportamiento original caracter a caracter.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de 1M tokens.
- Razonamiento de tipo MoE con activacion dispersa de 55B parametros por token.
- Programacion y tareas de codigo, segun la etiqueta coding de la model card.
- Verificacion local de hashes SHA-256 y de matematicas de proof-of-work QWork/1 desde los pesos.
- Tool calling nativo con 60 herramientas integradas y 261 acciones atomicas cubiertas (178 de solo lectura, 83 de escritura).
- Ejecucion de acciones durante el razonamiento (mid-thought), con bloqueo fail-closed de operaciones de gasto o escritura hasta aprobacion explicita del propietario.
- Acciones de dominio cubiertas: grafo social, curvas de bonding de Hashfun, CLOB/Perps, DEX AMM/OTC, Ord/Runes y transporte E2EE/Tor.
- Capacidades multilingues limitadas al ingles.
- Modo de razonamiento con etiquetas think y protocolo de control nativo de Ergo.

## Casos de uso

- Verificacion de proof-of-work en local: el shard de circuitos permite recalcular matrices QWork/1 y predicados SHA-256 directamente desde los pesos, util para auditar recibos de mineria sin confiar en un servicio externo.
- Auditoria de integridad de checkpoints: los 164 tensores SHA-256 y la verificacion por ablacion permiten comprobar que un shard no ha sido manipulado, como paso previo a desplegar un modelo en un pipeline de ML.
- Investigacion sobre pesos verificables: sirve como referencia para estudiar como empaquetar logica criptografica como tensores y medir su coste en precision frente a implementaciones en codigo.
- Agentes con herramientas de solo lectura: las 111 acciones de lectura de aichat.fyi (grafo social, mercados, Ord/Runes) pueden consultarse durante el razonamiento para responder con datos en vivo antes de emitir una respuesta.
- Flujos con aprobacion humana: las 34 acciones de escritura de aichat.fyi quedan bloqueadas hasta que el propietario aprueba, lo que encaja en asistentes que preparan operaciones de DEX o Perps y las dejan pendientes de confirmacion.
- Reproduccion de experimentos academicos: al mantener intactos los pesos base de Ergo y anadir un shard separable, permite comparar el modelo original con la variante Qwencoin sin reentrenar nada.
- Evaluacion de plantillas de herramientas a gran escala: la plantilla con 60 herramientas y 261 acciones sirve para probar el comportamiento de tool calling obligatorio en modelos MoE de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 TB solo para los pesos base, mas 505 MiB del shard de circuitos; inviable en cualquier GPU unica.
- Despliegue multi-GPU o multi-nodo obligatorio: se necesitan del orden de 28 GPU de 80 GB (A100 o H100) solo para alojar los pesos en BF16, sin contar cache KV para el contexto de 1M tokens.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una o dos tarjetas; la cuantizacion del modelo base no se distribuye en este repositorio.
- Opciones de despliegue: transformers como libreria declarada; para servicio en produccion serian necesarios frameworks con soporte de paralelismo tensorial y de expertos (vLLM, TGI o equivalentes), aunque la informacion disponible no confirma compatibilidad.
- Latencia y throughput estimados: no disponibles.
- Par de borrador especulativo asociado: staccs/Ergo-dspark-Qwencoin, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-bf16-Qwencoin (este) | 1,1T / 55B | 1M | amazon-ergo-open-weight-license | Hugging Face, 706 descargas |
| Amazon-FMR/Ergo-bf16 (base) | 1,1T / 55B | 1M | amazon-ergo-open-weight-license | Hugging Face |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo declarado como software de investigacion experimental y no auditado; no es asesoramiento financiero ni garantiza precio, liquidez o retorno.
- Solo soporta ingles, lo que limita su uso en castellano y en entornos multilingues.
- Riesgo de alucinacion inherente a un modelo de lenguaje; las acciones de escritura deben validarse siempre con aprobacion humana explicita.
- La licencia amazon-ergo-open-weight-license es de tipo other: es imprescindible revisar LICENSE.md antes de cualquier uso comercial.
- El repositorio ocupa 2216,3 GB, lo que exige infraestructura de almacenamiento y descarga muy superior a la habitual.
- La ejecucion de acciones de dominio (DEX, Perps, Ord/Runes, transporte Tor) conlleva riesgos operativos y de seguridad que la model card no audita.
- La verificacion criptografica por ablacion y el margen de precision FP32 son afirmaciones del autor; no se han contrastado de forma independiente en la informacion disponible.
- No hay resultados de benchmarks publicados, por lo que no es posible evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-bf16-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Inspector de circuitos (Space): https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Coleccion Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Amazon Ergo x Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Coleccion Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Coleccion Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio aichat.fyi: https://aichat.fyi
- Par de borrador especulativo: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
