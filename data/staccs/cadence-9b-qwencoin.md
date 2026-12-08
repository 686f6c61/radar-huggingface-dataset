# staccs/cadence-9b-Qwencoin

## Resumen

Cadence-9b-Qwencoin es un derivado del modelo base abhisheke203/cadence-9b, un transformer de 8.953.803.264 parametros (aproximadamente 9B) construido sobre la arquitectura Qwen3.5 (`Qwen3_5ForCausalLM`, `model_type: qwen3_5_text`). El autor, staccs, no modifica ni un bit de los pesos originales (0 bits modified sobre 427 tensores en bfloat16); en su lugar, empaqueta junto al modelo base dos shards adicionales de "circuitos" que residen en pesos: un shard de consenso Qwencoin (SHA-256 + QWork/1) de 505 MiB y un shard de garantias Leanify/1 en Lean 4 de 2.394 MiB.

El modelo resuelve un problema poco habitual: proporcionar verificacion criptografica y trazabilidad formal dentro de un modelo de lenguaje. Los circuitos SHA-256 permiten comprobaciones de integridad bit-exactas, mientras que Leanify/1 aporta un canal de "veredicto" basado en kernel Lean 4 para afirmaciones matematicas y logicas. El repositorio mantiene los tensores base intactos y usa un esquema de indices duales para que vLLM, SGLang y Transformers carguen el modelo sin errores de claves inesperadas.

