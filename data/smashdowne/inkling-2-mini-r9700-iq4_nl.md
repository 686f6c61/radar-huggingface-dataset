# Smashdowne/Inkling-2-Mini-R9700-IQ4_NL

## Resumen

Inkling-2-Mini-R9700-IQ4_NL es una cuantización GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario Smashdowne y optimizada específicamente para la GPU AMD Radeon AI PRO R9700 (arquitectura RDNA4, `gfx1201`, 32 GiB de VRAM). El artefacto principal emplea cuantización `IQ4_NL` para las capas MoE (con imatrix) y `Q8_0` para atención, capas de bucle y embeddings, alcanzando 4,71 bits por peso y un tamaño de 14,30 GiB. Incluye además una variante "Uncensored" del mismo tamaño y un drafter de decodificación especulativa tipo Leviathan (`DSpark`) en `Q4_K` de apenas 195 MiB.

El modelo base cuenta con 26.070.385.152 parámetros totales y una arquitectura con componentes MoE y capas de bucle (`inkling2_loop`), además de un módulo `dspark` para decodificación especulativa. La receta de cuantización, los kernels ROCm personalizados y los scripts de un clic se distribuyen en un repositorio GitHub bajo licencia MIT, mientras que los pesos derivados se publican bajo Apache 2.0.

La relevancia de esta ficha reside en que es una de las pocas publicaciones que documenta de forma verificable el rendimiento de un modelo de ~26B en hardware AMD consumer/workstation con ROCm, incluyendo cifras de throughput medidas (hasta 147,88 tok/s de mediana en contexto de 256K) y estabilidad multiagente (8/8 agentes concurrentes sin OOM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE y capas de bucle (`inkling2_loop`); drafter especulativo `dspark` |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (probado con recuperación de aguja en 192.047 tokens) |
| Tipos de cuantizacion | `IQ4_NL` (MoE, 4,71 bpw), `Q8_0` (atención, bucle, embeddings), `Q4_K` (cabeza y drafter DSpark) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); MIT (receta, kernels y scripts) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura híbrida que combina capas de mezcla de expertos (MoE) con capas de bucle recurrentes, identificadas en los tags como `inkling2_loop`. La cuantización distribuida en este repositorio respeta esa estructura: las capas MoE se cuantizan a `IQ4_NL` con una imatrix de calibración de 24 fragmentos × 512 tokens, mientras que atención, capas de bucle y embeddings se mantienen en `Q8_0` para preservar calidad, y la cabeza de salida se reduce a `Q4_K`. La divergencia medida frente a `Q8_0` es de KLD 0,0135, un valor bajo que indica pérdida de calidad limitada.

El artefacto `DSpark` es un drafter de decodificación especulativa "lossless" según el autor, compuesto por 29 tensores `Q4_K` más un `markov.w1` en `Q8_0`, con arquitectura declarada `dspark`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base, ya que la model card no los detalla.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de contexto largo verificado hasta 192.047 tokens en pruebas de recuperación de aguja.
- Generación y edición de código: la model card reporta picos de 199,9 tok/s en ediciones de código y 166,43 tok/s en prompts de código.
- Tool calling / function calling: se reportan 224,6 tok/s en llamadas a herramientas.
- Razonamiento multiagente: estabilidad verificada con 8 agentes concurrentes en un enjambre, sin OOM.
- Decodificación especulativa integrada mediante el drafter DSpark, que acelera la generación.
- Variante "Uncensored" con las mismas especificaciones técnicas para casos que requieran menor rechazo de contenido.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en producción: el modelo soporta tool calling y edición de código con throughput medido de hasta 199,9 tok/s en la R9700, lo que permite integrarlo en pipelines de CI/CD o asistentes de IDE con latencia interactiva.
- Atención al cliente automatizada: con 256K de contexto puede mantener conversaciones multi-turno largas y recuperar información de historiales extensos (probado con aguja en 192K tokens) sin perder el hilo.
- Procesamiento de documentos extensos: la ventana de 256K permite resumir o extraer información de contratos, informes o bases de código completas en una sola pasada, con prefill medido de 3.306 tok/s.
- Orquestación multiagente: la estabilidad con 8 agentes concurrentes sin OOM lo hace adecuado para sistemas de enjambre donde varios agentes comparten la misma GPU R9700.
- Despliegue en hardware AMD con ROCm: es una de las pocas opciones documentadas para RDNA4 (`gfx1201`), útil en entornos que no pueden usar CUDA.
- Generación de contenido sin restricciones: la variante Uncensored cubre casos de escritura creativa o investigación donde el modelo alineado rechazaría contenido.
- Inferencia de bajo coste en workstation: con 14,30 GiB de pesos y 22,53 GiB de VRAM en modo compacto, cabe en una única GPU de 32 GiB sin necesidad de clúster.

