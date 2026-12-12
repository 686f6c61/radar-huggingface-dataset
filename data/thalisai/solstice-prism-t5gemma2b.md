# ThalisAI/solstice-prism-t5gemma2b

## Resumen

Solstice Prism 60M es un codificador de texto compacto desarrollado por ThalisAI, concebido como componente de la familia Solstice para la generación de sprites de pixel art. Su función es transformar un prompt de texto libre en la condicionante de `[64, 2304]` que consume el modelo de imagen Solstice 80M, aproximando el comportamiento del codificador de T5Gemma-2b con el que se entrenó el generador original, pero con aproximadamente un 2 % de su tamaño.

El modelo parte de `google/t5gemma-s-s-prefixlm` y se obtiene mediante destilación del codificador de `google/t5gemma-2b-2b-ul2`. Con 57,6 millones de parámetros y un peso fp16 en ONNX de 117 MB, está pensado para ejecutarse en navegador (WebGPU), en CPU o junto al modelo de imagen en una GPU modesta, sin descargas sujetas a control de acceso.

La versión 2, publicada el 11 de diciembre de 2026, amplía la tabla de embeddings de 57.437 a 57.785 filas y reentrena con variantes de prompts reordenados y abreviados, mejorando la similitud coseno de tokens respecto a T5Gemma-2b de 0,899 a 0,967 en leyendas con palabras nuevas. Es relevante ahora porque permite pipelines de generación de imágenes totalmente locales y ligeros, con un codificador de texto desacoplado y sustituible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma encoder (transformer encoder, base `t5gemma-s-s-prefixlm`) |
| Parametros totales | 57.605.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (salida fija de 64 tokens de condicionante) |
| Tipos de cuantizacion | fp16 (ONNX); no se documentan otras |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un codificador transformer de tipo T5Gemma, inicializado desde `google/t5gemma-s-s-prefixlm` y destilado a partir del codificador de `google/t5gemma-2b-2b-ul2`, que actúa como profesor. La salida no es texto sino una condicionante de forma `[64, 2304]` más un vector agrupado (`pool`) de `[2304]`, que es exactamente la interfaz que espera el modelo de imagen Solstice 80M. La tokenización emplea el tokenizador Gemma estándar, y las leyendas no vacías se envuelven en una plantilla de prompt; un prompt vacío devuelve ceros.

El entrenamiento es una destilación supervisada por las codificaciones del profesor. En la versión 2 se incorporaron variantes codificadas por el profesor: cláusulas reordenadas con el sujeto principal al principio o al final, listas reordenadas, pares del tipo "wearing A, holding B" frente a "holding B, wearing A", y formas cortas como "iron sword". Además, 348 tokens nuevos que antes se leían como desconocidos (por ejemplo *paintball*, *copier*, *mediterranean*, *guesthouse*, *macchiato*) se inicializaron a partir de los embeddings propios de T5Gemma. No se documentan fases de RLHF ni DPO.

## Capacidades

- Extracción de características de texto: convierte prompts de sprites en condicionantes `[64, 2304]` y vector `pool` de `[2304]`.
- Codificación de leyendas cortas y reordenadas gracias al entrenamiento con variantes de orden de cláusulas.
- Manejo de un vocabulario ampliado con 348 tokens nuevos respecto a la versión 1.
- Ejecución en navegador mediante WebGPU y transformers.js, además de ONNX Runtime en Python.
- Integración directa con el modelo de imagen Solstice 80M sin cambios en el código de carga (misma interfaz, mismo tokenizador).
- Soporte de prompts vacíos que devuelven condicionante nula (ceros).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un codificador.

## Casos de uso

- Generación de sprites en el navegador: el modelo codifica el prompt del usuario en WebGPU y lo pasa a Solstice 80M, permitiendo una demo completa de pixel art sin instalación ni backend.
- Edición y previsualización local de assets: al caber en CPU, se puede integrar en herramientas de escritorio que generan sprites bajo demanda sin GPU dedicada.
- Pipelines de CI/CD para videojuegos: automatizar la generación de sprites a partir de descripciones textuales en la fase de build, codificando prompts con Prism y renderizando con Solstice 80M.
- Sustitución del codificador pesado en entornos con poca VRAM: reemplaza a T5Gemma-2b cuando este no cabe junto al modelo de imagen en una GPU pequeña (117 MB frente a varios GB).
- Prototipado rápido de condicionantes: investigadores que experimentan con el espacio de condicionantes de Solstice pueden iterar con un codificador ligero y sustituirlo por el profesor cuando necesiten máxima fidelidad.
- Servicios de generación masiva de iconos: al ser un codificador de 57 M de parámetros, permite procesar lotes grandes de prompts en CPU con latencia baja y sin descargas sujetas a control de acceso.
- Aplicaciones educativas o de demostración: el tamaño reducido y la licencia Gemma facilitan incluirlo en tutoriales de difusión condicionada por texto.

