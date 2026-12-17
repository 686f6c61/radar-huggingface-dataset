# ray0rf1re/hyperNix.4-nano-hf

## Resumen

hyperNix.4-nano-hf es la versión para Transformers de hyperNix.4-nano, un modelo de lenguaje conversacional de 3,48 millones de parámetros entrenado desde cero por el usuario ray0rf1re. Emplea una arquitectura propia denominada HyperNix0xV3 (tipo `hypernix0x_v3`), que combina bloques Tidepool, Keel y SwiGLU, y se distribuye con los mismos pesos que el modelo original, junto con la configuración de Transformers, el tokenizador (plantilla ChatML) y la configuración de generación.

El modelo está pensado como pieza de investigación y experimentación sobre diseños de arquitecturas alternativas y entrenamiento de modelos muy pequeños, no como herramienta de producción. Con 1.664 tokens de contexto, un vocabulario BPE a nivel de byte de 8.192 tokens y un entrenamiento que mezcla datos de texto educativo, código, narrativa de fanfiction (AO3) y datasets de instrucciones, el modelo produce texto fluido en apariencia pero con frecuencia incorrecto o incoherente.

Su relevancia actual es limitada pero concreta: sirve como referencia reproducible para estudiar arquitecturas híbridas con mecanismos de atención con ventana y resúmenes por bloques (Tidepool/Keel) a una escala que se puede entrenar y ejecutar en hardware muy modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (transformer con bloques Tidepool → Keel → SwiGLU), `model_type: hypernix0x_v3` |
| Parámetros totales | 3.481.172 (3,48 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.664 tokens (entrenado a esa longitud) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other (derivada de múltiples datasets con términos distintos) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo tiene 4 bloques con la secuencia Tidepool → Keel → SwiGLU, dimensión de modelo (d_model) de 192, 4 cabezas de consulta y 2 cabezas KV con head_dim de 48. Tidepool usa una ventana de atención de 128 tokens y un resumen por bloques (chunk summary) de 64; Keel dispone de 8 slots de 64. El vocabulario es un BPE a nivel de byte de 8.192 tokens y la longitud de contexto es de 1.664 tokens. La implementación de HyperNix0xV3 no mantiene caché KV: en cada paso se recalcula la secuencia completa, algo viable a este tamaño pero que impide el escalado típico de la inferencia autorregresiva.

El entrenamiento parte de cero y combina los datasets HuggingFaceFW/fineweb-edu, ray0rf1re/AO3-2020, HuggingFaceCode/stack-v3-train, nvidia/Nemotron-Pretraining-SFT-v1 y HuggingFaceTB/smoltalk2. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta de la mezcla ni si hubo fases de RLHF o DPO; la model card indica que no hay entrenamiento de seguridad o alineamiento más allá de lo que aporte smoltalk2. El repositorio es un envoltorio para Transformers: los pesos son idénticos a los del modelo base ray0rf1re/hyperNix.4-nano y producen los mismos logits que la implementación propia de HyperNix. El soporte de HyperNix0xV3 en Transformers está propuesto upstream y, hasta su publicación, requiere instalar una rama específica del repositorio de Transformers.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML (roles de sistema, usuario y asistente).
- Generación autoregresiva con parada en los tokens `<|im_end|>` y `<|endoftext|>`.
- Capacidad muy limitada de razonamiento, código y aritmética: el propio autor advierte de que no se debe confiar en los hechos, el código ni las operaciones que produce.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: solo inglés.
- No se documenta modo de pensamiento (etiquetas think), visión ni audio.
- Restricción operativa: los lotes no deben ir con padding, porque los resúmenes por bloques (chunk summaries) incluirían el relleno en el pooling.

## Casos de uso

- Investigación sobre arquitecturas alternativas: el modelo permite estudiar el comportamiento de los mecanismos Tidepool (ventana de 128 tokens con resumen de bloques de 64) y Keel (8 slots de 64) en un entorno de 3,48 M de parámetros, ejecutable en CPU o en cualquier GPU consumer.
- Experimentos de entrenamiento de modelos desde cero: como referencia reproducible de un pipeline completo que mezcla fineweb-edu, código, narrativa y datos de instrucciones, útil para comparar curvas de pérdida y estrategias de mezcla de datos a escala reducida.
- Pruebas de integración de nuevos `model_type` en Transformers: el repositorio sirve para validar el soporte upstream de `hypernix0x_v3` (carga de pesos, renombrado de tensores, tokenizador ChatML y configuración de generación) antes de que se integre en la librería principal.
- Docencia y divulgación: un modelo de 3,48 M de parámetros con contexto de 1.664 tokens y vocabulario de 8.192 tokens es adecuado para explicar tokenización BPE a nivel de byte, plantillas de chat y generación autoregresiva sin caché KV en un aula o taller.
- Evaluación de riesgos de datos de entrenamiento: al incluir AO3-2020 (CC BY-NC 4.0) y datos sintéticos de Nemotron, el modelo permite estudiar cómo se reflejan sesgos y contenidos maduros en un modelo pequeño sin alineamiento, en un entorno controlado y no comercial.
- Prototipado de interfaces de chat: para probar plantillas ChatML, flujos de parada por `<|im_end|>` y lógica de conversación multi-turno en prototipos internos, siempre que no se dependa de la corrección factual de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,48 M de parámetros ocupan aproximadamente 14 MB en fp32 y unos 7 MB en fp16); el cuello de botella es el recálculo completo de la secuencia en cada paso, no la memoria.
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100, H100 ni RTX 4090. El modelo cabe en CPU y en GPUs integradas.
- Cabe en GPU consumer: sí, en cualquier modelo (incluidas GTX serie 10 y anteriores), y también en CPU.
- Opciones de despliegue: Transformers con la rama `git+https://github.com/trail-b1az3er/transformers@add-hypernix0x-models`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de caché KV y la restricción de no usar padding complican su integración en servidores de inferencia estándar.
- Latencia y throughput estimados: no disponibles; a 3,48 M de parámetros y sin caché KV, la latencia por token crece con la longitud de la secuencia hasta el límite de 1.664 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hyperNix.4-nano-hf | 3,48 M | 1.664 | other | Arquitectura HyperNix0xV3 propia, sin caché KV, solo inglés |
| hyperNix.4-nano (base) | 3,48 M | 1.664 | other | Mismos pesos, implementación propia de HyperNix |
| Modelos de juguete tipo TinyStories / GPT-2 pequeño | 1 M – 124 M | 512 – 1.024 | variable | Referencias habituales de entrenamiento desde cero a escala reducida |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | Alternativa pequeña con alineamiento y soporte multilingüe |

