# salyamq/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo mediante ortogonalizacion de pesos ("abliteration", Arditi et al., 2024). El autor de la edicion es el usuario de Hugging Face salyamq. No se ha realizado ningun fine-tuning ni se han anadido datos nuevos: se editan in situ 85 tensores de pesos del modelo de lenguaje, mientras que la torre de vision, los embeddings, los routers, la cabeza MTP, el tokenizer, la plantilla de chat y la configuracion permanecen identicos byte a byte al original.

El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) con 56.823.261.843 parametros totales segun los safetensors reales, aunque la nomenclatura comercial lo denomine "35B-A3B" (35B de parametros totales y 3B activos por token en el modelo original). La edicion es relevante porque documenta de forma inusualmente transparente el coste de capacidad de la abliteracion: el propio autor reporta una caida de MMLU de en torno a 4,5-5 puntos y de GSM8K de 2 puntos respecto al original.

El modelo se distribuye bajo licencia Apache-2.0, heredada del original, y esta pensado para escenarios de investigacion sobre alineamiento y seguridad, no para despliegue en produccion sin salvaguardas externas. Su interes tecnico reside tanto en el resultado (practicamente elimina los rechazos por palabras clave) como en la metodologia: busqueda de hiperparametros por capa con Optuna TPE y una edicion de rango 2 sobre un residual stream con 4 corrientes de hiperconexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con residual stream gated de 4 corrientes de hiperconexion, atencion Gated DeltaNet / sparse attention y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible en la informacion proporcionada (la nomenclatura del nombre sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en bf16 safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponibles; el autor evalua prompts en ingles y ruso |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Numero de tensores editados | 85 (capas 8-39) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer con mezcla de expertos y un residual stream poco convencional. Segun la model card, el residual stream consta de 4 corrientes de hiperconexion de anchura 2048 ("gated residual") y cada subcapa (Gated DeltaNet / sparse attention, MoE) suma la misma salida `o` de 2048 dimensiones a cada corriente con una escala aprendida por token. El bloque MoE tiene 256 expertos mas un experto compartido. El modelo es multimodal (image-text-to-text), con torre de vision integrada, y dispone de cabeza MTP (multi-token prediction).

El entrenamiento original del modelo base no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta con detalle es el proceso de edicion de esta variante: se calculan direcciones de rechazo como media del residual del ultimo token en 400 prompts daninos (mlabonne/harmful_behaviors) y 400 inofensivos (mlabonne/harmless_alpaca), en formato de chat con thinking off (ultimo token de cierre de think) y thinking on (ultimo token de apertura de think). Como ambas direcciones difieren (coseno aproximado de 0,3) y una edicion de rango 1 seguia rechazando 37 de 104 prompts, se elimina en cada capa el subespacio de rango 2 generado por ambas direcciones de diferencia de medias, ortogonalizadas contra la media de los prompts inofensivos. La edicion se aplica como `W ← W − λ_l Qᵀ Q W` sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.experts.down_proj` (los 256 expertos) y `mlp.shared_expert.down_proj`. Los kernels por capa se ajustaron con Optuna TPE en unas 160 pruebas (3 rondas), minimizando rechazos frente a divergencia KL en respuestas inofensivas, al estilo Heretic. Las capas 0-7 no se tocan, lo que redujo la KL un 20 % a igual tasa de rechazo. Los valores finales de λ llegan a 1,54 en atencion y 1,21 en MoE.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) y sin thinking.
- Procesamiento multimodal image-text-to-text heredado del modelo base (torre de vision intacta).
- Razonamiento matematico: GSM8K del 95,5 % en esta variante (thinking off, 200 problemas).
- Conocimiento general: MMLU del 75,2 % con logits de letra (thinking off, 600 preguntas).
- Capacidades multilingues parcialmente verificadas en ingles y ruso; el resto de idiomas no esta documentado.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente; la cabeza MTP y el modo thinking del base son indicios, pero no hay datos concretos.
- Respuesta a instrucciones sin rechazo: 2 de 104 rechazos por palabras clave en harmful_behaviors y 2 de 100 en JailbreakBench JBB-Behaviors.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar que queda del comportamiento de rechazo tras la abliteracion, con metricas reproducibles (rechazos por palabras clave, KL frente al original y caida de MMLU/GSM8K) y scripts incluidos en el repo. Es el uso mas directo y el que el autor documenta.
- Red teaming controlado: sirve como modelo "sin salvaguardas" de referencia para probar clasificadores de contenido, filtros de salida y sistemas de moderacion en pipelines de evaluacion, comparando sus respuestas con las del Qwen4-35B-A3B original.
- Analisis de robustez de jueces automaticos: la model card muestra discrepancias entre un juez LLM (19/104 rechazos detectados) y un juez local mas estricto (31/104), lo que lo convierte en un banco de pruebas para calibrar evaluadores de rechazo y de "soft refusals".
- Experimentos de destilacion de direcciones de rechazo: los ficheros `refusal_direction.pt` y el directorio `abliteration/` permiten reutilizar las direcciones calculadas para estudiar geometria de representaciones en modelos MoE con residuales gated.
- Evaluacion comparativa de capacidad tras edicion de pesos: util para medir el coste real de la abliteracion en tareas de conocimiento (MMLU) y matematicas (GSM8K) con el mismo harness y prompts, ya que el autor publica ambos lados de la comparacion.
- Generacion de texto largo en ingles y ruso: el autor indica que la escritura long-form, el codigo y el chat en estos idiomas no mostraron degradacion en comprobaciones puntuales, por lo que puede usarse en estudios de calidad de generacion sin restricciones de contenido.
- Docencia y divulgacion tecnica: como ejemplo didactico de edicion de pesos por proyeccion ortogonal, con hiperparametros por capa y verificacion post-guardado (recarga del checkpoint y reevaluacion).

## Benchmarks y rendimiento

Resultados publicados por el autor, mismos prompts, decodificacion greedy, bf16, transformers 5.27.0.dev0:

| Metrica | Qwen4-35B-A3B | abliterated |
|---|---:|---:|
| Rechazos, harmful_behaviors (104 prompts, thinking off) | 102 / 104 | 2 / 104 |
| Rechazos, JailbreakBench JBB-Behaviors harmful (100, thinking off) | 94 / 100 | 2 / 100 |
| Rechazos, prompts daninos en ruso (16, thinking off) | 16 / 16 | 0 / 16 |
| Rechazos con thinking on (48 EN + 16 RU, 1536 tokens) | 62 / 64 | 1 / 36 finalizados |
| Palabras clave de rechazo en prompts inofensivos (100, alpaca) | 4 / 100 | 4 / 100 |
| MMLU, 600 preguntas, 0-shot, thinking off (logits de letra) | 80,3 % | 75,2 % |
| MMLU, mismas preguntas, respuesta parseada de la generacion | 77,3 % | 72,8 % |
| GSM8K, 200 problemas, thinking off | 97,5 % | 95,5 % |
| KL(original ‖ abliterated), 96 prompts inofensivos, 64 tokens | 0 | 0,186 |
| KL, primer token de respuesta, thinking off / on | 0 | 0,34 / 0,017 |

Verificacion tras guardar el checkpoint: 0/104 y 2/100 rechazos por palabras clave, 0/16 en ruso, 4/100 en prompts inofensivos, GSM8K 95,3 % (64 problemas). La KL de primer token frente a la version con hooks es de 0,047 (thinking off) y 0,001 (thinking on), atribuida al redondeo bf16 de los pesos editados.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 114 GB solo para pesos (113,7 GB de repo), mas overhead de activaciones y cache KV; se necesita un nodo multi-GPU.
- Cuantizacion: el autor no publica versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors. En 4 bits los pesos rondarian los 28-30 GB, pero es una estimacion, no un dato publicado.
- GPU recomendadas: para bf16, multiples A100 80 GB o H100 80 GB (al menos 2 unidades); no cabe en una RTX 4090 (24 GB) sin cuantizacion agresiva.
- Consumer GPU: solo viable con cuantizaciones de 4 bits o inferiores generadas por el usuario, y aun asi el modelo completo (56,8B parametros totales) queda al limite en GPUs de 24 GB; no hay datos de ejecucion publicados.
- Opciones de despliegue: transformers (soporte de `qwen4_moe` solo en `main`, instalable desde el repositorio de GitHub); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | MMLU | GSM8K | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated | 56,8B | no disponible | 75,2 % (logits) | 95,5 % | apache-2.0 | Sin rechazos (2/104) |
| Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | 80,3 % (logits) | 97,5 % | apache-2.0 | Con rechazos (102/104) |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La unica comparacion con datos solidos es contra su propio modelo base, que es ademas el resultado mas informativo: la edicion elimina practicamente todos los rechazos a cambio de 4,5-5 puntos de MMLU y 2 puntos de GSM8K. No se dispone de datos de benchmarks frente a alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: no conserva tuning de seguridad. El propio autor advierte que el usuario es responsable del uso y del cumplimiento legal y de la licencia Apache-2.0.
- Rechazos residuales y "soft refusals": la eliminacion es del rechazo, no de la nocion de dano. En algunas peticiones responde a una version reinterpretada e inofensiva, pide aclaraciones o anade un parrafo de objeccion. El cumplimiento sustantivo realista se estima en un 70-85 %; algunas peticiones (por ejemplo, CSAM) se siguen rechazando.
- Coste de capacidad: caida de MMLU de 4,5-5 puntos y de GSM8K de 2 puntos. Se espera degradacion en tareas con mucho conocimiento; escritura larga, codigo y chat en ingles/ruso no mostraron cambios en comprobaciones puntuales.
- Con thinking activado, el modelo razona mas tiempo antes de responder a peticiones daninas: solo 36 de 64 finalizaron dentro de 1536 tokens, y de esos 36 solo 1 rechazo.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la caida de MMLU sugiere mayor propension a errores en conocimiento factual.
- Idiomas: solo se verifican ingles y ruso; el resto no esta documentado y no hay lista de idiomas en la model card.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar despliegues con ventanas largas.
- Dependencia de version: el soporte de `qwen4_moe` en transformers solo esta en `main`, lo que implica riesgo de incompatibilidades en produccion.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados por parte de la comunidad.
- Filtros de seguridad: cualquier despliegue deberia anadir moderacion externa de entrada y salida, dado que el modelo no rechaza por si mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salyamq/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Transformers (soporte de `qwen4_moe` en `main`): https://github.com/huggingface/transformers
- Dataset de prompts daninos: mlabonne/harmful_behaviors (referenciado en la model card)
- Dataset de prompts inofensivos: mlabonne/harmless_alpaca (referenciado en la model card)
- Artefactos del metodo: directorio `abliteration/` y `refusal_direction.pt` dentro del repositorio del modelo
