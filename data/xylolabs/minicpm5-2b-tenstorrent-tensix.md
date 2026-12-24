# Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix

## Resumen

MiniCPM5-2B-Tenstorrent-Tensix es la exportación cuantizada y empaquetada en *tiles* del modelo denso openbmb/MiniCPM5-2B, realizada por Xylolabs para aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo base es un transformer denso de 2.000 millones de parámetros desarrollado por OpenBMB, diseñado para despliegue en dispositivo, local y en entornos con recursos limitados, con soporte de inglés y chino.

La aportación de esta versión concreta no es el modelo en sí, sino el formato: capas de atención y MLP cuantizadas en `bfloat8_b` (8 bits de bloque, 10,09 bits por peso) y `bfloat4_b` (4 bits de bloque, 6,94 bits por peso), mientras que embeddings, LM head y normalizaciones se mantienen en BF16. Los pesos van empaquetados en *tiles* para su ejecución directa sobre NPUs Tensix mediante `tensix-runner`.

Es relevante porque ofrece una vía concreta de inferencia de un LLM de 2B en hardware alternativo a GPU, con datos medidos de rendimiento y consumo energético en un chip Blackhole p300c: hasta 8.115 tok/s en prefill y 151,48 tok/s en decodificación con el paquete de 4 bits, con 63,3 W de potencia y 0,385 J por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-2B); exportación cuantizada en tiles para Tenstorrent Tensix |
| Parametros totales | 2.000 millones (2B, segun el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (bfp8, 10,09 bits por peso) y `bfloat4_b` (bfp4, 6,94 bits por peso); embeddings, LM head y norms en BF16 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles para Tensix; carpetas `bfp8/` y `bfp4/`; desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base, openbmb/MiniCPM5-2B, es el segundo miembro de la serie MiniCPM5 tras MiniCPM5-1B. Se trata de un transformer denso de 2B parámetros que amplía la misma receta de entrenamiento del modelo de 1B, orientado a despliegue local y en dispositivo. OpenBMB lo presenta como estado del arte open source en la clase de 2B, compitiendo con modelos de 4B en tareas de código, matemáticas, comprensión de contexto largo, uso de herramientas y tareas agénticas. No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

Sobre esa base, Xylolabs aplica un pipeline de cuantización de bloques en formato de punto flotante de bloque (BFP) específico para Tensix, con atención y MLP cuantizados y el resto de capas en BF16. Los pesos se almacenan empaquetados en tiles, con tamaños de 3,176 GB para `bfp8/` y 2,185 GB para `bfp4/`. Se indica que ambos paquetes coinciden con `transformers` en 32 de 32 tokens greedy, lo que da una referencia de fidelidad de la cuantización. La métrica de divergencia KL media aparece como "pending" en ambos casos.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento, matemáticas y generación de código, con ventajas declaradas por OpenBMB frente a modelos de tamaño comparable.
- Comprensión de contexto largo (sin longitud concreta publicada en la información disponible).
- Uso de herramientas (tool calling) y tareas agénticas, según las capacidades declaradas del modelo base.
- Inferencia sobre NPUs Tenstorrent Tensix mediante `tensix-runner`, con dos paquetes de precisión intercambiables (8 y 4 bits de bloque).
- Desempaquetado a BF16 para ejecución fuera de Tensix con el conjunto de herramientas `tensix_bfp.packed`.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente local en inglés o chino sobre un TT-QuietBox 2: con 151,48 tok/s en decodificación (bfp4, batch 1) y 63,3 W de consumo, el modelo permite servir un chatbot conversacional de 2B en un equipo de escritorio con NPU, sin GPU dedicada.
- Generación de código en editor o CI: el modelo base declara buen rendimiento en código y uso de herramientas, por lo que puede integrarse en pipelines de revisión, generación de tests o autocompletado en entornos donde no hay GPU disponible.
- Procesamiento por lotes con alta eficiencia energética: 0,385 J/tok en bfp4 frente a 0,504 J/tok en bfp8 permite estimar coste eléctrico por millón de tokens para tareas de clasificación, resumen o extracción masiva.
- Prototipado de agentes con tool calling: el soporte declarado de tareas agénticas del modelo base, combinado con un coste de inferencia bajo, hace viable iterar bucles multi-paso de razonamiento y llamadas a herramientas en local.
- Evaluación y desarrollo para hardware Tenstorrent: sirve como caso de referencia para validar el stack `tensix-runner` y `ttnn`, con datos publicados de prefill (8.115 tok/s en bfp4) y decodificación con contexto de 4.096 tokens (123,96 tok/s).
- Despliegue en entornos con restricciones de memoria: el paquete bfp4 ocupa 2,185 GB, lo que permite ejecutar el modelo en dispositivos con poca memoria de sistema o en chips con capacidad limitada.
- Fine-tuning o investigación sobre el modelo base: al ser Apache 2.0 y estar disponible el desempaquetado a BF16, se puede usar como punto de partida en proyectos académicos o comerciales.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `tensix-runner` del 2026-12-15, `ttnn 0.83.0`):

