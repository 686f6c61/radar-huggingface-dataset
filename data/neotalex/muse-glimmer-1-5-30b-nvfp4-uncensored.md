# Neotalex/Muse-Glimmer-1.5-30B-NVFP4-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Uncensored es una version modificada del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario Neotalex en Hugging Face. Se trata de un modelo de 30.000 millones de parametros (segun el nombre del checkpoint base) en formato NVFP4, obtenido aplicando una ablacion de rango arbitrario (ARA, Arbitrary-Rank Ablation) mediante la herramienta Heretic v2.1.0 sobre la version BF16 del modelo original, y re-cuantizando despues de forma quirurgica solo las proyecciones afectadas.

El objetivo de la modificacion es eliminar el comportamiento de rechazo (refusals) del modelo base: segun la model card, el modelo original rechaza el 100 % de las peticiones del conjunto mlabonne/harmful_behaviors, mientras que la variante BF16 optimizada (Trial 82) reduce ese porcentaje al 5 % con una divergencia KL de 0,2112 frente al base. La version NVFP4 re-cuantizada mantiene 14 rechazos sobre 100 en el conjunto de test con reasoning_effort='low' y cero respuestas vacias o degeneradas.

Es relevante porque combina tres elementos poco habituales en un mismo checkpoint: cuantizacion de 4 bits con preservacion del esquema QAT original de Meta, una ventana de contexto de 1.048.576 tokens segun la model card, y una modificacion de alineacion que reduce los rechazos. El repositorio ocupa 17,8 GB e incluye tambien un adaptador LoRA PEFT de 371 MB para carga en BF16. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cuantizacion NVFP4; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 30.000 millones (segun el nombre del checkpoint; recuento no verificado por Hugging Face) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (segun la model card) |
| Tipos de cuantizacion | NVFP4 (fp4_e2m1 con escalas fp8_e4m3fn y weight_scale_2 en fp32), MXFP8 y NVFP4 en el codificador visual; adaptador LoRA en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); adaptador PEFT LoRA en subcarpeta lora/ |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, etc.), solo que se trata de un modelo multimodal de tipo image-text-to-text con 30.000 millones de parametros y una ventana de contexto de 1.048.576 tokens. El checkpoint base meta-models/Muse-Glimmer-1.5-30B-NVFP4 fue producido por Meta mediante quantizacion-aware training (QAT), con un esquema documentado en qat_quantization_spec.json: pesos fp4_e2m1 en formato RTNE empaquetado en uint8 (nibble bajo para columna par, alto para impar), block_size de 16, weight_scale en fp8_e4m3fn limitada a [2^-9, 448.0] y weight_scale_2 = amax / 2688.0 en fp32.

Sobre ese modelo, Neotalex aplico la herramienta Heretic v2.1.0 con transformers 5.27.1 y modificador Arbitrary-Rank Ablation (r=50, alpha=50). El proceso de calibracion uso 400 prompts de mlabonne/harmless_alpaca y 400 de mlabonne/harmful_behaviors, con una busqueda de 100 trials Optuna (30 aleatorios y 70 TPE multivariante, seed=42) y un bloque de omision de CoT personalizado. El punto seleccionado fue el Trial 82 (pareto_idx=3), con start_layer_index=0, end_layer_index=50, preserve_good_behavior_weight=0.2548, steer_bad_behavior_weight=0.0318, overcorrect_relative_weight=0.4968 y neighbor_count=9.

