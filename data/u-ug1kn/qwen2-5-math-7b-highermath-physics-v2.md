# U-Ug1kn/Qwen2.5-Math-7B-HigherMath-Physics-v2

## Resumen

El modelo `U-Ug1kn/Qwen2.5-Math-7B-HigherMath-Physics-v2` es un adaptador LoRA (entrenado con QLoRA en 4 bits) sobre el modelo base `Qwen/Qwen2.5-Math-7B-Instruct`, especializado en la resolucion de problemas universitarios de matematicas superiores y fisica. Lo desarrolla el usuario independiente U-Ug1kn y se publica en Hugging Face como adaptador PEFT, no como modelo completo: el repositorio pesa 0,2 GB y contiene unicamente los pesos del adaptador (40.370.176 parametros entrenables, el 0,919 % del total del modelo base).

El objetivo es que el modelo genere soluciones paso a paso en LaTeX con la respuesta final encapsulada en `\boxed{...}`, cubriendo areas como analisis matematico, algebra lineal, variables complejas, analisis funcional, topologia, mecanica, termodinamica y electromagnetismo. Se espera que responda tanto a consultas en ingles como en ruso mediante prompts de sistema diferenciados, aunque los datos de entrenamiento son exclusivamente en ingles.

Su relevancia radica en que es un ejemplo de ajuste fino ligero y reproducible (documentado con manifiestos de entrenamiento, evaluacion y control de contaminacion) sobre un modelo matematico de 7B, ejecutable en GPUs de consumo o en instancias gratuitas como Kaggle T4. No obstante, el propio autor restringe el alcance: no cubre olimpiadas avanzadas, ecuaciones diferenciales, fisica cuantica, optica ni generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5-Math-7B-Instruct con adaptador LoRA (PEFT) |
| Parametros totales | 4.393.342.464 (modelo base) + 40.370.176 entrenables en el adaptador |
| Parametros activos | no aplica (no es MoE); parametros entrenables: 40.370.176 (0,919 %) |
| Longitud de contexto | 1024 tokens (max_seq_length usado en entrenamiento); la ventana nativa del base no se especifica |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion (bitsandbytes 0.48.2); el adaptador puede aplicarse a pesos en fp16/bf16 o cuantizados |
| Idiomas soportados | ingles en los datos de entrenamiento; prompts de sistema en ingles y ruso (sin datos de entrenamiento en ruso segun la model card) |
| Licencia | other (`mixed-training-data`, definida en el enlace de la model card; base Apache-2.0) |
| Formato de pesos | safetensors con configuracion PEFT/LoRA; libreria `peft` |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango `r=16`, `alpha=32`, `dropout=0.05`, `bias=none` y `target_modules=all-linear` (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), con `task_type=CAUSAL_LM`. El entrenamiento se realizo en 4 bits NF4 con doble cuantizacion sobre una NVIDIA Tesla T4 (compute capability 7.5) en fp16, usando `paged_adamw_8bit`, learning rate `3e-5` con scheduler coseno, warmup 0.03, weight_decay 0.01 y `max_grad_norm` 0.3. Se ejecutaron 240 pasos de optimizacion (epoch 1.05) con batch efectivo 16, gradient checkpointing activado, `max_seq_length` de 1024 (las secuencias mas largas se descartaron, no se truncaron: 3657 de 4549 ejemplos) y un tiempo total de 2,70 horas (9709,8 segundos). La perdida final de entrenamiento (train_loss) fue de 0,8724.

Los datos proceden de cinco fuentes (53.572 escaneados, 4.699 aceptados, divididos en 4.549 de entrenamiento y 150 de validacion con `seed=42`): `textbookreasoning_physics` (2600), `openr1_math` (1400), `numina_math_1_5` (411), `bkorodi_ug_physics` (132) y `zsee_cot_linear_algebra` (156). El filtrado incluyo clasificacion tematica, deduplicacion exacta y por 5-gramas, limite de longitud y un guard antibasura de contaminacion contra 14.268 preguntas de evaluacion. Las topics del entrenamiento son mecanica (1256), analisis matematico (1244), electromagnetismo (858), termodinamica (577), algebra lineal (302), variables complejas (242), topologia (49) y analisis funcional (21). La normalizacion de respuestas limpió 1288 objetivos y descarto 1363 invalidos. Las fuentes de entrenamiento son 1762 con licencia Apache-2.0 y 2787 de licencia desconocida; las licencias `nc` estan excluidas.

## Capacidades

- Generacion de soluciones matematicas paso a paso en LaTeX con respuesta final en `\boxed{...}`.
- Resolucion de problemas universitarios de analisis matematico, algebra lineal, variables complejas, analisis funcional y topologia.
- Resolucion de problemas de fisica: mecanica, termodinamica y electromagnetismo.
- Soporte de prompts de sistema en ingles y ruso (aunque el entrenamiento se realizo solo en ingles).
- Especializacion en el formato de respuesta "razonamiento + recuadro final", util para evaluacion automatica.
- No soporta de forma declarada tool calling, function calling, agentes ni vision; el autor excluye explicitamente la generacion de codigo y la conversacion general.

