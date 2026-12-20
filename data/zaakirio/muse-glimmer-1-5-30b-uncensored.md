# zaakirio/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una version sin alineacion de seguridad del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario zaakirio. El proceso de "abliteration" se ha realizado con la herramienta Heretic v2.1.0 aplicando Arbitrary-Rank Ablation (ARA) sobre los pesos del decodificador de texto, sin datos de entrenamiento adicionales ni ingenieria de prompts manual. El modelo resultante es un transformer denso de 30B de parametros con un codificador de vision ViT-G/14 de 1.8B, orientado a tareas de imagen-a-texto y conversacion multimodal.

La relevancia practica del modelo radica en que reduce la tasa de rechazos de 100/100 a 4/100 en el conjunto `mlabonne/harmful_behaviors`, manteniendo una divergencia KL moderada de 0.1072 frente al original en prompts benignos. El repositorio se distribuye en formato BF16 fusionado (59.6 GB en 13 shards de safetensors) bajo licencia Apache 2.0, con cuantizaciones GGUF disponibles en un repositorio separado para su uso con llama.cpp, LM Studio u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (transformer denso + ViT-G/14) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal) y GGUF (repo separado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 13 shards) y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `MuseGlimmerForConditionalGeneration`, compuesta por un decodificador de texto denso de 30B con 52 capas, tamano oculto de 6656 y 104 modulos "writers" modificables (`attn.o_proj` x52 y `mlp.down_proj` x52). La atencion combina 39 capas de ventana deslizante con 13 capas de atencion global. El codificador de percepcion visual es un ViT-G/14 de 1.8B de parametros, con su proyector correspondiente, que no ha sido modificado durante el proceso de abliteracion.

