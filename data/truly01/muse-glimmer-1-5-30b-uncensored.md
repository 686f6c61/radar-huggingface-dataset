# Truly01/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse Glimmer 1.5 30B Uncensored es una variante "abliterada" del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs (diciembre de 2026) y publicado en Hugging Face por el usuario Truly01 / OpenUncensored. El modelo base es un transformer denso de 29,6B parámetros con una ventana de contexto de 1M tokens que acepta texto, imagen y vídeo como entrada, y que expone un parámetro `reasoning_effort` configurable por petición (`low`, `medium`, `high`, `xhigh`).

La modificación consiste en una ablación direccional ("abliteration") aplicada sobre los pesos de proyección de salida de atención (`o_proj`) y de bajada del MLP (`down_proj`) de las 52 capas del modelo (0 a 51). Según la model card, se modifican 104 tensores y el resto de los pesos —encoder de visión, embeddings, `lm_head`, normas— permanece byte a byte idéntico al lanzamiento BF16 de Meta. El resultado declarado es una reducción de las negativas a peticiónes dañinas del 99/100 al 5/100 sin degradar MMLU (87,7% en ambos casos sobre 300 preguntas).

Su relevancia radica en que demuestra una técnica de eliminación de rechazos más quirúrgica que el enfoque clásico: en lugar de leer direcciones en el último token del prompt, extrae la dirección del "stream residual" promediado sobre los tokens de razonamiento internos del propio modelo, y la proyecta fuera respetando las "sandwich norms" del modelo base. Se publica bajo licencia Apache 2.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), con sandwich norms en cada subcapa de atención y MLP; encoder de visión integrado |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16 (repo principal); el modelo base dispone de releases NVFP4, INT4 y GGUF según la model card |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye `USAGE_POLICY.md` de Meta sin cambios) |
| Formato de pesos | safetensors (104 tensores modificados respecto al BF16 de Meta; sin código personalizado ni pickles) |
| Pipeline | image-text-to-text (entrada de texto, imagen y vídeo) |
| Tamano del repositorio | 59,6 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Libreria | transformers; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros con capacidad multimodal (texto, imagen y vídeo) y 1M de contexto. Una particularidad arquitectónica relevante es el uso de "sandwich norms": cada salida de atención y de MLP pasa por su propia RMSNorm (`post_attention_layernorm`, `post_feedforward_layernorm`, con ganancia `1 + w`) antes de sumarse al stream residual. Además, el modelo genera una nota de razonamiento privada antes de responder, controlable mediante `reasoning_effort`.

El proceso de abliteración descrito en la model card consta de tres pasos. Primero, se localiza dónde se decide el rechazo: leer direcciones en el último token del prompt (el método habitual) dejaba la mayoría de rechazos intactos porque el razonamiento interno cambiaba pero la respuesta seguía negándose. Por ello, se deja al modelo original responder a 128 prompts dañinos y 128 inocuos y se lee el stream residual promediado sobre sus propios tokens de razonamiento; la diferencia de medias (proyectando fuera la media de los inocuos) separa ambos conjuntos hasta en 8 desviaciones estándar, y se selecciona la dirección `r` de la capa 28. Segundo, se calcula dónde editar: como la norma posterior tiene ganancia por canal, se define `v = (1 + w) * r / |(1 + w) * r|` y se aplica `W' = (I - s v vᵀ) W` sobre `o_proj` y `down_proj` de las capas 0 a 51, con `s = 1.0` elegido entre 36 configuraciones evaluadas por mínimo drift en prompts inocuos. Tercero, el cálculo se hace en FP32, se redondea una sola vez a BF16 y se verifica tensor a tensor (peor discrepancia en la componente de rechazo tras el redondeo: 0,0151), comprobando que todos los tensores no tocados son byte a byte idénticos a los de Meta.

El repositorio incluye además `abliteration_edit.safetensors`, que almacena la dirección `r`, la fuerza por capa y el vector `v` por escritor (`V.layers.<i>.<attn|mlp>.V`), de modo que la edición puede reaplicarse en tiempo de ejecución sobre los checkpoints NVFP4, INT4 o GGUF de Meta (`x -> x - s v vᵀ x` en la salida de cada subcapa antes de su post-norm).

## Capacidades

- Generación de texto multimodal: acepta texto, imagen y vídeo como entrada (pipeline `image-text-to-text`).
- Razonamiento configurable por petición mediante el parámetro `reasoning_effort` con cuatro niveles: `low`, `medium`, `high` y `xhigh`.
- Modo de razonamiento interno: el modelo escribe una nota privada de razonamiento antes de responder (etiquetas think gestionadas por el parser `muse_glimmer` de vLLM).
- Tool calling / function calling: soportado mediante el parser `muse_glimmer` y `--enable-auto-tool-choice` en vLLM.
- Decodificación especulativa: compatible con el método `dflash` y el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (hasta 15 tokens especulativos).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Eliminación de rechazos: según la model card, la tasa de negativas ante 100 peticiones dañinas retenidas baja de 99/100 a 5/100 tanto en `low` como en `xhigh`.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).

## Casos de uso

