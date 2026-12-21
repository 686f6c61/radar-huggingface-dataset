# wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix

## Resumen

Swift-Qwen4-35B-A3B-FP8-Infernix es un artefacto de inferencia empaquetado por wallawalla47 a partir del fine-tune Swift-Qwen4-35B-A3B de UkisAI, que a su vez deriva de Qwen4-35B-A3B. Se trata de un modelo MoE multimodal (image-text-to-text) de 35.000 millones de parámetros totales con 3.000 millones activos, orientado a razonamiento eficiente en tokens: según la model card de UkisAI, el fine-tune piensa con menos tokens que el modelo base. El artefacto no está pensado para Hugging Face Transformers, sino para Infernix, un motor C++/CUDA desarrollado por el mismo autor que permite ejecutarlo en una única RTX 5090 de 32 GB.

La particularidad técnica es la gestión de memoria: los expertos enrutados en FP8 ocupan unos 30 GiB y no caben en la tarjeta junto al resto del modelo, por lo que residen en RAM (o en SSD) detrás de una caché de expertos en VRAM (expert-offload). El repositorio incluye en dos ficheros el modelo de texto, el drafter MTP, el drafter DFlash2 de RadixArk, la torre de visión, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas. La conversión es bit-exacta para el modelo principal y la torre de visión; solo los drafters se recuantizan. La tabla n-gram de PLE (160.003.584 filas) no está en este repositorio y debe descargarse por separado.

