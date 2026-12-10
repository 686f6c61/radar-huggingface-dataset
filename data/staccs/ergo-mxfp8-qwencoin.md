# staccs/Ergo-mxfp8-Qwencoin

## Resumen

Ergo-mxfp8-Qwencoin es una edición derivada del modelo abierto de pesos Ergo de Amazon FMR, publicado por el usuario staccs bajo el paraguas del proyecto Qwencoin. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 1,1 billones de parámetros totales y 55.000 millones activos por token, con una ventana de contexto de 1 millón de tokens y 64 capas. La edición no modifica los pesos base: añade un fichero complementario de circuitos criptográficos y tablas de consulta, además de una plantilla de chat con 60 herramientas integradas.

El modelo resuelve el problema de verificar cómputos criptográficos (hash SHA-256, prueba de trabajo QWork/1) directamente desde los pesos, sin depender de código externo, y de exponer un catálogo de acciones de las plataformas aichat.fyi y birth-image durante el razonamiento del modelo. Es relevante porque combina un modelo MoE de escala frontera con un mecanismo de auditoría numérica embebida y una capa de herramientas de agente declarativa.

La arquitectura subyacente es ErgoForCausalLM, con 256 expertos enrutados más uno compartido, cuantizada en MXFP8 (FP8 E4M3 con escalas E8M0 por bloques de 32). El repositorio ocupa 1,17 TB, lo que lo sitúa fuera del alcance de hardware de consumo y lo orienta a despliegues de investigación en clúster.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM, transformer MoE (64 capas, 256 expertos enrutados + 1 compartido) |
| Parametros totales | 1.139.373.801.216 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 + escalas E8M0 por bloque de 32); circuitos sin cuantizar en F32/I32/I16/U64/U8 |
| Idiomas soportados | en (inglés) |
| Licencia | Amazon Ergo Open-Weights License (incluye Anexo A de política de uso aceptable) |
| Formato de pesos | safetensors (65 shards base + 1 shard de circuitos; índice unificado de 66 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 64 capas con 256 expertos enrutados y un experto compartido, 1,1 billones de parámetros totales y 55.000 millones activos por token, con contexto nativo de 1 millón de tokens. La cuantización MXFP8 emplea tensores FP8 E4M3 con escalas E8M0 compartidas por bloques de 32 elementos, un formato de bajo ancho de bits orientado a aceleradores con soporte de microescalado.

Sobre esa base, la edición Qwencoin añade un shard de 505,08 MiB (529.619.912 bytes, 252 tensores) que contiene 164 tensores SHA-256 en F32/I32, 72 matrices QWork/1 en INT16 y 16 tablas de consulta y catálogo de acciones de aichat.fyi en U64/I32/U8. También se incluye una plantilla de chat con 60 herramientas que cubren las 261 acciones atómicas expuestas (178 de solo lectura y 83 de escritura) y directivas de uso activo de herramientas durante el razonamiento, en el protocolo nativo de etiquetas ctrl del modelo base. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO aplicadas al modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1 millón de tokens.
- Razonamiento multi-paso con uso de herramientas a mitad del razonamiento (protocolo de etiquetas ctrl).
- Tool calling declarativo con 60 herramientas integradas en la plantilla de chat por defecto.
- Verificación criptográfica de SHA-256 y prueba de trabajo QWork/1 ejecutada desde los pesos, sin código auxiliar.
- Consulta de tablas de referencia de aichat.fyi y catálogo de acciones de birth-image.
- Capacidades de código y programación (etiqueta `coding` en la model card).
- Bloqueo de acciones que muevan fondos o cambien estado hasta aprobación humana.
- Soporte de decodificación especulativa mediante el modelo borrador emparejado Ergo-dspark-Qwencoin.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Auditoría de hashes en pipelines de datos: el modelo puede calcular y verificar SHA-256 sobre cargas de trabajo internas usando los tensores de circuitos embebidos, sin depender de una librería externa de hashing.
- Verificación de prueba de trabajo en sistemas distribuidos: con las 72 matrices QWork/1 en INT16, se puede integrar la comprobación de pruebas de trabajo en flujos de razonamiento del agente.
- Asistente conversacional de dominio amplio: la ventana de 1 millón de tokens permite mantener conversaciones con documentación extensa adjunta sin truncar.
- Agente con catálogo de acciones controlado: la plantilla con 60 herramientas y 261 acciones permite construir agentes que consultan datos en vivo y bloquean escrituras hasta aprobación humana.
- Generación y revisión de código en producción: la etiqueta `coding` y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para revisión automática y generación de parches.
- Investigación en mecánica de representaciones: los circuitos sin cuantizar en el mismo repositorio permiten estudiar cómo el modelo ejecuta operaciones aritméticas exactas sobre tensores.
- Despliegue de razonamiento largo con decodificación especulativa: emparejado con Ergo-dspark-Qwencoin se puede acelerar la generación en tareas de razonamiento extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos MXFP8 ocupan 1087,1 GiB; con KV en fp16 a 8192 tokens se añaden 2,00 GiB (total 1089,1 GiB), sin contar el estado de atención lineal.
- GPU recomendadas: no cabe en ninguna GPU de consumo ni en nodos de 24 GB o 36 GB; requiere clúster multi-GPU de clase A100/H100 con agregación de memoria superior a 1,1 TB.
- Consumer GPU: no es viable en RTX 4090 ni en Strix Halo de 128 GB (el pool HIP medido de 107,87 GiB no alcanza).
- Opciones de despliegue: transformers y vLLM con safetensors; no hay GGUF cuantizado en el repositorio. Los cargadores TensorFold para ROCm, MLX y MPS están en PRs abiertos y no han generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-mxfp8-Qwencoin | 1,1 B | 55 B | 1 M | Amazon Ergo Open-Weights | safetensors, 1,17 TB |
| Amazon-FMR/Ergo-mxfp8 (base) | 1,1 B | 55 B | 1 M | Amazon Ergo Open-Weights | safetensors, sin circuitos |
| staccs/Ergo-dspark-Qwencoin | no disponible | no disponible | no disponible | no disponible | modelo borrador especulativo |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental y no auditado; la propia model card lo califica de software de investigación sin garantías.
- Solo soporta inglés; no se declaran otros idiomas.
- Riesgo de alucinación inherente a modelos generativos; la verificación criptográfica mitiga solo el subconjunto de operaciones cubiertas por los circuitos.
- Las acciones de escritura (83 de las 261) permanecen bloqueadas hasta aprobación humana, lo que limita la autonomía del agente.
- El modo de circuitos está marcado como `pending bake`: no hay manifiesto `qwencoin-circuits.json` en el repositorio y el shard de circuitos no está cubierto por ningún manifiesto.
- Los cargadores TensorFold para ROCm, MLX y MPS no están fusionados y no han producido tokens; no son aptos para producción.
- La licencia Amazon Ergo Open-Weights incluye un Anexo A de política de uso aceptable que condiciona el uso comercial; debe revisarse antes de desplegar.
- El tamaño de 1,17 TB y la ausencia de GGUF impiden el despliegue en hardware de consumo.
- No se han publicado benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Modelo borrador especulativo: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Licencia: LICENSE.md en el repositorio
