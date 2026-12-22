# thepiratelab/NemoChonk-Flash-422B-A24B-EXL3-Trunk-d7v6

## Resumen

NemoChonk-Flash-422B-A24B-EXL3-Trunk-d7v6 es un paquete de pesos cuantizados en EXL3 que contiene únicamente el tronco denso (trunk) del modelo multimodal MoE mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario thepiratelab. El modelo base tiene 422.000 millones de parámetros totales con 24.000 millones activos por token, y este repositorio actúa como sidecar: los expertos enrutados (206 GiB en formato MXFP4 propio del checkpoint oficial), las puertas, las normalizaciones y los embeddings de tokens se cargan sin cambios desde el checkpoint oficial de Mistral.

El paquete pesa 15,1 GB en el repositorio y contiene 627 capas lineales cuantizadas: 404 con K=7 (proyecciones de atención GDP y DSA, proyección de consulta del indexador, expertos compartidos, FFN densos y proyecciones up/down de expertos enrutados) y 223 con K=6 (torre de visión Pixtral, patch merger, adaptador, lm_head y capas densas MTP). Está diseñado específicamente para servirse con vLLM-Moet sobre tarjetas RTX PRO 6000 Blackwell (sm120), con soporte de visión Pixtral y decodificación especulativa MTP.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 422B parámetros con ventanas de contexto de hasta 1M tokens en hardware de estación de trabajo (1, 2 o 4 GPU RTX PRO 6000), manteniendo una divergencia KL de 0,0032–0,0049 frente al modelo BF16 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base: NemoChonk-Flash-422B-A24B-Preview) |
| Parametros totales | 422B (modelo base) |
| Parametros activos | 24B (modelo base) |
| Longitud de contexto | Hasta 1M tokens (3,61M tokens FP8 KV en 4× RTX PRO 6000); 393K–524K según configuración |
| Tipos de cuantizacion | EXL3 (K=7 y K=6 en el tronco denso); MXFP4 en expertos enrutados (checkpoint oficial) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (exl3-w*.safetensors + model.safetensors.index.json) |

## Arquitectura y entrenamiento

El paquete cuantiza el tronco denso del modelo base mediante EXL3, una técnica de cuantización de pesos con calibración por Hessian de activaciones. La calibración se realizó con Hessians (X^T X) del checkpoint BF16 oficial sobre 28 chunks de prefill (Wikipedia, C4, código, texto técnico y multilingüe), 32×256 trazas de decode y MTP, y 16 imágenes a través de la torre de visión. El tronco de texto usa K=7 (error proxy medio 1,015e-5, máximo 5,93e-5) y la torre Pixtral, el lm_head y las capas densas MTP usan K=6 (error proxy medio 1,948e-5, máximo 2,605e-4).

Nueve matrices FFN entrenadas con Muon cuyo error proxy supera 3e-4 se excluyen de la cuantización y se cargan en BF16 desde el checkpoint oficial: `layers.{5,7,12,14,16,21,26}.shared_experts.w1`, `layers.3.ffn.ffn.w1` y `mtp_linear`. El paquete incluye además dos copias EXL3 del lm_head para el drafter MTP (`draft_lm_head_k4.safetensors` por defecto y `draft_lm_head_k3.safetensors`), y un `quant_report.json` con el error proxy de cada capa lineal. La arquitectura del modelo base combina atención GDP y DSA con un indexador, expertos compartidos y enrutados, torre de visión Pixtral y capas MTP para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en el modelo base (422B MoE, 24B activos).
- Capacidades multimodales: torre de visión Pixtral incluida en el paquete cuantizado (K=6).
- Decodificación especulativa mediante capas MTP con drafters dedicados (lm_head K=4 y K=3).
- Soporte de contexto largo: hasta 1M tokens en configuraciones de 4× RTX PRO 6000.
- Atención GDP y DSA con indexador de consulta para eficiencia en contextos extensos.
- Capacidades de matemáticas y código demostradas en las evaluaciones del autor (GSM8K-100: 98–99/100).
- Soporte multilingüe: no confirmado explícitamente en la información disponible (la calibración incluye texto multilingüe, pero no se detallan los idiomas).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de modelos MoE de gran escala en estaciones de trabajo: con 2× o 4× RTX PRO 6000 Blackwell se obtienen 324–447 tok/s (un stream) y hasta 770 tok/s con 8 streams, permitiendo servir un modelo de 422B parámetros sin clústeres de datacenter.
- Procesamiento de documentos largos con visión: la combinación de torre Pixtral y contexto de hasta 1M tokens permite analizar documentos extensos con imágenes, tablas y texto en una sola pasada.
- Razonamiento matemático y generación de código en producción: el modelo mantiene 97,1–98,1% de acuerdo top-1 con el BF16 oficial y 98–99/100 en GSM8K-100, adecuado para pipelines de resolución de problemas y generación de código.
- Despliegue con decodificación especulativa: las capas MTP y los drafters lm_head K=4/K=3 aceleran la generación en vLLM-Moet, útil para aplicaciones interactivas de baja latencia.
- Evaluación y benchmarking de cuantización: el `quant_report.json` con el error proxy por capa permite a investigadores analizar el impacto de EXL3 K=7/K=6 en cada componente del modelo.
- Servicio multiusuario con batching: hasta 8 streams concurrentes a 770 tok/s en 4× RTX PRO 6000, adecuado para entornos de desarrollo con múltiples solicitudes simultáneas.
- Investigación en modelos MoE multimodales: el paquete permite reproducir y extender experimentos de cuantización sobre el checkpoint oficial sin modificar los expertos enrutados.