Es relevante porque demuestra una ruta práctica para servir un MoE multimodal de 35B en hardware de consumo (una RTX 5090), combinando cuantización FP8, offload de expertos, decodificación especulativa con dos drafters y soporte para MTP, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con Gated DeltaNet y atención dispersa; incluye MTP y drafter DFlash2 |
| Parametros totales | 35B (según nombre del modelo; no se detalla desglose en la información disponible) |
| Parametros activos | 3B (según nombre del modelo, sufijo A3B) |
| Longitud de contexto | 32.768 tokens en las comprobaciones documentadas (`--max-context 32768`, KV en INT8); máximo no disponible |
| Tipos de cuantizacion | FP8 para expertos enrutados; INT8 para KV cache; cabezas en 2 bits; drafters recuantizados; tabla n-gram en FP8, BF16 P12 o FP8 de RadixArk |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario `.infernix` (dos ficheros: 32 GB + 8,11 GB), más `conversion.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal. La model card del artefacto menciona explícitamente proyecciones de atención Gated DeltaNet y atención dispersa, expertos enrutados, expertos compartidos, hyper-connections, torre de visión y una tabla de embeddings por capa (PLE) de 160.003.584 filas. Incluye además un drafter MTP (multi-token prediction) y el drafter DFlash2 de RadixArk para decodificación especulativa. El fine-tune de UkisAI (Swift) se describe como "reasoning-efficient": piensa con marcadamente menos tokens que el base, aunque el método y los benchmarks están en la card de UkisAI, no en esta.

Sobre el entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no hay información en la documentación disponible. Sí se detalla la procedencia de los pesos: el checkpoint FP8 de Swift se construye sobre el de Qwen; la tabla n-gram es idéntica byte a byte a la de Qwen, y en las muestras revisadas los expertos enrutados, el router, los expertos compartidos, las hyper-connections y la torre de visión son bytes de Qwen, mientras que las proyecciones de atención (Gated DeltaNet y atención dispersa) son valores BF16 propios de Swift. La conversión a Infernix es bit-exacta para el modelo principal y la torre de visión; solo los drafters se recuantizan. El artefacto incluye además un sidecar opcional `ablation/refusal-cut-v1-qwen4-35b-a3b/` y un loop adapter de Jason Titus (MIT) para "Looped Qwen4-35B-A3B".

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32.768 tokens en la configuración probada.
- Razonamiento con modo de pensamiento eficiente en tokens (fine-tune Swift), con etiquetas think según la model card del base.
- Procesamiento multimodal image-text-to-text mediante torre de visión incluida en el artefacto.
- Decodificación especulativa con dos drafters (MTP y DFlash2) y cabeza de propuesta para `--lm-head-draft`.
- Soporte de offload de expertos a RAM/SSD con caché en VRAM.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.

## Casos de uso

- Asistente conversacional multimodal local en una RTX 5090: el artefacto cabe en 32 GB con expertos en RAM y una caché de 8.543 expertos de los disponibles en la comprobación documentada, permitiendo diálogo con imágenes en un equipo de escritorio.
- Razonamiento con presupuesto de tokens ajustado: el fine-tune Swift reduce el número de tokens de pensamiento respecto al base, lo que abarata tareas de razonamiento en producción donde la latencia y el coste por consulta importan.
- Análisis de documentos con imágenes: al soportar image-text-to-text y 32K de contexto, puede procesar capturas, diagramas o páginas escaneadas junto con texto largo.
- Investigación en decodificación especulativa: el repositorio empaqueta MTP y DFlash2, sirviendo como banco de pruebas para medir aceleración de drafters sobre un MoE real.
- Evaluación de técnicas de offload de expertos: útil para estudiar el equilibrio entre tamaño de caché en VRAM, latencia y throughput en GPUs de consumo.
- Prototipado de agentes con modo de razonamiento: aunque no se documenta tool calling, el modelo puede usarse como núcleo de razonamiento en pipelines propios que gestionen las llamadas externamente.
- Experimentos de ablación de rechazo: el sidecar `refusal-cut-v1` permite comparar comportamiento con y sin el recorte de rechazos en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la card de UkisAI/Swift-Qwen4-35B-A3B para el método y los benchmarks del fine-tune, pero no incluye cifras. Tampoco se documentan latencias ni throughput medidos, salvo la mención de que la caché de expertos albergó 8.543 expertos en la configuración de prueba.

## Requisitos de hardware

- GPU: construido y ajustado para NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB). Otras tarjetas no han sido probadas.
- VRAM: los pesos densos, drafters, KV cache y caché de expertos comparten la tarjeta; los ~30 GiB de expertos FP8 enrutados residen en RAM o SSD.
- Almacenamiento: se recomienda NVMe para los ficheros del artefacto (40,2 GB) y para el volumen n-gram (20,48 GB en FP8, 34,49 GB en BF16 P12).
- RAM: debe alojar los expertos fuera de VRAM y, opcionalmente, la tabla n-gram (`--ngram-residency`); cantidad mínima no disponible.
- Despliegue: exclusivamente mediante Infernix (release windows-2026.12.11 o posterior, `main` en `3c059182d`). No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-FP8-Infernix | 35B totales / 3B activos | 32.768 (probado) | Apache 2.0 | `.infernix` / Infernix | Fine-tune eficiente en tokens, expert-offload, doble drafter |
| Qwen4-35B-A3B-FP8-Infernix | 35B totales / 3B activos | no disponible | Apache 2.0 | `.infernix` / Infernix | Misma receta y layout; modelo base sin fine-tune Swift |
| Qwen4-35B-A3B-NVFP4-Infernix | 35B totales / 3B activos | no disponible | Apache 2.0 | `.infernix` / Infernix | Variante NVFP4 del base; comparte volúmenes n-gram |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | checkpoint FP8/BF16 | Modelo fuente del fine-tune |

## Limitaciones y advertencias

- El autor declara que el artefacto, la receta de conversión, el motor y gran parte de la card se hicieron con IA (mayoritariamente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o no del todo exacto.
- Dependencia estricta de Infernix en una versión concreta; no hay soporte documentado para otros motores ni para Hugging Face Transformers (`inference: false`).
- Requiere descargar aparte la tabla n-gram de PLE; sin ella el artefacto no funciona. Solo se verificó con el volumen FP8 de Qwen.
- Solo probado en RTX 5090; el rendimiento en otras GPU es desconocido.
- El offload de expertos a RAM/SSD introduce latencia dependiente del ancho de banda de memoria y del almacenamiento; no hay cifras publicadas.
- Idiomas soportados no documentados.
- Sesgos y riesgo de alucinación: no documentados específicamente; aplican los del modelo base y del fine-tune.
- El sidecar de "refusal-cut" modifica el comportamiento de rechazo; su uso en producción debe evaluarse con cuidado.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los componentes añadidos (drafter DFlash2 de RadixArk, loop adapter MIT) deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Checkpoint FP8 de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Artefacto hermano (base, misma receta): https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Volumen n-gram FP8 de Qwen: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram
- Volumen n-gram BF16 P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Volumen n-gram FP8 de RadixArk: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix/blob/main/Qwen4-35B-A3B-NVFP4-Infernix.ngram
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
