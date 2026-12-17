# ray0rf1re/hyperNix.4-nano-v3-2-hf

## Resumen
hyperNix.4-nano-v3-2-hf es un modelo de lenguaje de 3,48 millones de parámetros desarrollado por ray0rf1re, publicado en Hugging Face como un reempaquetado de los pesos de hyperNix.4-nano (3,48M de parámetros, arquitectura HyperNix0xV3) en el formato de la arquitectura HyperNix0xV3-2. No es un modelo entrenado por separado: la model card indica explícitamente que los cuatro bloques entrenados de V3 se recolocan como prelude, core y coda de V3-2, de modo que la función computada es la misma (los logits coinciden con los de V3 en torno a 2e-4 en fp32). Su relevancia es fundamentalmente de investigación: sirve como checkpoint real para validar la implementación de HyperNix0xV3-2 en Transformers.

Se trata de un modelo experimental de tipo "small language model" entrenado desde cero, orientado a chat conversacional en inglés y publicado bajo licencia "other" debido a la mezcla de datasets con términos distintos. El contexto de entrenamiento es de 1664 tokens y no mantiene caché KV (recalcula la secuencia en cada paso). Está pensado para estudiar el diseño HyperNix0xV3 y el entrenamiento de modelos muy pequeños, no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3-2 (variante de HyperNix0xV3 con prelude, core y coda) |
| Parametros totales | 3.482.712 (≈3,48M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1664 tokens (entrenado); comportamiento más allá no probado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura HyperNix0xV3-2, una variante de HyperNix0xV3 que organiza los bloques en tres secciones: prelude, core y coda. En este checkpoint, los cuatro bloques entrenados de V3 se mapean en orden: `prelude.0` ← `blocks.0`, `core.0` y `core.1` ← `blocks.1` y `blocks.2` (con `n_loops=1`), y `coda.0` ← `blocks.3`. Los tensores añadidos por V3-2 respecto a V3 se inicializan para no alterar el cómputo: las compuertas de salto se mantienen abiertas (`skip.weight` = 0, `skip.bias` = 30, sigmoide ≈ 1) y la reinyección de bucle se desactiva (`inject_scale` = 0, `loop_embed` = 0, `inject_norm` = 1). Además, `tool_layer=False` y `layer_drop=0`.

El modelo base es hyperNix.4-nano-hf, entrenado desde cero sobre una mezcla de datasets que incluye HuggingFaceFW/fineweb-edu, ray0rf1re/AO3-2020, HuggingFaceCode/stack-v3-train, nvidia/Nemotron-Pretraining-SFT-v1 y HuggingFaceTB/smoltalk2. La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO; sí indica que no se aplicó entrenamiento de seguridad o alineación más allá de lo presente en smoltalk2. Como innovación técnica destacable, el modelo no mantiene caché KV y recalcula la secuencia completa en cada paso de generación, lo cual es viable por su tamaño reducido.

## Capacidades
- Generación de texto en inglés con plantilla de chat ChatML.
- Conversación multi-turno básica (chat conversacional), con parada en `<|im_end|>` o `<|endoftext|>`.
- Generación de código y texto técnico de forma limitada (el modelo escribe texto fluido pero frecuentemente incorrecto).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.
- No soporta padding en lotes (los resúmenes por chunk agruparían el padding).

## Casos de uso
- Investigación de la arquitectura HyperNix0xV3-2: el checkpoint permite cargar y ejecutar la implementación de `HyperNix0xV32ForCausalLM` en Transformers para validar que los logits coinciden con los de V3 (≈2e-4 en fp32).
- Estudio de entrenamiento de modelos desde cero: útil para analizar cómo se comporta un modelo de 3,48M de parámetros entrenado sobre fineweb-edu, AO3-2020, stack-v3, Nemotron-Pretraining-SFT-v1 y smoltalk2.
- Experimentos de tokenización y plantillas de chat: permite probar la plantilla ChatML y el flujo de generación con `apply_chat_template` en un modelo pequeño y rápido de ejecutar.
- Docencia y demostraciones: sirve para ilustrar en clase las limitaciones de los modelos de lenguaje de muy pequeño tamaño (texto fluido pero factualmente erróneo).
- Pruebas de infraestructura de inferencia: al no usar caché KV y ser muy pequeño, es adecuado para validar pipelines de Transformers, scripts de generación y pruebas de integración continua.
- Análisis de licencias y procedencia de datos: el modelo documenta la mezcla de datasets con términos distintos (CC BY-NC 4.0, ODC-By, NVIDIA Open Data License), lo que lo convierte en un caso de estudio para auditoría de licencias en modelos derivados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,48M de parámetros), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 4090, RTX 3060, etc.) o CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: Transformers (requiere instalar la rama `git+https://github.com/trail-b1az3r/transformers@add-hypernix0x-models` hasta que se publique el soporte upstream); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card señala que recalcular la secuencia completa en cada paso es viable a este tamaño.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio modelo se compara con hyperNix.4-nano (V3), del que deriva y con el que coincide en logits (≈2e-4 en fp32).

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hyperNix.4-nano-v3-2-hf | 3,48M | 1664 | other | Reempaquetado de V3 en formato V3-2 |
| hyperNix.4-nano-hf | 3,48M | 1664 | other | Modelo base en formato Transformers |
| hyperNix.4-nano | 3,48M | 1664 | other | Pesos originales de V3 |

## Limitaciones y advertencias
- Modelo de investigación y experimentación; la model card indica explícitamente que no es para producción.
- Con 3,5M de parámetros genera texto que parece fluido pero con frecuencia es incorrecto o incoherente; no fiarse de hechos, código ni aritmética.
- Sin entrenamiento de seguridad ni alineación más allá de smoltalk2; puede producir texto maduro, sesgado u ofensivo.
- Contexto entrenado a 1664 tokens; el comportamiento por encima de esa longitud no está probado.
- Solo inglés.
- Licencia "other": los pesos derivan de datasets con términos distintos. AO3-2020 es CC BY-NC 4.0 (solo no comercial); Stack v3 es ODC-By con licencias originales por archivo; Nemotron-Pretraining-SFT-v1 está bajo NVIDIA Open Data License y es gated, e incluye datos sintéticos de modelos Qwen y DeepSeek cuyos términos pueden aplicar; fineweb-edu y smoltalk2 siguen sus propias fichas. Revisar cada término antes de reutilizar.
- No mantiene caché KV y no admite padding en lotes.
- Requiere una rama no publicada de Transformers para cargar la arquitectura HyperNix0xV3-2.

## Enlaces
- Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano-v3-2-hf
- Modelo base (Transformers): https://huggingface.co/ray0rf1re/hyperNix.4-nano-hf
- Pesos originales V3: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Rama de Transformers con soporte HyperNix0x: https://github.com/trail-b1az3r/transformers/tree/add-hypernix0x-models
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset stack-v3-train: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
