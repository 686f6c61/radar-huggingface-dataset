# Remek/basal-cortex-1.0-expert

## Resumen

`basal-cortex-1.0-expert` es un modelo de decisión estructurada desarrollado por Remek, construido sobre `google/gemma-4-26B-A4B-it`. Se trata de un Mixture-of-Experts (MoE) disperso de 26B parámetros totales con 3,8B activos por token, diseñado no para generar texto libre sino para emitir decisiones tipadas sin generación de tokens: selección entre hasta 255 opciones (`choice`), binarias (`noul`), ordinales (`score`), multietiqueta (`multi`) y acciones con control de riesgo (`act`). Soporta inglés y polaco.

Su relevancia radica en la arquitectura: un transformer recurrente en profundidad con un esquema de capas `6 + 18×T + 6`, donde las capas MoE centrales pueden ejecutarse en bucle (adaptive loop) hasta que la confianza de la decisión supera un umbral. Esto permite obtener conocimiento de un modelo de 26B a velocidad de uno de 3,8B activos por token, con un modo base de un solo pase y un modo adaptativo por defecto que sale tras el primer pase en el ~77,5% de las preguntas.

El modelo está pensado para pipelines de decisión deterministas y con control de riesgo (conformal prediction), no para generación abierta. Requiere exclusivamente `basal-engine >= 3.0.5` sobre GPUs NVIDIA y no funciona con runtimes estándar como vLLM, llama.cpp u Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en profundidad (looped transformer) con Mixture-of-Experts disperso; esquema de capas `6 + 18×T + 6` |
| Parámetros totales | 26B (25,2B en las capas MoE) |
| Parámetros activos | 3,8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 16-bit (checkpoint principal); ediciones Edge en FP8 (`--mode fp8`); edición Compact en grouped-INT4 a 4,5 bpp |
| Idiomas soportados | Inglés (en), polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it` y reorganiza su cómputo en un bloque inicial de 6 capas, un núcleo MoE de 18 capas que puede ejecutarse de forma recurrente (T pases) y un bloque final de 6 capas. En modo Base (`T=1`) se ejecuta un único pase de 30 capas; en modo Adaptive Loop (`T=2` por defecto, umbral `τ = 0,88`) las preguntas con alta confianza salen tras el primer pase y las difíciles recorren el núcleo MoE una segunda vez antes del bloque final. La variante `LoopCD` es una opción adicional de control de decisión.

El modelo se presenta como un "Recurrent Typed-Decision Model" orientado a clasificación y decisión estructurada, con soporte de predicción conformal para control de riesgo. Los pesos omít en las partes multimodales no utilizadas del modelo base sin alterar las probabilidades de respuesta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Decisión estructurada sin generación de tokens: `choice` (hasta 255 opciones), `noul` (sí/no), `score` (ordinal), `multi` (multietiqueta) y `act` (acción con control de riesgo).
- Clasificación de texto y decisión tipada en inglés y polaco.
- Razonamiento de múltiples pasos mediante el bucle adaptativo del núcleo MoE, activado solo cuando la confianza es baja.
- Control de riesgo mediante predicción conformal (conformal prediction).
- No es un modelo de generación abierta de texto, código ni matemáticas; su pipeline declarado es `text-classification`.
- No se documentan capacidades de tool calling, agentes autónomos, visión ni audio en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada solicitud en una de hasta 255 categorías con una sola llamada y sin generar texto, lo que reduce coste y latencia frente a un LLM generativo.
- Moderación de contenido binaria: usando la decisión `noul` con umbrales de confianza calibrados por predicción conformal, se puede filtrar contenido en inglés y polaco con una tasa de falsos positivos controlada.
- Scoring ordinal en evaluación de riesgo: la salida `score` permite asignar niveles ordenados (por ejemplo, riesgo de fraude o prioridad de incidencia) sin necesidad de post-procesar texto libre.
- Etiquetado multietiqueta de documentos: la decisión `multi` permite asignar varias etiquetas simultáneas a un mismo texto en pipelines de clasificación documental.
- Sistemas de decisión con garantías estadísticas: la decisión `act` con control de riesgo y predicción conformal es adecuada para entornos donde una acción errónea tiene coste alto y se requiere una cota de error.
- Clasificación en tiempo real en producción: con 18,8 decisiones/s en modo adaptativo y 25,3 decisiones/s en modo base, el modelo sirve cargas de clasificación de alta frecuencia donde un modelo generativo sería demasiado lento.
- Procesamiento en GPU de 24 GB: la edición Compact (grouped-INT4, 4,5 bpp) ocupa 13,68 GiB tras la carga y 15,43 GiB de pico, lo que permite desplegar el modelo en GPUs de consumo o de gama media.

## Benchmarks y rendimiento

| Modelo | Modo | Enterprise Decisions (6.000 tareas) | Enterprise Core Track | 21-Benchmark General Suite | VRAM lista en GPU |
|---|---|---|---|---|---|
| `basal-omni-2.0-max` (12B, anterior) | Single-Pass (T=1) | 77,49% | 83,91% | 71,78% | ~28 GiB |
| `basal-cortex-1.0-max` (12B denso) | Adaptive Loop | 78,73% | 84,25% | 71,63% | 34,4 GiB |
| `basal-cortex-1.0-edge` (12B Edge) | Edge Adaptive Loop (fp8) | 78,59% | 84,07% | 71,32% | 13,3 GiB |
| `basal-cortex-1.0-expert` (26B MoE) | Base Mode (T=1) | 81,28% | 85,10% | 73,61% | 48,8 GiB |
| `basal-cortex-1.0-expert` (26B MoE) | Adaptive Loop (por defecto) | 81,66% | 85,15% | 73,97% | 48,8 GiB |
| `basal-cortex-1.0-expert` (26B MoE) | Adaptive Loop + LoopCD | 81,65% | 85,17% | 73,80% | 48,8 GiB |
| `basal-cortex-1.0-expert-edge` (26B MoE Edge) | Edge Adaptive (fp8, 24,4 dec/s) | 81,27% | 84,85% | 73,76% | 35,1 GiB |
| `basal-cortex-1.0-expert-compact` (26B MoE Compact) | 4,5-bpw Compact MoE | no disponible en la tabla | no disponible en la tabla | no disponible en la tabla | 13,68 GiB |

Datos adicionales de rendimiento:

- Modo Adaptive Loop: 18,8 decisiones/s; modo Base: 25,3 decisiones/s; edición Edge: 24,4 decisiones/s con latencia p50 de 347,5 ms.
- La edición Compact reporta 2,17× el throughput del Expert en 400 peticiones, 93,48% de coincidencia exacta media en 3 conjuntos de desarrollo y 1,87 pp de ECE.
- La edición Edge reduce el VRAM de arranque un 28% (48,80 GiB a 35,13 GiB) y aumenta el throughput del Adaptive Loop un 29,8%.

## Requisitos de hardware

- VRAM de referencia del checkpoint 16-bit: 48,8 GiB en GPU lista (modo fast o fp8).
- Edición Edge (FP8): 35,1 GiB de VRAM lista.
- Edición Compact (grouped-INT4, 4,5 bpp): 13,68 GiB tras la carga, 15,43 GiB de pico bajo un límite de asignador de 16 GiB.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por los requisitos de VRAM, el checkpoint principal requiere GPUs de gama alta tipo A100/H100 de 80 GB o equivalentes, la edición Edge encaja en GPUs de 40-48 GB y la Compact en GPUs de 16-24 GB.
- No cabe en GPUs de consumo de 8-12 GB en ninguna de las ediciones documentadas.
- Despliegue: exclusivamente mediante `basal-engine >= 3.0.5` sobre NVIDIA GPUs, en modo `--mode fast` o `--mode fp8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 18,8 decisiones/s (Adaptive Loop), 25,3 decisiones/s (Base), 24,4 decisiones/s (Edge, p50 347,5 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Enterprise Decisions | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `basal-cortex-1.0-expert` | 26B MoE | 3,8B | no disponible | 81,66% | Apache-2.0 | Hugging Face (Remek) |
| `basal-cortex-1.0-max` | 12B denso | 12B | no disponible | 78,73% | Apache-2.0 | Hugging Face (Remek) |
| `basal-omni-2.0-max` | 12B | no disponible | no disponible | 77,49% | Apache-2.0 | Hugging Face (Remek) |
| `basal-cortex-1.0-ultra` | 31B denso | 31B | no disponible | 88,02% | Apache-2.0 | Hugging Face (Remek) |

No se dispone de comparativas con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo emite decisiones tipadas. No es adecuado para tareas de generación, resumen, traducción ni conversación abierta.
- Soporta únicamente inglés y polaco; no hay datos sobre otros idiomas.
- Dependencia estricta de `basal-engine >= 3.0.5` sobre GPUs NVIDIA; no es portable a otros runtimes de inferencia.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con entradas largas.
- El recuento de parámetros está marcado como no verificado en los metadatos de Hugging Face.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de clasificación, el riesgo se traslada a errores de etiqueta, mitigables parcialmente con predicción conformal.
- No se documentan sesgos conocidos ni restricciones adicionales de la licencia Apache-2.0 para uso comercial.
- El modelo tiene 21 descargas y 1 like en Hugging Face, lo que indica una adopción muy limitada y poca validación externa.
- Los benchmarks son mediciones del propio motor del autor (`/v1/systemone`), no evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-expert
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Edición Edge: https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
- Edición Compact: https://huggingface.co/Remek/basal-cortex-1.0-expert-compact
- Modelo anterior: https://huggingface.co/Remek/basal-omni-2.0-max
- Familia basal-cortex: https://huggingface.co/Remek/basal-cortex-1.0-max, https://huggingface.co/Remek/basal-cortex-1.0-ultra, https://huggingface.co/Remek/basal-cortex-1.0-edge, https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge, https://huggingface.co/Remek/basal-cortex-1.0-ultra-compact, https://huggingface.co/Remek/basal-cortex-1.0-max-compact