## Casos de uso

- Correccion automatica de ejercicios de grado: el formato `\boxed{...}` permite extraer la respuesta final y compararla con la solucion oficial en pipelines de evaluacion.
- Asistente de estudio para asignaturas de matematicas y fisica de primer ciclo universitario, con explicaciones paso a paso en LaTeX.
- Generacion de problemas resueltos para material docente, usado como propuesta inicial que el profesorado revisa y edita.
- Apoyo en laboratorios de fisica para resolver problemas de mecanica, termodinamica y electromagnetismo con desarrollo intermedio visible.
- Integracion en entornos de investigacion en didactica, como linea base de comparacion frente a modelos generalistas en tareas de razonamiento STEM.
- Despliegue ligero en infraestructura propia: al ser un adaptador de 0,2 GB, puede cargarse sobre el base cuantizado en una unica GPU de consumo para pruebas internas.
- Demostracion de ajuste fino LoRA/QLoRA en entornos gratuitos (Kaggle T4) reproducible con los manifiestos publicados.

## Benchmarks y rendimiento

El autor documenta un eval emparejado ("comparison.json" en el repositorio, version v2.1) pero los resultados numericos no son visibles en la informacion proporcionada. Los conjuntos de evaluacion declarados incluyen `math500`, `rumath500`, `college_math`, `omnimath`, `olympiadbench`, `ugphysics`, `scibench` y un conjunto `custom` de 32 preguntas (total 14.268).

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es de 0,2 GB; cargando el modelo base en 4 bits NF4 se requiere aproximadamente 4-6 GB de VRAM, y en fp16/bf16 en torno a 14-16 GB.
- GPU recomendadas: NVIDIA Tesla T4 (la usada en entrenamiento), RTX 3090/4090 (24 GB) para fp16, A100/H100 para despliegues mayores.
- Cabe en GPU de consumo: si, cargando el base en 4 bits o 8 bits (por ejemplo, RTX 3060 de 12 GB en cuantizacion 4-bit).
- Opciones de despliegue: Transformers + PEFT; llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM/TGI si se fusiona el adaptador. No hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Math-7B-Instruct (base) | 7B | no disponible | Matematicas generales | Apache-2.0 | Hugging Face publica |
| Qwen2.5-Math-7B-HigherMath-Physics-v2 | 7B + LoRA 40,4M | 1024 (entrenamiento) | Matematicas y fisica universitarias, EN/RU | mixed-training-data | Hugging Face, repositorio pequeño con adaptador |
| Modelos matematicos derivados de Qwen2.5-Math (otras adaptaciones comunitarias) | 7B | no disponible | Variable | variable | dispersion comunitaria |

## Limitaciones y advertencias

- Riesgo de alucinacion en problemas fuera de su dominio (olimpiadas avanzadas, EDP, fisica cuantica, optica, relatividad especial), donde el autor recomienda no usarlo.
- Entrenado exclusivamente con datos en ingles: las peticiones en ruso cuentan solo con prompts de sistema, sin datos de entrenamiento, lo que puede degradar la consistencia.
- Longitud de contexto limitada a 1024 tokens durante el entrenamiento; las secuencias mas largas se descartaron y el modelo puede fallar con problemas extensos.
- Licencia `mixed-training-data`: mezcla fuentes Apache-2.0 con fuentes de licencia desconocida (2787 de los 4699 ejemplos aceptados), lo que introduce riesgo juridico para uso comercial o redistribucion.
- El adaptador depende del base `Qwen/Qwen2.5-Math-7B-Instruct` y debe cargarse con PEFT; no es un modelo autonomo.
- El repositorio tiene 0 descargas y 0 likes en el momento del registro; no hay validacion independiente de la comunidad.
- Posibles sesgos no evaluados en el modelo base (Qwen2.5-Math); no hay estudio de sesgos especifico.
- No soporta generacion de codigo ni conversacion general, segun su uso previsto declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/U-Ug1kn/Qwen2.5-Math-7B-HigherMath-Physics-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct
- Dataset `textbookreasoning_physics`: https://huggingface.co/datasets/mingye94/textbookreasoning_physics
- Dataset `open-r1/OpenR1-Math-220k`: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset `project-numina/NuminaMath-1.5`: https://huggingface.co/datasets/project-numina/NuminaMath-1.5
- Dataset `bkorodi/undergraduate-physics-reasoning-corpus`: https://huggingface.co/datasets/bkorodi/undergraduate-physics-reasoning-corpus
- Dataset `0xZee/dataset-CoT-Linear-Algebra-667`: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
