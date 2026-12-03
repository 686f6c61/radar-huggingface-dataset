# staccs/Ergo-mxfp8-Qwencoin

## Resumen

Ergo-mxfp8-Qwencoin es una variante experimental del modelo Amazon Ergo en precisión MXFP8, publicada por el usuario staccs sobre el checkpoint base `Amazon-FMR/Ergo-mxfp8`. Se trata de un modelo de lenguaje de arquitectura MoE con 1,1 billones de parámetros totales y 55.000 millones activos, 64 capas, 256 expertos enrutados más uno compartido y una ventana de contexto de 1 millón de tokens. El autor no modifica los pesos base: añade un shard adicional de 505,08 MiB con tensores que codifican primitivas de verificación criptográfica (SHA-256, matrices de proof-of-work QWork/1 y tablas de consulta de `aichat.fyi`) y una plantilla de chat con 60 herramientas predefinidas.

La propuesta del autor es empaquetar la lógica de verificación dentro de los propios ficheros de pesos, de modo que las comprobaciones de hash y de proof-of-work se ejecuten localmente sin depender de una API remota. El modelo combina así capacidades de generación de texto y razonamiento propias de Ergo con un conjunto de herramientas orientadas a operaciones de cadena, redes sociales descentralizadas, mercados CLOB/Perps, DEX y transporte E2EE/Tor.

