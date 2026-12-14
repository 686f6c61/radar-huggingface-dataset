# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent (arquitectura Blackhole). El modelo mantiene la arquitectura y los pesos del Qwen3-4B-Base original, pero los pesos de atención y MLP se almacenan en formatos de bloque de punto flotante propietarios de Tensix (bfloat4_b y bfloat8_b) empaquetados en tiles, lo que reduce el tamaño del checkpoint de 7,5 GB a 3,607 GB (BFP4) o 5,424 GB (BFP8).

El problema que resuelve es la falta de checkpoints listos para usar en hardware Tenstorrent: en lugar de requerir una conversión manual desde el modelo original, el repositorio proporciona carpetas empaquetadas que se cargan directamente con `tensix-runner` o se descomprimen a bf16 para usarse en Transformers. Es relevante para desarrolladores que despliegan modelos en NPUs de Tenstorrent (TT-QuietBox 2, Blackhole p300c) y necesitan inferencia de texto con bajo consumo energético (58-60 W en decodificación) y rendimiento medido.

El modelo es de tipo texto únicamente, con 4.000 millones de parámetros y una ventana de contexto que la model card upstream describe como extendida hasta 32k tokens durante la fase 3 de preentrenamiento. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) con qk layernorm |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32k tokens (según la model card upstream) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16; empaquetado en tiles Tensix |
| Idiomas soportados | 119 idiomas (modelo base); la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`); descomprimible a bf16 para safetensors/Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Base, un transformer denso de 4.000 millones de parámetros con qk layernorm, preentrenado en tres fases sobre un corpus de 36 billones de tokens en 119 idiomas. La fase 1 se centró en modelado de lenguaje y conocimiento general; la fase 2 en razonamiento STEM, código y razonamiento lógico; y la fase 3 extendió la longitud de secuencia hasta 32k tokens para mejorar la comprensión de contexto largo. La model card upstream menciona ajuste de hiperparámetros guiado por leyes de escala, pero no detalla si hubo RLHF o DPO en esta variante base.

La innovación de esta ficha concreta es la cuantización de bloque de punto flotante para Tensix: los pesos de atención y MLP se almacenan como bfloat4_b o bfloat8_b, mientras que el resto permanece en bf16. Los pesos se empaquetan en tiles nativos de TT-NN. La fidelidad se mide con divergencia KL frente a bf16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,04765 para BFP4 y 0,00126 para BFP8. En Blackhole, 32 tokens greedy coinciden con Transformers sobre los mismos pesos, y las capas 0, 18 y 35 alcanzan PCC de al menos 0,99996.

## Capacidades

- Generación de texto autoregresiva en modo decoder-only.
- Razonamiento y conocimiento general (fase 2 de preentrenamiento incluye STEM y razonamiento lógico).
- Generación de código y matemáticas (la model card upstream cita datos de código, STEM y razonamiento).
- Comprensión de contexto largo hasta 32k tokens.
- Capacidades multilingües sobre 119 idiomas según el modelo base.
- No es un modelo instruct: no incluye modo thinking ni etiquetas think; es la variante base.
- Sin soporte de tool calling, function calling, agentes ni visión (no documentado en la información disponible).
- Ejecución en NPU Tensix mediante `tensix-runner` o desempaquetado a bf16 para Transformers.

## Casos de uso

- Inferencia de bajo consumo en TT-QuietBox 2: el modelo se ejecuta en un chip Blackhole p300c con 58,1 W (BFP4) o 60,1 W (BFP8) en decodificación, lo que lo hace adecuado para despliegues con restricciones energéticas.
- Servicio de generación de texto en NPU Tenstorrent: con 7.299 tok/s de prefill (pp512) y 40,2 tok/s de decode (tg128) en BFP4, puede atender cargas interactivas de batch 1.
- Prototipado de pipelines de IA en hardware Tenstorrent: `tensix-runner` permite lanzar prompts directamente desde línea de comandos sin infraestructura GPU.
- Evaluación de fidelidad de cuantización: los valores KL (0,04765 BFP4; 0,00126 BFP8) permiten comparar el impacto de la cuantización frente a bf16 en tareas de lenguaje.
- Despliegue con contexto largo: la ventana de hasta 32k tokens sirve para resumen de documentos extensos o análisis de código de repositorios medianos.
- Integración en Transformers tras desempaquetado: `tensix_bfp.packed unpack` convierte las carpetas empaquetadas a un checkpoint bf16 utilizable con la librería estándar, útil para validación cruzada o fine-tuning posterior.
- Investigación multilingüe: el modelo base cubre 119 idiomas, lo que permite experimentos de generación en idiomas distintos del inglés (la evaluación KL incluye coreano).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decode trazado, relojes de stock, media de 3 ejecuciones con `tensix-runner` 580d273 sobre TT-NN 0.83.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 7.299 | 70,2 | 40,2 | 37,0 | 58,1 |
| BFP8 (`bfp8-packed/`) | 7.197 | 71,1 | 39,1 | 36,1 | 60,1 |

Fidelidad de cuantización (KL medio frente a BF16 sobre 8.184 posiciones de inglés y coreano):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| BFP4 (`bfp4-packed/`) | Atención y MLP bfloat4_b; resto bf16; tiles Tensix | 3,607 | 0,04765 |
| BFP8 (`bfp8-packed/`) | Atención y MLP bfloat8_b; resto bf16; tiles Tensix | 5,424 | 0,00126 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitectura Blackhole (probado en TT-QuietBox 2, chip p300c).
- Tamaño de checkpoint empaquetado: 3,607 GB (BFP4) y 5,424 GB (BFP8); el repo completo ocupa 7,5 GB.
- VRAM: no disponible (no es un modelo orientado a GPU; los datos de memoria son de la NPU Tensix).
- GPU recomendadas: no disponible; el modelo está cuantizado para Tensix y no se documenta ejecución en GPU.
- Compatibilidad con GPU de consumo: no disponible; para uso en GPU habría que desempaquetar a bf16 y ejecutar con Transformers, sin datos de rendimiento publicados.
- Opciones de despliegue: `tensix-runner` (versión e4361257 o posterior) para ejecución nativa en Tensix; `tensix_bfp.packed unpack` de `tensix-bfp-gptq` para convertir a bf16 y usar con Transformers.
- Latencia y throughput: primer token en 70,2 ms (BFP4) y 71,1 ms (BFP8) con prompt de 512 tokens; decode de 40,2 y 39,1 tok/s respectivamente; decode a profundidad 4096 de 37,0 y 36,1 tok/s.
- Consumo: 58,1 W (BFP4) y 60,1 W (BFP8) en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix (BFP4) | 4B | hasta 32k | Apache 2.0 | Hugging Face, 118 descargas | Cuantizado para Tensix, 3,607 GB, KL 0,04765 |
| Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix (BFP8) | 4B | hasta 32k | Apache 2.0 | Hugging Face | Cuantizado para Tensix, 5,424 GB, KL 0,00126 |
| Qwen/Qwen3-4B-Base | 4B | hasta 32k | Apache 2.0 | Hugging Face | Modelo base original en bf16; no optimizado para Tensix |
| Qwen3-4B (instruct) | 4B | hasta 32k | Apache 2.0 | Hugging Face | Variante instruct con modo thinking; no disponible en este repo |

No se dispone de datos de benchmarks comparativos con otros modelos de 4B en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no está alineado para seguir instrucciones ni para conversación; requiere prompting de continuación o fine-tuning.
- Riesgo de alucinación inherente a un modelo de 4B sin RLHF documentado en esta variante.
- La cuantización BFP4 introduce una divergencia KL de 0,04765 frente a bf16, mayor que la de BFP8 (0,00126); para tareas sensibles a la precisión conviene usar BFP8 o desempaquetar a bf16.
- Los pesos empaquetados solo se cargan con `tensix-runner` e4361257 o posterior; versiones anteriores no son compatibles.
- Los valores empaquetados son idénticos a la rejilla desempaquetada salvo el signo del cero (-0.0 se carga como +0.0).
- La evaluación de fidelidad KL solo cubre inglés y coreano; no hay datos de degradación en otros idiomas de los 119 soportados por el modelo base.
- El repositorio eliminó las carpetas desempaquetadas (`bfp4/`, `bfp8/`) el 2026-12-12; solo quedan las empaquetadas.
- Licencia Apache 2.0 heredada del modelo base; los cambios están listados en `NOTICE`.
- No hay soporte documentado de tool calling, agentes, visión ni audio.
- El rendimiento medido es en un único chip Blackhole p300c con batch 1; no hay datos de escalado multi-chip ni de batch mayor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- README upstream de Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-runner (commit 580d273): https://github.com/XylolabsInc/tensix-runner/tree/580d2730a6b212a8a3a657db86a418c176660030
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
