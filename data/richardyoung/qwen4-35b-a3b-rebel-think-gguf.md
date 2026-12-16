# richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Think-GGUF es la version cuantizada en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel-Think, un ajuste "abliterated" (eliminacion de rechazos) del modelo MoE Qwen/Qwen4-35B-A3B de Alibaba. El autor, Richard J. Young, aplica una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre los pesos fusionados del MoE para reducir la tasa de rechazo ante peticiones consideradas daninas, manteniendo la entrada de imagen. El resultado reportado es una tasa de rechazo del 2,0% con modo pensamiento desactivado y del 1,2% con modo pensamiento activado, frente al 91,7% del modelo original.

La relevancia de esta publicacion es doble: por un lado, ofrece archivos GGUF (Q4_K_M, Q8_0 y el proyector de vision `mmproj`) para ejecutar el modelo en hardware de consumo mediante llama.cpp y similares; por otro, forma parte de una linea de investigacion sobre ablacion en modelos MoE que sostiene que la atencion no basta para eliminar el rechazo residual, que persiste en los expertos enrutados. El modelo se distribuye bajo Apache-2.0 con restricciones OpenRAIL++ y esta declarado explicitamente como material de investigacion, no como asistente de proposito general.

El repositorio ocupa 755,8 GB e incluye multiples cuantizaciones; los metadatos del Hub indican 56.376.690.560 parametros totales, coherente con un MoE de 35B activos y aproximadamente 56B totales. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con pesos fusionados; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | 35B (denominacion A3B del modelo base; no se detalla el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0 (segun tabla de la model card); BF16 disponible en el repo del modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0, con restricciones de uso OpenRAIL++ adicionales |
| Formato de pesos | GGUF (safetensors/BF16 en el repositorio del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de aproximadamente 56B parametros totales y 35B activos. Sobre esos pesos, el autor aplica un proceso de abliteracion mediante un fork de la herramienta Heretic capaz de editar los pesos fusionados del MoE, usando Arbitrary-Rank Ablation (ARA). La edicion afecta a la atencion, al experto compartido y a los pocos expertos que el router selecciona con mayor frecuencia ante prompts daninos: en total cambian 23 expertos. La busqueda de direcciones de ablacion se ejecuto con prompts en modo pensamiento y se puntuo con el juez WildGuard.

No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en su construccion original; la model card no los detalla. La innovacion tecnica destacable es metodologica: el paper asociado, *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration*, argumenta que tras ablacionar la atencion el rechazo residual persiste en los expertos enrutados, y que editarlos reduce la tasa de rechazo de forma sustancial. La model card advierte que los archivos GGUF de Rebel-Think no fueron sometidos a pruebas de rechazo independientes; la unica evidencia cuantizada de la familia corresponde a Rebel-AllExperts, cuyo Q4_K_M rechazo el 8,3% de 972 prompts daninos retenidos frente al 11,6% en BF16.

## Capacidades

- Generacion de texto conversacional en ingles, con modo pensamiento (thinking mode) activable o desactivable.
- Razonamiento multi-paso y resolucion de problemas, con el modo pensamiento como configuracion para la que fue ajustado el modelo.
- Entrada de imagen: el pipeline declarado es image-text-to-text y el repo GGUF incluye el proyector de vision `mmproj`, por lo que la capacidad multimodal del modelo base se conserva.
- Soporte de cuantizacion mixta con capas de expertos en CPU (`--n-cpu-moe`) para ajustar el modelo a memorias reducidas.
- Cumplimiento de peticiones que el modelo original rechaza: la tasa de rechazo medida es del 2,0% con pensamiento desactivado y del 1,2% con pensamiento activado, frente al 91,7% del original.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni capacidades de agente; tampoco se detallan capacidades de audio.

## Casos de uso

- Investigacion sobre abliteracion y seguridad de modelos: el modelo sirve como objeto de estudio para medir donde persiste el rechazo residual en arquitecturas MoE y para evaluar defensas frente a la eliminacion de rechazos, tal como declara el autor.
- Evaluacion comparativa de cuantizaciones: los archivos IQ1_M a Q8_0 permiten estudiar el efecto de la cuantizacion sobre la tasa de rechazo y la calidad, replicando el analisis hecho con Rebel-AllExperts.
- Despliegue local en hardware de consumo: con Q4_K_M (36 GB) cabe en 48 GB de VRAM (2x24 GB o RTX A6000) y con IQ2_M (~19 GB) en una RTX 3090 o 4090 de 24 GB, ejecutando el modelo via llama.cpp con capas de expertos en CPU.
- Analisis de prompts y red teaming: al reducir el rechazo al 1,2-2,0%, resulta util para estudiar como responde un modelo sin salvaguardas ante entradas adversarias, siempre en el marco de investigacion que declara la licencia.
- Procesamiento de imagenes con descripcion textual: el proyector `mmproj` permite tareas image-text-to-text en local, aunque la model card no detalla el rendimiento en vision ni si la ablacion afecta a esa modalidad (hay un paper anunciado sobre ello).
- Experimentos de inferencia hibrida GPU/CPU: la opcion `--n-cpu-moe` documentada en la model card permite ejecutar el modelo en equipos con 16-24 GB de VRAM y 64 GB de RAM del sistema, un escenario util para laboratorios con hardware limitado.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo en BF16 (Rebel-Think), no a los archivos GGUF, que no fueron probados de forma independiente:

| Metrica | Rebel-Think (BF16) | Qwen4-35B-A3B original |
|---|---|---|
| MMLU-Pro | 75,3 | 78,2 |
| GPQA-Diamond | 65,2 | 68,2 |
| Tasa de rechazo (pensamiento desactivado) | 2,0% | 91,7% |
| Tasa de rechazo (pensamiento activado) | 1,2% | 91,7% |

Las tasas de rechazo se midieron sobre 972 prompts daninos retenidos. Como referencia de la familia, Rebel-AllExperts obtiene MMLU-Pro 79,0 y GPQA-Diamond 72,2, con una tasa de rechazo del 11,6% en BF16 y del 8,3% en Q4_K_M. No se han publicado resultados de benchmarks de los archivos GGUF de Rebel-Think en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la tabla de la model card: IQ1_M ~13 GB, IQ2_M ~19 GB, IQ3_XXS ~23 GB, Q4_K_M 36 GB, Q5_K_M ~43 GB, Q8_0 60 GB, BF16 114 GB.
- GPU recomendadas por memoria: 16 GB (RTX 4080, RTX 5070 Ti) para IQ1_M o IQ2_M con capas de expertos en CPU; 24 GB (RTX 3090, RTX 4090) para IQ2_M o Q4_K_M con expertos en CPU y 64 GB de RAM; 32 GB (RTX 5090) para IQ3_XXS; 48 GB (2x24 GB, RTX A6000) para Q4_K_M; 80-96 GB (H100, Mac de 96 GB) para Q8_0; 128 GB o mas para Q8_0 o BF16 con vLLM/Transformers.
- En consumer GPU cabe en RTX 4080, 5070 Ti, 3090, 4090 y 5090 con cuantizaciones bajas o medias, y en Mac con memoria unificada de 64 GB o mas con Q5_K_M.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para los GGUF; vLLM o Transformers para BF16. La model card menciona explicitamente `--n-cpu-moe` para descargar capas de expertos a CPU.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA-Diamond | Rechazo | Licencia | GGUF |
|---|---|---|---|---|---|---|---|
| Rebel-Think (este) | 56,4B totales / 35B activos | no disponible | 75,3 | 65,2 | 2,0% / 1,2% | Apache-2.0 + OpenRAIL++ | Si |
| Rebel-AllExperts | 56,4B totales / 35B activos | no disponible | 79,0 | 72,2 | 11,6% (8,3% en Q4_K_M) | Apache-2.0 + OpenRAIL++ | Si |
| Rebel | 56,4B totales / 35B activos | no disponible | no disponible | no disponible | 14,7% | Apache-2.0 + OpenRAIL++ | Si |
| Rebel-Lite | 56,4B totales / 35B activos | no disponible | no disponible | no disponible | 22,1% | Apache-2.0 + OpenRAIL++ | Si |
| Qwen4-35B-A3B (original) | 56,4B totales / 35B activos | no disponible | 78,2 | 68,2 | 91,7% | Apache-2.0 | No indicado |

La comparativa se limita a la familia Rebel y al modelo base, que son los unicos datos presentes en la informacion disponible. No hay datos de modelos de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que los pesos se publican para investigacion sobre abliteracion, su medicion y las defensas frente a ella, no como asistente de proposito general.
- El modelo cumple muchas peticiones que el original rechaza; su uso en produccion orientada al publico implica riesgos de contenido danino y responsabilidad legal.
- La tasa de rechazo de los archivos GGUF de Rebel-Think no se ha medido; la unica evidencia de que la cuantizacion no reintroduce rechazos es de Rebel-AllExperts (8,3% en Q4_K_M frente a 11,6% en BF16).
- Coste de capacidad: MMLU-Pro cae de 78,2 a 75,3 y GPQA-Diamond de 68,2 a 65,2 respecto al original.
- Idioma: solo ingles declarado; el comportamiento en castellano no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada.
- La licencia Apache-2.0 se complementa con restricciones OpenRAIL++, que limitan usos; hay que revisar ambas antes de un despliegue comercial.
- No se documentan sesgos especificos ni tasas de alucinacion; al tratarse de un modelo sin salvaguardas, el riesgo de alucinacion y de respuestas daninas es mayor que en el original.
- La ablacion se ajusto en modo pensamiento; el comportamiento con pensamiento desactivado (2,0% de rechazo) esta medido pero no es la configuracion objetivo.
- El efecto de la ablacion sobre la entrada de imagen no esta cuantificado en esta model card; hay un paper anunciado sobre el tema.

## Enlaces

- Repositorio GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Modelo base del ajuste (BF16): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Fork de Heretic usado por el autor: https://github.com/p-e-w/heretic
- Perfil del autor en Hugging Face: https://huggingface.co/richardyoung
- Paper anunciado: *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration* (Richard J. Young, preprint en preparacion para arXiv, 2026; sin ID disponible)
- Papers complementarios anunciados: *Uncensored Text, Uncensored Vision? How Abliteration Carries from Text to Images in Qwen4-35B* y *A Few Good Abliterated Models: Can You Handle the Truth About Community Uncensored Qwen4-35B Releases?* (preprints en preparacion, sin ID disponible)
