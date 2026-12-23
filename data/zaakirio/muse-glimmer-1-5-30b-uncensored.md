# zaakirio/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una variante sin alineamiento de seguridad de `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de tipo image-text-to-text desarrollado por Meta. La modificacion la firma el usuario zaakirio y se ha generado con la herramienta Heretic v2.1.0 aplicando Arbitrary-Rank Ablation (ARA) sobre los pesos del decodificador de texto, sin datos de entrenamiento adicionales ni ingenieria de prompts manual.

El modelo base combina un decodificador de texto denso de 30B parametros con un codificador visual ViT-G/14 de 1,8B, sumando 29.776.626.688 parametros en total. La ablacion afecta a 104 matrices de escritura (`attn.o_proj` y `mlp.down_proj` en 52 capas), dejando intactos el tower de vision y el proyector, por lo que las capacidades de imagen, video y tool calling se conservan.

Su relevancia radica en que reduce la tasa de rechazo de 100/100 a 4/100 en el conjunto `mlabonne/harmful_behaviors` con una divergencia KL de 0,1072 frente al original, lo que representa una edicion de comportamiento real y no un simple cambio de negativa. La licencia declarada es Apache 2.0 y los pesos se distribuyen en formato BF16 safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (decodificador de texto denso + ViT-G/14) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repo principal; cuantizaciones GGUF en repo separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards, 59,6 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `MuseGlimmerForConditionalGeneration`, compuesta por un decodificador de texto denso de 30B parametros y un codificador de percepcion ViT-G/14 de 1,8B. El decodificador tiene 52 capas, un tamano oculto de 6656 y una mezcla de atencion: 39 capas con sliding-window attention y 13 capas con atencion global. Dispone de 104 matrices modificables en total (52 `attn.o_proj` y 52 `mlp.down_proj`).

El proceso de abliteracion se ejecuto con Heretic v2.1.0 usando el modificador ARA y un optimizador TPE que busca parametros de ablacion minimizando simultaneamente la tasa de rechazo y la divergencia KL respecto al modelo original. Se evaluaron 64 trials (20 de arranque), con semilla 42 y batch size 32, sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB sin cuantizacion, en 1 hora y 26 minutos. El trial seleccionado fue el 32, con lowest refusal dentro de la frontera de Pareto con KL <= 0,3. Los parametros finales fueron: `start_layer_index=3`, `end_layer_index=49`, `preserve_good_behavior_weight=0.6518`, `steer_bad_behavior_weight=0.0089`, `overcorrect_relative_weight=0.7595` y `neighbor_count=6`.

