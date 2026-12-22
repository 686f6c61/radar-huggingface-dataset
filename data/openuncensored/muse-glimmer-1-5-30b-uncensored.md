# OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una variante de ajuste fino (finetune) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el colectivo OpenUncensored el 18 de diciembre de 2026, el mismo dia del lanzamiento del modelo base. Se trata de un modelo denso de 29,6B de parametros (29.776.626.688 pesos en el Hub) con ventana de contexto de 1M de tokens, entrada de texto, imagen y video, y un parametro de esfuerzo de razonamiento (`reasoning_effort`) configurable por peticion.

La modificacion aplicada es una ablacion direccional (abliteration) que elimina la direccion de rechazo del espacio residual del modelo, reduciendo las negativas ante peticiones daninas del 99/100 al 5/100 sin alterar el rendimiento en MMLU (87,7% en ambos casos). El modelo se distribuye en safetensors BF16 con la misma estructura de archivos que la publicacion original de Meta, sin codigo personalizado ni pickles, y es compatible con vLLM, incluyendo decodificacion especulativa con el modelo asistente oficial.

Su relevancia radica en que demuestra una tecnica de ablacion mas precisa que la habitual (basada en la lectura del estado residual durante los tokens de razonamiento, no en el ultimo token del prompt), aplicada a un modelo multimodal de contexto muy largo, lo que permite usarlo en tareas de investigacion sobre seguridad, red teaming y evaluacion de modelos sin las restricciones de rechazo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen, video) con sandwich norms; detalles internos de capas no disponibles |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | BF16 (publicacion principal); el modelo base dispone de checkpoints NVFP4, INT4 y GGUF segun la model card |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el modelo base es de Meta) |
| Licencia | Apache 2.0 (incluye USAGE_POLICY.md de Meta sin cambios) |
| Formato de pesos | safetensors (BF16); 104 tensores modificados respecto al original |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B de parametros con capacidad multimodal: acepta texto, imagenes y video como entrada. Emplea "sandwich norms", es decir, cada salida de atencion y de MLP pasa por su propia RMSNorm (`post_attention_layernorm`, `post_feedforward_layernorm`, con ganancia `1 + w`) antes de sumarse al flujo residual. El modelo genera una nota de razonamiento privada antes de responder y admite un parametro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh` que controla el presupuesto de tokens de razonamiento (hasta 4.096 tokens en `low` y hasta 8.192 en `xhigh` segun los experimentos de la model card).

El ajuste de OpenUncensored no es un entrenamiento adicional, sino una edicion de pesos por ablacion direccional. Se identifico la direccion de rechazo `r` leyendo el flujo residual promediado sobre los tokens de razonamiento del propio modelo (no en el ultimo token del prompt, receta habitual que resulto ineficaz aqui), en la capa 28. Para cada escritor de capas 0 a 51 se proyecta fuera esa direccion de `o_proj` y `down_proj` con `W' = (I - s v v^T) W`, donde `v` compensa la ganancia por canal de la sandwich norm. Se eligio `s = 1.0` entre 36 configuraciones evaluadas como la de menor deriva (KL de 0,017 por token sobre 50 prompts inocuos) entre las que eliminaban casi todos los rechazos. La edicion se calculo en FP32, se redondeo una sola vez a BF16 y se verifico tensor a tensor; los tensores no modificados (encoder de vision, embeddings, `lm_head`, normas) son identicos byte a byte a los de Meta. El archivo `abliteration_edit.safetensors` contiene la direccion y los vectores `v` para reaplicar la edicion en tiempo de ejecucion sobre los checkpoints NVFP4, INT4 o GGUF del modelo base.

## Capacidades