| Carpeta | Tamano empaquetado (GB) | Bits por peso | Mean KL | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| `bfp4/` | 2,185 | 6,94 | Pending | 8.115 | 151,48 | 123,96 | 63,3 | 0,385 |
| `bfp8/` | 3,176 | 10,09 | Pending | 7.246 | 124,49 | 104,76 | 66,8 | 0,504 |

Fidelidad: ambos paquetes coinciden con `transformers` en 32 de 32 tokens greedy. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas de KL finales.

## Requisitos de hardware

- Hardware de destino principal: NPUs Tenstorrent Tensix (Blackhole y Wormhole), ejecutadas con `tensix-runner` y `ttnn 0.83.0` o posterior.
- Memoria necesaria según el paquete: 2,185 GB para `bfp4/` y 3,176 GB para `bfp8/`, más el espacio de trabajo de activaciones.
- Los benchmarks publicados se midieron en un solo chip Blackhole p300c dentro de un TT-QuietBox 2, con 180 W TDP; no se han publicado cifras para Wormhole ni para configuraciones multi-chip.
- No hay datos publicados sobre ejecución en GPUs NVIDIA o AMD de esta exportación concreta; fuera de Tensix requeriría desempaquetar a BF16 con `tensix_bfp.packed unpack` y ejecutar el modelo base con el stack habitual.
- Opciones de despliegue: `tensix-runner run <carpeta> "<prompt>"`; descarga con `hf download` filtrando por `bfp4/*` o `bfp8/*`.
- Rendimiento publicado (Blackhole p300c, batch 1): hasta 8.115 tok/s de prefill y 151,48 tok/s de decodificación en bfp4; 7,246 y 124,49 tok/s respectivamente en bfp8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Tenstorrent-Tensix (bfp4/bfp8) | 2B denso | No disponible | 151,48 tok/s decodificacion, 0,385 J/tok en Blackhole p300c | Apache 2.0 | Hugging Face, repo Xylolabs |
| openbmb/MiniCPM5-2B | 2B denso | No disponible | No disponible en la informacion suministrada | Apache 2.0 (segun repo base) | Hugging Face, OpenBMB |
| openbmb/MiniCPM5-1B | 1B denso | No disponible | No disponible | No disponible | Hugging Face, OpenBMB |

No se han proporcionado datos de calidad ni de rendimiento frente a modelos de otras familias de 2B, por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- La exportación está diseñada específicamente para NPUs Tensix; en otras plataformas requiere desempaquetar a BF16 y no se ha validado.
- La divergencia KL media de ambos paquetes figura como "pending": no hay medida publicada del impacto de la cuantización en la calidad más allá de la coincidencia en 32 tokens greedy.
- Idiomas soportados limitados a inglés y chino; no se declara soporte de español ni de otras lenguas.
- No se ha publicado la longitud máxima de contexto en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad para esta versión cuantizada.
- Sesgos: no se documentan sesgos conocidos del modelo base ni efectos de la cuantización sobre ellos.
- Los benchmarks de rendimiento corresponden a un único chip Blackhole p300c, batch 1 y una versión concreta de `tensix-runner` y `ttnn`; pueden no ser representativos de otras configuraciones.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos; se debe revisar el `NOTICE` del repositorio.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus respectivos titulares.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Modelo MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/minicpm5-2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Wiki de OpenBMB: https://openbmb.cn/docs/
- Repositorio GitHub de OpenBMB: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- README en chino del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/blob/main/README-cn.md
- Referencia arXiv adicional citada en los tags: arxiv:2602.09003 (sin enlace directo en la informacion proporcionada)