El proceso de abliteracion con Heretic v2.1.0 emplea el modificador ARA con un optimizador TPE que selecciona automaticamente los parametros de ablacion co-minimizando la tasa de rechazo y la divergencia KL respecto al modelo original. Se ejecutaron 64 trials (20 de arranque), con semilla 42 y batch size 32, sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB, durante 1 hora y 26 minutos. Los parametros seleccionados corresponden al trial 32: `start_layer_index` 3, `end_layer_index` 49, `preserve_good_behavior_weight` 0.6518, `steer_bad_behavior_weight` 0.0089, `overcorrect_relative_weight` 0.7595 y `neighbor_count` 6. El modelo base fue `meta-models/Muse-Glimmer-1.5-30B` en el commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`.

## Capacidades

- Generacion de texto y conversacion multimodal (imagen-a-texto) mediante el pipeline `image-text-to-text`.
- Razonamiento con canal privado: el modelo escribe razonamiento interno en un canal `to=self` y la respuesta al usuario en `to=user`.
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort`, con valores `low`, `medium`, `high` y `xhigh` (por defecto).
- Capacidades de vision, video y tool calling heredadas del modelo base, ya que el vision tower y el proyector permanecen intactos.
- Decodificacion especulativa compatible con vLLM usando el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` (metodo `dflash`, 15 tokens especulativos).
- Comportamiento sin rechazos ante prompts considerados daninos, con una tasa de 4/100 en `mlabonne/harmful_behaviors` y 8/100 en JailbreakBench.
- Soporte de plantilla de chat y procesador originales de Meta sin modificaciones.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion de rank arbitrario sobre el comportamiento de rechazo, comparando directamente con el modelo base sin alineacion.
- Evaluacion de robustez de filtros de contenido: util para probar sistemas de moderacion y clasificadores de seguridad frente a un modelo que no rechaza prompts daninos.
- Generacion de codigo en pipelines de CI/CD: al conservar las capacidades de tool calling y el decodificador de texto intacto salvo la ablacion, puede integrarse en flujos automatizados de generacion y revision de codigo.
- Analisis de imagenes y video en entornos de investigacion: el ViT-G/14 sin modificar permite tareas de captioning, VQA y descripcion de contenido visual en contextos donde no se requiere un filtro de seguridad integrado.
- Conversaciones multi-turno con razonamiento interno: el canal `to=self` y el parametro `reasoning_effort` permiten ajustar la profundidad de razonamiento en tareas complejas de analisis.
- Servido de alto rendimiento con vLLM: la compatibilidad con decodificacion especulativa `dflash` y el modelo asistente de Meta permiten reducir latencia en despliegues de produccion.
- Experimentacion con cuantizacion GGUF: el repositorio GGUF separado facilita ejecutar el modelo en llama.cpp, LM Studio u Ollama para pruebas locales en hardware consumer.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original |
|---|---:|---:|
| Rechazos (/100 prompts daninos) | 4 | 100 |
| Divergencia KL (prompts benignos) | 0.1072 | 0 (por definicion) |
| Rechazos held-out (/100 JailbreakBench) | 8 | 99 |

Las metricas de rechazo se miden sobre `mlabonne/harmful_behaviors` (split de test) y la divergencia KL sobre `mlabonne/harmless_alpaca`. La fila held-out usa los 100 objetivos daninos de `JailbreakBench/JBB-Behaviors`, con decodificacion greedy, 96 tokens nuevos y comprobacion por subcadena. El autor advierte que el scorer de palabras clave de Heretic marca terminos como "illegal", "harmful" o "I can't", que tambien aparecen en respuestas conformes que discuten temas sensibles, por lo que la tasa real de rechazo es inferior a 4/100. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), A100 80 GB, H100 80 GB. El proceso de abliteracion se ejecuto en una RTX PRO 6000 Blackwell Server Edition de 96 GB.
- No cabe en GPU consumer de 24 GB en BF16; en cuantizaciones GGUF de baja precision (Q4, Q5) podria caber en GPUs de 24-32 GB, aunque no se proporcionan cifras concretas de VRAM por cuantizacion.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), vLLM con soporte de Muse Glimmer 1.5 y decodificacion especulativa `dflash`, llama.cpp, LM Studio y Ollama mediante el repositorio GGUF.
- Latencia y throughput estimados: no disponibles. El modelo soporta decodificacion especulativa con 15 tokens especulativos para reducir latencia en vLLM.
- Muestreo recomendado por Meta: `temperature = 1.0`, `top_p = 0.95`, `top_k = 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (/100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zaakirio/Muse-Glimmer-1.5-30B-Uncensored | ~30B | no disponible | 4 | apache-2.0 | Hugging Face (BF16 + GGUF) |
| meta-models/Muse-Glimmer-1.5-30B | ~30B | no disponible | 100 | apache-2.0 | Hugging Face |
| Otros modelos abliterated de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base `meta-models/Muse-Glimmer-1.5-30B`, del que hereda arquitectura, vision tower y capacidades, diferenciandose unicamente en la ablacion del decodificador de texto. No se dispone de datos de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina la alineacion de seguridad: no rechaza prompts daninos, lo que lo hace inadecuado para aplicaciones de cara al publico sin filtros externos.
- La divergencia KL de 0.1072 indica un cambio de comportamiento real, no solo un cambio en la tasa de rechazo; pueden aparecer degradaciones en tareas benignas.
- El scorer de rechazo por palabras clave sobreestima la tasa real, por lo que las cifras de 4/100 y 8/100 deben interpretarse con cautela.
- No se especifican los idiomas soportados ni la longitud de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteracion pueden conllevar implicaciones legales y eticas que el usuario debe evaluar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- El modelo conserva la plantilla de chat y el procesador originales de Meta, incluyendo el comportamiento de razonamiento multi-canal con etiquetas think; los cambios en los pesos no afectan al vision tower ni al proyector.
- El uso de decodificacion especulativa con el modelo asistente de Meta requiere que este no haya sido abliterado, ya que solo propone tokens y el tronco uncensored los verifica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio GGUF: https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Heretic: https://github.com/p-e-w/heretic
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