## Benchmarks y rendimiento

| Configuración | KL vs BF16 | Acuerdo top-1 | GSM8K-100 |
|---|---:|---:|---:|
| 4× RTX PRO 6000, FP8 KV | 0,00322–0,00388 | 97,1–98,1% | 98/100 |
| 2× RTX PRO 6000, FP8 KV | 0,00349 | 97,11% | 99/100 |
| 1× RTX PRO 6000, trellis-kv 4-bit | 0,00486 | 97,73% | no disponible |
| BF16 oficial (referencia) | — | — | 99/100 |

Rendimiento de inferencia (medianas sobre prompts de matemáticas, código y prosa, límite de 400 W, offset de reloj GDDR7 +5000):

| Configuración | Un stream | Múltiples streams | Contexto |
|---|---:|---:|---|
| 4× RTX PRO 6000, todos los expertos en GPU | 324–447 tok/s (153 steps/s) | 687 tok/s en 4, 770 en 8 | 1M (3,61M tokens FP8 KV) |
| 2× RTX PRO 6000, pool GPU + CPU | 145–175 tok/s | 234 tok/s en 4 | 393K, o 1M con KV en RAM host |
| 1× RTX PRO 6000, pool GPU + CPU | 50–86 tok/s | — | 524K, o 1M con KV en RAM host |

## Requisitos de hardware

- VRAM estimada: el paquete EXL3 del tronco ocupa 12,83 GiB; los expertos enrutados en MXFP4 ocupan 206 GiB adicionales desde el checkpoint oficial. El total del modelo requiere 4× RTX PRO 6000 (96 GB cada una) para mantener todos los expertos en GPU.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm120) es el objetivo declarado; con 2× o 1× RTX PRO 6000 se usa un pool GPU + tier CPU para expertos.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, etc.) por el tamaño de los expertos enrutados (206 GiB); requeriría offload masivo a CPU/RAM.
- Opciones de despliegue: vLLM-Moet (imagen `ghcr.io/kacper-daftcode/vllm-moet:nemochonk-flash-r13`), con recetas específicas para 4×, 2× y 1× RTX PRO 6000. No se indica soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: 324–447 tok/s (un stream) en 4× RTX PRO 6000; 145–175 tok/s en 2×; 50–86 tok/s en 1×. Hasta 770 tok/s con 8 streams en 4× GPU.
- Requisito de descarga: es necesario descargar tanto el checkpoint oficial `mistralai/NemoChonk-Flash-422B-A24B-Preview` como este paquete EXL3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-EXL3-Trunk-d7v6 | 422B totales / 24B activos (base) | Hasta 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (este repo) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (BF16) | 422B totales / 24B activos | Hasta 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (checkpoint oficial) |
| Otros modelos MoE de ~400B | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el checkpoint BF16 oficial: este paquete EXL3 reduce el tronco denso a 12,83 GiB manteniendo una KL de 0,0032–0,0049 y 97,1–98,1% de acuerdo top-1, a costa de requerir vLLM-Moet y hardware Blackwell sm120. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete es un sidecar: no es autónomo y requiere descargar el checkpoint oficial completo (incluidos los 206 GiB de expertos enrutados en MXFP4).
- Dependencia de vLLM-Moet y de GPU RTX PRO 6000 Blackwell (sm120); no hay soporte documentado para otros motores de inferencia ni para GPU de consumo.
- La licencia mistral-5-ecosystem-open-weight-license es "other": es necesario revisar LICENSE.md para conocer las restricciones de uso comercial.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de sesgos.
- Idiomas soportados no disponibles; la calibración incluyó texto multilingüe, pero no se garantiza cobertura de idiomas concretos.
- El rendimiento medido se realizó con límite de 400 W y offset de reloj GDDR7 +5000; los resultados pueden variar con otras configuraciones de energía y refrigeración.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria amplia.
- Nueve matrices FFN se cargan en BF16 desde el checkpoint oficial, por lo que el ahorro de memoria no es completo en esas capas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thepiratelab/NemoChonk-Flash-422B-A24B-EXL3-Trunk-d7v6
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- vLLM-Moet (GitHub): https://github.com/kacper-daftcode/vLLM-Moet
- Registro de benchmarks: https://github.com/kacper-daftcode/vLLM-Moet/blob/main/docs/benchmarks/nemochonk-flash-422b-pro6000-2026-12-19.md
- Receta 4× RTX PRO 6000: https://github.com/kacper-daftcode/vLLM-Moet/blob/main/recipes/nemochonk-flash-4xpro6000.md
- Receta 2× RTX PRO 6000: https://github.com/kacper-daftcode/vLLM-Moet/blob/main/recipes/nemochonk-flash-2xpro6000.md
- Receta 1× RTX PRO 6000: https://github.com/kacper-daftcode/vLLM-Moet/blob/main/recipes/nemochonk-flash-1xpro6000.md
- Documentación del stack sm120: https://github.com/kacper-daftcode/vLLM-Moet/blob/main/docs/nemochonk-flash-pro6000-sm120.md
- Licencia: LICENSE.md en el repositorio de Hugging Face
