# ninachaubal/mvm-theta3b-v0.3

## Resumen

`mvm-theta3b-v0.3` es un prototipo de investigación de Model Vending Machine (`mvm`), un sistema que sintetiza pesos de modelos a partir de especificaciones en texto (una línea de prompt o un documento Markdown de hasta 8.192 tokens). Lo publica el usuario `ninachaubal` y se apoya en dos modelos congelados de terceros: el autoencoder de espacio de pesos `weightspacelabs/theta-3B` y el codificador de especificaciones de contexto largo `google/embeddinggemma-2`.

El checkpoint combina un `LapeFlowTransformer` de 9 ejes guiado por evaluación y una cabeza `LatentEvalHead`, con un pipeline híbrido de espacio de pesos más autodestilación local. El resultado son directorios estándar de `transformers` o `peft` (LoRA) cargables sin instalar `mvm`. La etiqueta del repositorio indica la versión histórica `v0.3`, mientras que la model card describe el estado `v0.8.0` del proyecto.

Es relevante como experimento reproducible de "spec-to-weight synthesis" y crecimiento de modelos preservando función (outpainting de anchura y profundidad, `1B → 4B`, `2×` profundidad) sobre una única GPU de escritorio. El autor lo declara explícitamente no apto para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `LapeFlowTransformer` (flow matching / rectified flow sobre espacio latente de pesos) + `LatentEvalHead`; base congelada `weightspacelabs/theta-3B`; codificador de especificaciones `google/embeddinggemma-2` |
| Parámetros totales | No disponible para el checkpoint `mvm`; el trunk congelado de referencia es `theta-3B` (3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens para la especificación de entrada (`embeddinggemma-2`, una pasada nativa) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch; salidas en directorios `transformers` (`AutoModelForCausalLM`, `AutoModelFor*Classification`) y `peft` (LoRA) |

## Arquitectura y entrenamiento

El núcleo es un `LapeFlowTransformer` que modela un flujo rectificado (rectified flow / flow matching) en el espacio latente de pesos definido por el autoencoder congelado `theta-3B`. Un codificador de especificaciones (`embeddinggemma-2`, 8.192 tokens) condiciona el flujo, y una cabeza `LatentEvalHead` implementa el guiado por evaluación en 9 ejes. El sistema se entrenó sobre 80 fine-tunes salvajes de clase 1B perfilados en esos 9 ejes (`MC`, `MBPP`, `HumanEval`, `GSM8K`, `BBH`, `BFCL` de function calling activo/irrelevancia, `google/IFEval` y concisión), abarcando `Llama-3.2-1B` (1,24B), `Gemma-3-1B` (1,00B), `Qwen3-0.6B` (0,60B) y `OLMo-2-1B` (1,48B).

En el rango 1B+, donde `Theta-3B` congelado no puede reconstruir pesos densos completos sin pérdida de fluidez, `mvm` ejecuta un pipeline híbrido: el flujo latente de `Theta-3B` resuelve el enrutado de trunk (`--arch auto`, < 50 ms), el direccionado de capacidades (`--optimize-for`) y la siembra de subespacios especialistas, mientras que 24–90 pasos locales de destilación por contexto con `AdamW` sobre `K=5` rollouts autoverificados (`maj@5`, `ast.parse`, JSON RFC-8259) y anclaje KL compilan esquemas estrictos y hechos de documentación en los pesos. El outpainting de anchura y profundidad usa slices ortogonales disjuntos en `RMSNorm` ($P_1 \perp \dots \perp P_K \subset P_\perp$) con deriva de logits nula en el paso 0, compensación en forma cerrada de la varianza post-sublayer y empalme de bloques híbridos RoPE (`26 + 6k`) o inpainting de bloques RePaint OT.

## Capacidades

- Síntesis de pesos a partir de una línea de prompt o de un Markdown de hasta 8.192 tokens, con salida en formato `transformers` o `peft` (`trust_remote_code=False`).
- Enrutado automático de trunk (`--arch auto`) entre `Llama-3.2-1B`, `Gemma-3-1B`, `Qwen3-0.6B` y `OLMo-2-1B` en menos de 50 ms.
- Direccionado de capacidades por evaluación en 9 ejes (`--optimize-for`) y siembra de subespacios especialistas (`--pure-flow` para síntesis sin pasos de gradiente).
- Outpainting conjunto de anchura y profundidad (`1B → 2B / 3B / 4B`, `2×` profundidad) sin datos externos ni destilación de profesor.
- Absorción recursiva de documentación (`--docs`) mediante autodidáctica atómica y anclaje KL.
- Clasificadores de visión, texto y audio sin solapamiento de roster: `ViT-Base` 224×224 (85,8M), `ModernBERT-Base` con contexto 8.192 (149,6M) y `Whisper-Small` 16 kHz (88,4M), con listas de clases arbitrarias `--labels`.
- Arnés de evaluación en bucle cerrado (`--eval`, `--candidates N`, `--json`) con ranking en `val` y auditoría única en `test` bloqueado.
- Generación universal de LoRA (`--lora`) de rango `r` para LLM de hasta 26,4B–35B en una sola GPU de menos de 36 GiB.

## Casos de uso

- Prototipado rápido de especialistas 1B: a partir de una especificación Markdown de requisitos, `mvm` sintetiza un `AutoModelForCausalLM` con el trunk y los ejes de capacidad elegidos, útil para validar hipótesis de diseño antes de invertir en entrenamiento completo.
- Generación de LoRA para modelos grandes en hardware limitado: `--lora` compila LoRA de rango `r` destilados de la especificación para LLM de 26,4B–35B en una GPU de menos de 36 GiB, evitando el ajuste completo.
- Investigación en crecimiento de modelos: el outpainting `1B → 3B` con `embiggened-gemma` permite estudiar si un modelo ensanchado y profundizado mantiene su rendimiento (`MC Avg` 57,43%–57,75% frente a 57,01% del original) sin datos nuevos.
- Clasificación multimodal con clases arbitrarias: generar clasificadores `ViT-Base`, `ModernBERT-Base` o `Whisper-Small` para etiquetas definidas por el usuario, útil en pruebas de concepto de dominios no vistos.
- Evaluación comparativa de candidatos: el arnés `--eval --candidates N` ordena N síntesis en `val` y audita una sola vez en `test`, adecuado para experimentos reproducibles con separación estricta de conjuntos.
- Absorción de manuales en pesos: `--docs` compila hechos de documentación técnica en el modelo mediante autodidáctica y anclaje KL, aplicable a asistentes de dominio cerrado con conocimiento acotado.

## Benchmarks y rendimiento

Resultados publicados en la model card para el proyecto `v0.8.0` (no específicos del tag `v0.3`):

| Modelo / configuración | MC Avg | BBH | MBPP | GSM8K |
|---|---|---|---|---|
| `Gemma-3-1B-IT` original | 57,01% | 52,00% | no disponible | no disponible |
| `embiggened-gemma` (~3B, 3,02B, 38L, d=1856, 4Q/1KV) | 54,50% (BBH) | 54,50% | 40,67% | 24,00% |
| Rango de rungs expandidos | 57,43%–57,75% (n=5.010) | no disponible | no disponible | no disponible |

Clasificadores sin solapamiento de roster: 57,5%–65,0% de exactitud binaria en dominios no vistos, degradando hacia el azar en `K=4` clases. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM pico estimada: ~8,5 GB para modelos causales de clase 1B sintetizados; menos de 36 GiB para compilar LoRA de hasta 26,4B–35B.
- GPU recomendadas: no disponible de forma explícita; el proyecto se describe como ejecutable en una única GPU de escritorio.
- Cabe en GPU de consumo: sí, según la cifra de ~8,5 GB pico para el caso 1B; modelos concretos no especificados.
- Opciones de despliegue: las salidas son directorios estándar de `transformers` o `peft` (`trust_remote_code=False`, `USE_HUB_KERNELS=0`), cargables sin `mvm`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: enrutado de trunk `--arch auto` en menos de 50 ms; no se publican cifras de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| `ninachaubal/mvm-theta3b` | No disponible (base `theta-3B`) | 8.192 (especificación) | Síntesis de pesos por flujo latente + autodestilación | MIT |
| `weightspacelabs/theta-3B` | 3B | No disponible | Autoencoder de espacio de pesos congelado | No disponible |
| `google/embeddinggemma-2` | No disponible | 8.192 | Codificador de especificaciones | No disponible |

No hay alternativas directamente comparables publicadas en la información disponible: `mvm` no es un LLM de propósito general, sino un generador de pesos.

## Limitaciones y advertencias

- Prototipo experimental de investigación: el autor indica explícitamente que no está pensado para despliegue en producción y que habrá resultados negativos e iteración activa.
- El tag del repositorio es `v0.3`, pero la model card describe `v0.8.0`; la correspondencia exacta entre versiones no está documentada.
- En el rango 1B+ el flujo puro pierde fluidez y requiere pasos de destilación local; `--pure-flow` solo es viable en rangos donde `Theta-3B` reconstruye pesos densos sin degradación.
- Los clasificadores multimodales degradan hacia el azar con `K=4` clases y su exactitud binaria en dominios no vistos es de 57,5%–65,0%.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- Licencia MIT: permite uso comercial, pero el estado experimental del proyecto desaconseja su uso en producción.
- Depende de dos modelos base congelados de terceros cuyas licencias no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/mvm-theta3b-v0.3
- Repositorio de código y CLI: https://github.com/ninachaubal/mvm
- Benchmarks: https://github.com/ninachaubal/mvm/blob/main/BENCHMARKS.md
- Recetas: https://github.com/ninachaubal/mvm/blob/main/RECIPES.md
- Changelog: https://github.com/ninachaubal/mvm/blob/main/CHANGELOG.md
- Colección de checkpoints de demostración `v0.8`: https://huggingface.co/collections/ninachaubal/mvm-v08-demo-checkpoints-6b27363efa481a4771190fd1
- `embiggened-gemma`: https://huggingface.co/ninachaubal/embiggened-gemma
- `Llama-3.2-Slama`: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- `solmo`: https://huggingface.co/ninachaubal/solmo
- `mvm-autolora`: https://huggingface.co/ninachaubal/mvm-autolora
- Modelo base `weightspacelabs/theta-3B`: https://huggingface.co/weightspacelabs/theta-3B
- Codificador `google/embeddinggemma-2`: https://huggingface.co/google/embeddinggemma-2
