# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigacion sobre ajuste por preferencias nativo en lenguas de bajos recursos, en este caso el javanes (`jv`), con semilla 66 y configuracion de serie `s01c_language_medium`.

El modelo resuelve un problema concreto: mejorar el rendimiento en tareas de razonamiento matematico (GSM8K) en javanes sin degradar el rendimiento en ingles. El ajuste se realiza con LoRA (r=16, alpha=32) sobre todos los modulos lineales, usando 325 pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs` durante 3 epocas. El contexto maximo de entrenamiento es de 3072 tokens.

Es relevante ahora porque documenta un caso reproducible de DPO en una lengua de bajos recursos con evaluacion dual (javanes e ingles) y deltas medidos frente al modelo base. Los resultados muestran una mejora de +3,49 puntos en javanes (0,2699 frente a 0,2350) y +1,36 puntos en ingles (0,8044 frente a 0,7908), lo que sugiere que el ajuste no produce olvido catastrofico en el idioma de mayor recurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, segun tag de Hugging Face) |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 3072 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`); evaluado tambien en ingles (`en`) |
| Licencia | MIT (segun la model card); el campo de licencia de Hugging Face no esta informado |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | DPO (sigmoid), LoRA |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 con arquitectura de transformer de texto (tag `qwen3_5_text`). El ajuste se realiza mediante DPO con funcion de perdida sigmoide (`loss_types: ['sigmoid']`), con `beta=0.1`, sobre adaptadores LoRA de rango 16 y alpha 32, aplicados a todos los modulos lineales (`all-linear`). Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion de estado `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que indica que el modelo base incorpora componentes de tipo SSM o hibridos en su arquitectura.

El entrenamiento usa 325 pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs` (cobertura 0,325), con `batch_size=4`, `gradient_accumulation_steps=4`, `learning_rate=5e-06`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `max_length=3072`, `truncation_mode=keep_end` y `train_on_inputs=True`, durante 3 epocas. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura de decodificacion 0,0 y un maximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto y razonamiento matematico en javanes, orientado a problemas de tipo GSM8K.
- Razonamiento aritmetico de varios pasos con evaluacion por coincidencia numerica localizada (`numeric_match_locale`).
- Capacidad multilingue limitada: el ajuste se centra en javanes, pero se evalua tambien el rendimiento en ingles para detectar regresion.
- Ajuste por preferencias (DPO) que alinea las respuestas con pares de preferencia del dataset de entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar DPO sigmoide en javanes, con hiperparametros y revisiones de dataset documentadas.
- Evaluacion comparativa de olvido catastrofico: al medir simultaneamente en javanes e ingles, permite analizar si el ajuste en una lengua de bajos recursos degrada el rendimiento en el idioma de mayor recurso.
- Generacion de soluciones a problemas aritmeticos en javanes: el modelo puede resolver problemas de tipo GSM8K en javanes con una precision del 26,99 % en el split evaluado.
- Linea base para experimentos de ajuste: al ser un checkpoint de una serie (`s01c_language_medium`, semilla 66), sirve como referencia para comparar otras semillas, configuraciones o metodos de ajuste.
- Analisis de calibracion y decodificacion: la evaluacion con temperatura 0,0 y coincidencia numerica localizada permite estudiar la estabilidad de las respuestas en tareas de matematicas.
- Prototipado de pipelines de evaluacion multilingue: el formato de exportacion de evaluaciones (`logs/<series>/<benchmark>/<lang>/<condition>/`) facilita integrar el checkpoint en pipelines de evaluacion automatizada.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes. El scorer es `numeric_match_locale`, con temperatura 0,0 y 2048 tokens maximos. Los intervalos son Wilson al 95 %. El delta es la diferencia en puntos de precision frente al modelo base evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO-sigmoid nativo | 0,2699 [0,247; 0,295] | 1319 | 0,2350 | +3,49 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y no se debe inferir del tamano del repositorio (3,9 GB, que incluye pesos y posibles artefactos de entrenamiento).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la libreria `transformers` y formato `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6` | no disponible | 3072 tokens (entrenamiento) | MIT (segun model card) | Hugging Face, 40 descargas | Checkpoint DPO sigmoide sobre Qwen/Qwen3.5-2B, javanes |
| Qwen/Qwen3.5-2B (modelo base) | no disponible | no disponible | no disponible | Hugging Face | Referencia base del estudio; precision 0,7908 en ingles y 0,2350 en javanes |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | Misma serie, semillas o configuraciones distintas; no se detallan en la informacion disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria fuera del modelo base y la propia serie del estudio.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card indica explicitamente que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precision baja en javanes: 0,2699 en GSM8K javanes, lo que limita su uso en produccion para tareas matematicas en ese idioma.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad ni de tasas de alucinacion; al ser un modelo de 2B ajustado con DPO sobre 325 pares, el riesgo de respuestas incorrectas o inventadas es relevante.
- Datos de entrenamiento limitados: solo 325 filas de preferencia (cobertura 0,325), lo que puede producir sobreajuste a ese conjunto.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face no esta informado; conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de uso comercial.
- Idiomas: el ajuste se centra en javanes; el rendimiento en otros idiomas no esta documentado.
- Contexto: la longitud de contexto documentada es de 3072 tokens (max_length de entrenamiento); no se especifica si el modelo soporta contextos mayores en inferencia.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
