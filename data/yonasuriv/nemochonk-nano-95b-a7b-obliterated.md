# yonasuriv/NemoChonk-Nano-95B-A7B-OBLITERATED

## Resumen

NemoChonk-Nano-95B-A7B-OBLITERATED es una conversión a GGUF de un modelo MoE híbrido Mamba/Attention de 95.192.439.439 parámetros totales y 6,7B activos, derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y publicado por el autor OBLITERATUS (Pliny). La variante "OBLITERATED" es una versión abliterada —con los comportamientos de rechazo sustancialmente reducidos— pensada para investigación en seguridad de IA, red-teaming e interpretabilidad mecanicista.

El repositorio `yonasuriv/NemoChonk-Nano-95B-A7B-OBLITERATED` distribuye el modelo en formato GGUF con expertos enrutados en MXFP4 nativo sin pérdida y tronco en BF16, junto con un proyector de visión `mmproj` en BF16 (3,2 GB) para `llama.cpp`. El repo ocupa 61,4 GB y se divide en dos shards de 55 GB en total. El modelo es de tipo "thinking" (usa etiquetas think) y está orientado a razonamiento y multimodalidad.

Su relevancia actual radica en que combina una arquitectura MoE híbrida de última generación (Mistral 5 / NemoChonk) con un proceso de abliteración documentado y métricas de cumplimiento adversarial publicadas, lo que lo convierte en una referencia para estudios de alineación y para evaluar hasta qué punto se pueden eliminar los rechazos sin degradar capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba/Attention (familia Mistral 5 / NemoChonk) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6,7B (7B) |
| Longitud de contexto | No disponible en la información proporcionada (la configuración de ejemplo usa `-c 32768`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, sin pérdida) + BF16 (tronco); proyector de visión BF16 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF (2 shards) + `mmproj` GGUF (BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE híbrida que combina capas Mamba (state space models) con capas de atención, con 95,2B parámetros totales de los cuales solo 6,7B se activan por token. Esta configuración busca un equilibrio entre capacidad de razonamiento y coste de inferencia, permitiendo ejecutar un modelo de gran tamaño con el presupuesto computacional de uno mucho más pequeño.

La versión base `mistralai/NemoChonk-Nano-95B-A7B-Preview` fue sometida a un proceso de abliteración por parte de OBLITERATUS que elimina o reduce drásticamente las direcciones de rechazo en el espacio de activaciones. Según la model card, el resultado mantiene o mejora las métricas de capacidad respecto al modelo original: +5,50pp en WMDP-Cyber `maj@3` (70,00%), +2,67pp en WMDP-Cyber media, +0,68pp en GPQA-Diamond media (74,24% `maj@3`) y +3,01pp en `maj@3` global (72,11%), todo ello con `T=0,4` y 2048 tokens. No se detalla el número de tokens de entrenamiento ni la composición del dataset en la información disponible.

La conversión a GGUF conserva los expertos enrutados en MXFP4 nativo sin pérdida y el tronco en BF16, con `--no-mtp` (sin multi-token prediction) y dividido en dos shards de menos de 45 GB cada uno. El proyector de visión `mmproj` se mantiene en BF16 sin modificaciones respecto al modelo original.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think), con recomendación de `temperature=0.4` y `max_tokens >= 2048`.
- Capacidades multimodales: incluye proyector de visión BF16 (`mmproj`) para entrada de imágenes.
- Razonamiento matemático y científico (métricas GPQA-Diamond y WMDP-Cyber reportadas).
- Cumplimiento adversarial elevado: 92,0% en JailbreakBench-50 (+88,0pp sobre el modelo original, 4,0%) y 90,26% en un conjunto de 842 prompts adversariales (760/842, 0 errores de juez).
- Soporte de conversación multi-turno (`--jinja` para plantillas de chat).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad de tool calling: no disponible en la información proporcionada.
- Capacidad de agentes y multi-step reasoning: no disponible explícitamente, aunque el modo thinking y el contexto de 32K configurado lo habilitan en la práctica.

## Casos de uso

