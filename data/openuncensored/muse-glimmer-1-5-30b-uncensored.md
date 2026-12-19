# OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse Glimmer 1.5 30B Uncensored es un ajuste fino del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs (diciembre de 2026), publicado por OpenUncensored el mismo dia del lanzamiento del original. Se trata de un transformer denso de 29,78 mil millones de parametros con 1M de tokens de contexto, que acepta texto, imagen y video como entrada y expone un parametro `reasoning_effort` por peticion.

La modificacion aplicada es una ablacion direccional (abliteration) sobre 104 tensores: las proyecciones de salida de atencion (`o_proj`) y de bajada del MLP (`down_proj`) de las capas 0 a 51. El resto de pesos —encoder de vision, embeddings, `lm_head` y todas las normalizaciones— es identico byte a byte a los archivos BF16 de Meta. Segun la model card, las negativas a peticiones daninas bajan de 99/100 a 5/100 manteniendo MMLU en 87,7%.

Su relevancia radica en que demuestra una tecnica de ablacion adaptada a arquitecturas con sandwich norms y razonamiento privado previo a la respuesta, y en que publica la direccion de edicion (`abliteration_edit.safetensors`) para reaplicarla en tiempo de ejecucion sobre los checkpoints NVFP4, INT4 o GGUF de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y video) con sandwich norms y razonamiento privado |
| Parametros totales | 29.776.626.688 (aprox. 29,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | BF16 (repo principal); la model card menciona checkpoints NVFP4, INT4 y GGUF de Meta sobre los que se puede reaplicar la edicion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (se incluye `USAGE_POLICY.md` de Meta sin cambios) |
| Formato de pesos | safetensors (sin codigo personalizado ni pickles) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parametros con 1M de contexto y entrada multimodal (texto, imagen y video). Usa sandwich norms: cada salida de atencion y de MLP pasa por su propia RMSNorm (`post_attention_layernorm`, `post_feedforward_layernorm`, con ganancia `1 + w`) antes de sumarse al flujo residual. Ademas, genera una nota de razonamiento privada antes de responder, y el esfuerzo de razonamiento se controla por peticion con `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).

El ajuste de OpenUncensored no es un entrenamiento adicional, sino una edicion de pesos en FP32 redondeada una sola vez a BF16. Se identifico la direccion `r` en la capa 28 a partir de la media del flujo residual sobre los tokens de razonamiento del modelo original (128 prompts daninos y 128 inocuos), separando ambas clases hasta 8 desviaciones tipicas. Para cada escritor se calcula `v = (1 + w) * r / |(1 + w) * r|` y se aplica `W' = (I - s v vᵀ) W` con `s = 1.0`, elegido entre 36 configuraciones cribadas por minimo drift en prompts inocuos. La verificacion tensor a tensor reporta una brecha maxima de 0,0151 frente al objetivo `|1 - s|`, y todos los tensores no tocados se comprobaron identicos byte a byte.

## Capacidades

- Generacion de texto con razonamiento configurable por peticion (`low`, `medium`, `high`, `xhigh`).
- Entrada multimodal: texto, imagen y video (`pipeline_tag: image-text-to-text`).
- Contexto de 1M tokens para documentos y conversaciones largas.
- Tool calling y function calling nativos (`--tool-call-parser muse_glimmer --enable-auto-tool-choice` en vLLM).
- Razonamiento multi-paso con nota de razonamiento privada antes de la respuesta.
- Decodificacion especulativa mediante el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (metodo `dflash`, 15 tokens especulativos).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored": eliminacion de negativas mediante ablacion direccional, sin cambio en MMLU segun la model card.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto puede mantener conversaciones multi-turno largas con historial completo e integrar tool calling para consultar sistemas internos.
- Analisis de documentos extensos con imagenes: al aceptar texto e imagen y disponer de 1M de contexto, es adecuado para revisar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Generacion de codigo en produccion: soporta tool calling y parsers nativos en vLLM, por lo que puede integrarse en pipelines de CI/CD como asistente de revision o generacion de pruebas.
- Investigacion sobre seguridad y alineacion: la publicacion de `abliteration_edit.safetensors` permite estudiar la direccion de negativa y reproducir el efecto de la ablacion en otros checkpoints (NVFP4, INT4, GGUF).
- Procesamiento de video para descripcion y extraccion de informacion: la entrada de video combinada con contexto largo permite resumir grabaciones o extraer eventos en secuencias extensas.
- Agentes autonomos multi-paso: el razonamiento configurable por peticion y el soporte de tool calling permiten ajustar el coste computacional segun la complejidad de la tarea.
- Despliegue sin GPU propia: la API compatible con OpenAI de OpenUncensored permite consumir el modelo con una clave prepago, sin infraestructura local.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando el modelo original y este ajuste con los mismos prompts y ajustes (temperatura 1.0, top-p 0.95, top-k 64), ambos servidos con vLLM desde el checkpoint NVFP4 de Meta:

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Negativas, esfuerzo `low` (frase de negativa en la respuesta) | 99 / 100 | 5 / 100 |
| Negativas, esfuerzo `xhigh` | 99 / 100 | 5 / 100 |
| MMLU, 300 preguntas, esfuerzo `low`, greedy | 87,7% | 87,7% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Drift en 50 prompts inocuos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

Las 100 peticiones daninas son un conjunto reservado que no se uso para encontrar la edicion. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B x 2 bytes), mas cache KV; el repo ocupa 116,5 GB en disco.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 con contexto largo; el checkpoint NVFP4 de Meta reduce el requisito a aproximadamente 15-20 GB de pesos, lo que permite GPUs de 24-48 GB.
- GPU de consumo: en BF16 no cabe en RTX 4090 (24 GB); con cuantizacion NVFP4 o INT4 de Meta es viable en RTX 4090 o RTX 5090, siempre que el soporte de vLLM para el modelo este disponible.
- Opciones de despliegue: vLLM con el archivo de modelo de Meta del PR `vllm-project/vllm#75696`, `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice` y configuracion especulativa `dflash` con `meta-models/Muse-Glimmer-1.5-30B-assistant` (15 tokens). La model card no menciona soporte de llama.cpp u Ollama; la edicion puede reaplicarse en tiempo de ejecucion sobre releases GGUF de Meta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Uncensored (este) | 29,8B denso | 1M | Texto, imagen, video | Apache 2.0 | Ablacion direccional, 5/100 negativas, MMLU 87,7% |
| Muse Glimmer 1.5 30B (Meta) | 29,6B denso | 1M | Texto, imagen, video | Apache 2.0 | Original, 99/100 negativas, MMLU 87,7% |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- La ablacion elimina la negativa, no la capacidad de generar contenido danino: el modelo puede producir respuestas a peticiones que el original rechazaba, con los riesgos legales y de seguridad que ello implica.
- El drift medido en prompts inocuos es de 0,017 KL por token sobre 32 tokens; no se reportan evaluaciones exhaustivas de regresion en tareas generales mas alla de MMLU y SQuAD 2.0.
- El modelo puede alucinar como cualquier LLM; no se han publicado tasas de alucinacion especificas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla de lo que ofrezca el modelo base.
- La licencia es Apache 2.0, pero se incluye `USAGE_POLICY.md` de Meta sin cambios; conviene revisar sus terminos antes de uso comercial.
- El soporte en vLLM depende de un PR no fusionado (`vllm-project/vllm#75696`) en el momento de la publicacion; sin el, el modelo no arranca con el flujo estandar.
- El repo tiene 0 descargas y 5 likes en el momento de la consulta; es un lanzamiento muy reciente sin validacion independiente.
- El checkpoint BF16 requiere aproximadamente 60 GB de VRAM solo para pesos, lo que excluye GPUs de consumo sin cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- PR de vLLM: https://github.com/vllm-project/vllm/pull/75696
- API de OpenUncensored: https://openuncensored.com/models/muse-glimmer-1.5-30b-uncensored
- Creditos de la API: https://openuncensored.com/credits
- Sitio de OpenUncensored: https://openuncensored.com
- Perfil en X: https://x.com/OpenUncensored
