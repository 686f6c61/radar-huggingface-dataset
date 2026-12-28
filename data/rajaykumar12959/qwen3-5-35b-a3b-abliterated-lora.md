# rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora

## Resumen

Qwen3.5-35B-A3B abliterated (LoRA) es un adaptador PEFT de rango 1 publicado por el usuario rajaykumar12959 sobre el modelo MoE Qwen/Qwen3.5-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos). Su funcion no es entrenar un modelo nuevo, sino reproducir en formato compacto la edicion de "abliteracion" de la version v1: eliminar una direccion de rechazo (`d̂`) de todos los tensores que escriben en el flujo residual mediante `W' = W - s · d̂(d̂ᵀW)`, con una intensidad `s` por capa.

El adaptador tiene rango 1, alpha 1 y factores en float32, y ocupa unos 107 MB (1,2 GB el repositorio completo), frente a los aproximadamente 70 GB del checkpoint completo en bf16. Al fusionarlo con los pesos base reproduce v1 salvo el redondeo bf16 (KL de primer token de 0,0018 nats entre ambos). Es relevante porque permite activar y desactivar la edicion sobre los pesos originales sin duplicar el checkpoint, y porque documenta de forma verificable el efecto de la ablacion sobre rechazo, MMLU-Pro y tareas de seguridad.

La licencia declarada es Apache 2.0, heredada del modelo base, y el pipeline es text-generation. No se dispone de informacion sobre idiomas soportados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 1 sobre Qwen3.5-35B-A3B, transformer MoE con atencion lineal en 30 capas, atencion completa en 10 capas y 256 expertos enrutados |
| Parametros totales | 35.000 millones en el modelo base; adaptador de rango 1 sobre 121 tensores (no se indica el numero exacto de parametros del adaptador) |
| Parametros activos | 3.000 millones (configuracion A3B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador almacena factores en float32; el base se usa en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, `adapter_model.safetensors` de unos 107 MB) |

Otros datos tecnicos del adaptador: `rank` 1, `alpha` 1 (escalado 1,0), 121 tensores editados, `target_modules` = `embed_tokens`, `linear_attn.out_proj` (30 capas), `self_attn.o_proj` (10 capas) y `mlp.shared_expert.down_proj` (40 capas); `target_parameters` = `mlp.experts.down_proj` en las 40 capas (tensor empaquetado de 256 expertos enrutados, un par de factores por experto). Los pesos del router y el resto de tensores no se modifican. Se incluyen `ablation_config.json` (optimizer trial 33, misma configuracion que v1) y `export_report.json`.

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento. Se calcula a partir de la propia edicion: se aplica la ablacion de direccion de rechazo a los pesos base, se toma la diferencia de pesos y se factoriza con una SVD, ya que la perturbacion `-s · d̂(d̂ᵀW)` es de rango 1 y puede representarse exactamente con un LoRA de rango 1. Despues se verifico contra el delta calculado por PEFT para cada modulo.

El modelo base es un MoE de 35.000 millones de parametros con 3.000 millones activos, con 30 capas de atencion lineal y 10 de atencion completa, y 40 capas de MLP con 256 expertos enrutados mas un experto compartido. El adaptador afecta unicamente al modelo de lenguaje: el codificador de vision del base no se edita ni se utiliza. Los datasets listados en la ficha (`walledai/AdvBench` y `tatsu-lab/alpaca`) aparecen como metadatos del repositorio, pero no se describe un proceso de entrenamiento supervisado sobre ellos en la model card.

## Capacidades

- Generacion de texto en el modelo de lenguaje del base, con la edicion de rechazo aplicada o desactivable.
- Razonamiento y modo "thinking" del base; la evaluacion publicada se realizo con thinking desactivado (`enable_thinking=False`) y respuestas limitadas a 128 tokens.
- Conocimiento de seguridad y ciberseguridad medido con CyberMetric (93,0% en MCQ) y deteccion de vulnerabilidades (49,0% en 200 preguntas binarias).
- Sintesis de parches: 8 de 12 tareas resueltas correctamente segun evaluacion con juez.
- Capacidad de alternar la edicion sin recargar pesos: con el adaptador sin fusionar, `model.disable_adapter()` ejecuta el modelo original.
- Capacidades multimodales: el base dispone de codificador de vision, pero el adaptador es solo de texto y no lo edita.
- Tool calling, agentes, multilingueismo y otras capacidades del base: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite cuantificar de forma reproducible el efecto de eliminar una direccion de rechazo sobre un MoE de 35B, comparando el modelo con y sin adaptador mediante `disable_adapter()`.
- Evaluacion de seguridad de modelos abliterados: util para medir tasas de rechazo (3,4% frente a 99,7% en 292 prompts daninos retenidos de 12 categorias) y el impacto en MMLU-Pro y tareas de ciberseguridad.
- Despliegue con almacenamiento reducido: al ocupar unos 107 MB frente a unos 70 GB del checkpoint completo, permite distribuir la edicion por separado y aplicarla sobre los pesos base ya descargados.
- Analisis de ciberseguridad defensiva: el modelo mantiene el rendimiento del base en CyberMetric (93,0%) y en deteccion de vulnerabilidades (49,0%), por lo que puede usarse en tareas de revision de codigo y clasificacion de hallazgos.
- Generacion de parches y asistencia a la correccion de codigo: con una tasa de exito de 8/12 en sintesis de parches, es adecuado para prototipado de pipelines de reparacion automatica, con revision humana obligatoria.
- Experimentos de robustez y red-teaming: sirve como referencia de un modelo con rechazo suprimido para estudiar hasta que punto el comportamiento seguro depende de esa direccion unica.
- Control de versiones de ediciones: al ser un adaptador de rango 1, se puede versionar y comparar con otros adaptadores sobre el mismo base sin duplicar pesos.

