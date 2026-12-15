# waddie/cloudmini-3.2-FP8

## Resumen

cloudmini-3.2-FP8 es una cuantización dinámica en FP8 del modelo multimodal cloudmini-3.2, publicada por el usuario waddie en Hugging Face. Se trata de un modelo de tipo image-text-to-text, construido sobre la familia de arquitecturas Gemma 4 (tag `gemma4`), orientado a conversación, uso de herramientas (tool-use) y procesamiento conjunto de imagen y texto. El modelo base cuenta con aproximadamente 7.941 millones de parámetros según los metadatos del Hub.

La variante FP8 emplea el formato `compressed-tensors` con esquema `FP8_DYNAMIC` y está diseñada específicamente para servir el modelo en GPUs de 24 GB de las generaciones Ada y Hopper (L4, L40S, H100), reduciendo el streaming de pesos activos por token de 9,29 GB en BF16 a 5,40 GB en FP8. La cuantización afecta a 258 capas lineales de los bloques del modelo de lenguaje, mientras que las capas críticas para la precisión (embeddings, lm_head, Per-Layer Embeddings, normas, layer_scalar y el vision_tower completo) se mantienen en BF16 exacto, preservando el OCR multimodal sobre imágenes PNG.

Su relevancia radica en que permite desplegar un modelo multimodal de casi 8.000 millones de parámetros con capacidades de tool calling en hardware de gama media-profesional (L4, L40S) sin sacrificar la torre de visión, lo que lo hace atractivo para pipelines de inferencia con restricciones de VRAM y coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4 |
| Parametros totales | 7.941.100.874 (~7,94 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinámico (`compressed-tensors` `FP8_DYNAMIC`): 258 lineales en `float8_e4m3fn` por fila con activaciones dinámicas por token; capas críticas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 12,0 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer multimodal de la familia Gemma 4, con un bloque de lenguaje y una torre de visión (`vision_tower`) que procesa entradas de imagen junto con texto. La cuantización FP8 se aplica a 258 capas lineales del modelo de lenguaje: las proyecciones `q/k/v/o_proj` de atención y `gate/up/down_proj` del MLP, cuantizadas a `float8_e4m3fn` por fila con activaciones dinámicas por token. Se mantienen en BF16 exacto las capas sensibles a la precisión: `embed_tokens`/`lm_head` (con pesos atados), Per-Layer Embeddings (PLE), `layer_scalar`, las normas y la torre de visión completa, lo que preserva el OCR multimodal sobre PNG.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de entrenamiento específicas más allá de los componentes arquitectónicos mencionados (PLE, layer_scalar) y el soporte de `kv-sharing-fast-prefill` y prefix caching en el serving con vLLM.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento multimodal imagen-texto: entrada de imágenes con texto, con OCR sobre PNG preservado gracias a la torre de visión en BF16.
- Uso de herramientas y function calling (tag `tool-use`), con parser de tool calls específico `gemma4` en vLLM.
- Razonamiento multi-paso y flujos de agente compatibles con `--enable-auto-tool-choice`.
- Soporte de prefix caching y `kv-sharing-fast-prefill` para acelerar prompts repetidos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modos especiales (thinking, audio, vídeo): no disponibles; la configuración de serving de ejemplo limita las modalidades a `{"image":1,"video":0,"audio":0}`.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas o imágenes (por ejemplo, facturas o pantallas de error) y el modelo responde con texto, aprovechando la torre de visión en BF16 para mantener la calidad de OCR.
- Extracción de datos de documentos escaneados: al preservar el `vision_tower` en precisión completa, es adecuado para pipelines de OCR sobre PNG (tickets, formularios, etiquetas) combinados con salida estructurada mediante tool calling.
- Agentes con function calling en producción: el soporte de `--enable-auto-tool-choice` y el parser `gemma4` permiten integrar el modelo en orquestadores de agentes que invocan APIs externas en varios pasos.
- Asistente de soporte técnico con imágenes: diagnóstico de errores a partir de capturas de pantalla, con respuestas guiadas y llamadas a herramientas internas de ticketing.
- Serving de bajo coste en GPUs de 24 GB: el formato FP8 reduce el streaming de pesos por token de 9,29 GB a 5,40 GB, lo que permite desplegar el modelo en L4 o L40S con vLLM y prefix caching para cargas de inferencia concurrentes.
- Clasificación y moderación de contenido imagen-texto: uso del modelo como componente de un pipeline que evalúa pares imagen-texto y devuelve etiquetas o decisiones estructuradas.
- Prototipado de aplicaciones multimodales en investigación: al ser una cuantización con licencia Apache 2.0, facilita experimentación y evaluación comparativa frente al modelo base en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 12,0 GB en safetensors; el streaming de pesos activos por token es de 5,40 GB en FP8 frente a 9,29 GB en BF16. Con overhead de KV cache y activaciones, encaja en GPUs de 24 GB.
- GPUs recomendadas por el autor: L4, L40S y H100 (generaciones Ada y Hopper).
- Cabe en GPU de consumo: no se indica explícitamente; por tamaño (12 GB de pesos) sería viable en GPUs de 24 GB como RTX 4090, aunque el autor no lo confirma.
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--kv-sharing-fast-prefill`, `--enable-prefix-caching` y límite de modalidades multimedia). Otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cloudmini-3.2-FP8 (este) | ~7,94 mil millones | no disponible | FP8 (`compressed-tensors`), safetensors | apache-2.0 | Cuantización FP8 del base, visión en BF16 |
| cloudmini-3.2 (base) | ~7,94 mil millones | no disponible | BF16, safetensors | no disponible en la información | Modelo base sin cuantizar; streaming de 9,29 GB/token |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la información |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo multimodal, existe riesgo inherente en tareas de OCR y extracción de datos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `waddie/cloudmini-3.2`, que no se detalla en la información disponible.
- La cuantización FP8 puede introducir degradación en tareas sensibles a la precisión; el autor mitiga esto manteniendo en BF16 las capas críticas y la torre de visión, pero no se publican evaluaciones comparativas frente al base.
- La configuración de serving de ejemplo limita las modalidades a una imagen por prompt (`"image":1,"video":0,"audio":0`); el soporte real de vídeo y audio no está confirmado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- No se documentan opciones de despliegue fuera de vLLM (llama.cpp, Ollama, TGI), lo que puede limitar su uso en entornos no soportados por `compressed-tensors`.

## Enlaces

- Hugging Face: https://huggingface.co/waddie/cloudmini-3.2-FP8
- Modelo base: https://huggingface.co/waddie/cloudmini-3.2
- Documentación de `compressed-tensors`: no disponible en la información proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
