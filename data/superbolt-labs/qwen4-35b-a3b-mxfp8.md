# superbolt-labs/Qwen4-35B-A3B-MXFP8

## Resumen

Superbolt-labs/Qwen4-35B-A3B-MXFP8 es una cuantización en formato MXFP8 (W8A16) del modelo multimodal Qwen4-35B-A3B, desarrollado por Superbolt Labs sobre el modelo base de Qwen. El modelo original es un MoE (Mezcla de Expertos) con 35.000 millones de parámetros totales y 3.000 millones activos por token, diseñado para generación de texto e imagen-a-texto en un único pipeline.

La relevancia de esta variante radica en su enfoque de cuantización selectiva: en lugar de comprimir todos los pesos, Superbolt Labs protege 64 tensores considerados críticos (tensores atípicos o "outliers", capas de borde, `lm_head`, proyecciones GDN, indexador de atención dispersa, codificador de visión y las tablas PLE de n-gramas de 20.000 millones de parámetros) en BF16 nativo, mientras aplica MXFP8 al resto. Esto permite reducir el espacio en VRAM a 37,40 GiB para los pesos en GPU, manteniendo la fidelidad del modelo base.

El modelo está orientado a despliegues en GPUs Blackwell con motores como Hyperflare, vLLM o SGLang, y su licencia Apache 2.0 facilita tanto uso académico como comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet (atención lineal) + atención dispersa completa (relación 3:1); `Qwen4MoeForConditionalGeneration` |
| Parámetros totales | 56.823.261.843 (según metadatos del Hub; etiqueta comercial "35B") |
| Parámetros activos | 3B |
| Longitud de contexto | Nativa de 1M tokens; capacidad de KV escalable según VRAM (hasta 16,3M tokens en FP4 con 128G) |
| Tipos de cuantización | MXFP8 (W8A16) con 64 tensores críticos en BF16; FP8 KV cache; FP4 KV cache opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (18 shards, 76 GiB; repo de 81,2 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida MoE con 256 expertos por capa y 40 capas. La combinación 3:1 de capas Gated DeltaNet (atención lineal con estado recurrente fijo) y capas de atención dispersa completa permite manejar contextos ultralargos con un coste de memoria KV reducido: solo 10 capas de atención completa contribuyen al KV cache (10,00 KiB/token en FP8), mientras que las 30 capas lineales/SSM usan estado recurrente fijo. El tamaño oculto es 2048 y la dimensión de cabeza es 256.

La cuantización MXFP8-W8A16 de Superbolt Labs se basa en un perfilado previo de 890 tensores ("Model X-Ray") que identifica 64 tensores sensibles que se mantienen en BF16 nativo para preservar la precisión. Además, las tablas PLE (n-gram embedding) de 20B parámetros se mantienen en BF16 y se sirven desde NVMe/RAM (38,19 GiB), sin ocupar VRAM de GPU. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre el proceso de alineación (RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Comprensión de imagen-a-texto (pipeline `image-text-to-text`, codificador de visión incluido en el modelo).
- Soporte de tool calling y function calling (inferido del tipo de modelo y su uso en agentes, aunque no se detalla explícitamente en la información disponible).
- Capacidades multilingües: no se especifican los idiomas soportados.
- Modo de razonamiento extendido: no se menciona explícitamente.
- Atención de contexto ultralargo (hasta 1M tokens nativos, con escalado a millones de tokens en configuraciones de memoria alta).

## Casos de uso

- Análisis de documentos extensos y contratos legales: la ventana de 1M tokens permite procesar manuales completos o expedientes enteros sin truncar, manteniendo coherencia entre secciones gracias a las capas de atención lineal y dispersa.
- Asistentes multimodales de atención al cliente: el modelo acepta imágenes (capturas, fotos de productos) y texto, pudiendo gestionar conversaciones multi-turno con contexto largo.
- Generación de código en producción: integrable en pipelines de CI/CD para revisión automática de pull requests o generación de tests, aprovechando su tamaño activo de 3B para latencia moderada.
- Resumen y extracción de información de informes técnicos con gráficos: el pipeline image-text-to-text permite extraer datos de diagramas y tablas junto con el texto circundante.
- Agentes autónomos con memoria extendida: la capacidad de contexto de hasta 1M tokens y el KV cache escalable facilitan tareas de planificación multi-paso con historial largo.
- Despliegue en clústeres Blackwell con vLLM/SGLang: la cuantización MXFP8 está optimizada para GPUs Blackwell (GB10, B200), permitiendo servir el modelo con 37,40 GiB de VRAM en pesos y hasta 16,3M tokens de KV agregado con 128G de memoria.
- Evaluación de investigación en contextos ultralargos: los benchmarks AA-LCR, LongBench-v2 y MRCR verifican la no inferioridad de la cuantización FP8 frente a BF16, siendo útil como referencia para estudios de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente pruebas de no inferioridad de la cuantización FP8 KV frente a BF16 en tareas de contexto largo:

| Benchmark | N emparejado | Baseline BF16 | Candidato FP8 | Delta | p de McNemar | Veredicto |
|---|---:|---:|---:|---:|---:|---|
| AA-LCR | 100 | 79,0% | 83,0% | +4,0 pp | 0,344 | No inferior |
| LongBench-v2 | 108 | 64,8% | 60,2% | -4,6 pp | 0,302 | No inferior |
| MRCR (ratio medio) | 100 | 0,6756 | 0,6919 | +0,0163 | — | No inferior |

## Requisitos de hardware

- VRAM para pesos en GPU: 37,40 GiB (MXFP8-W8A16); las tablas PLE en BF16 (38,19 GiB) se sirven desde NVMe/RAM, sin ocupar VRAM.
- KV cache disponible: con 48G de VRAM total, 8,6G para KV (880K tokens en FP8 / 1,60M en FP4); con 64G, 24,2G (2,54M / 4,51M); con 128G, 87,6G (9,19M / 16,3M).
- GPUs recomendadas: Blackwell (GB10, B200) para aprovechar MXFP8; también compatible con vLLM y SGLang en GPUs con suficiente VRAM.
- No cabe en GPUs de consumo convencionales (requiere al menos ~38 GiB solo para pesos en GPU, más KV cache y overhead).
- Opciones de despliegue: Hyperflare (script `flare-mxfp8-gb10.sh` en el repo de recetas), vLLM, SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | VRAM (pesos) | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 35B / 3B | 1M | Apache 2.0 | No disponible | Modelo base sin cuantizar |
| Qwen4-35B-A3B-MXFP8 (este) | 56,8B (metadatos) / 3B | 1M nativo, escalable | Apache 2.0 | 37,40 GiB | Cuantización W8A16 con protección X-Ray |
| Qwen4-35B-A3B-NVFP4 (Superbolt) | 35B / 3B | 1M | Apache 2.0 | 25–28 GiB | 4 perfiles NVFP4, orientado a velocidad |
| Qwen4-35B-A3B-GGUF (Superbolt) | 35B / 3B | 1M | Apache 2.0 | 24,0–55,9 GiB en disco | Para llama.cpp/Ollama/LM Studio, 7 niveles |
| Qwen4-35B-A3B-EXL3 (Superbolt) | 35B / 3B | 1M | Apache 2.0 | 8,6–24,4 GiB | ExLlamaV3, 9 ramas de 2 a 6 bpw |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización, puede introducir degradaciones en tareas sensibles no cubiertas por los benchmarks de contexto largo; los tensores críticos están protegidos, pero el resto se cuantiza a MXFP8.
- El modelo base puede alucinar y presentar sesgos; no se documentan mitigaciones específicas en la model card.
- Los idiomas soportados no están especificados, por lo que el rendimiento multilingüe es incierto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen4-35B-A3B.
- El despliegue requiere GPUs Blackwell o configuraciones con al menos ~38 GiB de VRAM más KV cache; no es apto para GPUs de consumo.
- Las tablas PLE de 20B parámetros dependen de NVMe/RAM; el rendimiento puede degradarse si el almacenamiento es lento.
- La longitud de contexto nativa es de 1M tokens; los totales de KV superiores (hasta 16,3M) corresponden a capacidad agregada entre múltiples streams concurrentes, no a una única petición.
- No se han publicado benchmarks generales (MMLU, HumanEval, etc.) que permitan comparar directamente con otros modelos.

## Enlaces

- [Hugging Face: superbolt-labs/Qwen4-35B-A3B-MXFP8](https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Colección SuperBolt Labs Qwen4-35B-A3B](https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd)
- [Repositorio de recetas (scripts de despliegue)](https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b)
- [Script flare-mxfp8-gb10.sh](https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/flare-mxfp8-gb10.sh)
- [Variante GGUF](https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF)
- [Variante NVFP4](https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4)
- [Variante EXL3](https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3)
