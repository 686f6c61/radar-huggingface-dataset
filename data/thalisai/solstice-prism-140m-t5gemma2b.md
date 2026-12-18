# ThalisAI/solstice-prism-140m-t5gemma2b

## Resumen

Solstice Prism 140M es un codificador de texto (text encoder) destilado del encoder de google/t5gemma-2b-2b-ul2, desarrollado por ThalisAI como parte de la familia Solstice. Su funcion es convertir prompts de texto libre en una condicionamiento de forma `[64, 2304]` que consume el modelo generador de pixel art Solstice 62M, aproximando el comportamiento del encoder T5Gemma-2b original con aproximadamente un 5 % de su tamano (137,2 M de parametros frente a los 2B del profesor). El punto de partida del ajuste es google/t5gemma-b-b-prefixlm.

El modelo es relevante porque permite ejecutar la codificacion de prompts en navegador mediante WebGPU y transformers.js (277 MB en ONNX fp16), sin descargas con acceso restringido, lo que facilita el despliegue de pipelines de generacion de sprites en entornos cliente. La version 2 (11 de diciembre de 2026) amplia el vocabulario de 57.437 a 57.785 filas y re-destila con prompts reordenados y mas cortos, mejorando la similitud coseno con T5Gemma-2b en prompts con palabras nuevas (de 0,863 a 0,932 en prompts no vistos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder derivado de T5Gemma (transformer encoder, prefijo LM como punto de partida) |
| Parametros totales | 137.674.752 (137,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (ONNX); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (el tokenizador es el de Gemma) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder tipo transformer derivado de la arquitectura T5Gemma, inicializado desde google/t5gemma-b-b-prefixlm y destilado a partir del encoder de google/t5gemma-2b-2b-ul2. La salida es una matriz de condicionamiento de dimensiones `[64, 2304]`, identica a la que produce el encoder profesor, de modo que puede sustituirlo sin cambios en el pipeline de Solstice 62M.

El entrenamiento combina captions de entrenamiento con variantes codificadas por el profesor: un tercio del entrenamiento en la version 2 usa prompts con clausulas reordenadas (sujeto principal primero o desplazado, listas reordenadas, intercambio de clausulas "wearing A, holding B") y formas cortas como "iron sword". La tabla de embeddings crecio de 57.437 a 57.785 filas para cubrir 348 tokens que antes se leian como desconocidos (por ejemplo, paintball, copier, mediterranean, guesthouse, macchiato), inicializando esas filas con los embeddings propios de T5Gemma. No se especifican el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Codificacion de texto a condicionamiento `[64, 2304]` para el modelo de generacion de pixel art Solstice 62M.
- Manejo de prompts de texto libre, incluidas formas cortas ("iron sword") y prompts con clausulas reordenadas.
- Vocabulario ampliado en la version 2 con 348 tokens nuevos tomados de las captions y prompts de prueba mas recientes.
- Ejecucion en navegador mediante ONNX y WebGPU con transformers.js, sin descarga con acceso restringido.
- Interfaz compatible con Transformers (`AutoModel`, `AutoTokenizer`).
- No es un modelo generativo de texto: no se le atribuyen capacidades de razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Generacion de sprites en navegador: el modelo codifica el prompt del usuario en el cliente con WebGPU y alimenta a Solstice 62M, eliminando la necesidad de un servidor GPU para la fase de codificacion.
- Pipeline de pixel art con presupuesto de memoria reducido: con 277 MB en fp16 ONNX, sustituye al encoder T5Gemma-2b en entornos donde el profesor de 2B no cabe, manteniendo el mismo formato de salida `[64, 2304]`.
- Aplicaciones de escritorio o WASM: la variante Prism 60M (117 MB) o la 140M permiten integrar la codificacion de prompts en aplicaciones locales sin GPU dedicada o con GPU integrada.
- Demos interactivas en Hugging Face Spaces: el Space enlazado codifica prompts en vivo con Prism, util para validar prompts antes de entrenar o ajustar el generador.
- Evaluacion de prompts de pixel art: la similitud coseno frente a T5Gemma-2b permite comparar prompts y detectar perdida de fidelidad por orden de palabras o vocabulario no cubierto.
- Prototipado de generadores condicionados por texto: al compartir interfaz y salida con el encoder profesor, sirve para experimentar con nuevos modelos de imagen sin reentrenar el codificador.

## Benchmarks y rendimiento

Similitud coseno de tokens frente a T5Gemma-2b (version 1 a version 2; mayor es mas cercano):

| Conjunto de prueba | Prism 140M |
|---|---|
| Captions con las palabras nuevas | 0,900 → 0,978 |
| Prompts no vistos con palabras nuevas | 0,863 → 0,932 |
| Sujeto principal desplazado al final del prompt | 0,945 → 0,957 |
| Clausulas "wearing / holding" intercambiadas | 0,947 → 0,961 |
| Caida al mover el sujeto principal | −0,017 → −0,010 |
| Captions no vistas de la version 1 | 0,9686 → 0,9699 |

Solapamiento de sprites frente a T5Gemma-2b:

| Tamano | Parametros | ONNX fp16 | Solapamiento, 391 prompts de prueba | Prompts de texto libre | Repo |
|---|---:|---:|---:|---:|---|
| Prism 140M | 137,2 M | 277 MB | 0,905 | 0,867 | este repo |
| Prism 60M | 57,3 M | 117 MB | 0,893 | 0,860 | solstice-prism-60m-t5gemma2b |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 277 MB en fp16 (ONNX), mas el overhead del runtime; no se detallan cuantizaciones de menor precision.
- GPU recomendadas: no se especifican modelos concretos; el modelo esta pensado para ejecucion en navegador con WebGPU y para entornos con GPU disponible cuando T5Gemma-2b no cabe.
- Cabe en GPU de consumo: si, con un peso de 277 MB en fp16 es viable en practicamente cualquier GPU de consumo actual; la documentacion recomienda Prism 60M para CPU, WASM y descargas mas pequenas.
- Opciones de despliegue: Transformers (Python), ONNX Runtime, WebGPU y transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Solapamiento (391 prompts) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Solstice Prism 140M | 137,2 M | `[64, 2304]` | 0,905 | Gemma Terms of Use | Hugging Face, ONNX fp16 277 MB |
| Solstice Prism 60M | 57,3 M | `[64, 2304]` | 0,893 | Gemma Terms of Use | Hugging Face, ONNX fp16 117 MB |
| T5Gemma-2b (profesor) | 2 B | `[64, 2304]` | referencia | Gemma Terms of Use | Hugging Face (google/t5gemma-2b-2b-ul2) |

## Limitaciones y advertencias

- Los sprites generados con Prism suelen coincidir con los de T5Gemma en sujeto y composicion, pero a menudo difieren en detalles y paleta.
- Parte de la sensibilidad al orden de las palabras reside en el propio modelo de imagen: T5Gemma-2b tambien pierde algun detalle al reordenar clausulas, por lo que ningun encoder puede corregir esa parte por si solo.
- Las figuras de ejemplo y las tablas de benchmarks principales se generaron con la version 1; la version 2 solo actualiza las metricas de similitud coseno indicadas.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de distribucion que deben revisarse antes de produccion.
- No es un modelo de proposito general: su unica funcion es la codificacion de prompts para el pipeline de Solstice; no debe usarse para generacion de texto.
- No se documentan sesgos, riesgos de alucinacion ni cobertura de idiomas; el tokenizador es el de Gemma y no hay datos sobre rendimiento en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Space de demostracion WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Variante Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Modelo base: https://huggingface.co/google/t5gemma-b-b-prefixlm
- Profesor: https://huggingface.co/google/t5gemma-2b-2b-ul2
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Prompt Library: https://thalismind.github.io/solstice-prompt-library/
- Licencia Gemma: https://ai.google.dev/gemma/terms