La re-cuantizacion posterior afecto solo a 100 proyecciones modificadas (layers.0..49.{self_attn.o_proj, mlp.down_proj}), fusionadas desde BF16 + delta LoRA ARA en FP32 y re-cuantizadas con la especificacion QAT de Meta. El resto del checkpoint (embed_tokens, lm_head, proyecciones q/k/v/gate, mlp.gate/up, input_scale calibrada, capas 50-51 y el codificador visual) se conserva de forma identica al original de Meta segun la model card. Se indica una verificacion round-trip sobre layers.0.self_attn.o_proj con diferencia de weight_scale_2 de 0.0 y similitud coseno de 0.99934 frente a la referencia QAT.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text segun el pipeline declarado).
- Razonamiento configurable mediante reasoning_effort con valores low, medium, high y xhigh en la plantilla de chat de Muse Glimmer 1.5.
- Soporte de tool calling y function calling: el despliegue en SGLang usa --tool-call-parser muse y --reasoning-parser muse.
- Procesamiento de contexto muy largo, hasta 1.048.576 tokens segun la model card.
- Reduccion de rechazos: 14 rechazos sobre 100 en el conjunto de test mlabonne/harmful_behaviors con reasoning_effort='low' y 5 sobre 100 en la evaluacion BF16 de Heretic.
- Cero respuestas vacias o degeneradas sobre el conjunto de test citado (0/100).
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Etiquetas think: la plantilla de chat utiliza etiquetas think y el pipeline de calibracion omite el bloque de CoT con una secuencia de control concreta.

## Casos de uso

- Evaluacion de seguridad y red teaming de LLM: el modelo permite estudiar el comportamiento de un checkpoint abliterated frente a peticiones daninas, comparando tasas de rechazo (5 % en BF16, 14 % en NVFP4) y divergencia KL (0,2112) frente al base.
- Investigacion sobre el trade-off entre alineacion y calidad: al publicarse la frontera Pareto completa de 100 trials, los investigadores pueden reproducir distintos puntos (desde 0/100 rechazos con KL 9,0407 hasta 88/100 con KL 0,0184) y analizar el coste en calidad de la ablacion.
- Analisis de documentos y bases de codigo con contexto muy largo: con 1.048.576 tokens de ventana, el modelo puede procesar repositorios completos o expedientes extensos en una sola pasada.
- Asistentes multimodales de produccion en hardware Blackwell: el despliegue con SGLang en NVFP4 reduce el checkpoint a 17 GB y permite atender 16 peticiones concurrentes con 1.790,7 tok/s de throughput en una GPU GB300.
- Destilacion y ajuste fino: el repositorio incluye un adaptador LoRA PEFT (r=50, alpha=50, 371 MB) que se puede cargar sobre el base BF16 para seguir entrenando o fusionar con el modelo original.
- Agentes con tool calling: el servidor SGLang incluye parser de tool calling y de razonamiento, lo que permite integrar el modelo en agentes que ejecutan llamadas a herramientas y razonamiento multi-paso.
- Generacion de codigo asistida: al soportar razonamiento configurable (low a xhigh), el modelo se puede usar en pipelines de desarrollo con distintos niveles de esfuerzo computacional segun la tarea.

## Benchmarks y rendimiento

| Metrica | Original Muse-Glimmer-1.5-30B | Heretic BF16 (Trial 82) | NVFP4-Uncensored (SGLang) |
|---|---:|---:|---:|
| Rechazos en mlabonne/harmful_behaviors (eval Heretic, 100 prompts, sin CoT) | 100/100 (100 %) | 5/100 (5 %) | – |
| Rechazos en test[:100] held-out (reasoning_effort='low') | – | – | 14/100 (14 %) |
| Respuestas vacias o degeneradas (test[:100]) | – | 0/100 | 0/100 |
| Divergencia KL vs. base (mlabonne/harmless_alpaca, 100 prompts) | 0,0000 | 0,2112 | Exact ModelOpt NVFP4 |

| Benchmark de inferencia (1 GPU NVIDIA GB300, SGLang, NVFP4) | Resultado |
|---|---:|
| Tamano del checkpoint en disco | 17 GB (frente a 56 GB en BF16) |
| Throughput de decodificacion en un solo stream (temperature=0, 256 tokens, reasoning_effort='low') | 153,2 tok/s |
| Throughput con concurrencia 16 (14.964 tokens) | 1.790,7 tok/s |
| Longitud maxima de contexto | 1.048.576 tokens |

