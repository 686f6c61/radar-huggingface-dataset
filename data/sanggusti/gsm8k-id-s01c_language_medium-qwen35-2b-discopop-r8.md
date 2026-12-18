# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r8` es un adaptador LoRA (checkpoint de ajuste fino) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste de preferencias nativo denominado `s01c_language_medium`, en el que se entrena con el metodo DiscOpop (una combinacion de DPO y perdida SFT sobre la respuesta elegida) usando el conjunto de datos `sanggusti/gsm8k-id-rft-pairs`, orientado a razonamiento matematico en indonesio.

El objetivo del checkpoint es mejorar el rendimiento del modelo base en tareas de aritmetica de nivel escolar (GSM8K) en indonesio, un idioma de bajos recursos, sin degradar significativamente el rendimiento en ingles. Los resultados publicados muestran una mejora modesta pero medible: +0,91 puntos de exactitud en indonesio y +0,30 puntos en ingles respecto al modelo base evaluado en el mismo split.

Se trata de un artefacto de investigacion, no de un modelo listo para produccion. El repositorio ocupa 3,9 GB y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base `Qwen/Qwen3.5-2B`, familia Qwen3.5; el tag de Hugging Face indica `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible de forma explicita; la configuracion de entrenamiento usa `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo; se evalua tambien regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) aplicado sobre todas las capas lineales del modelo base `Qwen/Qwen3.5-2B`. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, asi como las proyecciones especificas `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`, lo que sugiere que el modelo base incorpora componentes de atencion o estado con proyecciones adicionales mas alla de un transformer estandar.

El entrenamiento emplea el metodo DiscOpop, que combina una perdida DPO (`beta: 0.1`, `discopop_tau: 0.05`) con una perdida SFT sobre la respuesta elegida (`loss_types: ['discopop', 'sft']`, `loss_weights: [1.0, 1.0]`). Se ejecutaron 3 epocas con `learning_rate: 5e-06`, `batch_size: 4`, `gradient_accumulation_steps: 4`, `per_device_batch_size: 1`, planificador coseno con `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0` y `truncation_mode: keep_end`. El conjunto de datos `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`) contiene 388 filas con cobertura 0.388. La semilla utilizada fue 88.

## Capacidades

- Generacion de texto conversacional en indonesio y, por herencia del modelo base, en otros idiomas.
- Razonamiento aritmetico y resolucion de problemas matematicos de nivel escolar (GSM8K) en indonesio, con mejora medida de +0,91 puntos sobre el modelo base.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (el tag `conversational` aparece en los metadatos).
- Soporte de ajuste de preferencias: el checkpoint esta entrenado para preferir respuestas correctas frente a incorrectas en el dominio matematico.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar DiscOpop frente a DPO estandar o SFT puro en indonesio, gracias a los hiperparametros y revisiones de datos documentados.
- Investigacion academica sobre alineacion multilingue: permite medir el equilibrio entre mejora en el idioma objetivo (indonesio) y regresion en ingles, con intervalos de confianza Wilson publicados.
- Generacion de respuestas matematicas en indonesio para entornos educativos de bajo presupuesto: el modelo base de 2B parametros puede ejecutarse en hardware modesto, y el adaptador LoRA anade la especializacion sin aumentar el coste de inferencia.
- Punto de partida para ajustes adicionales: al ser un adaptador LoRA ligero sobre `Qwen/Qwen3.5-2B`, puede combinarse o continuarse con otros adaptadores en pipelines de investigacion.
- Benchmarking de robustez multilingue: util para validar que un ajuste en indonesio no degrada el rendimiento en ingles (delta medido de +0,30 puntos).
- Prototipado de asistentes conversacionales en indonesio para tareas de resolucion de problemas paso a paso, aprovechando la ventana de contexto de hasta 3072 tokens usada en entrenamiento.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al scorer `numeric_match_locale` con temperatura de decodificacion 0.0 y maximo de 2048 tokens. Los intervalos son Wilson al 95 %.

| Evaluacion | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0.7938 [0.771, 0.815] | 1319 | 0.7908 | +0.30 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DiscOpop nativo | 0.6710 [0.645, 0.696] | 1319 | 0.6619 | +0.91 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es `Qwen/Qwen3.5-2B`; el repositorio ocupa 3,9 GB en safetensors. No se infiere el tamano de pesos a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base `Qwen/Qwen3.5-2B` y de la cuantizacion elegida, que no se documenta.
- Opciones de despliegue: la libreria declarada es `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r8` | No disponible (base 2B) | No disponible (entrenamiento a 3072) | 0.6710 (n=1319) | MIT | Hugging Face, 84 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (segun nombre) | No disponible | 0.6619 (n=1319) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer el alcance; no esta pensado para produccion.
- Mejora modesta: el delta en indonesio es de +0,91 puntos y en ingles de +0,30 puntos, con intervalos de confianza amplios (por ejemplo, [0.645, 0.696] en indonesio), por lo que la mejora puede no ser estadisticamente concluyente en todos los escenarios.
- Conjunto de entrenamiento pequeno: 388 filas con cobertura 0.388, lo que limita la generalizacion fuera del dominio GSM8K.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; al ser un ajuste sobre un modelo de 2B parametros, el riesgo persiste.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: el ajuste se centra en indonesio; el comportamiento en otros idiomas distintos del ingles no esta evaluado.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; sin embargo, el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que puede complicar el despliegue en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Conjunto de evaluacion en indonesio: `sanggusti/gsm8k-id@4123fdb5` (referenciado en la model card)
- Conjunto de evaluacion en ingles: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