## Benchmarks y rendimiento

Rendimiento medido en AMD Radeon AI PRO R9700 (`gfx1201`), cliente de escritorio SSE, `temp=0.6`, panel de 6 prompts de código y prosa:

| Escenario | Mediana (tok/s) | Pico (tok/s) | VRAM |
|---|---|---|---|
| Compacto 256K (`q4rot` KV + `F16` SWA) | 147,88 | 166,43 | 22,53 GiB |
| Lossless 256K (`F16` KV), Uncensored | 140,91 | 172,16 | 28,17 GiB |
| Lossless 256K (`F16` KV), Aligned | 133,72 | 172,16 | 28,17 GiB |
| Código (compacto) | 162,04 | — | — |
| Prosa (compacto) | 135,63 | — | — |
| Edición de código (lossless) | 199,9 | — | — |
| Tool calls (lossless) | 224,6 | — | — |
| Recuperación de aguja 192.047 tokens | 72,3 (decode) | 3.306 (prefill) | — |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,53 GiB en modo compacto (KV `q4rot` global + `F16` SWA) y 28,17 GiB en modo lossless (`F16` KV en todas las capas).
- GPU objetivo: AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`, 32 GiB). Es el hardware para el que se compilaron los kernels personalizados.
- Cabe en GPU consumer de 32 GiB; no se documenta funcionamiento en GPUs de 24 GiB o menos con contexto completo.
- Opciones de despliegue: llama.cpp / GGUF con kernels ROCm personalizados; el repositorio GitHub incluye scripts de un clic y receta de build para Windows ROCm 10 y Linux ROCm.
- Throughput: 133–148 tok/s de mediana en generación, 15,92–16,54 ms por paso (94–97% del techo de ancho de banda de 571,76 GB/s), 3.306 tok/s de prefill en contexto largo.
- Multiagente: 8 agentes concurrentes estables, 0 OOM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Inkling-2-Mini-R9700-IQ4_NL | 26,07B | 256K | `IQ4_NL` + `Q8_0` (4,71 bpw) | Apache 2.0 | AMD R9700 (RDNA4) |
| Inkling-2-Mini (base) | 26,07B | 256K | safetensors (precisión original) | Apache 2.0 | no disponible |
| Alternativas GGUF de ~26B para CUDA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos frente a otros modelos de la misma categoría, por lo que no es posible establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- El rendimiento reportado está medido exclusivamente en AMD R9700 con kernels ROCm personalizados; en otras GPUs o backends los números pueden diferir sustancialmente.
- No se documentan sesgos conocidos, composición del dataset ni idiomas soportados del modelo base.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no se aportan evaluaciones de fidelidad factual.
- La variante "Uncensored" puede generar contenido no filtrado; requiere revisión y políticas de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero los kernels y scripts del repositorio GitHub están bajo MIT y deben atribuirse por separado.
- La integridad de los archivos debe verificarse con `SHA256SUMS.txt` del repositorio GitHub; no se garantiza la reproducibilidad sin esa comprobación.
- El modo lossless consume 28,17 GiB de VRAM, dejando poco margen en una GPU de 32 GiB para otros procesos.
- No hay información sobre latencia en GPUs no AMD ni sobre compatibilidad con vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Smashdowne/Inkling-2-Mini-R9700-IQ4_NL
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub (receta, kernels y scripts, MIT): https://github.com/edsmashd/inkling-2-mini-r9700-optimized
