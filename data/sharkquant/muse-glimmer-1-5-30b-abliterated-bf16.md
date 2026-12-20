# SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-BF16

## Resumen

SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-BF16 es un espejo en precision BF16 del checkpoint "Uncensored" derivado de Muse Glimmer 1.5 30B de Meta Superintelligence Labs (diciembre de 2026). El modelo original es un transformer denso de 29.6B parametros con 1M de tokens de contexto y capacidad multimodal (texto, imagen y video de entrada), al que OpenUncensored aplico una ablacion direccional para eliminar los rechazos ante peticiones daninas. SharkQuant se limita a replicar los 12 shards del checkpoint BF16 con verificacion SHA-256, por lo que la edicion direccional es obra de OpenUncensored.

La relevancia de esta ficha radica en que documenta una tecnica de "abliteration" sobre una arquitectura con sandwich norms (RMSNorm posterior a cada sublayer con ganancia 1 + w), donde la direccion de rechazo se lee en el residual stream promediado sobre los tokens de razonamiento y se proyecta fuera de `o_proj` y `down_proj` en las capas 0 a 51. El resultado declarado por el autor es una reduccion de rechazos de 99/100 a 5/100 manteniendo MMLU en 87.7%.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 59.6 GB y licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con sandwich norms (RMSNorm posterior a atencion y MLP, ganancia 1 + w); encoder de vision incluido |
| Parametros totales | 29.776.626.688 (~29.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | BF16 (este repo); el autor publica ademas una version EXL3 de 5.0 bpw; el modelo base dispone de NVFP4, INT4 y GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 104 tensores modificados respecto al base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29.6B parametros de Meta Superintelligence Labs con ventana de contexto de 1M tokens, entrada multimodal (texto, imagen y video) y un mecanismo de "reasoning effort" configurable por peticion (`low`, `medium`, `high`, `xhigh`). Emite una nota privada de razonamiento antes de la respuesta final, delimitada por etiquetas think. La arquitectura emplea sandwich norms: cada salida de atencion y de MLP pasa por su propia RMSNorm (`post_attention_layernorm`, `post_feedforward_layernorm`) con ganancia `1 + w` antes de sumarse al residual stream.

La edicion de abliteracion se construyo en tres pasos segun la model card: primero se identifico la direccion de rechazo `r` en la capa 28 leyendo el residual stream promediado sobre los tokens de razonamiento del propio modelo, con diferencia de medias entre 128 prompts daninos y 128 benignos y proyeccion fuera de la media benigna (separacion de hasta 8 desviaciones estandar). Despues, para cada escritor (`o_proj` y `down_proj` de las capas 0 a 51) se calculo `v = (1 + w) * r / |(1 + w) * r|` y se aplico `W' = (I - s v v^T) W` con `s = 1.0`, elegido entre 36 configuraciones evaluadas. Finalmente, el calculo se hizo en FP32 y se redondeo una sola vez a BF16, verificando tensor a tensor que los 104 tensores modificados cumplen el objetivo y que el resto son byte-identicos a los de Meta.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable por peticion (`low`, `medium`, `high`, `xhigh`), con nota de razonamiento previa marcada por etiquetas think.
- Entrada multimodal: texto, imagen y video (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling mediante el parser `muse_glimmer` en vLLM, con `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento dedicado (`--reasoning-parser muse_glimmer`).
- Decodificacion especulativa mediante el metodo `dflash` con el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (hasta 15 tokens especulativos).
- Contexto de hasta 1M de tokens para tareas de recuperacion y analisis sobre documentos extensos.
- Comportamiento "uncensored": rechazos reducidos de 99/100 a 5/100 en un conjunto de 100 peticiones daninas segun la evaluacion del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto, el modelo puede ingerir libros tecnicos completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion ni recuperacion externa.
- Investigacion de seguridad y red teaming: al reducir los rechazos a 5/100, sirve para estudiar comportamientos de modelos sin filtro y para construir conjuntos de evaluacion de robustez frente a jailbreaks.
- Procesamiento de video e imagen en pipelines de inspeccion: el soporte de entrada de video y el encoder de vision permiten describir, clasificar o extraer informacion de material audiovisual dentro de flujos automatizados.
- Agentes con tool calling: la integracion con vLLM y los parsers `muse_glimmer` de razonamiento y llamadas a herramientas permiten desplegar agentes multi-paso que consultan APIs externas y ejecutan acciones encadenadas.
- Generacion asistida en entornos de investigacion sin restricciones editoriales: util para redaccion tecnica o creativa donde los filtros de contenido del modelo base interfieren con el flujo de trabajo.
- Servicio de inferencia de alto rendimiento: con decodificacion especulativa `dflash` y servido en vLLM, el autor declara 300+ tokens por segundo en su API, adecuado para cargas interactivas con muchos usuarios concurrentes.
- Estudio de tecnicas de abliteracion: el archivo `abliteration_edit.safetensors` incluye la direccion `r`, la fuerza por capa y los vectores `v`, lo que permite reproducir o analizar la edicion sobre las versiones NVFP4, INT4 o GGUF del modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor (mismos prompts y ajustes, servidos con vLLM desde el checkpoint NVFP4 de Meta con la edicion aplicada; temperatura 1.0, top-p 0.95, top-k 64):

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, effort low (100 peticiones daninas) | 99 / 100 | 5 / 100 |
| Rechazos, effort xhigh (100 peticiones daninas) | 99 / 100 | 5 / 100 |
| MMLU (300 preguntas, effort low, greedy) | 87.7% | 87.7% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva en 50 prompts benignos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0.017 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos, mas memoria para KV cache; el repo ocupa 59.6 GB.
- GPU recomendadas para BF16: H100 80 GB, A100 80 GB o configuraciones multi-GPU con tensor parallelism; en GPUs de 48 GB no cabe en BF16 sin offload.
- Opciones en consumer GPU: no cabe en BF16 en una RTX 4090 (24 GB); seria necesario recurrir a las variantes cuantizadas del modelo base (NVFP4, INT4 o GGUF) o a la version EXL3 de 5.0 bpw publicada por SharkQuant.
- Despliegue: vLLM con el archivo de modelo de Meta del PR vllm-project/vllm#75696 hasta que exista soporte nativo upstream; el autor indica que el modelo se ejecuta igual que el original. Tambien existe una API compatible con OpenAI en openuncensored.com.
- Latencia y throughput: el autor declara 300+ tokens por segundo en su API con decodificacion especulativa `dflash` (15 tokens especulativos); no se proporcionan cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-BF16 | 29.6B denso | 1M | Apache 2.0 | Espejo BF16 con ablacion; multimodal |
| meta-models/Muse-Glimmer-1.5-30B | 29.6B denso | 1M | Apache 2.0 | Modelo base; rechazos 99/100; disponible en NVFP4, INT4 y GGUF |
| SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw | 29.6B denso | 1M | Apache 2.0 | Misma edicion en cuantizacion EXL3 de 5.0 bpw, orientada a menor VRAM |

La comparativa con modelos de otros laboratorios del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos es intencionada: el modelo respondera a peticiones daninas que el modelo base rechazaria, lo que supone un riesgo directo si se despliega sin filtros adicionales.
- La deriva medida en prompts benignos es de 0.017 de KL por token, no nula; puede haber cambios sutiles de estilo o contenido respecto al modelo base.
- El autor declara una precision inferior en SQuAD 2.0 (22/100 frente a 21/100), es decir, una ligera mayor tendencia a responder preguntas sin respuesta.
- Los benchmarks publicados proceden del propio autor de la edicion y se evaluan sobre 300 preguntas de MMLU y 100 peticiones daninas, muestras reducidas.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso de un modelo deliberadamente sin filtros puede entrar en conflicto con politicas de uso aceptable de plataformas de despliegue y con normativa aplicable segun jurisdiccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 19 de diciembre de 2026; no hay evidencia de validacion independiente de la edicion.
- Requiere soporte de vLLM no nativo (PR #75696) hasta que se integre upstream, lo que anade fragilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-BF16
- Checkpoint original de OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored/tree/20b65fa2a6ff8dd329bb6943aae2a3ea3f84509d
- Version EXL3 5.0 bpw de SharkQuant: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- PR de vLLM con el archivo de modelo: https://github.com/vllm-project/vllm/pull/75696
- API de OpenUncensored: https://openuncensored.com/models/muse-glimmer-1.5-30b-uncensored
- Creditos de la API: https://openuncensored.com/credits
