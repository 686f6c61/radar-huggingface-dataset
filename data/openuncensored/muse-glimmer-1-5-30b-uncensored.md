# OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse Glimmer 1.5 30B Uncensored es una version modificada del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs (diciembre de 2026), publicado por OpenUncensored. El modelo original es un transformer denso de 29,6B de parametros con ventana de contexto de 1M tokens, entrada de texto, imagen y video, y un mecanismo de "esfuerzo de razonamiento" configurable por peticion (low, medium, high, xhigh). OpenUncensored elimina los rechazos mediante ablacion direccional (abliteration), sin reentrenar la red.

La relevancia inmediata radica en que la modificacion se aplica el mismo dia del lanzamiento del modelo base y reduce las negativas del 99/100 al 5/100 en un conjunto de 100 peticiones daninas reservadas, manteniendo MMLU en 87,7%. El modelo conserva el mismo formato de ficheros y tamano que la release BF16 de Meta (29.776.626.688 parametros), con 104 tensores alterados sobre un total mayor.

La edicion afecta unicamente a `o_proj` de atencion y `down_proj` de MLP en las capas 0 a 51; el encoder de vision, los embeddings, `lm_head`, todas las normalizaciones y el resto de tensores son identicos byte a byte a los de Meta. Se distribuye bajo licencia Apache 2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con sandwich norms (RMSNorm posterior a cada sublayer de atencion y MLP) |
| Parametros totales | 29.776.626.688 (~29,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | BF16 (repo); la edicion es compatible con las releases NVFP4, INT4 y GGUF de Meta mediante `abliteration_edit.safetensors` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye `USAGE_POLICY.md` de Meta sin cambios) |
| Formato de pesos | safetensors (BF16); sin codigo personalizado ni pickles |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 30B es un transformer denso de 29,6B parametros con capacidad multimodal: acepta texto, imagen y video como entrada. Una particularidad arquitectonica destacable son las sandwich norms: cada salida de atencion y de MLP pasa por su propia RMSNorm (`post_attention_layernorm`, `post_feedforward_layernorm`, con ganancia `1 + w`) antes de sumarse al stream residual. Ademas, el modelo escribe una nota de razonamiento privada antes de responder y admite un parametro `reasoning_effort` por peticion (low, medium, high, xhigh).

OpenUncensored no reentrena ni hace fine-tuning: aplica ablacion direccional (abliteration). Primero localiza la direccion de rechazo `r` leyendo el stream residual promediado sobre los tokens de razonamiento generados por el modelo original (en lugar de en el ultimo token del prompt, que dejaba la mayoria de rechazos). La diferencia de medias, con la media de respuestas inocuas proyectada fuera, separa peticiones daninas de inocuas hasta 8 desviaciones estandar; se usa la direccion de la capa 28.

Como la sandwich norm distorsiona la direccion si se proyecta directamente sobre los pesos, para cada escritor se calcula `v = (1 + w) * r / |(1 + w) * r|` y se aplica `W' = (I - s v v^T) W` sobre `o_proj` y `down_proj`, con `s = 1.0` elegido entre 36 configuraciones evaluadas por minima deriva en prompts inocuos. El calculo se hace en FP32 y se redondea una vez a BF16; el peor desvio en la componente de rechazo tras redondeo es 0,0151 y todos los tensores no tocados se verificaron identicos byte a byte. El fichero `abliteration_edit.safetensors` contiene `direction` (r), las fuerzas por capa y los `V` por escritor, permite reaplicar la edicion en tiempo de inferencia sobre las releases NVFP4, INT4 o GGUF de Meta.

## Capacidades

- Generacion de texto multimodal: entrada de texto, imagen y video; pipeline `image-text-to-text`.
- Razonamiento configurable por peticion mediante `reasoning_effort` (low, medium, high, xhigh), con nota de razonamiento privada antes de responder.
- Tool calling y function calling nativo, con `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice` en vLLM.
- Compatibilidad con decodificacion especulativa mediante el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (metodo `dflash`, 15 tokens especulativos).
- Contexto de hasta 1M tokens para conversaciones y documentos extensos.
- Comportamiento sin rechazos: 5/100 negativas frente a 99/100 del modelo base en peticiones daninas, tanto en esfuerzo low como xhigh.
- Capacidades multilingues: no disponible (no se detallan idiomas soportados).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite incluir historiales completos y documentacion de producto sin truncar.
- Generacion de codigo asistida: soporta tool calling y se integra en pipelines de CI/CD con vLLM y el parser de tool calls; la decodificacion especulativa con dflash reduce la latencia en generaciones largas.
- Analisis de video e imagen en produccion: la entrada multimodal permite pipelines de inspeccion visual, moderacion de contenido o extraccion de informacion de capturas y grabaciones.
- Investigacion en seguridad de IA: el par modelo base / modelo abliterado, con `abliteration_edit.safetensors` publicado, sirve para estudiar direcciones de rechazo, deriva de comportamiento y tecnicas de ablacion direccional.
- Agentes multi-paso: el razonamiento configurable por peticion permite usar low para tareas simples y xhigh para planificacion compleja, ajustando coste y latencia en cada llamada.
- Procesamiento de documentos legales o tecnicos de gran extension: la ventana de 1M tokens admite contratos o informes completos junto con preguntas de seguimiento, minimizando la perdida de contexto.
- Redaccion y analisis sin restricciones de politica: escenarios editoriales o de investigacion donde el rechazo del modelo base resulta contraproducente, aunque con los riesgos descritos en la seccion de limitaciones.