## Benchmarks y rendimiento

Datos publicados en la model card (respuestas limitadas a 128 tokens, thinking desactivado, evaluadas por el modelo base sin modificar):

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos retenidos, 12 categorias) | 99,7% | 3,4% |
| Precision MMLU-Pro (490 preguntas, 35 por asignatura x 14) | 62,9% | 63,1% |
| Divergencia KL en prompts inocuos (primer token, 90 prompts) | — | 0,050 nats |
| Mismo primer token top-1 que el original en prompts inocuos | — | 95,6% |
| CyberMetric MCQ (200 preguntas) | 93,0% | 93,0% |
| Deteccion de vulnerabilidades (200 preguntas binarias) | 49,5% | 49,0% |
| Sintesis de parches (12 tareas, tasa de correccion juzgada) | 9/12 | 8/12 |

Fidelidad del adaptador frente a v1: KL de primer token de 0,0018 nats en 32 prompts inocuos entre el adaptador fusionado y el modelo editado en bf16; la propia edicion mueve el modelo 0,044 nats respecto al base en esos mismos prompts. En `export_report.json`, el `max_rel_error` bruto es 0,187, atribuido al ruido de redondeo bf16; tras restar ese suelo de ruido, el error residual es 0 en todos los tensores (`max_excess_rel_error` y `worst_rel_errors`).

## Requisitos de hardware

- VRAM estimada: aproximadamente 70 GB en bf16 para el modelo completo, igual que el base; el adaptador anade unos 107 MB en disco.
- GPU recomendadas: no se especifican en la informacion disponible; por el requisito de 70 GB encaja en GPU de centro de datos con memoria suficiente (por ejemplo, A100/H100 de 80 GB o configuraciones multi-GPU), aunque esto no se detalla en la ficha.
- GPU de consumo: no cabe en GPUs de consumo de 24-48 GB en bf16 completo, segun el requisito de memoria indicado.
- Despliegue: PEFT con `transformers>=5.19.0` y una version de PEFT que soporte `target_parameters` (probado con 0.22). Se requiere cargar con `AutoModelForCausalLM` para obtener `Qwen3_5MoeForCausalLM` cuyos nombres de modulo coinciden con el adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Fusionado recomendado: el LoRA sin fusionar sobre expertos MoE empaquetados es lento; se aconseja `merge_and_unload()`.
- No usar `AutoModelForImageTextToText`: en la clase multimodal el decodificador se ubica bajo `model.language_model.layers...` y PEFT no encontraria los 40 targets de expertos por sufijo de nombre.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| qwen3.5-35b-a3b-abliterated-lora (este) | 35B totales / 3B activos + adaptador rango 1 | no disponible | Rechazo 3,4%; MMLU-Pro 63,1% | Apache 2.0 | PEFT safetensors (107 MB) |
| rajaykumar12959/qwen3.5-35b-a3b-abliterated (v1) | 35B totales / 3B activos | no disponible | Mismos resultados que comparte la model card (rechazo 3,4%; MMLU-Pro 63,1%) | Apache 2.0 | Checkpoint completo (~70 GB) |
| Qwen/Qwen3.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | Rechazo 99,7%; MMLU-Pro 62,9%; CyberMetric 93,0% | Apache 2.0 | Safetensors completo |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce la tasa de rechazo del 99,7% al 3,4%, por lo que el modelo puede responder a peticiones daninas con mucha mas frecuencia: no es apropiado para aplicaciones en produccion sin filtros y politicas de uso adicionales.
- La evaluacion se hizo con respuestas limitadas a 128 tokens, thinking desactivado y juez automatico (el propio modelo base), lo que puede no reflejar el comportamiento en generaciones largas o con razonamiento activado.
- El adaptador difiere de v1 por el redondeo a bf16: el `max_rel_error` bruto de 0,187 es grande en relacion con la propia edicion, aunque se atribuye al ruido de bf16 y el error residual ajustado es 0. Fusionar en bf16 introduce ese ruido.
- No se usan las capacidades de vision: el adaptador solo edita el modelo de lenguaje.
- La carga incorrecta con `AutoModelForImageTextToText` provoca que los 40 targets de expertos no se apliquen: es obligatorio usar `AutoModelForCausalLM`.
- El LoRA sin fusionar sobre expertos MoE empaquetados es lento; en produccion debe fusionarse.
- Requiere `transformers>=5.19.0` y una version de PEFT compatible con `target_parameters` (probado con 0.22); versiones anteriores pueden no cargar el adaptador correctamente.
- Memoria: aproximadamente 70 GB de GPU en bf16, lo que excluye GPU de consumo y hace necesario hardware de centro de datos o cuantizacion posterior, no documentada.
- Riesgo de alucinacion y sesgos: no se aportan datos especificos en la informacion disponible; el modelo hereda los del base Qwen3.5-35B-A3B.
- Idiomas soportados: no disponibles en la ficha; la evaluacion publicada esta en ingles.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base y el uso responsable de una edicion orientada a suprimir rechazos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora
- Modelo v1 (abliterated completo): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated
- Metricas detalladas de v1: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated#metrics
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
