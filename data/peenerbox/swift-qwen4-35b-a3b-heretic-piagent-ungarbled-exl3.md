# peenerbox/Swift-Qwen4-35B-A3B-Heretic-PiAgent-Ungarbled-exl3

## Resumen

`peenerbox/Swift-Qwen4-35B-A3B-Heretic-PiAgent-Ungarbled-exl3` es una cuantización EXL3 de un modelo derivado de la familia Qwen4-35B-A3B, publicada por el usuario peenerbox. Se trata de un modelo MoE (Mixture of Experts) con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas de razonamiento, código y agentes, con soporte multimodal de entrada imagen-texto.

El modelo parte de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` y le aplica una fusión en una sola pasada en FP32 de tres adaptadores LoRA: Pi-Agent v5 (restaura tool calling paralelo y codificación agéntica), Pi-LoRA (mejora en LiveCodeBench/SWE) y Ungarbled-v2 (reduce fugas multilingües en alemán, francés, polaco y japonés). Solo se actualizan 311 tensores densos y de cabeza de salida; los 40 expertos enrutados del MoE, la tabla PLE de n-gramas de 20,5B, el vision tower BF16 y la cabeza MTP permanecen intactos antes de la cuantización.

La cuantización EXL3 resultante (`4.35bpw_s8_h8_1xb70`) está optimizada para ejecutarse en una única Intel Arc Pro B70 de 32 GB mediante `xe-serve v0.19.0+` y ExLlamaV3, con un tamaño de repositorio de 42,8 GB. Es relevante porque demuestra un flujo completo de fusión LoRA + cuantización de precisión mixta sobre hardware Intel Arc, un nicho poco cubierto frente a las habituales soluciones NVIDIA/CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B, con atención lineal y visión (image-text-to-text) |
| Parámetros totales | ~35.000 millones (10.970.286.576 parámetros en pesos cuantizados del repo) |
| Parámetros activos | ~3.000 millones (A3B) |
| Longitud de contexto | Hasta 524.288 tokens (configurado en `xe-serve` con `--max-seq 524288`) |
| Tipos de cuantización | EXL3 `4.35bpw_s8_h8_1xb70` (codebook `mul1`): expertos enrutados a 5,0/4,0 bpw, spine a 8 bpw, `lm_head` a 8 bpw, `embed_tokens` en BF16, vision tower sin cuantizar en BF16 |
| Idiomas soportados | No disponible (tags indican alemán y multilingüe `mul1`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de expertos enrutados, 256 expertos por capa y una tabla PLE (n-gram embedding) de 20,5B parámetros. Incluye un vision tower en BF16 y una cabeza MTP (Multi-Token Prediction). La variante Heretic aplica una ablación quirúrgica de 44 tensores con bajo KL sin tocar los expertos enrutados, reduciendo el overthinking del modelo original. El modelo base `ukisai/Swift-Qwen4-35B-A3B` es a su vez una variante de `Qwen/Qwen4-35B-A3B`.

Sobre ese base se realiza una fusión en una sola pasada en FP32 de tres LoRA con peso 1.0: Pi-Agent v5 (`r=8, alpha=16`, 310 tensores del spine denso), Pi-LoRA (`r=8, alpha=16`, 2 tensores de atención) y Ungarbled-v2 (`r=48/32/16`, 311 tensores incluyendo `lm_head`). La suma se hace en FP32 con un único redondeo a BF16. Después se cuantiza con `exllamav3 v1.7.4` usando calibración `-mae 0.01 -cr 125 -cc 4096` sobre 512.000 tokens en secuencias de 4K. No se dispone de datos sobre el número total de tokens de entrenamiento original del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Generación y edición de código, con mejoras específicas en LiveCodeBench y SWE-Bench vía el adaptador Pi-LoRA.
- Tool calling y function calling paralelo (restaurado por el adaptador Pi-Agent v5).
- Comportamiento agéntico y razonamiento multi-step para pipelines de agentes.
- Entrada multimodal imagen-texto mediante el vision tower BF16 sin cuantizar.
- Capacidades multilingües con mitigación de fugas en alemán, francés, polaco y japonés (adaptador Ungarbled-v2).
- Modo de razonamiento extendido con etiquetas think (heredado de la familia Qwen4).
- Decodificación especulativa mediante Dflash (`--dflash-k 7`) y cuantización KV int8.

## Casos de uso

- Agentes de codificación autónomos: el modelo soporta tool calling paralelo y razonamiento multi-paso, adecuado para bucles de edición-ejecución-prueba en IDE o CI/CD.
- Asistente de atención al cliente multi-turno: la ventana de hasta 524.288 tokens permite mantener historiales largos sin truncar.
- Generación de código en producción: integrable en pipelines mediante la API de `xe-serve` con cuantización KV int8 y decodificación especulativa para reducir latencia.
- Análisis de documentos con imágenes: el vision tower BF16 permite procesar capturas, diagramas o páginas escaneadas junto con texto.
- Despliegue en hardware Intel Arc: caso de uso principal de esta cuantización, orientado a entornos con una única Arc Pro B70 de 32 GB sin GPU NVIDIA.
- Traducción y generación multilingüe en alemán, francés, polaco y japonés: el adaptador Ungarbled-v2 reduce las fugas de tokens de otros idiomas.
- Investigación sobre ablación y alineación: el modelo Heretic permite estudiar el efecto de la ablación de bajo KL en modelos MoE sin tocar expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~32 GB para el checkpoint EXL3 de 4,35 bpw en una Intel Arc Pro B70 (32 GB), con `embed_tokens` en BF16 en RAM del host y vision tower con `--vision-residency ram`.
- GPU recomendadas: 1× Intel Arc Pro B70 (32 GB) como objetivo principal. No se indica compatibilidad con A100, H100 ni RTX 4090 en la información disponible.
- Cabe en consumer GPU: no disponible (la cuantización está pensada para Arc Pro B70, no para GPUs de consumo convencionales).
- Opciones de despliegue: `xe-serve v0.19.0+` con ExLlamaV3. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se menciona decodificación especulativa Dflash con `--dflash-k 7` y cuantización KV int8 para reducir latencia, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `peenerbox/Swift-Qwen4-35B-A3B-Heretic-PiAgent-Ungarbled-exl3` | ~35B totales / ~3B activos (MoE) | Hasta 524.288 tokens | Apache 2.0 | Hugging Face, formato EXL3 |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (base) | ~35B totales / ~3B activos (MoE) | No disponible | No disponible | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (base original) | ~35B totales / ~3B activos (MoE) | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo es una variante "uncensored" derivada de una ablación Heretic; puede producir contenido que los modelos alineados rechazarían.
- La cuantización EXL3 de 4,35 bpw introduce pérdida de precisión frente al modelo en BF16, especialmente en los expertos enrutados de capas intermedias a 4,0 bpw.
- El adaptador Ungarbled-v2 está orientado a mitigar fugas en alemán, francés, polaco y japonés; otros idiomas pueden presentar problemas no documentados.
- La model card advierte de que el preset de `presence_penalty=1.5` de Qwen4 provoca fugas de tokens extranjeros; se recomienda `presence_penalty=0.0` para salida limpia en alemán y lenguas europeas.
- La cuantización está optimizada para `xe-serve` y ExLlamaV3 sobre Intel Arc; no se garantiza compatibilidad con otros runtimes.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los adaptadores tienen sus propias condiciones que conviene verificar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/peenerbox/Swift-Qwen4-35B-A3B-Heretic-PiAgent-Ungarbled-exl3
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base intermedio: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Adaptador Pi-LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- Adaptador Ungarbled-v2: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
