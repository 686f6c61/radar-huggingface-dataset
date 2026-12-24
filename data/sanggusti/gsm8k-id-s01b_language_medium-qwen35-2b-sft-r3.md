# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino mediante LoRA y SFT con refuerzo (RFT-SFT) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste de preferencias nativo orientado a lenguas con pocos recursos, en concreto el indonesio (`id`), y su objetivo declarado es mejorar el razonamiento aritmetico de nivel escolar (GSM8K) en ese idioma sin degradar el rendimiento en ingles.

El artefacto se distribuye como adaptador LoRA fusionado o cargable con `transformers`, con pesos en `safetensors` y un tamano de repositorio de 3,9 GB. La model card documenta una evaluacion controlada con `numeric_match_locale` sobre 1319 ejemplos, con una mejora de +2,20 puntos en indonesio nativo frente al base y una variacion de +0,23 en ingles (lo que sugiere ausencia de olvido catastrofico en esa prueba).

Es relevante porque ilustra una metodologia reproducible de evaluacion cruzada de lenguas (indonesio, javanes, minangkabau, sundanés) con intervalos Wilson al 95 %, util para quienes investigan transferencia entre idiomas de una misma familia. No obstante, se trata de un artefacto de investigacion con capacidades limitadas y sin soporte de produccion documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`), adaptacion LoRA sobre el base |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | `id` declarado en la model card y en los tags (`indonesian-languages`); el base soporta multilingue pero no se detalla |
| Licencia | MIT |
| Formato de pesos | Safetensors (`transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.5-2B` (texto puro, segun el campo `model_type: qwen3_5_text`), sin modificaciones estructurales: el ajuste se realizo como LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo que cubren proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`, y proyecciones especificas `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El entrenamiento uso el metodo RFT-SFT (refinement fine-tuning con SFT) sobre el dataset `sanggusti/gsm8k-id-rft` (revision `d5054fa...`, 807 filas, cobertura 0,807), con 3 epocas, batch size 4, learning rate 2e-4, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `train_on_inputs=True` y semilla 33.

La evaluacion se realizo con decodificacion determinista (temperatura 0,0, `max_tokens=2048`) y scorer `numeric_match_locale`, comparando contra el base fijado en el mismo split. El diseño experimental se organiza en series configuradas (`s01b_language_medium`), con trazabilidad documentada mediante pines de revision de datasets, exportaciones de evaluacion y un ledger de experimentos. No se especifican en la informacion disponible el numero de tokens de entrenamiento del base, la composicion completa de su dataset ni detalles sobre RLHF o DPO (el metodo declarado es RFT-SFT, no preference optimization clasico).

## Capacidades

- Generacion de texto conversacional en indonesio (`id`) y en ingles (heredadas del base).
- Razonamiento aritmetico de nivel escolar (GSM8K): el ajuste se dirige especificamente a mejorar la resolucion de problemas matematicos en indonesio.
- Ajuste de preferencias nativo: el estudio evalua comportamiento preferido en el idioma de entrenamiento.
- Transferencia parcial a idiomas de la misma familia (javanes, minangkabau, sundanés) segun las cifras de evaluacion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (`thinking`).
- No se documentan etiquetas think en la model card.

## Casos de uso

- Investigacion academica sobre transferencia entre lenguas de bajos recursos: usar el checkpoint como referencia reproducible en experimentos comparativos con el base, aprovechando la evaluacion documentada sobre 1319 ejemplos y los intervalos Wilson.
- Evaluacion de forgetting en cambio de idioma: el resultado en ingles (+0,23 puntos) sirve como caso de estudio de ajuste localizado sin regresion notable, aplicable a disenos de pipelines de fine-tuning.
- Generacion de respuestas matematicas en indonesio para datasets de entrenamiento: el checkpoint puede etiquetar problemas GSM8K en `id` con una exactitud aproximada del 68 %, util como pseudo-etiquetador en un bucle de destilacion.
- Baseline de comparacion para nuevos metodos de RFT-SFT: la configuracion de hiperparametros (LoRA r=16, lr 2e-4, 3 epocas) y las metricas publicadas permiten reproducir o contrastar tecnicas alternativas.
- Experimentos de adaptacion a idiomas regionales de Indonesia: las evaluaciones en javanes, minangkabau y sundanés muestran deltas de +5,61, +1,36 y +4,85 puntos respectivamente, lo que resulta informativo para planificar futuras expansiones del ajuste.
- Prototipos de tutoria escolar en indonesio: aunque la tasa de acierto (~68 %) es insuficiente para produccion, el modelo puede servir para validar interfaces conversacionales de bajo coste en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos Wilson al 95 %):

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles | 0,7930 [0,770; 0,814] | 1319 | 0,7908 | +0,23 |
| id | Nativo (entrenamiento y evaluacion coinciden) | 0,6839 [0,658; 0,708] | 1319 | 0,6619 | +2,20 |
| id (pro1) | Nativo sobre reinstanciacion pro1 | 0,6444 [0,618; 0,670] | 1319 | 0,6096 | +3,49 |
| jv | Pivote indonesio (entrenado en `id`) | 0,2911 [0,267; 0,316] | 1319 | 0,2350 | +5,61 |
| min | Pivote indonesio (entrenado en `id`) | 0,2911 [0,267; 0,316] | 1319 | 0,2775 | +1,36 |
| su | Pivote indonesio (entrenado en `id`) | 0,2926 [0,269; 0,318] | 1319 | 0,2441 | +4,85 |

No se han publicado resultados de MMLU, HumanEval, GSM8K en formato estandar (ingles sin locale) ni otros benchmarks fuera de los anteriores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no proporciona cifras y el recuento de parametros del Hub no esta verificado, por lo que no se infieren tamanos de peso ni requisitos de memoria.
- Tamanos de repositorio: el repo ocupa 3,9 GB en `safetensors`, dato util para estimar el espacio en disco del checkpoint completo (no de una cuantizacion concreta).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion.
- Opciones de despliegue: `transformers` (libreria declarada), con `pipeline: text-generation`; compatible con `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K `id` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA RFT-SFT sobre Qwen3.5-2B) | No verificado | No disponible | 0,6839 (base 0,6619) | MIT | Hugging Face, 105 descargas |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,6619 | No disponible | Hugging Face |
| Alternativas SFT en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

Dentro del espacio documentado solo se dispone del modelo base como referencia directa; no se han identificado en la informacion proporcionada otros checkpoints comparables de la misma categoria y tamano.

## Limitaciones y advertencias

- Artefacto de investigacion declarado explicitamente como tal; no se documentan garantias de uso en produccion.
- Precedente de alucinacion en modelos de 2B: aunque no hay datos, la tasa de acierto del 68 % en `id` implica un 32 % de fallos en tareas aritmeticas, inadmisible para sistemas con requisitos de exactitud.
- Transferencia entre idiomas muy limitada: en javanes, minangkabau y sundanés la exactitud ronda el 29 %, lo que sugiere que el ajuste no generaliza mas alla de los idiomas presentes en el dataset.
- Licencia MIT: permite uso comercial, pero la falta de datos sobre el dataset de entrenamiento (procedencia del base, composicion de `gsm8k-id-rft`) impide evaluar riesgos de sesgo o contaminacion.
- Sin datos de sesgos, idiomas soportados fuera de `id`, contexto maximo ni cuantizaciones disponibles: cualquier integracion requiere verificacion empírica previa.
- Solo 105 descargas y 0 "likes": artefacto de baja adopcion y sin validacion comunitaria.
- No se documentan etiquetas think ni modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (id pro1): https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
- Dataset de evaluacion (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
