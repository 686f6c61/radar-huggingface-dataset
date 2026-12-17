# ray0rf1re/hyperNix.4-nano-v3-3-hf

## Resumen

hyperNix.4-nano-v3-3-hf es un modelo de lenguaje de 3,48 millones de parámetros desarrollado por ray0rf1re, publicado en Hugging Face como un reempaquetado de los pesos ya entrenados de hyperNix.4-nano (un modelo HyperNix0xV3) en la arquitectura HyperNix0xV3-3. No es un modelo entrenado por separado: el autor reorganiza los cuatro bloques entrenados del V3 como prelude, core y coda del V3-3, de modo que la clase `HyperNix0xV33ForCausalLM` tenga un checkpoint real que cargar. Los logits coinciden con los del V3 con una tolerancia de aproximadamente 2e-4 en fp32.

El modelo está orientado a investigación y experimentación con arquitecturas de modelos diminutos y entrenamiento desde cero ("from-scratch"). Se entrenó con datos de fineweb-edu, AO3-2020, Stack v3, Nemotron-Pretraining-SFT-v1 y smoltalk2, y utiliza una plantilla de chat ChatML. Su contexto de entrenamiento es de 1664 tokens. No está pensado para producción: a 3,5 millones de parámetros genera texto fluido en apariencia pero frecuentemente incorrecto o incoherente.

Su relevancia es fundamentalmente didáctica: sirve para estudiar el diseño HyperNix0xV3 (con mecanismos de skip gate, loop re-injection y una caché KV con compresión TurboQuant) y para validar la integración de esta arquitectura en Transformers mediante una rama propuesta upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3-3 (transformer con prelude, core con bucle y coda; skip gates y loop re-injection) |
| Parametros totales | 3.482.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1664 tokens (entrenamiento); comportamiento más allá no probado |
| Tipos de cuantizacion | no disponible (pesos en safetensors; caché KV con TurboQuant a kv_bits=3 por defecto) |
| Idiomas soportados | inglés (en) |
| Licencia | other (derivada de múltiples datasets con términos distintos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura HyperNix0xV3-3 organiza el modelo en tres secciones: un prelude (`prelude.0`), un core de dos bloques (`core.0`, `core.1`) que se ejecuta con `n_loops=1`, y una coda (`coda.0`). En este reempaquetado, los cuatro bloques entrenados del V3 original se colocan en orden: `blocks.0` pasa a `prelude.0`, `blocks.1` y `blocks.2` a `core.0` y `core.1`, y `blocks.3` a `coda.0`. Los tensores adicionales que introduce el V3-3 se neutralizan: el skip gate de cada bloque se mantiene abierto (`skip.weight` = 0, `skip.bias` = 30, con sigmoide ≈ 1) y, al ejecutarse una sola pasada, la reinyección de bucle queda desactivada (`inject_scale` = 0, `loop_embed` = 0, `inject_norm` = 1). También se fija `tool_layer=False` y `layer_drop=0`.

El entrenamiento original del V3 utilizó los datasets fineweb-edu, AO3-2020, Stack v3, Nemotron-Pretraining-SFT-v1 y smoltalk2. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La decodificación emplea `HyperNix0xV33Cache`, que mantiene exactas las claves y valores recientes y comprime los antiguos con TurboQuant a `kv_bits=3`; se puede desactivar la compresión con `model.config.kv_bits = 0` para una caché a precisión completa.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat ChatML.
- Generación autoregresiva con parada en los tokens especiales `<|im_end|>` y `<|endoftext|>`.
- Capacidad de razonamiento, código y matemáticas muy limitada y poco fiable a este tamaño (3,5M de parámetros).
- Soporte de tool calling / function calling: no disponible (el reempaquetado fija `tool_layer=False`).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidad especial: caché KV con compresión TurboQuant configurable (`kv_bits`).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Estudio de la arquitectura HyperNix0xV3: el modelo permite inspeccionar cómo se comportan el prelude, el core con bucle y la coda, y comparar logits entre V3 y V3-3 con la tolerancia documentada de ~2e-4.
- Validación de la integración en Transformers: sirve para probar la rama `add-hypernix0x-models` que añade `HyperNix0xV33ForCausalLM`, verificando carga de checkpoint, plantilla de chat y generación.
- Experimentos de entrenamiento de modelos diminutos desde cero: como referencia de un modelo de 3,48M de parámetros entrenado con datasets públicos, útil para estudiar curvas de escalado en el régimen más pequeño.
- Pruebas de la caché KV comprimida: permite medir el efecto de `kv_bits=3` frente a `kv_bits=0` en calidad de generación y uso de memoria en un modelo lo bastante pequeño para iterar rápido.
- Docencia y divulgación: ejemplo práctico de cómo se construye y reempaqueta un modelo de lenguaje con arquitectura experimental y plantilla ChatML.
- Prototipado de pipelines de inferencia: banco de pruebas para validar scripts de generación con `AutoModelForCausalLM` y `AutoTokenizer` antes de portarlos a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 3,48M de parámetros en fp32 los pesos ocupan aproximadamente 14 MB, y en fp16/bf16 unos 7 MB, más la caché KV (comprimida a `kv_bits=3` por defecto).
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, y también en CPU.
- Opciones de despliegue: Transformers (con la rama `add-hypernix0x-models`), endpoints compatibles según los tags del Hub. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Nota: los batches no deben ir con padding, porque los resúmenes de chunk agruparían el padding.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia cualitativa, el modelo pertenece a la categoría de modelos de lenguaje experimentales de pocos millones de parámetros entrenados desde cero, una categoría donde las alternativas habituales son modelos didácticos de tamaño similar; no se dispone de datos verificados de parámetros, contexto, rendimiento ni licencia de esas alternativas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyperNix.4-nano-v3-3-hf | 3,48M | 1664 | other | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación y experimentación; el autor indica explícitamente que no es para producción.
- A 3,5M de parámetros produce texto fluido en apariencia pero frecuentemente incorrecto o incoherente; no fiarse de hechos, código ni aritmética.
- Sin entrenamiento de seguridad o alineación más allá de lo presente en smoltalk2; puede generar contenido maduro, sesgado u ofensivo.
- Contexto entrenado a 1664 tokens; el comportamiento más allá no está probado.
- Licencia `other`: los pesos derivan de datasets con términos distintos. AO3-2020 es CC BY-NC 4.0 (solo no comercial); Stack v3 es ODC-By con licencias originales por archivo; Nemotron-Pretraining-SFT-v1 está bajo NVIDIA Open Data License y es gated, con datos sintéticos de Qwen y DeepSeek cuyos términos pueden aplicar; fineweb-edu y smoltalk2 siguen sus propias fichas. Revisar cada término antes de reutilizar.
- Requiere una rama no oficial de Transformers (`add-hypernix0x-models`) hasta que el soporte se publique upstream.
- Los batches no deben ir con padding.
- Solo inglés.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano-v3-3-hf
- Modelo base V3 (Transformers): https://huggingface.co/ray0rf1re/hyperNix.4-nano-hf
- Modelo original: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Rama de Transformers con soporte HyperNix0x: https://github.com/trail-b1az3r/transformers/tree/add-hypernix0x-models
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- Banner del proyecto: https://huggingface.co/spaces/ray0rf1re/HyperNix/resolve/main/banner.png