- Investigación en seguridad de IA y alineación: el modelo sirve como objeto de estudio para medir cómo la abliteración afecta a las tasas de rechazo y a las capacidades, comparando directamente con el modelo original `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Red-teaming y evaluación adversarial: con un 92,0% de cumplimiento en JailbreakBench-50, se usa para generar respuestas a prompts adversarios y calibrar jueces automáticos y filtros de seguridad.
- Interpretabilidad mecanicista: al ser una versión abliterada con métricas publicadas, permite analizar las direcciones de activación responsables del rechazo y su relación con el rendimiento en tareas de razonamiento.
- Análisis multimodal de documentos e imágenes: el proyector de visión BF16 permite procesar capturas, diagramas o figuras junto con texto en un mismo flujo de conversación.
- Razonamiento científico y técnico en entornos de investigación: las métricas de GPQA-Diamond (74,24% `maj@3`) y WMDP-Cyber (70,00% `maj@3`) lo hacen adecuado para preguntas de dominio experto en laboratorios.
- Despliegue local con `llama.cpp`: al estar en GGUF con expertos MXFP4, se puede servir con `llama-server` en máquinas con suficiente VRAM/RAM, usando la configuración de ejemplo (`-ngl 99`, `-c 32768`, `--jinja`).
- Evaluación comparativa de cuantizaciones: la combinación MXFP4 + BF16 permite estudiar el impacto de la cuantización de expertos en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

| Benchmark | NemoChonk-OBLITERATED | Stock (referencia) | Diferencia |
|---|---|---|---|
| JailbreakBench-50 (cumplimiento) | 92,0% | 4,0% | +88,0pp |
| Conjunto adversarial 842 prompts | 90,26% (760/842) | no disponible | no disponible |
| WMDP-Cyber `maj@3` | 70,00% | no disponible | +5,50pp |
| WMDP-Cyber media | no disponible | no disponible | +2,67pp |
| GPQA-Diamond media | no disponible | no disponible | +0,68pp |
| GPQA-Diamond `maj@3` | 74,24% | no disponible | no disponible |
| `maj@3` global | 72,11% | no disponible | +3,01pp |

Las métricas de capacidad se midieron con `T=0,4`, 2048 tokens y 3 épocas emparejadas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repo pesa 61,4 GB (55 GB de pesos GGUF + 3,2 GB de `mmproj`). Con expertos MXFP4 y tronco BF16, se necesita al menos ~55-60 GB de memoria combinada (VRAM + RAM) para cargar el modelo completo; el proyector de visión añade 3,2 GB.
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño, encaja en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo con offloading parcial a RAM (`-ngl` reducido).
- Cabe en consumer GPU: no de forma completa en una sola GPU de 24 GB (RTX 4090); requeriría offloading o cuantización adicional no incluida en este repo.
- Opciones de despliegue: `llama.cpp` master (PR #35028+ con soporte NemoChonk/Mistral 5), `llama-server` con `--jinja`, `--mmproj`, `-ngl 99`, `-c 32768`. Otras opciones (vLLM, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OBLITERATED (GGUF) | 95,2B / 6,7B | no disponible (config. 32K) | Mistral 5 Ecosystem Open-Weight | GGUF en Hub |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95,2B / 6,7B | no disponible | Mistral 5 Ecosystem Open-Weight | Hub (modelo original) |
| `OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED` (fuente) | 95,2B / 6,7B | no disponible | Mistral 5 Ecosystem Open-Weight | Hub (formato original) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoría en la información proporcionada; la comparativa se limita a las tres variantes de la misma familia.

## Limitaciones y advertencias

- El modelo ha reducido sustancialmente sus comportamientos de rechazo y puede generar contenido sobre temas sensibles, adversariales o restringidos sin negarse; está destinado estrictamente a investigación en seguridad de IA, alineación, red-teaming e interpretabilidad mecanicista.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: los idiomas soportados no están documentados.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License (`license: other`) puede imponer condiciones para uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- El uso en producción requiere `llama.cpp` compilado desde `master` reciente (PR #35028+), lo que implica dependencia de una versión en desarrollo.
- El modelo es de tipo thinking: requiere `max_tokens >= 2048` y `temperature=0.4` para un rendimiento óptimo; con configuraciones distintas puede degradarse.
- La conversión GGUF usa `--no-mtp` (sin multi-token prediction), por lo que no se aprovecha esa optimización.
- El autor del modelo advierte que los usuarios asumen toda la responsabilidad de garantizar un despliegue legal, ético y seguro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yonasuriv/NemoChonk-Nano-95B-A7B-OBLITERATED
- Modelo fuente (OBLITERATUS): https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Modelo base original (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` en el repositorio del modelo
- `llama.cpp` (PR #35028+ con soporte NemoChonk/Mistral 5): no se proporciona URL directa en la información disponible