La comparación con modelos de la misma categoría (modelos de lenguaje entrenados desde cero a escala de millones de parámetros) es cualitativa: no hay benchmarks publicados para hyperNix.4-nano-hf y no se dispone de datos comparativos medidos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación y experimentación: el autor indica explícitamente que no es para producción.
- Con 3,5 M de parámetros produce texto fluido en apariencia pero frecuentemente incorrecto o incoherente; no se debe confiar en hechos, código ni aritmética.
- Sin entrenamiento de seguridad ni alineamiento más allá de lo presente en smoltalk2: puede generar texto maduro, sesgado u ofensivo.
- Contexto entrenado a 1.664 tokens; el comportamiento por encima de esa longitud no está probado.
- Solo inglés; no hay soporte multilingüe documentado.
- Licencia `other`: los pesos derivan de datasets con términos distintos. AO3-2020 es CC BY-NC 4.0 (solo uso no comercial), Stack v3 es ODC-By con licencias originales por archivo, Nemotron-Pretraining-SFT-v1 está bajo NVIDIA Open Data License y es gated, e incluye datos sintéticos de modelos Qwen y DeepSeek cuyos términos pueden aplicar. Hay que revisar cada dataset antes de reutilizar los pesos.
- No mantiene caché KV: cada paso recalcula la secuencia completa, lo que limita el throughput en secuencias largas.
- Los lotes no deben llevar padding, porque los resúmenes por bloques incluirían el relleno en el pooling.
- Requiere una rama no publicada de Transformers para cargar el `model_type: hypernix0x_v3`; hasta que se integre upstream, la instalación depende de un repositorio de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano-hf
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Rama de Transformers con soporte HyperNix0xV3: https://github.com/trail-b1az3er/transformers/tree/add-hypernix0x-models
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset stack-v3-train: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
- Dataset smoltalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