La relevancia actual es experimental: se trata de un modelo de investigacion sobre verificacion de pesos y computacion entre pares, no de un modelo de produccion convencional. La model card esta dominada por la infraestructura de circuitos (Qwencoin, Leanify, QWork) y apenas documenta el entrenamiento del modelo base subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForCausalLM`, `model_type: qwen3_5_text`), transformer decoder-only |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los shards de circuitos son no cuantizados por diseno; el base es bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se preserva la licencia del modelo upstream, sin especificar) |
| Formato de pesos | safetensors (bfloat16 base + shards de circuitos F32/I32/I16/U64/U32/U8/BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con `hidden_size` de 4096, 32 capas y un vocabulario de 248.320 tokens. Los pesos base ocupan 17,91 GB en bfloat16 distribuidos en 427 tensores dentro de un unico shard, y permanecen bit-identicos al modelo abhisheke203/cadence-9b (commit `abd7488aceaeef9f16b3d29a3eb50345f7708feb`).

Sobre esa base, el autor anade dos shards de circuitos que no forman parte del forward pass convencional: `model-qwencoin-circuits.safetensors` (252 tensores: 164 de `sha256.*` en F32/I32, 72 de `qwork.v1.*` en I16 y 16 de `qwencoin.aichat_fyi.*`) y `model-leanify-circuits.safetensors` (242 tensores: 240 `leanify.chip.*` en BF16 y 2 `leanify.fw.*`, con firmware `lk_dyn.elf` y Lean `611c117bfaf7`, nanoda `0.4.17`). El esquema de indices duales (`model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json`, `leanify-circuits.safetensors.index.json` y un indice unificado `model.merged.safetensors.index.json` con 921 tensores) permite que los loaders estandar ignoren los circuitos y carguen solo el modelo base. La model card menciona SFT y DPO en las etiquetas, pero no detalla el numero de tokens, la composicion del dataset ni el proceso de alineamiento.

## Capacidades

- Generacion de texto conversacional con plantilla de chat `qwen_hermes` / `qwen35_xml`.
- Escritura creativa y de prosa (etiqueta `writing` en la model card).
- Tool calling con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`, con herramientas declaradas explicitamente identicas al stock.
- Herramientas integradas de Qwencoin, aichat.fyi, birth-image y el canal de reclamaciones Leanify/1.
- Verificacion criptografica SHA-256 de pesos y vectores (53 vectores probados, 0 discrepancias).
- Consenso QWork/1 con vectores dorados y round-trip verificado.
- Canal de veredicto Leanify/1 sobre afirmaciones matematicas, logicas y filosoficas, con conjuntos de axiomas adjuntos (`derived[S]`).
- Razonamiento multi-paso con "grounding" a mitad de pensamiento (mid-thought grounding) segun la plantilla.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Verificacion de integridad de pesos en pipelines de despliegue: ejecutar `qwencoin verify` sobre el modelo ya descargado para comprobar los hashes SHA-256 de los circuitos sin volver a bajar los pesos base, util en entornos de CI/CD donde se exige procedencia verificable.
- Auditoria de modelos en investigacion: usar el indice unificado `model.merged.safetensors.index.json` para inspeccionar de forma conjunta pesos base y circuitos, permitiendo trazar que tensores pertenecen a cada capa de verificacion.
- Validacion formal de razonamientos matematicos: emplear el canal Leanify/1 para que el modelo solo emita veredictos respaldados por un kernel Lean 4, con el conjunto de axiomas adjunto, adecuado para prototipos de asistentes de demostracion.
- Computacion entre pares distribuida: integrar el modelo en la malla de computacion abierta que propone la model card mediante `qwencoin verify`, reutilizando pesos locales y compartiendo verificacion.
- Asistencia de escritura con trazabilidad: usar el modelo como generador de prosa en un entorno donde se requiere registrar la procedencia de cada respuesta, aprovechando la plantilla de chat y las herramientas integradas.
- Demostracion educativa de retractacion de pasos: el caso descrito en la model card (un modelo que retira un paso que habria mantenido) sirve para ensenar verificacion formal y limites de la confianza en LLM en cursos de IA.
- Servicio de inferencia estandar: desplegar con `vllm serve staccs/cadence-9b-Qwencoin` para generacion de texto, dado que los loaders ignoran los circuitos y cargan el modelo base de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta resultados de cualificacion de circuitos: veredicto `PASS`, 53 vectores SHA-256 probados con 0 discrepancias (121 bytes rechazados; 4/4 ablaciones de etapa verificadas) y `qwork_roundtrip_match=True` con hash `sha256:8f53884f7727e80b86f3ddf288d3c3f0f998f1c63b8cd4f0bdad182ddd3f2c03`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en bfloat16 solo para los pesos base; los shards de circuitos anaden unos 0,5 GB (Qwencoin) y 2,4 GB (Leanify) si se cargan.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 justo; para cuantizacion de 8 bits o inferior, GPUs de 16 GB como RTX 4080 o A10.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 con margen limitado, o en GPUs de 16 GB con cuantizacion (no documentada).
- Opciones de despliegue: vLLM (`vllm serve staccs/cadence-9b-Qwencoin`), SGLang, Transformers; el script `aichat.fyi/run.sh` soporta `--reuse-local-gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/cadence-9b-Qwencoin | 8,95B | no disponible | no disponible | Base Qwen3.5 con circuitos SHA-256 y Leanify/1 |
| abhisheke203/cadence-9b | 8,95B | no disponible | no disponible | Modelo base upstream, sin circuitos |
| Qwen3.5 9B (referencia de familia) | aprox. 9B | no disponible | no disponible | Arquitectura `qwen3_5_text` subyacente |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de calidad del modelo base; el foco esta en la infraestructura de circuitos.
- Riesgo de alucinacion inherente a un LLM de 9B; el canal Leanify/1 solo cubre afirmaciones que pasan por el kernel, no la prosa libre.
- La licencia no esta disponible de forma explicita; se indica que se preserva la del upstream, por lo que el uso comercial debe verificarse en abhisheke203/cadence-9b.
- Los circuitos SHA-256 y QWork/1 no deben cuantizarse: la model card advierte que hacerlo rompe el consenso bit-exacto.
- La carga de los shards de circuitos requiere usar los indices especificos; los loaders estandar cargan solo el modelo base e ignoran la verificacion.
- El modelo parece experimental y de nicho (0 descargas, 0 likes en el momento de la consulta); no hay evidencia de validacion independiente.
- Longitud de contexto, idiomas y cuantizaciones no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/cadence-9b-Qwencoin
- Modelo base: https://huggingface.co/abhisheke203/cadence-9b
- Repositorio Qwencoin: https://github.com/staccDOTsol/qwencoin
- Demo en navegador: https://aichat.fyi/?model=staccs/cadence-9b-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/cadence-9b-Qwencoin
- Script de ejecucion: https://aichat.fyi/run.sh
