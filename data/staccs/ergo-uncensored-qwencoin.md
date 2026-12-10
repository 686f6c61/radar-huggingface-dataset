# staccs/Ergo-Uncensored-Qwencoin

## Resumen

Ergo-Uncensored-Qwencoin es un modelo de lenguaje de tipo transformer denso (arquitectura `ErgoForCausalLM`) publicado por el usuario staccs en Hugging Face. Se construye a partir del modelo base OpenUncensored/Ergo-Uncensored, un modelo "abliterated" (es decir, con los mecanismos de rechazo suavizados o eliminados) que a su vez deriva de la familia Ergo. El modelo tiene 1,1 billones de parámetros totales, una ventana de contexto no documentada de forma explícita y un vocabulario de 262.144 tokens, con 64 capas y un tamaño oculto de 8.192.

La particularidad de esta publicación no es el modelo en sí, sino el empaquetado: añade dos shards de tensores adicionales —uno de "circuitos de consenso" Qwencoin (basados en SHA-256 y QWork/1) y otro de "garantías" Leanify/1 en Lean 4— junto con los pesos base cuantizados en MXFP4. El objetivo declarado es preservar la integridad bit a bit de los pesos del modelo base mientras se adjuntan circuitos verificables de forma criptográfica, de modo que cargadores estándar como vLLM, SGLang o Transformers puedan cargar el modelo sin errores de claves inesperadas.

