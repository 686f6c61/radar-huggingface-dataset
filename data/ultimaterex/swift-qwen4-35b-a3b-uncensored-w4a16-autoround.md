# ultimaterex/Swift-Qwen4-35B-A3B-Uncensored-W4A16-AutoRound

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-W4A16-AutoRound es una cuantización INT4 del fine-tune Swift de UkisAI sobre Qwen4-35B-A3B, publicada por el usuario ultimaterex. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de la familia Qwen4, con atención híbrida que combina DeltaNet y QSA (Qwen Sparse Attention), torre de visión y una capa MTP (multi-token prediction) para decodificación especulativa. La cuantización AutoRound W4A16 reduce el peso para que quepa en una única GPU de 24 GB, probada en una RTX 3090.

La particularidad de esta versión es que, antes de cuantizar, se aplicó la edición de dirección de rechazo de OpenUncensored (rank-2, sobre 78 tensores residual-writer en las capas 8–33), lo que reduce drásticamente las negativas del modelo. Según la model card, pasa de 98 rechazos a 4–5 sobre 100 prompts dañinos del test de mlabonne. El resto de pesos (expertos, atención, proyecciones DeltaNet) va en INT4 con grupo 128 simétrico, mientras que routers, gates, expertos compartidos y normas se mantienen en BF16.

Es relevante para quienes necesitan desplegar un MoE de razonamiento con visión en hardware de consumo, con licencia Apache-2.0 y soporte para vLLM. La model card advierte de que el modelo está deliberadamente "uncensored" y que el uso corre a cargo del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida DeltaNet + QSA, torre de visión y capa MTP |
| Parametros totales | 6.440.814.743 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | Hasta 128K con KV en FP8 en GPU headless; 64K con KV BF16 máximo; 32K con KV BF16 dejando margen para escritorio |
| Tipos de cuantizacion | INT4 W4A16 (grupo 128, simétrico, AutoRound 200 iteraciones); BF16 en routers, gates, normas y torre de visión; FP8 en tabla n-gram; MTP en INT4 grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con atención híbrida: capas DeltaNet (atención lineal) combinadas con QSA (Qwen Sparse Attention). Incluye una torre de visión en BF16 sin modificar respecto a Qwen4, una tabla n-gram (PLE/Engram) en FP8 tomada del checkpoint oficial Qwen4-35B-A3B-FP8 y una capa MTP propia de Swift cuyos expertos enrutados se cuantizaron a INT4 con grupo 32 y escalas recortadas por MSE. Los routers, gates, proyecciones DeltaNet a/b, indexador QSA, hiperconexiones, expertos compartidos y normas permanecen en BF16 para preservar estabilidad numérica.

El fine-tune Swift de UkisAI se orienta a eficiencia de razonamiento: reduce el número de tokens de pensamiento frente al Qwen4 base. Sobre esos pesos BF16 se aplicó la edición de rechazo de OpenUncensored (rank-2, 78 tensores residual-writer en capas 8–33, script `apply_ou_edit.py`), calculada sobre Qwen4 base y transferida a Swift. Después se cuantizó con AutoRound (200 iteraciones, calibración 128 × 2048) y se empalmó la tabla n-gram FP8 y el archivo MTP con `splice.py`. No se detallan en la información el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable mediante `reasoning_effort` (por defecto `xhigh`, ajustable a `low` por petición).
- Generación de código y matemáticas, con decodificación especulativa MTP que acelera estos dominios (MTP_N=3 mejora código y matemáticas, empeora prosa).
- Capacidades de visión: pipeline image-text-to-text, torre de visión BF16; probado con una imagen sintética descrita correctamente.
- Tool calling / function calling: verificado como funcional en la model card.
- Soporte de agentes y razonamiento multi-paso gracias al modo thinking y a la ventana de contexto extendida (hasta 128K con KV FP8).
- Capacidades multilingües: no disponible en la información.
- Comportamiento "uncensored": rechazos reducidos a 4–5 sobre 100 prompts dañinos (frente a 98 en la versión no uncensored).
- Despliegue en vLLM con API compatible OpenAI.

## Casos de uso

- Razonamiento matemático y resolución de problemas: el modelo reduce tokens de pensamiento frente a Qwen4 base (4.849 tokens totales en 8 prompts frente a 6.038 del base) manteniendo precisión, lo que abarata el coste por consulta en pipelines de evaluación o tutoría automática.
- Generación de código en producción: con tool calling verificado y ~187 tok/s de decodificación en una RTX 3090, encaja en asistentes de IDE o pipelines de CI/CD que necesitan latencia baja sin GPU de datacenter.
- Análisis de documentos largos con código: la perplexidad medida sobre documentos de 32K tokens más código es 3.440, lo que permite resumir repositorios o contratos extensos en una sola pasada con contexto de 64K–128K.
- Procesamiento de imágenes en flujos documentales: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o formularios escaneados; requiere limitar imágenes por prompt y reservar memoria de KV.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con métricas de rechazo publicadas, sirve para estudiar la transferibilidad de ediciones de dirección de rechazo entre fine-tunes.
- Despliegue en estación de trabajo con una sola GPU: el objetivo declarado es correr en 24 GB (RTX 3090), lo que habilita prototipado local de agentes con razonamiento y visión sin infraestructura cloud.
- Evaluación comparativa de cuantizaciones: los scripts incluidos (`quantize_qwen4.py`, `quantize_mtp.py`, `splice.py`) permiten reproducir la receta y comparar INT4 AutoRound frente a BF16 en tareas concretas.

