# ThalisAI/solstice-prism-t5gemma2b

## Resumen

Solstice Prism 60M es un codificador de texto (text encoder) destilado que forma parte de la familia Solstice, un conjunto de modelos orientados a la generación de pixel art. Lo desarrolla ThalisAI y su función es convertir un prompt de sprite en una representación de condicionamiento de dimensión `[64, 2304]` que consume el modelo de imagen Solstice 62M, aproximando el comportamiento del codificador T5Gemma-2b original con aproximadamente el 2 % de su tamaño.

Con 57,3 M de parámetros (57.783.808 según los metadatos del Hub), el modelo parte de `google/t5gemma-s-s-prefixlm` y se destila a partir del codificador de `google/t5gemma-2b-2b-ul2`. Su relevancia radica en que permite ejecutar la codificación de prompts en navegador (WebGPU / transformers.js), en CPU o junto al modelo de imagen en una GPU modesta, sin necesidad de descargas con acceso restringido (gated). La versión 2, publicada el 11 de diciembre de 2026, amplía el vocabulario en 348 tokens y mejora la robustez frente a prompts cortos o reordenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5Gemma (variante destilada del codificador); arquitectura exacta no disponible en detalle |
| Parametros totales | 57.783.808 (57,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (ONNX); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (el tokenizador es el de Gemma; prompts de ejemplo en inglés) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX (fp16, 117 MB), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo es un codificador de texto basado en la familia T5Gemma de Google, inicializado desde `google/t5gemma-s-s-prefixlm` y destilado a partir del codificador de `google/t5gemma-2b-2b-ul2` (el "teacher"). El objetivo de la destilación es reproducir la salida de condicionamiento `[64, 2304]` del teacher con un modelo mucho menor, manteniendo la misma interfaz: mismo tokenizador, misma forma de salida y el mismo código de carga.

La versión 2 del entrenamiento (11 de diciembre de 2026) incorpora dos cambios principales. Primero, la tabla de embeddings crece de 57.437 a 57.785 filas para cubrir 348 tokens presentes en los captions y prompts de test más recientes (por ejemplo, *paintball*, *copier*, *mediterranean*, *guesthouse*, *macchiato*), cuyas filas nuevas se inicializan con los embeddings propios de T5Gemma. Segundo, un tercio del entrenamiento emplea variantes codificadas por el teacher: cláusulas reordenadas con el sujeto principal al inicio o desplazado, listas reordenadas, intercambio de cláusulas "wearing A, holding B" frente a "holding B, wearing A" y formas cortas como "iron sword". No se especifica el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Codificación de texto (feature extraction) para condicionamiento de modelos de generación de imágenes: transforma un prompt de sprite en un tensor `[64, 2304]`.
- Aproximación del codificador T5Gemma-2b con un 2 % de sus parámetros.
- Robustez mejorada en la versión 2 frente a prompts cortos, reordenados o con vocabulario nuevo.
- Ejecución en navegador mediante WebGPU y transformers.js, y en CPU.
- Interfaz compatible con el modelo de imagen Solstice 62M sin cambios en el código de carga.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Generación de pixel art en navegador: el modelo codifica el prompt del usuario en el cliente (WebGPU / transformers.js) y pasa el condicionamiento a Solstice 62M, eliminando la necesidad de un servidor de inferencia para la fase de codificación.
- Aplicaciones de escritorio o móviles con recursos limitados: al ocupar 117 MB en fp16 ONNX y 57,3 M de parámetros, puede ejecutarse en CPU junto al modelo de imagen en GPUs modestas.
- Herramientas de creación de sprites para desarrolladores de videojuegos: integración en editores o pipelines que generen assets de pixel art a partir de descripciones textuales, donde la codificación del prompt debe ser rápida y ligera.
- Demos interactivas en Hugging Face Spaces: el Space oficial `solstice-62m-webgpu` emplea Prism para codificar prompts de texto libre sin instalación.
- Sistemas con restricciones de descarga: al no requerir descargas con acceso restringido (a diferencia de T5Gemma-2b), simplifica el despliegue en entornos con limitaciones de licencia o acceso.
- Prototipado de condicionamiento de modelos de difusión: útil para experimentar con representaciones de texto `[64, 2304]` en pipelines propios de generación de imágenes.

## Benchmarks y rendimiento

La model card proporciona métricas de similitud (coseno de tokens) frente al teacher T5Gemma-2b y de solapamiento de sprites, no benchmarks estándar como MMLU o HumanEval.

| Metrica | Prism 60M | Prism 140M |
|---|---|---|
| Parametros | 57,3 M | 137,2 M |
| fp16 ONNX | 117 MB | 277 MB |
| Solapamiento de sprites, 391 prompts de test | 0,893 | 0,905 |
| Prompts de texto libre | 0,860 | 0,867 |

Evolución de la similitud coseno de tokens frente a T5Gemma-2b (versión 1 → versión 2):

| Conjunto de test | Prism 60M |
|---|---|
| Captions con palabras nuevas | 0,899 → 0,967 |
| Prompts held-out con palabras nuevas | 0,869 → 0,924 |
| Sujeto principal desplazado al final | 0,937 → 0,951 |
| Cláusulas "wearing / holding" intercambiadas | 0,940 → 0,957 |
| Caída al mover el sujeto principal | −0,020 → −0,010 |
| Captions held-out de la versión 1 | 0,9640 → 0,9643 |

## Requisitos de hardware

- VRAM estimada: 117 MB en fp16 ONNX; el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU, en navegador con WebGPU o junto a Solstice 62M en una GPU pequeña.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (Python), ONNX Runtime, transformers.js con WebGPU, Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (solapamiento sprites) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 60M | 57,3 M | No disponible | 0,893 (391 prompts) | Gemma Terms of Use | Hugging Face, sin acceso restringido |
| Solstice Prism 140M | 137,2 M | No disponible | 0,905 (391 prompts) | Gemma Terms of Use | Hugging Face |
| T5Gemma-2b (teacher) | 2 B | No disponible | Referencia | Gemma Terms of Use | Hugging Face (posible acceso restringido) |

## Limitaciones y advertencias

- Los sprites generados con Prism suelen coincidir con los de T5Gemma en sujeto y composición, pero a menudo difieren en detalles y paleta.
- Parte de la sensibilidad al orden de las palabras reside en el propio modelo de imagen: T5Gemma-2b también pierde detalles al reordenar cláusulas, por lo que ningún codificador puede corregirlo por sí solo.
- El modelo no genera texto ni admite tool calling, agentes, visión o audio; su única función es la codificación de prompts.
- La licencia Gemma Terms of Use impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- La longitud de contexto, los idiomas soportados y el detalle de la arquitectura no están documentados en la información disponible.
- Los datos de benchmarks de la model card corresponden en su mayoría a la versión 1; las métricas de la versión 2 se limitan a la similitud coseno de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-t5gemma2b
- Space de demostración WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Teacher T5Gemma-2b-2b-ul2: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Punto de partida T5Gemma-s-s-prefixlm: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
