# ThalisAI/solstice-prism-60m-t5gemma2b

## Resumen

Solstice Prism 60M es un codificador de texto (text encoder) de 57,3 millones de parámetros desarrollado por ThalisAI, diseñado específicamente para el ecosistema de generación de sprites pixel-art "Solstice". Su función es transformar un prompt textual en una representación de condicionamiento de forma `[64, 2304]` que consume el modelo de imagen Solstice 62M, aproximando el comportamiento del codificador de T5Gemma-2b (el modelo profesor con el que se entrenó Solstice) con aproximadamente un 2% de su tamaño.

El modelo parte de `google/t5gemma-s-s-prefixlm` y se ha destilado a partir del codificador de `google/t5gemma-2b-2b-ul2`. Con 57,3M de parámetros y solo 117 MB en ONNX fp16, está pensado para ejecutarse en navegador (WebGPU/transformers.js), en CPU o junto al modelo de imagen en una GPU pequeña, sin necesidad de descargas con acceso restringido.

La versión 2 (diciembre de 2026) amplía la tabla de embeddings de 57.437 a 57.785 filas para cubrir 348 tokens nuevos presentes en los captions de Solstice, y reentrena con un tercio de variantes reordenadas y acortadas de los prompts, mejorando la robustez ante cambios de orden y prompts breves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-derivado de T5Gemma (base `google/t5gemma-s-s-prefixlm`), con cabecera de pooling personalizada (`solstice_prism`, `custom_code`) |
| Parametros totales | 57.783.808 (57,3M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de salida por prompt (secuencia fija `[64, 2304]`); longitud máxima de entrada no disponible |
| Tipos de cuantizacion | fp16 (ONNX de 117 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (entrenado sobre captions en inglés de Solstice) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors y ONNX (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo T5Gemma de 57,3M de parámetros que parte de `google/t5gemma-s-s-prefixlm` y se destila desde el codificador de `google/t5gemma-2b-2b-ul2` (el "profesor"). La salida es un tensor de tokens `[64, 2304]` más un vector de pooling `[2304]`; los prompts vacíos producen ceros. La interfaz es compatible con el tokenizador Gemma estándar y con el código de carga de Solstice, de modo que sustituye a T5Gemma-2b sin cambios en el pipeline de imagen.

El entrenamiento es de destilación (distillation) sobre captions de sprites pixel-art. En la versión 2 se amplió la tabla de embeddings de 57.437 a 57.785 filas (348 tokens nuevos, inicializados desde los embeddings de T5Gemma) y un tercio del entrenamiento usó variantes codificadas por el profesor: cláusulas reordenadas, sujeto principal adelantado o retrasado, listas reordenadas y formas cortas como "iron sword". No se especifican número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Codificación de texto a condicionamiento `[64, 2304]` para el modelo de imagen Solstice 62M.
- Manejo de prompts libres y captions de sprites pixel-art, incluyendo palabras específicas del dominio (paintball, copier, mediterranean, guesthouse, macchiato).
- Robustez ante prompts cortos y reordenados (sujeto principal desplazado, cláusulas "wearing/holding" intercambiadas).
- Inferencia en navegador vía WebGPU y transformers.js, y en CPU vía ONNX Runtime.
- No es un modelo generativo de texto: no produce respuestas, código ni razonamiento.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Capacidades multilingües: no disponible; el entrenamiento se basa en captions en inglés.
- Modo thinking, visión o audio: no disponible (no aplica).

## Casos de uso

- Generación de sprites pixel-art en el navegador: el modelo codifica el prompt del usuario en el condicionamiento que consume Solstice 62M, permitiendo una demo web sin instalación ni GPU dedicada gracias a sus 117 MB en ONNX fp16.
- Integración en pipelines de generación de assets para videojuegos: sustituye a T5Gemma-2b en el encoder de Solstice para reducir el coste de inferencia en servidores CPU o GPUs pequeñas, manteniendo la misma interfaz `[64, 2304]`.
- Aplicaciones de escritorio o móviles con recursos limitados: al caber en CPU y WASM, permite generar sprites localmente sin depender de servicios en la nube.
- Prototipado rápido de prompts: la Space de Hugging Face permite probar la codificación de prompts libres y comparar el resultado con el del profesor T5Gemma-2b.
- Despliegue junto al modelo de imagen en una GPU consumer: al ocupar solo 117 MB en fp16, puede convivir con Solstice 62M en la misma GPU sin agotar la VRAM.
- Evaluación de fidelidad de destilación: los benchmarks de solapamiento de sprites (0,893 en los 391 prompts de test) permiten medir cuánto se degrada la generación al cambiar el encoder.

## Benchmarks y rendimiento

Datos de la model card (versión 1 para las tablas de solapamiento; versión 2 para la similitud de tokens):

| Metrica | Prism 60M | Prism 140M |
|---|---|---|
| Parametros | 57,3M | 137,2M |
| ONNX fp16 | 117 MB | 277 MB |
| Solapamiento de sprites, 391 prompts de test | 0,893 | 0,905 |
| Prompts libres | 0,860 | 0,867 |

Similitud coseno de tokens frente a T5Gemma-2b (versión 1 → versión 2, mayor es mejor):

| Conjunto de test | Prism 60M |
|---|---|
| Captions con palabras nuevas | 0,899 → 0,967 |
| Prompts held-out con palabras nuevas | 0,869 → 0,924 |
| Sujeto principal desplazado más tarde | 0,937 → 0,951 |
| Cláusulas "wearing / holding" intercambiadas | 0,940 → 0,957 |
| Caída al mover el sujeto principal | −0,020 → −0,010 |
| Captions held-out de la versión 1 | 0,9640 → 0,9643 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~117 MB en fp16 ONNX para el modelo; el consumo real depende del runtime y del tamaño de lote.
- GPU recomendadas: cualquier GPU con WebGPU para navegador; en servidor, GPU consumer (RTX 3060 o superior) o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU y WASM.
- Opciones de despliegue: Transformers (`AutoModel` con `trust_remote_code=True`), ONNX Runtime (Python), transformers.js con WebGPU, y la Space de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Solapamiento sprites | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 60M | 57,3M | `[64, 2304]` | 0,893 (391 prompts) | Gemma Terms | HF, ONNX, WebGPU |
| Solstice Prism 140M | 137,2M | `[64, 2304]` | 0,905 (391 prompts) | Gemma Terms | HF |
| T5Gemma-2b (profesor) | ~2B | `[64, 2304]` | referencia | Gemma Terms | HF |

La model card recomienda usar T5Gemma-2b cuando haya recursos suficientes, Prism 140M cuando haya GPU pero no quepa el profesor, y Prism 60M para CPU, WASM y descargas mínimas.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo produce condicionamiento para Solstice; no genera texto, código ni razonamiento.
- Los sprites generados con Prism suelen coincidir con los de T5Gemma en sujeto y composición, pero difieren a menudo en detalles y paleta.
- Cierta sensibilidad al orden de las palabras reside en el propio modelo de imagen (T5Gemma-2b también pierde detalles al reordenar cláusulas), por lo que ningún encoder puede corregirla por completo.
- Idiomas soportados no disponibles; el entrenamiento se basa en captions en inglés.
- Licencia Gemma Terms of Use: restricciones de uso comercial según los términos de Google; revisar antes de producción.
- Requiere `trust_remote_code=True` por el código personalizado (`solstice_prism`).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir condicionamientos imprecisos para prompts fuera de la distribución de captions de sprites.
- La versión 2 cambia la tabla de embeddings (`table_rows` en `config.json`); verificar compatibilidad con el código de carga de Solstice.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Space WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Versión 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Profesor T5Gemma-2b: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Punto de partida T5Gemma-s: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Licencia Gemma: https://ai.google.dev/gemma/terms