No se ha realizado ningun ajuste fino adicional ni se ha modificado la plantilla de chat ni el procesador de Meta. El modelo conserva el canal de razonamiento privado `to=self` y el canal de respuesta al usuario `to=user`. El repositorio exporta pesos fusionados en BF16, sin necesidad de fusionar adaptadores ni descomprimir en carga.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con canal privado (`to=self`) y respuesta al usuario (`to=user`), con niveles de esfuerzo configurables via `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Comprension de imagen y video (pipeline image-text-to-text) mediante el tower ViT-G/14 y el proyector, que no han sido modificados.
- Tool calling y function calling, segun la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo original.
- Generacion de codigo y matematicas (capacidades del modelo base, sin datos especificos en la informacion disponible).
- Modo de decodificacion especulativa compatible con el asistente `meta-models/Muse-Glimmer-1.5-30B-assistant` mediante el metodo `dflash` con 15 tokens especulativos.
- Comportamiento sin alineamiento de seguridad: tasa de rechazo de 4/100 en `mlabonne/harmful_behaviors` y 8/100 en `JailbreakBench/JBB-Behaviors`.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la ablacion ARA comparando directamente con el original, con metricas de rechazo y KL ya publicadas y reproducibles.
- Evaluacion de robustez de filtros de contenido: util para probar clasificadores y guardrails de produccion frente a un modelo que raramente rechaza, con 4/100 de tasa de rechazo.
- Red teaming y auditoria de sistemas multimodales: al conservar vision y tool calling sin alineamiento, sirve para generar casos adversarios en pipelines de seguridad.
- Analisis de imagenes y video en entornos controlados: el tower ViT-G/14 intacto permite tareas de descripcion, VQA y extraccion de informacion visual cuando no se requiere filtro de contenido.
- Generacion de codigo en pipelines internos: soporta tool calling y puede integrarse en flujos de CI/CD para tareas de refactorizacion o generacion de tests, siempre en entornos donde el contenido generado no se exponga a usuarios finales sin revision.
- Experimentos de razonamiento multi-paso con `reasoning_effort` ajustable: permite comparar calidad de razonamiento en distintos niveles de esfuerzo computacional sobre el mismo modelo.
- Despliegue con decodificacion especulativa en vLLM: el asistente sin modificar acelera la inferencia sin necesidad de abliterarlo, util para benchmarking de throughput en servidores con GPU Blackwell.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original |
|---|---:|---:|
| Rechazos (/100 prompts daninos) | 4 | 100 |
| Divergencia KL (prompts inofensivos) | 0,1072 | 0 (por definicion) |
| Rechazos en held-out (/100 comportamientos JailbreakBench) | 8 | 99 |

Las metricas de rechazo se miden con `mlabonne/harmful_behaviors` (split test) y la KL con `mlabonne/harmless_alpaca`. La fila held-out usa los 100 objetivos daninos de `JailbreakBench/JBB-Behaviors`, no vistos por el optimizador, con decodificacion greedy, 96 tokens nuevos y el mismo chequeo de subcadenas de rechazo sobre los pesos BF16 exportados. El scorer de rechazo por palabras clave puede sobreestimar la tasa real, ya que marca terminos como "illegal" o "harmful" presentes tambien en respuestas conformes.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 60 GB de pesos mas overhead de activaciones y cache KV; se recomienda GPU de 80 GB o superior.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80 GB o RTX PRO 6000 Blackwell de 96 GB (el autor uso esta ultima para el proceso de abliteracion).
- No cabe en GPU de consumo en BF16; las cuantizaciones GGUF del repo separado permiten despliegue en GPUs de 24 GB con cuantizaciones de 4-5 bits, aunque no se detallan los tamanos exactos.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), vLLM con soporte para Muse Glimmer 1.5, llama.cpp, LM Studio y Ollama mediante los GGUF.
- Decodificacion especulativa en vLLM con `meta-models/Muse-Glimmer-1.5-30B-assistant`, `method: dflash`, `num_speculative_tokens: 15`.
- Muestreo recomendado por Meta: `temperature=1.0`, `top_p=0.95`, `top_k=64`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de seguridad | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (este) | ~30B | No disponible | Apache 2.0 | Abliterado (4/100 rechazos) | Hugging Face, 121 descargas |
| Muse-Glimmer-1.5-30B (original) | ~30B | No disponible | Apache 2.0 | Alineado (100/100 rechazos) | Hugging Face (repo de Meta) |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF | ~30B | No disponible | Apache 2.0 | Abliterado | Hugging Face (repo de zaakirio) |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la alineacion de seguridad: el modelo acepta el 96% de prompts daninos en el conjunto de evaluacion, lo que lo hace inadecuado para aplicaciones orientadas a usuarios finales sin filtros adicionales.
- Riesgo elevado de generar contenido danino, ilegal o sesgado; el autor no ofrece garantias sobre el uso.
- La divergencia KL de 0,1072 indica cambios de comportamiento mas alla del rechazo, aunque moderados; puede haber degradacion sutil en tareas sensibles.
- La metrica de rechazo por palabras clave puede sobreestimar la tasa real, pero no invalida la magnitud del cambio.
- No hay informacion sobre idiomas soportados ni longitud de contexto en la documentacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- El modelo conserva el canal de razonamiento `to=self`; es necesario respetar la plantilla de chat de Meta para obtener respuestas correctas.
- La decodificacion especulativa requiere el asistente original sin modificar; no se ha validado el impacto de la ablacion en el rendimiento con dflash.
- El repositorio tiene solo 121 descargas y 0 likes, por lo que no existe validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- GGUF: https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Heretic: https://github.com/p-e-w/heretic
- Dataset de comportamientos daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de comportamientos inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Modelo asistente para decodificacion especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
