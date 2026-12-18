# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste por preferencias nativo (`s01c_language_medium`). El objetivo es mejorar el razonamiento aritmetico de Qwen3.5-2B en bjn (banjar, una lengua de Indonesia), un idioma de bajos recursos, usando un conjunto de pares de preferencia derivado de GSM8K traducido (`sanggusti/gsm8k-bjn-rft-pairs`, 422 filas).

El checkpoint se entrena con LoRA (r=16, alpha=32, dropout=0.05) sobre todos los modulos lineales, con 3 epocas, learning rate 5e-6, beta KTO de 0.1 y longitud maxima de 3072 tokens. Segun la model card, el resultado es una mejora de +7,73 puntos de precision en bjn (0,4223 frente a 0,3450 del base, n=1319) con una regresion minima en ingles (+0,83 puntos, 0,7991 frente a 0,7908), lo que lo convierte en una referencia util para investigar el trade-off entre especializacion en idiomas de bajos recursos y retencion de capacidades generales en modelos pequenos.

Su relevancia actual es metodologica: documenta de forma reproducible (semilla 66, revisiones de dataset fijadas, intervalos de Wilson al 95 %) un caso de ajuste por preferencias con pocos datos y LoRA sobre un modelo de 2B, un regimen accesible para investigadores con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (qwen3_5_text, transformer con modulos de atencion con proyecciones `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`; detalles exactos de atencion no disponibles) |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 3072 tokens (max_length de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | bjn (banjar) como idioma de entrenamiento; ingles evaluado para regresion; resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un adaptador LoRA con r=16, alpha=32, dropout=0.05 y modulos objetivo `o_proj`, `down_proj`, `v_proj`, `gate_proj`, `up_proj`, `q_proj`, `k_proj`, `out_proj` y las proyecciones lineales del bloque de atencion (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El ajuste usa KTO (`loss_type: kto`) con beta=0.1, learning rate 5e-6, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, weight decay 0.0, max_grad_norm 1.0, batch efectivo de 4 (batch_size 4, gradient_accumulation_steps 2, per_device_batch_size 2), 3 epocas y `train_on_inputs: True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-bjn-rft-pairs` en la revision `ef600368cdfda4fadea303c982d21a5baa44e185`, con 422 filas y una cobertura declarada de 0.422. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura 0.0 y max tokens 2048, comparando contra el base fijado sobre el mismo split con intervalos de Wilson al 95 %. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF/DPO) mas alla del propio esquema KTO con LoRA.

## Capacidades

- Generacion de texto conversacional en bjn (banjar) y en ingles, heredada del base Qwen3.5-2B.
- Razonamiento aritmetico de tipo GSM8K (problemas de matematicas de primaria en varios pasos), especialidad declarada del ajuste.
- Evaluacion de respuestas numericas mediante el scorer `numeric_match_locale`, con normalizacion por locale.
- Capacidad multilingue limitada: bjn como idioma objetivo y en como idioma de control; el resto de idiomas no esta documentado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible (solo se evalua razonamiento aritmetico de un turno).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible (semilla 66, revisiones fijadas) para comparar KTO con DPO u otros metodos sobre el mismo dataset de 422 pares en bjn.
- Evaluacion del trade-off especializacion-retencion: util para medir cuanto gana un modelo de 2B en bjn (+7,73 puntos) y cuanto pierde en ingles (+0,83 puntos) al aplicar LoRA con KTO, un analisis habitual en estudios de alineamiento multilingue.
- Tutoria de matematicas basicas en banjar: el modelo puede resolver problemas aritmeticos de varios pasos planteados en bjn, con una precision del 42,23 % en el split de evaluacion, adecuada para prototipos de asistencia educativa con revision humana.
- Generacion de datos sinteticos de razonamiento en bjn: el checkpoint puede producir cadenas de razonamiento que, filtradas por el scorer numerico, alimenten nuevos conjuntos de entrenamiento para idiomas de Indonesia.
- Banco de pruebas de cuantizacion y despliegue en consumer GPU: al derivar de un modelo de 2B, permite validar pipelines de inferencia (transformers, llama.cpp u Ollama) en hardware modesto antes de escalar a modelos mayores.
- Analisis de sesgos y calidad linguistica en banjar: util como baseline para estudiar como un ajuste de preferencias con datos traducidos de GSM8K afecta la fluidez y la correccion en una lengua de bajos recursos.
- Comparacion de metodos de adaptacion (LoRA frente a ajuste completo, KTO frente a DPO) en entornos academicos con presupuesto de computo reducido, gracias a que el adaptador y los hiperparametros estan completamente documentados.

## Benchmarks y rendimiento

Datos de la model card (scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95 %):

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0,4223 [0,396; 0,449] | 1319 | 0,3450 | +7,73 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint KTO | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al derivar de un modelo de 2B, la inferencia en fp16 requeriria aproximadamente 4-6 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1,5-2,5 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano del base, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin necesidad de tensor parallelism.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 6 GB o mas en fp16 y con 3-4 GB en cuantizacion de 4 bits (estimacion no verificada).
- Opciones de despliegue: transformers (libreria declarada, `endpoints_compatible`); llama.cpp, Ollama, vLLM o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r6 | Base Qwen3.5-2B (adaptador LoRA) | 3072 (entrenamiento) | 0,4223 en bjn; 0,7991 en en (GSM8K, numeric_match_locale) | MIT | Hugging Face, 71 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (aprox., segun nombre) | No disponible | 0,3450 en bjn; 0,7908 en en (mismo split) | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | Base Qwen3.5-2B | 3072 | No disponible | MIT (segun este checkpoint) | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma tarea (razonamiento aritmetico en banjar).

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la identificacion de idioma (LID) queda por debajo del umbral de 0,90 y que el idioma esta en `pool_exclude`, por lo que la calidad linguistica en banjar puede no ser fiable.
- Precision limitada: 0,4223 en bjn implica que mas de la mitad de los problemas GSM8K evaluados se responden incorrectamente; no es apto para uso autonomo en tareas aritmeticas sin verificacion.
- Riesgo de alucinacion en razonamiento multi-paso: al ser un modelo de 2B ajustado con solo 422 pares de preferencia, puede generar cadenas de razonamiento plausibles pero incorrectas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un base entrenado mayoritariamente en otros idiomas, es esperable un sesgo hacia el ingles y hacia patrones de traduccion automatica en bjn.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion; no obstante, el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveat de produccion: el checkpoint se publica como material de investigacion (`research` en las etiquetas), con 71 descargas y sin validacion externa; no se recomienda su despliegue en produccion sin evaluacion adicional.
- Contexto de entrenamiento de 3072 tokens: conversaciones o problemas mas largos pueden degradar el rendimiento.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en bjn: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