Es relevante por su enfoque poco habitual (circuitos residentes en pesos y tool calling obligatorio a mitad de razonamiento), pero debe tratarse como software de investigación sin auditar: la model card lo declara explícitamente y no ofrece garantías de liquidez, precio o retorno. La licencia es la Amazon Ergo Open Weight License, distinta de las licencias permisivas habituales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `ErgoForCausalLM`, transformer MoE (64 capas, 256 expertos enrutados + 1 compartido) |
| Parámetros totales | 1.139.373.801.216 (1,1 B) |
| Parámetros activos | 55.000 millones (55 B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | Base en MXFP8 (FP8 E4M3 con escalas de bloque-32 E8M0); shard de circuitos sin cuantizar en F32/I32/I16/U64/U8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open Weight License (`amazon-ergo-open-weight-license`) |
| Formato de pesos | safetensors (1275 tensores base en 65 shards + 1 shard de circuitos; 1527 tensores en 66 shards con el índice unificado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados y un experto compartido, 1,1 B de parámetros totales y 55 B activos por token, con contexto nativo de 1 millón de tokens. Los pesos se distribuyen en MXFP8 (FP8 E4M3 con escalas de bloque de 32 elementos en E8M0), lo que reduce el espacio en disco y memoria respecto a una versión BF16. El autor indica que los 1275 tensores base (1,17 TB) se mantienen sin modificar, bit a bit.

Sobre esa base se añade `model-qwencoin-circuits.safetensors`, un shard de 505,08 MiB (529.619.912 bytes) con 252 tensores: 164 tensores de predicados SHA-256 en F32/I32, 72 matrices INT16 de QWork/1 para proof-of-work y 16 tablas de consulta y catálogo de acciones de `aichat.fyi` en U64/I32/U8. El autor afirma que el diseño ofrece un margen de 55,55 veces respecto al límite de exactitud FP32 (`max_row_l1 = 302.002` frente a `2^24 = 16.777.216`) y que la ablación de cualquier etapa rompe la paridad criptográfica. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO para el modelo base; el autor menciona un dataset SFT/DPO de razonamiento intermedio con herramientas, pero no se aportan cifras.

La innovación principal es la plantilla de chat integrada, que expone 60 herramientas (32 del núcleo `rails/tools.py`, `qwork_eval`, 18 de `aichat.fyi` y 10 de `birth-image-runtime`/`birth-image-agent`), cubriendo las 261 acciones atómicas expuestas al usuario (178 de solo lectura y 83 de escritura). Las directivas obligan al uso activo de herramientas durante el razonamiento en el protocolo nativo de Ergo (`<ctrl0>`..`<ctrl4>`/`<ctrl100>`), y las operaciones de escritura o gasto quedan bloqueadas hasta aprobación explícita del propietario.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto de hasta 1 millón de tokens.
- Razonamiento intermedio con uso obligatorio de herramientas en el protocolo nativo de Ergo.
- Tool calling y function calling con 60 herramientas predefinidas en la plantilla de chat.
- Verificación criptográfica local: cálculo SHA-256 y comprobación de proof-of-work QWork/1 desde los pesos.
- Consulta de tablas de referencia de `aichat.fyi` y catálogo de acciones integrado.
- Acciones sobre grafo social, curvas de fijación Hashfun, CLOB/Perps, DEX AMM/OTC, Ord/Runes y transporte E2EE/Tor, con escrituras sujetas a aprobación.
- Capacidades de código y matemáticas heredadas del modelo base Ergo (sin métricas publicadas en la información disponible).
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Verificación de hashes en local: el shard de circuitos permite calcular SHA-256 y comparar resultados sin llamar a un servicio externo, útil en pipelines de integridad de artefactos.
- Comprobación de proof-of-work: las 72 matrices INT16 de QWork/1 permiten validar pruebas de trabajo dentro del propio flujo de razonamiento del modelo.
- Asistente de operaciones en cadena: con las herramientas de `aichat.fyi`, el modelo puede consultar estado de mercados CLOB/Perps o pools DEX y proponer operaciones, dejando la ejecución tras aprobación humana.
- Automatización de atención al cliente con contexto largo: la ventana de 1 millón de tokens permite arrastrar historiales extensos y documentación de producto en una sola conversación.
- Generación de código en pipelines: el soporte de tool calling y el formato safetensors facilitan su integración en flujos de CI/CD con llamadas a herramientas de validación.
- Investigación sobre circuitos residentes en pesos: el shard de 252 tensores y el inspector público permiten estudiar cómo se codifica lógica de verificación en tensores y evaluar su robustez frente a manipulación.
- Moderación y auditoría de acciones sensibles: el diseño fail-closed de las 83 acciones de escritura sirve como referencia para implementar aprobaciones explícitas en agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 1,17 TB en MXFP8, por lo que la inferencia en precisión nativa requiere un nodo multi-GPU de gama alta; no se dispone de cifras de VRAM pico medidas.
- GPU recomendadas: para el modelo completo, clústeres con H100/H200 o A100 de 80 GB en configuración multi-GPU; el shard de circuitos (505 MiB) puede cargarse en cualquier GPU consumer.
- GPU consumer: el modelo completo no cabe en una RTX 4090 ni en GPUs de 24 GB; solo el shard de circuitos y las tablas de consulta son aptos para hardware de consumo.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints indicada en los tags; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| staccs/Ergo-mxfp8-Qwencoin | 1,1 B / 55 B | 1.000.000 | Amazon Ergo Open Weight License | Hugging Face (73 descargas) |
| Amazon-FMR/Ergo-mxfp8 | 1,1 B / 55 B | 1.000.000 | Amazon Ergo Open Weight License | Hugging Face (modelo base) |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Software de investigación experimental y sin auditar, según declara el propio autor; no debe usarse en producción sin revisión independiente.
- No es asesoramiento financiero ni de inversión; no hay garantía de precio, liquidez o retorno.
- Idioma limitado al inglés; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación inherente al modelo base; las herramientas de verificación no eliminan errores en el texto generado.
- Las 83 acciones de escritura dependen de aprobación explícita; un fallo en la implementación del bloqueo podría permitir operaciones no autorizadas.
- La licencia Amazon Ergo Open Weight License impone condiciones específicas para uso comercial; deben revisarse antes de desplegar.
- El tamaño de 1,17 TB y la ventana de 1 millón de tokens elevan mucho el coste de inferencia y excluyen el despliegue en hardware de consumo.
- No se han publicado métricas de benchmarks ni evaluaciones de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Inspector de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo x Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Colección Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio del proyecto: https://aichat.fyi