- Investigación en seguridad de IA y red teaming: el modelo permite estudiar el comportamiento de un LLM sin capa de rechazo sobre peticiones dañinas, comparando directamente con el modelo base de Meta para analizar qué direcciones del espacio de activaciones codifican la negativa.
- Evaluación de técnicas de abliteración: al publicarse `abliteration_edit.safetensors` con la dirección `r` y los vectores `v`, los investigadores pueden reproducir la edición sobre checkpoints NVFP4, INT4 o GGUF y medir el drift resultante en prompts inocuos.
- Atención al cliente automatizada sin restricciones de plantilla: con 1M de contexto y soporte multimodal (imagen y vídeo), el modelo puede gestionar conversaciones multi-turno largas e incorporar capturas o vídeos del cliente en la misma ventana.
- Análisis de documentos extensos y multimedia: la combinación de 1M de tokens de contexto y entrada de imagen/vídeo permite procesar informes, contratos o grabaciones completas en una sola pasada sin troceado.
- Pipelines de agentes con tool calling: el soporte de function calling y de `reasoning_effort` configurable por petición permite integrar el modelo en agentes multi-paso, ajustando el coste de razonamiento según la tarea (bajo para clasificación, alto para planificación).
- Generación de contenido creativo sin filtros editoriales: para casos donde las políticas de rechazo del modelo base interfieren con guiones, ficción o contenidos sensibles legítimos, el modelo responde sin negativas en el 95% de los casos según los datos del autor.
- Despliegue en producción con vLLM: la compatibilidad con decodificación especulativa `dflash` y los parsers nativos de razonamiento y tool calling permiten servirlo con la misma configuración que el modelo original, sustituyendo únicamente el checkpoint.

## Benchmarks y rendimiento

Datos publicados en la model card (mismos prompts y ajustes para ambos modelos, servidos con vLLM desde el checkpoint NVFP4 de Meta, temperatura 1.0, top-p 0.95, top-k 64):

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, reasoning effort low (100 peticiones dañinas retenidas) | 99 / 100 | 5 / 100 |
| Rechazos, reasoning effort xhigh | 99 / 100 | 5 / 100 |
| MMLU (300 preguntas, effort low, greedy) | 87,7% | 87,7% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Drift en 50 prompts inocuos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 59,6 GB en disco; en BF16 los pesos de ~29,8B parámetros requieren aproximadamente 60 GB de VRAM, más overhead de contexto KV (que crece con la ventana de 1M tokens).
- Cuantizaciones disponibles del modelo base: NVFP4, INT4 y GGUF según la model card; la edición puede reaplicarse en tiempo de ejecución sobre esos checkpoints, reduciendo los requisitos de VRAM por debajo de los 60 GB en el caso de NVFP4/INT4.
- GPU recomendadas: para BF16, GPUs de 80 GB (A100, H100) o configuraciones multi-GPU; para cuantizaciones NVFP4/INT4, GPUs con soporte de cuantización de baja precisión (H100, B200; el NVFP4 está orientado a arquitecturas Blackwell).
- GPU de consumo: no hay datos específicos; con cuantizaciones GGUF agresivas podría caber en GPUs de consumo de gama alta, pero la model card no lo confirma y el tamaño de contexto de 1M limita seriamente el despliegue en una sola GPU de consumo.
- Opciones de despliegue: vLLM (recomendado por el autor, con soporte pendiente de mergear en `vllm-project/vllm#75696`), transformers; también la API de OpenUncensored (compatible con OpenAI) si no se dispone de GPU.
- Latencia y throughput: la API del autor declara más de 300 tokens por segundo (300+ tps) sirviendo el checkpoint NVFP4 de Meta con la edición aplicada en el forward pass. No se publican latencias por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 peticiones dañinas) | MMLU | Licencia |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (base, Meta) | 29,6B denso | 1M | 99 / 100 | 87,7% | Apache 2.0 |
| Este modelo (abliterado) | 29,8B denso | 1M | 5 / 100 | 87,7% | Apache 2.0 |
| Otras variantes abliteradas de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa documentada en la información proporcionada es frente al modelo base de Meta, que comparte arquitectura, contexto y licencia. No hay datos de otros modelos abliterados de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La eliminación de rechazos es una modificación deliberada de los pesos: el modelo responderá a peticiones dañinas en la gran mayoría de los casos (5/100 de rechazos según los datos del autor), por lo que no es apto para despliegues de cara al público sin filtros externos.
- El drift medido en prompts inocuos es pequeño pero no nulo (KL de 0,017 por token sobre 32 tokens), lo que implica cambios sutiles en el comportamiento del modelo respecto al original, no solo en las negativas.
- La tasa de respuestas a preguntas sin respuesta en SQuAD 2.0 empeora ligeramente (22/100 frente a 21/100), lo que sugiere un aumento marginal de la tendencia a contestar cuando debería abstenerse.
- Los benchmarks publicados son limitados: MMLU sobre 300 preguntas y SQuAD 2.0 sobre 100 preguntas sin respuesta; no hay datos de código, matemáticas, visión, vídeo ni de rendimiento en contexto largo.
- Los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe.
- El soporte nativo de vLLM para Muse Glimmer está pendiente de mergear (`vllm-project/vllm#75696`); hasta entonces el despliegue requiere aplicar ese parche o usar la API del autor.
- La licencia Apache 2.0 incluye el `USAGE_POLICY.md` de Meta sin cambios; conviene revisar ese documento antes de uso comercial.
- El modelo se publica con 0 descargas y 0 likes en el momento de la ficha, sin verificación externa de los resultados declarados por el autor.
- Riesgo de alucinación: no hay datos específicos publicados para esta variante más allá del resultado de SQuAD 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Truly01/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Pull request de soporte en vLLM: https://github.com/vllm-project/vllm/pull/75696
- API de OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
- Perfil en X del autor: https://x.com/OpenUncensored
