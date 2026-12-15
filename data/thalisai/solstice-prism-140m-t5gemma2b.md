# ThalisAI/solstice-prism-140m-t5gemma2b

## Resumen

Solstice Prism 140M es un codificador de texto (text encoder) destilado desarrollado por ThalisAI, diseñado como componente auxiliar del modelo generativo de sprites pixel-art Solstice 62M. Su función es convertir un prompt textual en el condicionamiento latente de forma `[64, 2304]` que consume el modelo de imagen, aproximando el comportamiento del codificador de T5Gemma-2b (el profesor original) con aproximadamente un 5 % de sus parámetros.

Se trata de un fine-tuning sobre `google/t5gemma-b-b-prefixlm` con 137,2 millones de parámetros (137.674.752 según los metadatos del Hub), distribuido en formato safetensors y ONNX fp16 (277 MB), lo que permite ejecutarlo en navegador mediante WebGPU y transformers.js sin descargas sujetas a control de acceso.

La relevancia del modelo radica en su relación tamaño/fidelidad: la versión 2 (11 de diciembre de 2026) amplió el vocabulario a 57.785 filas y añadió entrenamiento con prompts reordenados y abreviados, alcanzando una similitud coseno por token de 0,978 frente a T5Gemma-2b en captions con las palabras nuevas y 0,932 en prompts no vistos. No es un modelo generativo de texto: su pipeline es `feature-extraction` y su única salida útil es el condicionamiento para Solstice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder derivado de Gemma), ajustado como codificador de texto; `custom_code` |
| Parametros totales | 137.674.752 (137,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (salida fija de 64 tokens, 2304 dimensiones) |
| Tipos de cuantizacion | fp16 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (entrenado sobre captions en ingles de pixel-art) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`) |
| Modelo base | google/t5gemma-b-b-prefixlm |
| Profesor de destilacion | encoder de google/t5gemma-2b-2b-ul2 |
| Tamano del repo | 2,8 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de `google/t5gemma-b-b-prefixlm` y se ajusta mediante destilación desde el codificador de T5Gemma-2b-2b-ul2. La interfaz es fija: recibe texto, lo envuelve en una plantilla de prompt y devuelve dos tensores, `tokens` de forma `(batch, 64, 2304)` y `pool` de forma `(batch, 2304)`; un prompt vacío produce ceros. El tokenizador es el de Gemma estándar, con una tabla de embeddings ampliada de 57.437 a 57.785 filas en la versión 2 para cubrir 348 tokens ausentes en la versión 1 (por ejemplo, *paintball*, *copier*, *mediterranean*, *guesthouse*, *macchiato*), inicializados desde los embeddings propios de T5Gemma.

La versión 2 incorpora además un tercio de entrenamiento con variantes codificadas por el profesor: cláusulas reordenadas con el sujeto principal al inicio o desplazado, listas permutadas, intercambio de cláusulas "wearing A, holding B" frente a "holding B, wearing A" y formas abreviadas como "iron sword". No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Tampoco se describe ninguna innovación de decodificación especulativa o atención lineal.

## Capacidades

- Codificación de texto a condicionamiento latente `[64, 2304]` para el modelo de imagen Solstice 62M.
- Aproximación del codificador de T5Gemma-2b con un ~5 % de sus parámetros.
- Robustez mejorada en la versión 2 frente a prompts cortos, reordenados o con vocabulario específico de pixel-art.
- Interfaz compatible con el modelo de imagen: mismo tokenizador, misma forma de salida y mismo código de carga que la versión 1.
- Ejecución en navegador vía ONNX y WebGPU con transformers.js.
- No es un modelo de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo thinking, audio ni capacidades multimodales.

## Casos de uso

- Generación de sprites pixel-art desde prompts libres: el codificador produce el condicionamiento que consume Solstice 62M; es su caso de uso principal y el único documentado por el autor.
- Ejecución de un generador de sprites en el navegador: con 277 MB en fp16 ONNX y soporte WebGPU, permite encodificar prompts en cliente sin servidor ni descarga con control de acceso.
- Integración en pipelines de generación de activos 2D: sustituye al codificador T5Gemma-2b cuando el presupuesto de memoria o de descarga es limitado, manteniendo la misma forma de salida.
- Despliegue en CPU o entornos WASM: la variante Prism 60M (57,3 M parámetros, 117 MB) está orientada a estos escenarios; Prism 140M se recomienda cuando hay GPU disponible.
- Experimentación con destilación de codificadores: el repositorio documenta métricas de similitud coseno por token frente al profesor, útil como referencia para trabajos de destilación de encoders.
- Evaluación comparativa de fidelidad de condicionamiento: las tablas de solapamiento de sprites (0,905 en los 391 prompts de test, 0,867 en prompts libres) permiten medir el impacto de sustituir el codificador original.
- Prototipado de interfaces de creación de sprites: el Space enlazado en la model card permite probar la codificación en vivo sin instalación.

## Benchmarks y rendimiento

Similitud coseno por token frente a T5Gemma-2b (versión 1 → versión 2, mayor es mejor):

| Conjunto de prueba | Prism 140M |
|---|---|
| Captions con las palabras nuevas | 0,900 → 0,978 |
| Prompts no vistos con palabras nuevas | 0,863 → 0,932 |
| Sujeto principal desplazado más tarde en el prompt | 0,945 → 0,957 |
| Cláusulas "wearing / holding" intercambiadas | 0,947 → 0,961 |
| Caída al mover el sujeto principal | −0,017 → −0,010 |
| Captions no vistos de la versión 1 | 0,9686 → 0,9699 |

Solapamiento de sprites frente a T5Gemma-2b:

| Tamaño | Parámetros | ONNX fp16 | Solapamiento, 391 prompts de test | Prompts libres |
|---|---:|---:|---:|---:|
| Prism 140M | 137,2 M | 277 MB | 0,905 | 0,867 |
| Prism 60M | 57,3 M | 117 MB | 0,893 | 0,860 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ONNX fp16 ocupa 277 MB, por lo que el consumo en memoria debería situarse en ese orden de magnitud más las activaciones.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que Prism 140M requiere una GPU disponible y que Prism 60M es la opción para CPU, WASM y las descargas más pequeñas.
- Cabe en GPU de consumo: sí, por tamaño (277 MB en fp16 ONNX); no se documentan pruebas en modelos concretos como RTX 4090.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, ONNX Runtime en Python y transformers.js con WebGPU en navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Salida | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Solstice Prism 140M | 137,2 M | `[64, 2304]` | Gemma Terms of Use | Hugging Face, ONNX, WebGPU |
| Solstice Prism 60M | 57,3 M | `[64, 2304]` | Gemma Terms of Use | Hugging Face, ONNX, WebGPU |
| T5Gemma-2b (profesor) | 2 B (codificador) | condicionamiento de Solstice | Gemma Terms of Use | Hugging Face |

El autor recomienda usar T5Gemma-2b cuando cabe en el entorno, Prism 140M cuando no cabe pero hay GPU, y Prism 60M para CPU, WASM y descargas mínimas. No se dispone de comparativas con otros codificadores destilados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo condicionamientos latentes para Solstice.
- Los sprites generados con Prism suelen coincidir con los de T5Gemma en sujeto y composición, pero difieren a menudo en detalles y paleta.
- Parte de la sensibilidad al orden de las palabras reside en el propio modelo de imagen: T5Gemma-2b también pierde detalles al reordenar cláusulas, por lo que ningún codificador puede corregirlo por completo.
- Entrenado sobre captions en inglés de pixel-art; el comportamiento en otros idiomas no está documentado.
- Licencia Gemma Terms of Use: existen restricciones y obligaciones específicas para uso comercial que deben revisarse antes de producción.
- Requiere `trust_remote_code=True` por el código personalizado del modelo.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero sí posible deriva semántica en el condicionamiento cuando el prompt se aleja de la distribución de entrenamiento.
- La versión 2 cambia la tabla de embeddings (57.785 filas); el código de carga debe respetar el nuevo `table_rows` de `config.json`.
- Las figuras y tablas de benchmarks principales se generaron con la versión 1; las métricas de la versión 2 se limitan a las tablas de similitud coseno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Variante Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Space de demostración WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Profesor T5Gemma-2b-2b-ul2: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Punto de partida T5Gemma-b-b-prefixlm: https://huggingface.co/google/t5gemma-b-b-prefixlm
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
