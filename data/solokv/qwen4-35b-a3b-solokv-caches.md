# solokv/Qwen4-35B-A3B-SoloKV-Caches

## Resumen

Qwen4-35B-A3B-SoloKV-Caches es un conjunto de pesos auxiliares (checkpoint de tipo adaptador) publicado por solokv que implementa DELOS, un método de compresión de la caché KV para el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35 000 millones de parámetros totales y 3 000 millones activos. El repositorio no contiene el modelo completo: son aproximadamente 65 MB por nivel que, insertados en una carpeta local junto a los pesos originales, fusionan las diez cachés KV de atención del backbone en una única caché compartida entre capas.

La propuesta resuelve el cuello de botella de memoria en contextos largos: según el autor, la caché KV estándar de diez capas ocupa unos 20 GB a 1 millón de tokens, mientras que las variantes de SoloKV la reducen a 1,15 GB (nivel 20×) o 0,56 GB (nivel 40×), lo que permite ventanas de 256K tokens o más en una sola GPU de 24 GB y múltiples flujos concurrentes de 256K en 32 GB. El método no aplica entrenamiento posterior ni descarte de tokens: conserva el 100 % del historial y funciona como superposición sobre checkpoints locales en BF16, FP8, INT8, AWQ, GPTQ y compressed-tensors.

Es relevante ahora porque el despliegue local de modelos MoE con contexto largo está limitado por la memoria de la caché KV más que por los pesos, y esta solución se integra en vLLM sin modificar el backbone, con soporte de MTP nativo y una tasa de acierto de caché de prefijos del 99,3 % declarada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; el repositorio contiene pesos de caché KV compartida entre capas (DELOS), no el backbone |
| Parametros totales | 35 000 millones (modelo base Qwen4-35B-A3B); los pesos del repositorio suman unos 226 MB en cuatro niveles de ~65 MB y uno de 33,1 MB |
| Parametros activos | 3 000 millones (modelo base, sufijo A3B) |
| Longitud de contexto | 256K tokens o más con SoloKV; el modelo base se distribuye con etiqueta de 256k |
| Tipos de cuantizacion | Niveles de caché en BF16 (5×), FP8 (10×), INT4 (20×) y extreme (40×); compatible con checkpoints del backbone en BF16, FP8, INT8, AWQ, GPTQ y compressed-tensors |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (solokv_fp8.safetensors, solokv_int4.safetensors, solokv_bf16.safetensors, solokv_extreme.safetensors) más solokv_manifest.json |

## Arquitectura y entrenamiento

El repositorio no es un modelo entrenado desde cero, sino un adaptador de caché KV para el backbone Qwen4-35B-A3B. DELOS, el método que implementa, fusiona las diez cachés KV de atención del modelo base en una única caché global compartida desde el primer token, manteniendo el 100 % de los tokens históricos sin evicción. El autor indica que no requiere entrenamiento posterior: los pesos se obtienen mediante una proyección en forma cerrada (calibración opcional con `solokv fit --calibrate`, entre 1 y 5 minutos) que empareja las proyecciones de atención del checkpoint local.

Los niveles incluidos corresponden a factores de compresión de 5× (BF16, referencia de 16 bits), 10× (FP8, nivel equilibrado por defecto), 20× (INT4, para GPU de consumo de 24-32 GB) y 40× (extreme, 33,1 MB, para máximo batching multi-flujo y presupuestos ajustados de 24 GB). La integración se hace mediante el paquete `solokv` sobre vLLM (versión 0.36 en las pruebas del autor), con soporte de MTP nativo y caché de prefijos. No se dispone de datos sobre el volumen de tokens de entrenamiento del modelo base ni sobre su composición de dataset en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino con el backbone Qwen4-35B-A3B.
- Razonamiento, código y matemáticas heredados del modelo base (no se detallan evaluaciones específicas en la información disponible).
- Contexto largo real de 256K tokens o más gracias a la caché KV compartida, sin descarte de tokens.
- Caché de prefijos con tasa de acierto declarada del 99,3 %, útil para agentes y conversaciones multi-turno.
- Servicio compatible con la API de OpenAI en `http://127.0.0.1:8000/v1`, consumible por Cursor, OpenCode, Cline, Roo Code, Cherry Studio y Open WebUI.
- Soporte de MTP (multi-token prediction) nativo del backbone, activable con `--mtp` en GPU de 32 GB o más.
- Despliegue con vLLM y offload de expertos MoE por PCIe en configuraciones de 12-16 GB de VRAM con 48 GB o más de RAM de sistema.
- Restauración completa al modelo original eliminando la carpeta `solokv_caches`.

## Casos de uso