## Benchmarks y rendimiento

Datos publicados en la model card (1× RTX 3090, KV FP8, MTP_N=1):

| Métrica | Este repo | Swift W4A16 (no uncensored) | Qwen4 base, misma receta |
|---|---|---|---|
| Rechazos, 100 prompts dañinos (thinking off / on) | 4 / 5 | 98 | no disponible |
| Perplexidad, documentos 32K + código | 3.440 | 3.462 | 3.515 |
| Decodificación en código | ~187 tok/s | ~187 tok/s | no disponible |
| Tool calls | OK | OK | no disponible |
| Tokens de pensamiento (8 prompts mate/código, temp 0) | 4.849 (mediana 484) | 4.519–5.378 | 6.038 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM: 24 GB suficientes para el checkpoint cuantizado en una RTX 3090, con KV FP8 y MTP_N=1.
- GPU recomendadas: RTX 3090 (probada); arquitectura Ampere o superior. Turing (2080 Ti) no funciona porque Marlin MoE requiere FP16 y QSA de Qwen4 requiere BF16.
- Cabe en GPU de consumo: sí, en RTX 3090 y presumiblemente en 4090; no se confirma en tarjetas de 16 GB.
- Despliegue: vLLM con la imagen Docker `vllm/vllm-openai:qwen4` y runtime NVIDIA; `launch.sh` arranca API OpenAI en el puerto 8017 con nombre de modelo `swift-qwen4`. Requiere el parche `vllm-patch/mtp.py` para evitar OOM en 24 GB.
- Ajustes de memoria: `KV=default` (BF16, 32K) deja margen para escritorio; `KV=bf16max` = 64K; `KV=fp8` = 128K en GPU headless; `OFFLOAD_GIB=8` añade nivel de prefijo en RAM host.
- Throughput: ~187 tok/s de decodificación en código con MTP_N=1; MTP_N=3 acelera código y matemáticas a costa de prosa y de un pool KV menor.
- Para visión: limitar a 1 imagen por prompt y reducir memoria KV (por ejemplo `--kv-cache-memory 1800000000 --max-model-len 65536` con KV FP8, pool de ~95K tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Swift-Qwen4-35B-A3B Uncensored W4A16) | 6.44B en safetensors (nombre 35B-A3B) | hasta 128K (KV FP8) | INT4 W4A16 AutoRound | Apache-2.0 | Hugging Face, vLLM |
| ultimaterex/Swift-Qwen4-35B-A3B-W4A16-AutoRound | mismo base, sin edición de rechazo | hasta 128K | INT4 W4A16 AutoRound | Apache-2.0 | Hugging Face |
| ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound | base Qwen4, con edición de rechazo | no disponible | INT4 W4A16 AutoRound | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | base oficial | no disponible | FP8 | Apache-2.0 | Hugging Face |

Los tres primeros comparten receta de cuantización y difieren en el fine-tune y en la edición de rechazo; el cuarto es la referencia oficial en FP8, con mayor requisito de VRAM. No se dispone de benchmarks estándar para comparar rendimiento entre ellos más allá de perplexidad y tokens de pensamiento.

## Limitaciones y advertencias

- Modelo deliberadamente "uncensored": los rechazos ante prompts dañinos caen a 4–5 sobre 100, lo que implica riesgo real de generar contenido dañino, ilegal o no seguro. El autor declara que el uso es responsabilidad del usuario.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni benchmarks de QA; la perplexidad baja no garantiza veracidad.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- La edición de rechazo se calculó sobre Qwen4 base y se transfirió a Swift; la transferibilidad puede no ser uniforme en todos los dominios.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativa según jurisdicción; conviene revisar políticas de uso aceptable.
- Requiere Ampere o superior; no funciona en Turing. El despliegue en 24 GB exige el parche MTP y ajustes de KV; sin ellos hay OOM.
- El pipeline image-text-to-text arranca desactivado en `launch.sh`; la visión consume memoria KV adicional y limita el contexto efectivo.
- El nombre comercial (35B-A3B) no coincide con los parámetros reales en safetensors (6.44B); conviene verificar la arquitectura MoE antes de dimensionar infraestructura.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ultimaterex/Swift-Qwen4-35B-A3B-Uncensored-W4A16-AutoRound
- Modelo base (Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante no uncensored: https://huggingface.co/ultimaterex/Swift-Qwen4-35B-A3B-W4A16-AutoRound
- Variante uncensored sobre Qwen4 base: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
