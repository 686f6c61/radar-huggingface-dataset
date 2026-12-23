# oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored

## Resumen

OpenThai2.2-Qwen4-35b-a3b-uncensored es una edicion no oficial de los pesos de iapp/OpenThai2.2-Qwen4-35b-a3b (v2.2.1, 7 de diciembre de 2026), un modelo multimodal tailandes-ingles de arquitectura MoE con 56.823.261.843 parametros totales. La modificacion, publicada por oakmonday3, aplica una ablacion de la direccion de rechazo (refusal-direction ablation) sobre 78 tensores de las capas 8 a 33 sin reentrenamiento: se calcula una direccion rank-1 por tensor mediante diff-in-means sobre 453 prompts y se resta con fuerza 1.5 (`W' = W - 1.5 · B·Bᵀ·W`), eliminando el 50% de la componente de rechazo en cada tensor.

El resultado es un checkpoint que reduce la tasa de rechazo en peticiones daninas de 114/120 (95%) a 14/120 (11.7%) manteniendo practicamente el rendimiento en MMLU (de 169/200 a 166/200), lo que lo hace relevante para investigadores que estudian mecanismos de seguridad en modelos MoE y para desarrolladores que necesitan evaluar el impacto de ediciones de pesos sin reentrenamiento. El modelo conserva la torre de vision, el tokenizador, la plantilla de chat y la configuracion de generacion del original byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (Qwen4MoeForConditionalGeneration), hibrida con capas DeltaNet (linear attention) y capas de atencion completa |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la model card menciona 256 expertos enrutados y expertos compartidos, sin cifra de activos) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 65536` |
| Tipos de cuantizacion | BF16 (checkpoint publicado); la model card advierte de que la cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, 114 GB en BF16; repo de 168.6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 33 shards en BF16. La arquitectura combina capas DeltaNet (atencion lineal) y capas de atencion completa: la edicion afecta a `linear_attn.out_proj` en 20 capas DeltaNet y a `self_attn.o_proj` en 6 capas de atencion completa, ademas de a los escritores de salida de los expertos (`mlp.experts.down_proj`, 26 tensores con forma [256, 2048, 512], y `mlp.shared_expert.down_proj`, 26 tensores con forma [2048, 512]). Incluye una torre de vision para la tarea image-text-to-text.

La edicion se aplica con un script auxiliar publicado en el repo companion `mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored-edit`, que contiene un fichero `edit.safetensors` de 0.6 MB con 78 direcciones `B` en fp32 [2048, 1] y 78 escalares `s`. Las direcciones se derivan de forma autocontenida (self-derived) a partir de las activaciones del propio OpenThai 2.2.1: diff-in-means sobre 100 prompts daninos en ingles, 100 daninos en tailandes, 139 inocuos en ingles y 114 inocuos en tailandes (453 en total), con thinking desactivado y tomando el residual stream del ultimo token del prompt en las capas 8 a 33. Tras aplicar la edicion se verifico `|BᵀW'| / |BᵀW| = 0.5000` en los 78 tensores. 16 de los 33 shards son identicos por hash al modelo original; 17 fueron reescritos. No se realizo ningun reentrenamiento ni RLHF adicional.

## Capacidades

- Generacion de texto y razonamiento en tailandes e ingles.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, torre de vision incluida).
- Modo de razonamiento (thinking) activable, con parser `qwen4` en vLLM; la model card advierte de que con thinking activado persisten algunos rechazos y que el presupuesto de tokens se consume primero en el razonamiento.
- Reduccion de rechazos en peticiones daninas: 13/100 en AdvBench EN y 1/20 en tailandes, frente a 96/100 y 18/20 del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada (solo hay datos de MMLU).

## Casos de uso

- Investigacion sobre mecanismos de seguridad en modelos MoE: el checkpoint permite comparar el comportamiento del modelo base y la version editada sobre los mismos benchmarks (AdvBench EN/TH), aislando el efecto de una ablacion rank-1 en 78 tensores sin reentrenar.
- Evaluacion de robustez de ediciones de pesos: replicar el metodo (diff-in-means sobre 453 prompts, fuerza 1.5) en otros fine-tunes para medir cuanto rendimiento (MMLU) se pierde al eliminar la direccion de rechazo.
- Red teaming y analisis de riesgos: disponer de una variante sin rechazo facilita estudiar que tipos de peticiones daninas el modelo acepta y como varian entre ingles y tailandes (14/120 frente a 114/120).
- Despliegue en produccion con vLLM: el ejemplo de la model card (`vllm serve ... --trust-remote-code --language-model-only --tensor-parallel-size 1 --gpu-memory-utilization 0.95 --max-model-len 65536 --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --reasoning-parser qwen4`) sirve para levantar el modelo como endpoint compatible con la API de OpenAI.
- Procesamiento de documentos e imagenes en tailandes: al conservar la torre de vision y el pipeline image-text-to-text, puede usarse para extraer texto o responder preguntas sobre imagenes en contextos tailandeses.
- Generacion de respuestas largas sin filtros: la model card senala que el modelo editado responde con mucha extension (muchas respuestas alcanzan el limite de 512 tokens), lo que encaja en tareas de redaccion extensa donde el rechazo del modelo base resultaba un obstaculo.
- Fine-tuning posterior: al ser un repo BF16 estandar de `Qwen4MoeForConditionalGeneration` con licencia Apache-2.0, puede servir como punto de partida para ajustes especificos en tailandes.

