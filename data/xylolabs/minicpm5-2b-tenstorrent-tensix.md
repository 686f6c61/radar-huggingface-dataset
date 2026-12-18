# Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix

## Resumen

MiniCPM5-2B-Tenstorrent-Tensix es una exportación cuantizada del modelo denso MiniCPM5-2B de OpenBMB, empaquetada en formato tile-packed para las NPU Tensix de Tenstorrent (arquitectura Blackhole y Wormhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es habilitar la inferencia local del modelo sobre aceleradores Tensix con pesos en `bfloat8_b` y `bfloat4_b`.

El modelo base es un transformer denso de 2.000 millones de parámetros con soporte para inglés y chino, orientado a despliegue en dispositivo y entornos con recursos limitados. La cuantización se aplica únicamente a las capas de atención y MLP, mientras que los embeddings, la LM head y las normas se mantienen en BF16.

La relevancia de esta ficha radica en que combina dos piezas poco habituales: un modelo pequeño de código abierto con licencia Apache 2.0 y un formato de pesos específico para hardware de inferencia no-GPU, con métricas de rendimiento y consumo energético medidas sobre un chip Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-2B) |
| Parametros totales | 2B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8, 10,09 bits por peso) y `bfloat4_b` (bfp4, 6,94 bits por peso) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, tile-packed para Tensix (carpetas `bfp8/` y `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer denso de 2B parámetros, segundo miembro de la serie MiniCPM5 tras MiniCPM5-1B. Según la model card del modelo base, se entrenó escalando la misma receta de entrenamiento de la serie y está diseñado para despliegue en dispositivo, local y en escenarios con recursos restringidos. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución específica de esta exportación es la cuantización post-entrenamiento en formato `bfloat` empaquetado en tiles para las NPU Tensix. Las capas de atención y MLP se cuantizan a `bfloat8_b` o `bfloat4_b`, mientras que embeddings, LM head y normas permanecen en BF16. El repositorio ocupa 4,3 GB en total y ofrece dos carpetas: `bfp8/` con 3,176 GB de pesos empaquetados y `bfp4/` con 2,185 GB. El autor indica que ambos formatos coinciden con `transformers` en 32 de 32 tokens greedy, lo que sugiere una degradación mínima en decodificación determinista, aunque las métricas de divergencia KL aparecen como "pending".

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento, código, matemáticas y comprensión de contexto largo, según las ventajas declaradas por el modelo base frente a modelos de tamaño comparable.
- Uso de herramientas (tool use) y tareas agénticas, según la model card del modelo base.
- Inferencia en NPU Tensix mediante el runner `tensix-runner`.
- Desempaquetado a BF16 para su uso con otras herramientas mediante `tensix_bfp.packed unpack`.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente local en inglés o chino sobre hardware Tensix: el modelo puede ejecutarse en un chip Blackhole p300c con 63-67 W de consumo, lo que lo hace adecuado para despliegues de borde o entornos con presupuesto energético ajustado.
- Generación de código en entornos con recursos limitados: el modelo base declara ventajas en coding frente a modelos de tamaño similar, y la versión cuantizada permite integrarlo en estaciones de trabajo con NPU en lugar de GPU.
- Tareas agénticas y uso de herramientas: la model card del modelo base menciona tool use y tareas agénticas como puntos fuertes, por lo que puede emplearse como planificador o ejecutor en pipelines multi-paso.
- Procesamiento de documentos largos: el modelo base declara ventajas en comprensión de contexto largo; en producción habría que verificar la longitud de contexto efectiva, que no está documentada en esta ficha.
- Evaluación de cuantización en hardware Tensix: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para investigadores que quieran medir el impacto de `bfp4` frente a `bfp8` en tareas concretas.
- Despliegue en clústeres Tenstorrent: con `tensix-runner` y los pesos empaquetados, se puede servir el modelo en nodos TT-QuietBox o similares sin depender de CUDA.
- Prototipado de aplicaciones multilingües en y [sic] chino: el soporte de ambos idiomas permite construir asistentes bilingües sin modelos adicionales.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, commit `fc5416c`, `ttnn 0.83.0`):

| Carpeta | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4/` | 8.115 | 151,48 | 123,96 | 63,3 | 0,385 |
| `bfp8/` | 7.246 | 124,49 | 104,76 | 66,8 | 0,504 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas de divergencia KL aparecen como "pending" en la model card.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Blackhole p300c medido; se mencionan también Wormhole como marca registrada, aunque no hay métricas para esa arquitectura).
- Tamaño de pesos: 3,176 GB en `bfp8/` y 2,185 GB en `bfp4/`, más embeddings, LM head y normas en BF16.
- Consumo medido: 63,3 W (`bfp4`) y 66,8 W (`bfp8`) sobre Blackhole p300c.
- No se proporcionan requisitos de VRAM para GPU ni compatibilidad con CUDA en la información disponible.
- Despliegue: `tensix-runner` (repositorio de Xylolabs) y `tensix-bfp-gptq` para desempaquetar a BF16.
- Throughput medido: hasta 151,48 tok/s en `tg128 d0` con `bfp4` y 123,96 tok/s con contexto de 4096 tokens.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Tenstorrent-Tensix (bfp4/bfp8) | 2B | no disponible | Apache 2.0 | NPU Tensix | Hugging Face (Xylolabs) |
| openbmb/MiniCPM5-2B | 2B | no disponible | Apache 2.0 | GPU/CPU (transformers) | Hugging Face (OpenBMB) |
| openbmb/MiniCPM5-1B | 1B | no disponible | no disponible | GPU/CPU | Hugging Face (OpenBMB) |

La comparativa se limita a la familia MiniCPM5 porque no se han proporcionado datos de otros modelos de 2B con los que contrastar rendimiento o contexto. La diferencia clave frente al modelo base es el formato de pesos y el hardware objetivo: esta exportación está pensada para Tensix, no para GPU.

## Limitaciones y advertencias

- Solo se documentan idiomas inglés y chino; el rendimiento en castellano no está evaluado.
- La longitud de contexto no está especificada en la información disponible; las ventajas en contexto largo son declaraciones del modelo base, no medidas en esta exportación.
- Las métricas de divergencia KL de la cuantización están pendientes, por lo que no hay una medida publicada de la pérdida de calidad frente al modelo base.
- El proyecto es comunitario e independiente; no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- El modelo puede alucinar, como cualquier modelo de lenguaje; no se documentan sesgos específicos.
- La compatibilidad con herramientas estándar (vLLM, llama.cpp, Ollama) no está confirmada; el flujo documentado depende de `tensix-runner`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Wiki MiniCPM (chino): https://openbmb.cn/docs/
- Repositorio OpenBMB: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