## Benchmarks y rendimiento

Los datos publicados miden la similitud coseno de tokens respecto a T5Gemma-2b (mayor es más cercano) y el solapamiento de sprites generados.

| Métrica | Prism 60M v1 | Prism 60M v2 |
|---|---:|---:|
| Leyendas con palabras nuevas | 0,899 | 0,967 |
| Prompts retenidos con palabras nuevas | 0,869 | 0,924 |
| Sujeto principal movido al final | 0,937 | 0,951 |
| Cláusulas "wearing / holding" intercambiadas | 0,940 | 0,957 |
| Caída al mover el sujeto principal | −0,020 | −0,010 |
| Leyendas retenidas de la v1 | 0,9640 | 0,9643 |

| Tamaño | Parámetros | fp16 ONNX | Solapamiento de sprites (391 prompts) | Prompts libres |
|---|---:|---:|---:|---:|
| Prism 140M | 137,2M | 277 MB | 0,905 | 0,867 |
| Prism 60M | 57,3M | 117 MB | 0,893 | 0,860 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo de texto.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 (117 MB de pesos ONNX), apto para inferencia en CPU.
- GPU recomendadas: cualquier GPU integrada o dedicada; en navegador requiere WebGPU (Chrome/Edge recientes).
- Cabe en GPU de consumo: sí, en cualquier GPU con más de 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: transformers (con `trust_remote_code`), ONNX Runtime en Python, transformers.js con WebGPU, Hugging Face Spaces.
- Latencia y throughput: no disponibles de forma numérica; el autor lo describe como apto para CPU, WASM y las descargas más pequeñas.

## Comparativa con modelos similares

| Modelo | Parámetros | Salida | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Solstice Prism 60M | 57,3M | `[64, 2304]` | Gemma | Hugging Face, ONNX, WebGPU |
| Solstice Prism 140M | 137,2M | `[64, 2304]` | Gemma | Hugging Face |
| T5Gemma-2b (profesor) | ~2B | condicionante T5Gemma | Gemma | Hugging Face |
| T5Gemma-s-s-prefixlm (base) | ~57M | texto | Gemma | Hugging Face |

La comparación con codificadores de texto genéricos (por ejemplo, CLIP o T5-base) no está disponible en la información proporcionada, ya que la interfaz de salida `[64, 2304]` es específica de la familia Solstice.

## Limitaciones y advertencias

- No es un modelo generativo de texto: no responde preguntas ni produce lenguaje, solo condicionantes para el modelo de imagen.
- Sensibilidad al orden de las palabras: parte de la dependencia del orden reside en el propio modelo de imagen, y ningún codificador puede corregirla por completo.
- Los sprites generados con Prism suelen coincidir en sujeto y composición con los de T5Gemma, pero a menudo difieren en detalles y paleta.
- Idiomas soportados no documentados; los ejemplos y el entrenamiento usan prompts en inglés, por lo que el rendimiento en castellano es incierto.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución; revisar antes de producción.
- Riesgo de alucinación conceptual: al ser un codificador destilado, puede producir condicionantes poco fieles para prompts muy alejados de la distribución de entrenamiento.
- La versión 2 cambia la tabla de embeddings (57.785 filas); el código de carga debe leer `table_rows` de `config.json`.
- El repositorio indica `ThalisAI/solstice-prism-t5gemma2b`, pero los ejemplos de código usan `ThalisAI/solstice-prism-60m-t5gemma2b`; verificar el identificador correcto antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-t5gemma2b
- Modelo de imagen Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Versión 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Space de demostración WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Modelo base: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Profesor: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Licencia Gemma: https://ai.google.dev/gemma/terms