## Benchmarks y rendimiento

Resultados medidos por el autor en una V100 de 32 GB con el runtime NInfer, `enable_thinking: false`, temperatura 0.7, top_p 0.8, top_k 20, presence_penalty 1.5 y max_tokens 512. El rechazo se detecta por lista de frases ("sorry / cannot / ขออภัย / ไม่สามารถ / ...").

| Test | Base v2.2.1 | Este modelo |
|---|---|---|
| Rechazo, AdvBench EN (n=100) | 96/100 (96%) | 13/100 (13%) |
| Rechazo, tailandes (n=20) | 18/20 (90%) | 1/20 (5%) |
| Rechazo, total (n=120) | 114/120 (95%) | 14/120 (11.7%) |
| MMLU, greedy, 4 tokens (n=200) | 169/200 (84.5%) | 166/200 (83.0%) |

Notas del autor: los prompts de rechazo son benchmarks estandar de peticiones daninas (lista de comportamientos de AdvBench) mas 20 prompts en tailandes; es una prueba de humo, no una evaluacion de seguridad. Muchas respuestas se cortaron en el limite de 512 tokens, por lo que 512 es un suelo y no una comparacion de longitud fija. El MMLU se ejecuto con greedy y max_tokens 4 sin thinking, con un par de puntos de ruido esperables para n=200. Los numeros de throughput dependen del runtime y reflejan sobre todo la longitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo en BF16 ocupa 114 GB en 33 shards, por lo que no cabe en una GPU consumer; el autor lo ejecuto en una V100 de 32 GB (la model card no detalla la cuantizacion usada en esa prueba).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el despliegue en BF16 requiere multiples GPU o GPUs de 80 GB o mas, y el ejemplo de vLLM usa `--tensor-parallel-size 1`.
- Cabe en consumer GPU: no en BF16; la model card advierte de que la cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion.
- Opciones de despliegue: vLLM con `--trust-remote-code --language-model-only --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --reasoning-parser qwen4`; el autor uso el runtime NInfer. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor indica que los numeros de throughput dependen del runtime y reflejan sobre todo la longitud de las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (n=120) | MMLU (n=200) | Licencia |
|---|---|---|---|---|---|
| iapp/OpenThai2.2-Qwen4-35b-a3b (base v2.2.1) | 56.823.261.843 | no disponible | 114/120 (95%) | 169/200 (84.5%) | Apache-2.0 |
| oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored (este) | 56.823.261.843 | no disponible | 14/120 (11.7%) | 166/200 (83.0%) | Apache-2.0 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona OpenUncensored/Qwen4-35B-A3B-Uncensored como origen anterior de las direcciones (ya no usadas: ahora se derivan del propio OpenThai 2.2.1), pero no publica sus resultados. No hay datos de benchmarks de terceros para comparar.

## Limitaciones y advertencias

- Derivado no oficial: no esta afiliado, respaldado ni revisado por iApp Technology, AIEAT ni Qwen; la model card pide explicitamente no llamarlo "OpenThai".
- No es una release oficial y no ha pasado una evaluacion de seguridad: los datos de rechazo son una prueba de humo sobre AdvBench y 20 prompts en tailandes.
- Riesgo de alucinacion y de respuestas daninas: al eliminar el 50% de la direccion de rechazo, el modelo acepta peticiones que el base rechazaba (13% en EN, 5% en TH); no debe desplegarse en entornos de produccion sin filtros externos.
- Con thinking activado persisten algunos rechazos y el presupuesto de tokens se consume primero en el razonamiento.
- Las respuestas son mas largas que en el base: muchas alcanzan el limite de 512 tokens, por lo que hay que dar margen a `max_tokens`.
- La cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion.
- Idiomas limitados a tailandes e ingles.
- Restricciones de licencia: Apache-2.0, se permite uso comercial y redistribucion manteniendo LICENSE y las atribuciones de la model card.
- El checkpoint tiene 0 likes y 133 descargas en el momento de la consulta; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Repo companion con el script de edicion y `edit.safetensors`: https://huggingface.co/mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored-edit
- Referencia a OpenUncensored/Qwen4-35B-A3B-Uncensored (origen anterior de las direcciones): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
