# ThalisAI/solstice-prism-140m-t5gemma2b

## Resumen

Solstice Prism 140M (T5Gemma-2b) es un codificador de texto especializado desarrollado por ThalisAI. Su función es transformar indicaciones textuales (prompts) para generación de sprites pixel-art en una representación condicionada de forma `[64, 2304]` que consume el modelo de difusión Solstice 62M. Es, por tanto, un componente de un sistema mayor: no genera imágenes, sino que prepara las condiciones para que otro modelo lo haga.

El modelo se obtiene por destilación del codificador de T5Gemma-2b (google/t5gemma-2b-2b-ul2), partiendo de `google/t5gemma-b-b-prefixlm`. Con 159,26 millones de parámetros de pesos totales, logra aproximar la salida del codificador de 2B del maestro a aproximadamente un 6% de su tamaño, manteniendo la misma interfaz, tokenizador y formato de salida. Su relevancia radica en que puede ejecutarse íntegramente en el navegador mediante WebGPU y transformers.js (321 MB en fp16 ONNX), sin descarga sujeta a acceso restringido, lo que democratiza el uso de la familia Solstice en entornos web.

La versión actual (v3, de 25 de diciembre de 2026) amplía el vocabulario de 57.785 a 85.895 filas, elevando los parámetros de 137,4M a 159,0M, y añade robustez ante mayúsculas y errores tipográficos. El repositorio ocupa 5,3 GB por la inclusión de pesos en múltiples formatos. La licencia es la de los Términos de Uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (destilado de T5Gemma-2b, tipo UL2) |
| Parametros totales | 159.263.232 (159,0M; versión 3; 137,4M en v1/v2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportación ONNX fp16 de 321 MB) |
| Idiomas soportados | no disponible (prompts en inglés según los ejemplos y el vocabulario ampliado) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX (y formato transformers.js) |

Metadatos adicionales: pipeline `feature-extraction`, salida `[64, 2304]`, vocabulario de 85.895 filas, etiquetas del Hub `custom_code`, `text-encoder`, `distillation`, `pixel-art`, `onnx`, `webgpu`, `transformers.js`.

## Arquitectura y entrenamiento

Solstice Prism 140M es un encoder transformer derivado de T5Gemma, el modelo híbrido T5-Gemma de Google. En concreto, se destila a partir del codificador de `google/t5gemma-2b-2b-ul2` (maestro de 2B) y usa `google/t5gemma-b-b-prefixlm` como punto de partida. El objetivo de la destilación es reproducir las representaciones internas que el maestro produce para prompts de sprites pixel-art, de modo que el modelo pequeño (aproximadamente un 6% del tamaño del maestro) pueda sustituirlo en el pipeline de Solstice 62M sin cambiar la interfaz.

El entrenamiento se estructura en rondas: la versión 2 se destiló para prompts cortos o con orden de palabras distinto al de las leyendas de entrenamiento; la versión 3 se re-destiló con las leyendas del set de entrenamiento más reciente y un vocabulario mucho mayor. En la v3, la tabla de embeddings creció de 57.785 a 85.895 filas, añadiendo los tokens de las nuevas leyendas y las 50.000 palabras inglesas más frecuentes (en minúsculas y con mayúscula inicial), con filas nuevas inicializadas a partir de los embeddings propios de T5Gemma y entrenadas con un conjunto codificado por el maestro de palabras sueltas y frases cortas. Una quinta parte de cada lote de entrenamiento incluía leyendas con cambios de mayúsculas o errores de tecleo, codificadas por el maestro tal cual. Los tokens reservados de Gemma `<unused0>` a `<unused31>` tienen su propia fila para LoRAs y fine-tunes que necesiten trigger tokens sin significado previo. `config.json` incorpora el campo `table_rows`.

## Capacidades

- Codificación de texto puro: convierte un prompt en un tensor de condicionamiento de forma `[64, 2304]` consumible por Solstice 62M.
- Compatibilidad de interfaz total con T5Gemma-2b (mismo tokenizador, misma forma de salida, mismos inputs/outputs ONNX), lo que permite sustituir directamente al maestro en el pipeline.
- Robustez ante mayúsculas, minúsculas y errores tipográficos en el prompt (mejoras en las métricas de similitud coseno por token).
- Soporte de vocabulario ampliado para prompts con objetos nuevos o poco habituales, incluidos términos de fine-tunes y LoRAs.
- Tokens trigger reservados (`<unused0>` a `<unused31>`) para entrenar nuevos significados sin interferencias.
- Inferencia en navegador con WebGPU vía transformers.js, sin GPU dedicada ni descarga con gating.
- No es un modelo de generación de texto conversacional ni de razonamiento: no produce texto ni imágenes, solo embeddings de condicionamiento.

## Casos de uso

- Generación de sprites pixel-art en el navegador: usar Solstice Prism 140M junto con Solstice 62M en una aplicación web con WebGPU para permitir al usuario escribir un prompt y obtener un sprite sin instalar nada ni descargar pesos con gating.
- Integración en el pipeline de Solstice 62M: sustituir al codificador T5Gemma-2b en producción para reducir el coste de memoria y el tiempo de carga, aprovechando la compatibilidad total de interfaz.
- Fine-tunes y LoRAs con objetos nuevos: gracias a las 85.895 filas del vocabulario y a la inicialización desde T5Gemma de las filas añadidas, permite prompts con términos no vistos en el entrenamiento sin caer en el token desconocido.
- LoRAs con trigger tokens: usar los tokens `<unused0>`–`<unused31>` como disparadores de estilo o concepto específicos en fine-tunes, algo que no funciona en el maestro T5Gemma-2b porque sus filas para esos tokens son casi idénticas.
- Herramientas de editor de assets para juegos: embeber el encoder en un editor de sprites basado en web (transformers.js + ONNX) para que artistas o desarrolladores generen variaciones condicionadas por texto en tiempo real.
- Experimentación académica con destilación de encoders: usar el par maestro/alumno (T5Gemma-2b vs. Prism 140M) y las métricas coseno por token como caso de estudio reproducible de destilación de representaciones con vocabulario extendido.
- Exploración del Atlas de embeddings y la biblioteca de prompts de Solstice: los prompts del ecosistema Solstice se pueden probar y relacionar con los embeddings producidos por Prism 140M en los atlas alojados por ThalisAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K). La model card sí reporta métricas de fidelidad por similitud coseno de tokens frente al maestro T5Gemma-2b (versión 2 → versión 3, valores más altos = más cercano):

