# ray0rf1re/hyperNix.4-nano-v3-2-hf

## Resumen

hyperNix.4-nano-v3-2-hf es un modelo de lenguaje conversacional de 3,48 millones de parámetros publicado por el usuario ray0rf1re en Hugging Face. No es un modelo entrenado de forma independiente: se trata de los pesos ya entrenados de hyperNix.4-nano (un modelo HyperNix0xV3) reordenados como un modelo HyperNix0xV3-2 para que la arquitectura `HyperNix0xV32ForCausalLM` disponga de un checkpoint real que cargar. Según el autor, sus logits coinciden con los del modelo V3 original con un margen de aproximadamente 2e-4 en precisión fp32.

El modelo pertenece a la familia experimental HyperNix0x, un proyecto de investigación centrado en el diseño de arquitecturas y en el entrenamiento de modelos de lenguaje extremadamente pequeños desde cero. Con solo 3,5 millones de parámetros y un contexto de entrenamiento de 1664 tokens, su utilidad es puramente de investigación y experimentación: estudiar el diseño HyperNix0xV3-2 y los procesos de entrenamiento de modelos minúsculos.

Es relevante ahora únicamente en el ámbito de la investigación de arquitecturas, ya que demuestra cómo reutilizar los pesos de un diseño (V3) bajo otro (V3-2) manteniendo la equivalencia funcional. No está pensado para producción ni para tareas del mundo real: genera texto que parece fluido pero que con frecuencia es incorrecto o incoherente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3-2 (`HyperNix0xV32ForCausalLM`), derivada de HyperNix0xV3 |
| Parámetros totales | 3.482.712 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1664 tokens (entrenado); comportamiento más allá no probado |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other (derivada de varios datasets con términos distintos) |
| Formato de pesos | safetensors |
| Librería | transformers |
| Modelo base | ray0rf1re/hyperNix.4-nano-hf |
| Tokenizer | el de hyperNix.4-nano (plantilla de chat ChatML) |
| Caché KV | no (recalcula la secuencia en cada paso) |

## Arquitectura y entrenamiento

La arquitectura HyperNix0xV3-2 organiza el modelo en tres partes: un prelude, un core y un coda. En este checkpoint concreto, los cuatro bloques entrenados del modelo V3 se colocan en orden: `blocks.0` pasa a `prelude.0`, `blocks.1` y `blocks.2` a `core.0` y `core.1` (con `n_loops=1`), y `blocks.3` a `coda.0`. Los tensores que V3-2 añade y que V3 no tiene se configuran para que no alteren el resultado: la compuerta de salto de cada bloque queda abierta (`skip.weight` = 0, `skip.bias` = 30, de modo que la sigmoide da aproximadamente 1) y, con una sola pasada, la reinyección del bucle queda desactivada (`inject_scale` = 0, `loop_embed` = 0, `inject_norm` = 1). Además, `tool_layer=False` y `layer_drop=0`.

Los datos de entrenamiento del modelo original (hyperNix.4-nano) incluyen fineweb-edu, AO3-2020, Stack v3, Nemotron-Pretraining-SFT-v1 y smoltalk2. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO; el autor solo indica que no hay entrenamiento de seguridad o alineación más allá de lo que aporte smoltalk2. Una particularidad técnica destacable es que el modelo no mantiene caché KV: cada paso de generación recalcula la secuencia completa, algo asumible a este tamaño. Además, los lotes no deben ir con padding, ya que los resúmenes por fragmentos agruparían el relleno.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat ChatML.
- Razonamiento y matemáticas: no fiables; el modelo produce texto verosímil pero frecuentemente incorrecto.
- Generación de código: no fiable a este tamaño.
- Tool calling / function calling: no soportado (`tool_layer=False`).
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: ninguna destacable; es un modelo de investigación de arquitectura.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Estudio de la arquitectura HyperNix0xV3-2: el modelo sirve como checkpoint de referencia para cargar y depurar la implementación `HyperNix0xV32ForCausalLM` en Transformers, comparando sus logits con los del modelo V3 original.
- Investigación sobre equivalencia de pesos: permite verificar experimentalmente cómo reordenar los bloques de un diseño V3 en un V3-2 mantiene la función con un margen de 2e-4 en fp32.
- Docencia sobre entrenamiento de modelos minúsculos: útil para ilustrar el ciclo completo de entrenamiento desde cero con datasets como fineweb-edu o smoltalk2.
- Pruebas de integración de nuevas arquitecturas en Transformers: sirve para validar la rama de desarrollo que añade soporte HyperNix0x antes de su publicación upstream.
- Experimentos de generación sin caché KV: permite medir el coste de recalcular la secuencia en cada paso a pequeña escala y extrapolar conclusiones.
- Pruebas de plantillas de chat y tokenizer: útil para validar el comportamiento de la plantilla ChatML y los tokens de parada `<|im_end|>` y `<|endoftext|>` en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,48 M de parámetros equivalen a unos 14 MB de pesos); el consumo real vendrá dominado por el runtime y las activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; también funciona en CPU.
- Cabe en cualquier GPU consumer y en CPU sin problema.
- Opciones de despliegue: transformers (requiere la rama `add-hypernix0x-models` del repositorio de trail-b1az3r hasta que se publique upstream). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al no usar caché KV, cada token generado implica recalcular la secuencia completa, lo que penaliza la latencia en secuencias largas aunque a este tamaño es asumible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (modelos de investigación de ~3,5 M de parámetros con arquitectura propia).

## Limitaciones y advertencias

- Modelo exclusivamente de investigación y experimentación; no apto para producción.
- Con 3,5 M de parámetros escribe texto que parece fluido pero con frecuencia es erróneo o incoherente; no es fiable para hechos, código ni aritmética.
- Sin entrenamiento de seguridad ni alineación más allá de lo presente en smoltalk2; puede generar contenido maduro, sesgado u ofensivo.
- Contexto entrenado a 1664 tokens; el comportamiento más allá no está probado.
- Solo inglés.
- Sin caché KV: cada paso recalcula la secuencia completa.
- Los lotes no deben llevar padding, ya que los resúmenes por fragmentos agruparían el relleno.
- Licencia `other`: los pesos derivan de datasets con términos distintos. AO3-2020 es CC BY-NC 4.0 (solo uso no comercial); Stack v3 es ODC-By con licencias originales por archivo; Nemotron-Pretraining-SFT-v1 está bajo la NVIDIA Open Data License, con acceso restringido y datos sintéticos de Qwen y DeepSeek cuyos términos podrían aplicar; fineweb-edu y smoltalk2 se rigen por sus propias fichas. Es necesario revisar cada uno antes de reutilizar.
- Requiere una rama no publicada de Transformers, lo que añade riesgo de incompatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano-v3-2-hf
- Modelo base (V3): https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Versión Transformers del V3: https://huggingface.co/ray0rf1re/hyperNix.4-nano-hf
- Rama de Transformers con soporte HyperNix0x: https://github.com/trail-b1az3r/transformers/tree/add-hypernix0x-models
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