- Agentes de programación locales: el modelo expone una API compatible con OpenAI que Cursor, Cline o Roo Code pueden consumir; la caché de prefijos del 99,3 % evita recalcular el contexto del repositorio en cada turno de edición.
- Análisis de repositorios y documentos extensos: con 256K tokens de contexto en una GPU de 24 GB, se pueden cargar varios ficheros o un libro técnico completo sin trocear en fragmentos y sin pérdida de historial.
- Atención al cliente multi-turno: la caché compartida permite mantener conversaciones largas con historial completo en memoria, reduciendo el coste de memoria frente a la caché KV estándar de diez capas.
- Servidores de inferencia multi-cliente en 32 GB: el autor reporta entre 14 y 16 flujos concurrentes de 256K tokens o 8 sesiones de agente de 48K en caché sobre una RTX 5090, adecuado para equipos pequeños que comparten un servidor.
- Procesamiento por lotes de documentos largos: el nivel extreme (40×) reduce la huella a 0,56 GB por millón de tokens, lo que permite encolar varios documentos de gran tamaño en una sola GPU.
- Despliegue en estaciones de trabajo con offload: en GPUs de 12-16 GB con 48 GB o más de RAM de sistema, el offload PCIe de expertos MoE permite servir el modelo con contexto de 65 536 tokens a velocidad de decodificación reducida.
- Ajuste de checkpoints propios: con `solokv fit --calibrate` se pueden regenerar las proyecciones para derivados finos del backbone cuyos pesos de atención hayan derivado, en 2 a 5 minutos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (vLLM 0.36, modelo base Qwen/Qwen4-35B-A3B-FP8):

| Metrica | KV estandar de 10 capas | SoloKV-FP8 (10×) | SoloKV-INT4 (20×) |
|---|---|---|---|
| Huella KV a 1M tokens | 20,00 GB (~8,0 GB NVFP4) | 1,15 GB (20×) · 0,56 GB (40×) | 1,15 GB (20×) · 0,56 GB (40×) |
| GPU de 24 GiB (RTX 3090 / 4090) | 40K máx. (OOM a 64K+) | 167K – 398K tokens en pool | 167K – 398K tokens en pool |
| GPU de 32 GiB (RTX 5090) | 0,42M (1 flujo de 256K) | 3,81M – 5,71M tokens en pool | 3,81M – 5,71M tokens en pool |
| Flujos concurrentes de 256K en 32 GiB | 1 | 14 – 16 | 14 – 16 |

La model card incluye una segunda tabla de recuperación, fidelidad y throughput de servicio cuyo contenido no está completo en la información proporcionada; no se han publicado en ella resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para pesos del backbone: 24-32 GB o más para el checkpoint de 4 bits con SoloKV; 36-48 GB o más para FP8 con PLE en RAM de host; 80 GB o más para BF16 completo.
- VRAM para la caché KV: 1,15 GB por millón de tokens en nivel 20× y 0,56 GB en nivel 40×, frente a 20 GB de la caché estándar.
- GPU de consumo: RTX 3090 y RTX 4090 (24 GB) alcanzan 167K-398K tokens de pool; RTX 5090 (32 GB) alcanza 3,81M-5,71M tokens y permite activar `--mtp`.
- GPU de servidor: A100, L4, H100 y Blackwell están listados como compatibles por el autor.
- Configuración mínima con offload: GPU de 12-16 GB más 48 GB o más de RAM de sistema, con offload PCIe de expertos MoE y `--max-len 65536` a velocidad de decodificación reducida.
- Despliegue: vLLM 0.36 a través del paquete `solokv` (`solokv serve`), o vLLM directo con `--language-model-only --gpu-memory-utilization 0.95`. GGUF/Ollama y bitsandbytes NF4 no están soportados directamente por el backend MoE de Qwen4 en vLLM.
- Latencia y throughput: no se proporcionan cifras concretas de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Caché KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SoloKV-Caches (este) | 35B totales / 3B activos (backbone) | 256K+ | Compartida, 1,15 GB/M tokens (20×) | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Qwen4-35B-A3B (base, sin SoloKV) | 35B totales / 3B activos | 256K (etiqueta) | 10 capas, ~20 GB/M tokens | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-SoloKV-INT4 | 35B totales / 3B activos | 256K+ | Compartida, nivel 20× | Apache 2.0 | Hugging Face (35,3 GiB, incluye backbone) |
| Qwen4-35B-A3B-SoloKV-FP8 | 35B totales / 3B activos | 256K+ | Compartida, nivel 10× | Apache 2.0 | Hugging Face (56,3 GiB, incluye backbone) |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo los pesos de caché (unos 226 MB); sin el backbone Qwen4-35B-A3B no es funcional por sí solo.
- Solo soporta inglés y chino según los metadatos; el rendimiento en otros idiomas no está documentado.
- No es compatible con GGUF, Ollama ni bitsandbytes NF4 en el backend MoE de Qwen4 en vLLM.
- En derivados finos del backbone con pesos de atención desplazados, las proyecciones pueden requerir recalibración con `solokv fit --calibrate`.
- La compresión de la caché KV puede afectar a la fidelidad de la recuperación en contextos muy largos; la model card menciona métricas de fidelidad, pero los datos completos no están disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validación independiente publicada.
- Riesgo de alucinación y sesgos del backbone Qwen4-35B-A3B: no se documentan en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de producción.
- El método DELOS se publica en Zenodo (DOI 10.5281/zenodo.25782297); la reproducibilidad de los resultados depende del código del repositorio GitHub del autor.

## Enlaces

- Hugging Face: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-Caches
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/Alexios-M/SoloKV
- Documentación en chino: https://github.com/Alexios-M/SoloKV/blob/main/README_ZH.md
- Paper DELOS: https://doi.org/10.5281/zenodo.25782297
- ModelScope: https://modelscope.cn/models/MyagentGPT/Qwen4-35B-A3B-SoloKV-Caches
- Variante INT4: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-INT4
- Variante FP8: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-FP8
- Variante BF16: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-BF16