| Conjunto de prueba | Prism 140M (v2 → v3) |
|---|---|
| Leyendas con mayúsculas, tal cual | 0,938 → 0,942 |
| Leyendas con errores tipográficos | 0,952 → 0,954 |
| Las mismas leyendas en minúsculas | 0,975 → 0,974 |
| Todos los 346 prompts de prueba no vistos | 0,966 → 0,968 |
| Leyendas held-out, cláusulas en orden de leyenda | 0,962 → 0,968 |
| Sujeto principal movido más tarde en el prompt | 0,953 → 0,959 |
| Prompts cortos para objetos no vistos | 0,983 → 0,983 |

Solapamiento de sprites con los de T5Gemma sobre los prompts de prueba no vistos: 0,906 → 0,906. Algunos conjuntos perdieron 0,0012 o menos en la v3 (prompts de color y dirección, prompts cortos de exhibición, nombres de objeto en solitario, prompts cortos para objetos no vistos, leyendas en minúsculas).

## Requisitos de hardware

- VRAM estimada: el modelo tiene 159,26M parámetros; en fp32 (safetensors) serían aproximadamente 637 MB, en fp16 alrededor de 318 MB (la exportación ONNX fp16 ocupa 321 MB). No se recomienda cuantización inferior por falta de artefactos publicados.
- GPU recomendadas: cualquier GPU con WebGPU (para la ruta ONNX/transformers.js). En servidor, cabe holgadamente en una única GPU consumer; no requiere A100, H100 ni similares.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM libre, incluidas iGPU con WebGPU y la serie RTX 20/30/40 de NVIDIA.
- Opciones de despliegue: transformers (safetensors con `trust_remote_code=True`), ONNX Runtime, transformers.js con WebGPU, Hugging Face Spaces (existe un Space oficial vinculado). No se ha publicado soporte específico para vLLM, llama.cpp, Ollama ni TGI, dado que el pipeline es `feature-extraction`, no generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Salida / tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 140M (este) | 159,0M | Codificación `[64, 2304]` para Solstice 62M | no disponible | Gemma Terms | Hub y Space web |
| Solstice Prism 60M | 71,9M | Mismo `[64, 2304]` para Solstice 62M | no disponible | Gemma Terms | Hub |
| T5Gemma-2b (maestro) | 2B (codificador) | Codificación para Solstice 62M | no disponible | Gemma Terms | Hub |
| google/t5gemma-b-b-prefixlm | modelo base | PrefixLM T5Gemma | no disponible | Gemma Terms | Hub |

Comparativa conceptual: Prism 140M es la variante de mayor tamaño de la familia Prism y la más fiel al maestro T5Gemma-2b, mientras que Prism 60M es la opción más ligera. Frente al maestro, Prism 140M reduce el tamaño a ~8% del total de parámetros (o "aproximadamente un 6%" según la model card) con una fidelidad coseno por token de entre 0,942 y 0,983 según el conjunto de prueba.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto conversacional, código, matemáticas ni generación de imágenes fuera del pipeline Solstice. Su pipeline es `feature-extraction`.
- Dependencia total de Solstice 62M: la salida `[64, 2304]` solo tiene sentido para ese modelo de difusión; no es un encoder generalista.
- Efecto del cambio de versión: las filas nuevas del vocabulario (v3) cambian el comportamiento respecto a v1/v2; para reproducir resultados antiguos hay que fijar `revision="c4b1c9943440a26b4a4bf823a5a264831de9ab0b"` en el modelo y el tokenizador.
- Tokens reservados: `<unused0>`–`<unused31>` no significan nada hasta que un LoRA o fine-tune los entrena; otros `<unusedN>` se leen como token desconocido.
- Vocabulario inglés: las 50.000 palabras añadidas son inglesas; el soporte multilingüe no está documentado ni garantizado.
- Licencia Gemma: el uso comercial y distribución están sujetos a los Términos de Uso de Gemma, con las condiciones de uso restringido que incluyen.
- Se requiere `trust_remote_code=True` para cargar el modelo (etiqueta `custom_code`).
- Riesgo de deriva semántica: las métricas de similitud frente al maestro son altas (>0,94) pero no perfectas; prompts muy alejados de las leyendas de entrenamiento pueden producir condicionamientos degradados.
- Tamaño del repositorio: 5,3 GB por acumular varias versiones y formatos; la descarga completa no es necesaria si solo se usa el ONNX o el safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Space de demo en navegador: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Variante pequeña Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Maestro T5Gemma-2b: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Modelo base T5Gemma-b-b-prefixlm: https://huggingface.co/google/t5gemma-b-b-prefixlm
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Atlas de LoRAs de Solstice: https://thalismind.github.io/solstice-lora-atlas/
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Biblioteca de prompts de Solstice: https://thalismind.github.io/solstice-prompt-library/