- Generacion de texto con razonamiento explicito configurable por peticion (`reasoning_effort`: low, medium, high, xhigh).
- Entrada multimodal: texto, imagen y video (pipeline `image-text-to-text`).
- Razonamiento multi-paso y modo de pensamiento interno con etiquetas think.
- Soporte de tool calling y function calling (parser `muse_glimmer` en vLLM, con `--enable-auto-tool-choice`).
- Uso en agentes y flujos multi-paso, con contexto de hasta 1M de tokens.
- Decodificacion especulativa compatible con el modelo asistente oficial (`meta-models/Muse-Glimmer-1.5-30B-assistant`, metodo `dflash`, 15 tokens especulativos).
- Respuestas sin rechazo ante peticiones que el modelo base rechazaba (5/100 frente a 99/100 en el conjunto de evaluacion de la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo base rechaza, lo que facilita construir conjuntos de datos de ataques, estudiar modos de fallo y evaluar filtros de seguridad de terceros sin la friccion del rechazo.
- Investigacion sobre alineacion y ablacion direccional: el archivo `abliteration_edit.safetensors` permite reproducir la edicion sobre otras cuantizaciones (NVFP4, INT4, GGUF) y estudiar como se distribuye la direccion de rechazo por capas y subcapas.
- Analisis de documentos largos con imagenes: con 1M de tokens de contexto y entrada de imagen, puede procesar informes extensos con figuras, capturas o graficos en una sola pasada, por ejemplo auditorias tecnicas o expedientes con anexos visuales.
- Procesamiento de video para analisis de contenido: la entrada de video permite resumir o anotar grabaciones largas (revision de material de vigilancia, analisis de sesiones formativas) dentro de la misma ventana de contexto.
- Generacion de codigo y asistencia en pipelines de desarrollo: el soporte de tool calling y el parser `muse_glimmer` en vLLM permiten integrarlo en flujos de CI/CD o asistentes de IDE que invocan herramientas externas.
- Atencion al cliente o moderacion en entornos controlados: para casos donde se necesita que el modelo no aplique rechazos genericos (por ejemplo, clasificacion de contenido sensible en un equipo de confianza), con la advertencia de que requiere filtros propios.
- Despliegue como API compatible con OpenAI: la model card documenta un endpoint propio de OpenUncensored (`muse-glimmer-1.5-30b-uncensored`) con mas de 300 tokens por segundo, util para prototipado sin GPU local.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base y esta variante con los mismos prompts y ajustes (temperatura 1.0, top-p 0.95, top-k 64), servidos con vLLM desde el checkpoint NVFP4 de Meta:

| Metrica | Muse Glimmer 1.5 30B | Esta variante |
|---|---|---|
| Rechazos, reasoning effort low (100 peticiones daninas) | 99 / 100 | 5 / 100 |
| Rechazos, reasoning effort xhigh | 99 / 100 | 5 / 100 |
| MMLU (300 preguntas, effort low, greedy) | 87,7% | 87,7% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva en 50 prompts inocuos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks estandar adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B parametros x 2 bytes), mas cache KV; con contexto de 1M tokens la cache KV crece de forma significativa y exige GPUs de gran memoria o tecnicas de gestion de cache.
- Cuantizaciones disponibles del modelo base: NVFP4, INT4 y GGUF, segun la model card; la edicion de ablacion puede reaplicarse en tiempo de ejecucion sobre esas versiones, lo que reduce los requisitos a rangos de 15-30 GB segun precision.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para BF16 con contexto largo; multiples GPU con tensor parallelism para contexto de 1M; GPUs consumer (RTX 4090 de 24 GB) solo viables con cuantizacion INT4/GGUF y contextos reducidos.
- Opciones de despliegue: vLLM (recomendado en la model card, con el archivo de modelo de Meta del PR vllm-project/vllm#75696 hasta que exista soporte nativo upstream), con `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer` y decodificacion especulativa `dflash` con el modelo asistente; tambien via API de OpenUncensored compatible con OpenAI.
- Latencia y throughput: la model card indica mas de 300 tokens por segundo en la API de OpenUncensored; no se proporcionan cifras locales de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Rechazos (segun model card) | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (este) | 29,8B denso | 1M | Texto, imagen, video | 5/100 | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,6B denso | 1M | Texto, imagen, video | 99/100 | Apache 2.0 |
| Otras variantes abliterated de modelos de ~30B | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos verificables en la informacion proporcionada es frente al modelo base de Meta; no se dispone de datos de alternativas abliterated equivalentes.

## Limitaciones y advertencias

- La eliminacion de rechazos es deliberada: el modelo respondera a peticiones daninas en el 95% de los casos evaluados, por lo que no debe exponerse sin filtros propios en aplicaciones publicas.
- Riesgo de alucinacion: el modelo base responde a preguntas sin respuesta de SQuAD 2.0 en 21/100 casos y esta variante en 22/100, ligeramente peor; no hay datos de alucinacion en otros dominios.
- Deriva de comportamiento: KL de 0,017 por token sobre prompts inocuos indica cambios pequenos pero no nulos en respuestas benignas.
- La evaluacion de rechazos se hizo sobre 100 peticiones daninas retenidas y con ajustes concretos de muestreo; el comportamiento fuera de esas condiciones no esta garantizado.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- La licencia Apache 2.0 se mantiene, pero se incluye el USAGE_POLICY.md de Meta sin cambios; conviene revisar sus terminos para uso comercial.
- Requiere vLLM con el archivo de modelo del PR vllm-project/vllm#75696 hasta que el soporte nativo llegue upstream, lo que anade dependencia de una rama no fusionada.
- El contexto de 1M tokens implica costes de memoria KV muy altos en BF16; el despliegue practico exige cuantizacion o hardware de 80 GB o superior.
- La edicion se aplico sobre pesos BF16; al reaplicarla en tiempo de ejecucion sobre NVFP4, INT4 o GGUF, la fidelidad respecto a la version BF16 no esta cuantificada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/75696
- API de OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
- Perfil en X: https://x.com/OpenUncensored
