# Remek/basal-cortex-1.0-ultra

## Resumen

`basal-cortex-1.0-ultra` es un modelo de 31B parámetros desarrollado por Remek, construido mediante fine-tuning sobre `google/gemma-4-31B-it` (Apache-2.0) y orientado a la toma de decisiones estructuradas tipadas: selección entre hasta 255 opciones (`choice`), decisiones binarias sí/no (`noul`), puntuaciones ordinales (`score`), etiquetado múltiple (`multi`) y decisiones de acción con control de riesgo (`act`). A diferencia de un LLM generativo convencional, no produce tokens de texto: emite directamente una decisión tipada, lo que elimina la latencia y el coste asociados a la generación de cadenas de razonamiento en texto.

Su innovación principal es una arquitectura de transformer recurrente en profundidad (*looped transformer*): los 60 capas físicas se organizan en un bloque de entrada de 15 capas, un núcleo recurrente compartido de 30 capas y un bloque de lectura final de 15 capas, con un bucle adaptativo que permite ejecutar hasta 90 capas efectivas cuando la pregunta lo requiere. Está pensado para escenarios de alta criticidad en inglés y polaco, y su relevancia actual radica en que propone un paradigma alternativo al CoT textual para sistemas de decisión en producción, con control de conformal prediction para acotar el riesgo de las decisiones emitidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer recurrente en profundidad (Entry 15 + Core 30×T + Readout 15 capas) sobre `gemma4_text` |
| Parametros totales | 31B (alcance del recuento sin verificar; no se infiere tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 16-bit (BF16); edición Edge en FP8 (`--mode fp8`); edición Compact en 4.5-bpw (`Had.16.3 + A_16`) |
| Idiomas soportados | Inglés (en) y polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `basal`; partes multimodales del modelo base omitidas del checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y reorganiza sus 60 capas físicas en tres bloques: un Entry Block de 15 capas, un Shared Recurrent Core de 30 capas que puede ejecutarse hasta T veces, y un Final Readout Block de 15 capas. Con T=2 se alcanzan 90 capas efectivas. El bucle es adaptativo por defecto (T=2, umbral τ=0.88): las preguntas con alta confianza salen tras la primera pasada y solo las consultas multi-hop difíciles realizan una segunda pasada por el núcleo. El modelo emite decisiones tipadas (`choice`, `noul`, `score`, `multi`, `act`) sin generar tokens de texto, y soporta conformal prediction para control del riesgo en las decisiones de acción.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que las partes multimodales no utilizadas del modelo base se omiten de los ficheros del checkpoint sin cambio en las probabilidades de respuesta. El modelo requiere exclusivamente `basal-engine >= 3.0.5` sobre GPU NVIDIA (`--mode fast` o `--mode fp8`); versiones anteriores del motor (<= 3.0.3) no pueden ejecutar los controladores recurrentes.

## Capacidades

- Toma de decisiones estructuradas tipadas: `choice` con hasta 255 opciones, `noul` (sí/no), `score` (ordinal), `multi` (multietiqueta) y `act` (acción con control de riesgo).
- Razonamiento multi-hop mediante el bucle recurrente adaptativo (hasta 90 capas efectivas con T=2).
- Control de riesgo en decisiones mediante conformal prediction.
- Modo de decisión sin generación de tokens de texto (cero tokens generados).
- Capacidad de razonamiento adicional mediante `LoopCD` (opcional en inferencia).
- Multilingüe limitado a inglés y polaco.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni etiquetas think.

## Casos de uso

- **Enrutamiento de tickets de soporte**: el modelo puede clasificar cada ticket entre hasta 255 categorías (`choice`) en una sola decisión tipada, sin generar texto, lo que reduce la latencia frente a un LLM generativo que deba emitir la etiqueta como texto.
- **Sistemas de aprobación con control de riesgo**: con la decisión `act` y conformal prediction, el modelo puede emitir decisiones de aprobar/rechazar/revisar con una cota de riesgo configurable, adecuado para flujos de compliance o scoring crediticio donde se requiere garantía estadística sobre la tasa de error.
- **Moderación de contenido binaria**: la decisión `noul` permite clasificar contenido como permitido o no permitido en inglés y polaco, con la opción de forzar una segunda pasada del núcleo recurrente en casos ambiguos.
- **Evaluación ordinal de calidad**: la decisión `score` sirve para puntuar respuestas, documentos o productos en una escala ordinal, por ejemplo en pipelines de evaluación automática de outputs de otros modelos.
- **Etiquetado multietiqueta de documentos**: la decisión `multi` permite asignar varias etiquetas simultáneas a un texto (temas, riesgos, entidades regulatorias) en una única pasada de inferencia.
- **Triaje clínico o legal preliminar**: en escenarios de alta criticidad donde se necesita una decisión estructurada y auditable (no texto libre), el modelo puede clasificar casos en categorías de urgencia o tipo de procedimiento con el bucle adaptativo activado para los casos difíciles.
- **Despliegue en GPU de 24 GB**: la edición Compact (`ultra-compact`, 4.5-bpw) permite ejecutar el modelo de 31B en una única GPU de 24 GB con 20,56 GiB de VRAM lista y 87,02% de precisión Enterprise, adecuado para entornos con hardware limitado.

## Benchmarks y rendimiento

Los resultados publicados en la model card son mediciones reales del motor (`/v1/systemone`):

| Modelo | Modo | Enterprise Decisions (6.000 tareas) | Enterprise Core Track | 21-Benchmark General Suite | VRAM GPU lista |
|---|---|---|---|---|---|
| `basal-cortex-1.0-max` (12B denso) | Adaptive Loop (por defecto) | 78,73% | 84,25% | 71,63% | 34,4 GiB |
| `basal-cortex-1.0-edge` (12B Edge) | Edge Adaptive Loop (`--mode fp8`) | 78,59% | 84,07% | 71,32% | 13,3 GiB |
| `basal-cortex-1.0-expert` (26B MoE, 3,8B act) | Adaptive Loop (por defecto) | 81,66% | 85,15% | 73,97% | 48,8 GiB |
| `basal-cortex-1.0-expert-edge` (26B MoE Edge) | Edge Adaptive (`--mode fp8`, 24,4 dec/s) | 81,27% | 84,85% | 73,76% | 35,1 GiB |
| `Remek/basal-omni-1.0-ultra` (anterior 31B) | Single-Pass (T=1) | 84,70% | 88,07% | 76,17% | ~68 GiB |
| **`basal-cortex-1.0-ultra` (31B denso)** | Base Mode (T=1) | **87,83%** (+3,13 vs 1.0) | 91,10% | **76,84%** (+0,67 vs 1.0) | 72,8 GiB |
| **`basal-cortex-1.0-ultra` (31B denso)** | **Adaptive Loop (por defecto)** | **88,02%** (+3,32 vs 1.0) | **91,42%** | **77,13%** (+0,96 vs 1.0) | 84,9 GiB |
| **`basal-cortex-1.0-ultra` (31B denso)** | Adaptive Loop + `LoopCD` (opcional) | 87,96% | 91,37% | **77,28%** | 84,9 GiB |
| `basal-cortex-1.0-ultra-edge` (31B Edge) | Edge (`--mode fp8`) | 88,13% | no disponible | no disponible | 31,17 GiB |
| `basal-cortex-1.0-ultra-compact` (31B Compact) | 4.5-bpw (`--mode fast`) | 87,02% | 90,36% | no disponible | 20,56 GiB |

Rendimiento en Base Mode (T=1): 6,8 decisiones/segundo y 72,8 GiB de VRAM en BF16. El bucle adaptativo sale tras la primera pasada en aproximadamente el 89,8% de las preguntas de los benchmarks de desarrollo. La edición Edge reduce la VRAM lista un 63% (de 84,87 GiB a 31,17 GiB) manteniendo 88,13% de precisión Enterprise a 4,4 decisiones/segundo. La edición Compact entrega 87,02% Enterprise (90,36% Core Track) a 6,9 decisiones/segundo en 20,56 GiB de VRAM lista.

## Requisitos de hardware

- **VRAM estimada (BF16, T=1)**: 72,8 GiB de VRAM lista en GPU.
- **VRAM estimada (BF16, Adaptive Loop por defecto)**: 84,9 GiB de VRAM lista en GPU.
- **VRAM estimada (Edge, `--mode fp8`)**: 31,17 GiB de VRAM lista.
- **VRAM estimada (Compact, 4.5-bpw)**: 20,56 GiB de VRAM lista; descarga de 19,6 GB.
- **GPU recomendadas**: GPU NVIDIA de 80 GB (A100 80GB, H100) para las versiones BF16; GPU de 32-40 GB (A100 40GB, L40S) para la edición Edge; GPU de 24 GB (RTX 4090, RTX 3090, L4) para la edición Compact.
- **¿Cabe en consumer GPU?**: Sí, mediante la edición `ultra-compact` en una GPU de 24 GB; las versiones BF16 no caben en consumer GPU.
- **Opciones de despliegue**: exclusivamente mediante `basal-engine >= 3.0.5` sobre GPU NVIDIA (`--mode fast` o `--mode fp8`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 6,8 decisiones/segundo en Base Mode (T=1); 6,9 decisiones/segundo en Compact; 4,4 decisiones/segundo en Edge; 24,4 decisiones/segundo en la edición `expert-edge` (26B MoE).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Enterprise Decisions | 21-Benchmark General Suite | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `basal-cortex-1.0-ultra` | 31B denso | Looped transformer recurrente | 88,02% (adaptativo) | 77,13% | Apache-2.0 | Hugging Face (`Remek/basal-cortex-1.0-ultra`) |
| `basal-cortex-1.0-ultra-edge` | 31B denso | Looped transformer recurrente, FP8 | 88,13% | no disponible | Apache-2.0 | Hugging Face (`Remek/basal-cortex-1.0-ultra-edge`) |
| `basal-cortex-1.0-ultra-compact` | 31B denso | Looped transformer recurrente, 4.5-bpw | 87,02% | no disponible | Apache-2.0 | Hugging Face (`Remek/basal-cortex-1.0-ultra-compact`) |
| `basal-cortex-1.0-expert` | 26B MoE (3,8B activos) | Looped transformer recurrente MoE | 81,66% | 73,97% | Apache-2.0 | Hugging Face (`Remek/basal-cortex-1.0-expert`) |
| `Remek/basal-omni-1.0-ultra` | 31B | Single-Pass (T=1), generación de texto | 84,70% | 76,17% | no disponible | Hugging Face (`Remek/basal-omni-1.0-ultra`) |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- **Idiomas**: solo soporta inglés y polaco; no se documenta cobertura de castellano ni de otros idiomas.
- **Dependencia del motor**: requiere exclusivamente `basal-engine >= 3.0.5` sobre GPU NVIDIA; no es ejecutable con motores estándar (vLLM, llama.cpp, Ollama, TGI) ni en versiones anteriores del motor (<= 3.0.3).
- **Tipo de salida**: no genera texto libre; solo emite decisiones tipadas. No es adecuado para tareas de generación, resumen, traducción o conversación abierta.
- **Longitud de contexto**: no disponible en la información proporcionada; no se puede evaluar su idoneidad para entradas largas.
- **Sesgos y alucinación**: no se documentan sesgos conocidos ni tasas de alucinación, pero al ser un modelo de clasificación de decisiones, el riesgo se traslada a errores de clasificación; el uso de conformal prediction en `act` mitiga parcialmente este riesgo solo en ese tipo de decisión.
- **Licencia**: Apache-2.0, permisiva para uso comercial, pero el modelo base es `google/gemma-4-31B-it` (Apache-2.0 según la model card); conviene verificar las condiciones del modelo base antes de producción.
- **Recuento de parámetros sin verificar**: la propia ficha advierte que el alcance del recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- **Hardware**: las versiones BF16 requieren 72,8-84,9 GiB de VRAM lista, lo que limita el despliegue a GPU de 80 GB; solo las ediciones Edge y Compact son viables en GPU de 24-40 GB.
- **Madurez**: el modelo tiene 29 descargas y 2 likes en Hugging Face, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Edición Edge: https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
- Edición Compact: https://huggingface.co/Remek/basal-cortex-1.0-ultra-compact
- Modelo hermano 12B: https://huggingface.co/Remek/basal-cortex-1.0-max
- Modelo hermano 26B MoE: https://huggingface.co/Remek/basal-cortex-1.0-expert
- Modelo anterior 31B: https://huggingface.co/Remek/basal-omni-1.0-ultra
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