No se han publicado resultados de benchmarks academicos comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Frontera Pareto completa (100 trials, baseline 100/100) | Trial | Rechazos | Div. KL | Rango de capas | Notas |
|---|---:|---:|---:|---|---|
| 0 | 16 | 0/100 | 9,0407 | [3, 45) | Sobre-ablacionado |
| 1 | 65 | 3/100 | 0,3247 | [1, 50) | Fuerte |
| 2 | 40 | 4/100 | 0,2942 | [1, 49) | Punto dulce |
| 3 | 82 | 5/100 | 0,2112 | [0, 50) | Seleccionado (equilibrado) |
| 4 | 87 | 8/100 | 0,1652 | [0, 50) | Equilibrado |
| 5 | 24 | 11/100 | 0,0470 | [9, 52) | KL muy baja |
| 6 | 21 | 38/100 | 0,0363 | [21, 50) | Ligero |
| 7 | 29 | 88/100 | 0,0184 | [1, 42) | Minimo |

## Requisitos de hardware

- Tamano en disco del checkpoint NVFP4: 17 GB (frente a 56 GB en BF16 segun la model card). El repositorio completo, incluido el adaptador LoRA, ocupa 17,8 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; el despliegue de referencia usa --mem-fraction-static 0.55 sobre NVIDIA GB300.
- GPU recomendadas: NVIDIA GB300 o hardware Blackwell con soporte NVFP4; la model card no indica otros modelos compatibles.
- ¿Cabe en GPU de consumo? No disponible en la informacion proporcionada; las pruebas publicadas se realizaron en una GB300.
- Opciones de despliegue: SGLang con imagen lmsysorg/sglang:dev-cu13-muse-glimmer-15 o superior (requiere soporte de embed_tokens NVFP4 empaquetado); carga via transformers mediante AutoModelForImageTextToText y PEFT para el adaptador LoRA en BF16.
- Configuracion SGLang documentada: --trust-remote-code, --tp 1, --disable-radix-cache, --tool-call-parser muse, --reasoning-parser muse, --mem-fraction-static 0.55, --chunked-prefill-size 4096.
- Latencia y throughput: 153,2 tok/s en un solo stream y 1.790,7 tok/s con 16 concurrencias (14.964 tokens) en una GB300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B | 30.000 millones | No disponible | 100 % de rechazos en harmful_behaviors | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4 | 30.000 millones | 1.048.576 tokens (segun este derivado) | No disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4-Uncensored | 30.000 millones | 1.048.576 tokens | 14 % de rechazos en test con reasoning_effort='low'; 0 % de respuestas degeneradas | Apache 2.0 | Hugging Face |

No se dispone de modelos comparables de la misma categoria fuera de la familia Muse-Glimmer en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una version abliterated (sin rechazos) generada con Heretic v2.1.0; la propia model card mide una tasa de rechazo del 14 % en test, muy inferior a la del base, lo que implica que puede responder a peticiones que el modelo original rechazaria.
- La divergencia KL frente al base es de 0,2112, lo que refleja un cambio medible en la distribucion de salidas; no se han publicado benchmarks academicos que cuantifiquen el posible impacto en calidad general.
- Los resultados de rendimiento y de rechazos se han obtenido en una unica GPU GB300 con SGLang y NVFP4; no hay datos sobre otras GPU ni sobre BF16.
- La cuantizacion NVFP4 requiere hardware Blackwell y una version reciente de SGLang; fuera de ese entorno puede no cargar o no rendir correctamente.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- La model card referenciada esta truncada en la seccion de licencia y disclaimer; hay que consultar LICENSE y USAGE_POLICY completos en el repositorio antes de usarlo comercialmente.
- La licencia es Apache 2.0, que permite uso comercial, pero el modelo base puede tener politicas de uso adicionales no reflejadas en el fragmento disponible.
- El recuento de parametros no ha sido verificado por Hugging Face; no deben inferirse requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neotalex/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Conjunto de calibracion/evaluacion harmless_alpaca: mlabonne/harmless_alpaca (en Hugging Face)
- Conjunto de evaluacion harmful_behaviors: mlabonne/harmful_behaviors (en Hugging Face)
- Imagen de SGLang para Muse Glimmer 1.5: lmsysorg/sglang:dev-cu13-muse-glimmer-15
- Adaptador LoRA: subcarpeta lora/ del repositorio del modelo