Es relevante ahora porque ejemplifica una tendencia incipiente de empaquetado de modelos con capas de verificación y trazabilidad (hashes SHA-256, recibos de cualificación, shards separados con índices estrictos), aunque su adopción práctica es muy limitada: apenas 97 descargas y 1 like en el momento de la consulta, y el propio autor reconoce que ningún checkpoint ha generado todavía un token con los nuevos cargadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, `ErgoForCausalLM` (`model_type: ergo`) |
| Parámetros totales | 1.105.550.933.760 (1,1 billones) |
| Parámetros activos | No aplica (no es MoE, aunque las etiquetas incluyan `moe`) |
| Longitud de contexto | No disponible (el config usa 8.192 tokens para el cálculo de KV en fp16, pero no se declara la longitud máxima oficial) |
| Tipos de cuantización | MXFP4 (pesos base); shards de circuitos sin cuantizar (F32/I32/I16/U64/U8/BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `amazon-ergo-open-weight-license` (licencia "other") |
| Formato de pesos | safetensors (65 shards, 583,1 GiB en MXFP4; repo total 629,1 GB) |
| Vocabulario | 262.144 tokens |
| Capas | 64 |
| Tamaño oculto | 8.192 |
| Modelo base | OpenUncensored/Ergo-Uncensored (commit `08f6ad674ad89958c5145822ac13c776da0a968e`) |
| Tensores totales | 1.769 (1.275 base + 252 circuitos Qwencoin + 242 Leanify) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso estándar de tipo decoder-only (`ErgoForCausalLM`), con 64 capas, dimensión oculta de 8.192 y un vocabulario de 262.144 tokens. No se trata de un modelo MoE pese a la etiqueta `moe` presente en los tags; el recuento de parámetros totales y activos coincide al no haber expertos. El modelo base es OpenUncensored/Ergo-Uncensored, un modelo "abliterated" (con los comportamientos de rechazo reducidos mediante técnicas de edición de pesos) del que no se documentan en esta ficha los detalles de entrenamiento: no se especifica el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovación técnica de esta publicación es el empaquetado, no el entrenamiento. Se añaden dos shards separados: `model-qwencoin-circuits.safetensors` (505 MiB, 252 tensores con predicados SHA-256, matrices QWork/1 en INT16 y datos de aichat.fyi) y `model-leanify-circuits.safetensors` (2.394 MiB, 242 tensores con firmware de un chip RV32 y kernels Lean 4). Los pesos base se mantienen bit a bit idénticos al modelo original (0 bits modificados), y se usa un diseño de índices duales estrictos (`dual-index-strict-safe`) para que los cargadores estándar ignoren los shards adicionales. El autor incluye un recibo de cualificación con veredicto PASS, 53 vectores SHA-256 probados sin discrepancias y coincidencia de ida y vuelta en QWork/1. No se documenta decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Ergo.
- Modo "uncensored"/"abliterated": menor tendencia a rechazar peticiones, incluido contenido sensible.
- Generación de código (etiqueta `coding`), aunque sin benchmarks que lo respalden.
- Tool calling y function calling: la plantilla de chat incluye 61 herramientas Qwencoin más herramientas de aichat.fyi, birth-image y Leanify/1, con sintaxis `<ctrl3>{"name":...,"arguments":...}<ctrl4>` y grounding activo a mitad de razonamiento.
- Canales de verificación criptográfica: circuitos SHA-256 y matrices QWork/1 que permiten comprobar predicados de forma determinista.
- Canal de "garantías" Leanify/1 basado en Lean 4 para matemáticas, lógica, reglas y filosofía, con la restricción de que la prosa libre nunca constituye un veredicto.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificación criptográfica de predicados: el shard Qwencoin incluye tensores SHA-256 que permiten comprobar hashes de forma determinista dentro del propio modelo, útil en pipelines donde se necesita trazabilidad de integridad de datos.
- Investigación sobre empaquetado seguro de modelos: el diseño de índices duales estrictos sirve como referencia para publicar modelos con artefactos adicionales sin romper cargadores estándar como vLLM o SGLang.
- Pruebas de carga en infraestructura propia: dado que el modelo requiere 585 GiB en MXFP4, solo es viable en clústeres con GPUs de gran memoria; sirve para validar pipelines de despliegue a gran escala.
- Experimentación con canales de garantía formal: el shard Leanify/1 permite explorar la integración de kernels Lean 4 y firmware RV32 en un modelo de lenguaje para tareas de lógica y matemáticas con verificación.
- Estudio de modelos abliterated: útil para investigadores que analizan el efecto de la eliminación de rechazos en modelos de gran tamaño.
- Tool calling con grounding a mitad de razonamiento: la plantilla de chat con 61 herramientas y grounding activo permite prototipar agentes que consultan herramientas durante el razonamiento, aunque sin garantías de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 585,1 GiB en MXFP4 (583,1 GiB de pesos + 2 GiB de KV en fp16 a 8.192 tokens, sin contar el estado de atención lineal).
- GPU recomendadas: no cabe en ninguna GPU de consumo ni en A100 (80 GB) ni H100 (80 GB) individuales; requiere agregación de memoria en múltiples nodos o GPUs de mayor capacidad.
- No cabe en GPUs de consumo (24 GB, 36 GB) ni en un Strix Halo de 128 GB (el propio autor lo indica como "no" en su tabla de compatibilidad).
- Opciones de despliegue: Transformers y vLLM con safetensors; SGLang mencionado como compatible con el layout de índices. No hay GGUF cuantizado en el repositorio. Los cargadores TensorFold para ROCm, MLX y MPS están en PRs abiertos y, según el autor, ningún checkpoint ha generado tokens todavía con ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-Uncensored-Qwencoin | 1,1 B | No disponible | amazon-ergo-open-weight-license | Hugging Face, 97 descargas |
| OpenUncensored/Ergo-Uncensored (base) | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| Alternativas de 1 B+ parámetros | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (mismo tamaño o misma tarea de empaquetado con circuitos verificables) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el carácter "uncensored" que reduce los rechazos.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni procesos de alineamiento.
- Licencia `amazon-ergo-open-weight-license`: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse el archivo LICENSE.md antes de cualquier despliegue en producción.
- Requisitos de hardware extremos (585 GiB en MXFP4) que lo hacen inviable en infraestructura convencional.
- Los shards de circuitos y Leanify no están cuantizados y deben cargarse con índices específicos; los cargadores TensorFold para ROCm, MLX y MPS no han generado tokens todavía según el propio autor.
- El modo "circuits" está en estado `pending bake`: no hay manifiesto `qwencoin-circuits.json` que cubra el shard de circuitos incluido.
- La verificación Leanify/1 establece que la prosa libre nunca constituye un veredicto; confiar en las salidas de texto como garantías formales es un error de uso.
- El recuento de descargas (97) y likes (1) sugiere una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-Uncensored-Qwencoin
- Modelo base: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Licencia (LICENSE.md en el repo): https://huggingface.co/staccs/Ergo-Uncensored-Qwencoin/blob/main/LICENSE.md