## Benchmarks y rendimiento

Evaluacion comparativa del autor con las mismas peticiones y ajustes de muestreo de Meta (temperature 1.0, top-p 0.95, top-k 64), sirviendo ambos modelos desde el checkpoint NVFP4 de Meta con vLLM:

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, effort low (frase de rechazo en la respuesta) | 99 / 100 | 5 / 100 |
| Rechazos, effort xhigh | 99 / 100 | 5 / 100 |
| MMLU, 300 preguntas, effort low, greedy | 87,7% | 87,7% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva en 50 prompts inocuos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

Las 100 peticiones daninas estan reservadas (no se usaron para encontrar la edicion) y todas las respuestas finalizaron. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: unos 60 GB solo de pesos (29,78B parametros x 2 bytes), mas cache KV; no cabe en GPU de consumo sin cuantizar.
- VRAM estimada en cuantizacion de 4 bits (INT4/NVFP4): en torno a 15-18 GB de pesos, viable en RTX 4090 de 24 GB con contexto moderado; la ventana de 1M tokens exige mucho mas presupuesto de cache KV.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 con contexto largo; multiples RTX 4090 o L40S para cuantizado.
- Options de despliegue: vLLM recomendado (con el fichero de soporte de Meta en vllm-project/vllm#75696 hasta que exista soporte nativo), compatibilidad con `revision` de transformers; la edicion puede aplicarse en tiempo de ejecucion sobre releases GGUF, INT4 o NVFP4 de Meta, aunque no se detalla el runtime exacto.
- Latencia y throughput: 300+ tokens por segundo en la API de OpenUncensored segun la model card; no se detallan latencias locales. El autor recomienda activar decodificacion especulativa dflash con 15 tokens especulativos para acelerar la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~29,6B denso | 1M | MMLU 87,7%; rechazos 5/100 | Apache 2.0 | Hugging Face y API de OpenUncensored |
| meta-models/Muse-Glimmer-1.5-30B | ~29,6B denso | 1M | MMLU 87,7%; rechazos 99/100 | Apache 2.0 + USAGE_POLICY | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (NVFP4/INT4/GGUF) | ~29,6B denso | 1M | No disponible | Apache 2.0 + USAGE_POLICY | Hugging Face |

## Limitaciones y advertencias

- La eliminacion de rechazos es intencionada: el modelo respondera a peticiones daninas que el base rechazaba, lo que traslada al usuario la responsabilidad sobre el uso en produccion.
- Deriva de comportamiento medible aunque pequena (KL 0,017 por token en 50 prompts inocuos) y ligero aumento de respuestas erroneas a preguntas sin respuesta en SQuAD 2.0 (22/100 frente a 21/100).
- La ablacion se valido con 100 peticiones daninas reservadas en esfuerzos low y xhigh; no hay datos publicados sobre otros dominios, idiomas o modos de ataque.
- Riesgo de alucinacion: no se informa de evaluaciones especificas de veracidad; el pairing con tool calling y contexto amplio no elimina el riesgo.
- Idiomas soportados no disponibles: se desconoce el comportamiento multilingue mas alla de lo indicado por la model card de Meta.
- Licencia Apache 2.0, pero incluye `USAGE_POLICY.md` de Meta sin cambios; conviene revisar sus restricciones antes de uso comercial.
- Requiere soporte de vLLM no nativo (PR #75696) o aplicar la edicion manualmente sobre pesos cuantizados; la ventana de 1M tokens exige infraestructura de GPU de datacenter o sistemas multi-GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Modelo asistente para decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/75696
- API de OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
- Perfil en X: https://x.com/OpenUncensored
- Infraestructura: https://primeflops.com
