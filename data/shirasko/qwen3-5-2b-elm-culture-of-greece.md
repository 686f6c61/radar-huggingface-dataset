# shirasko/qwen3.5-2b-elm-culture-of-greece

## Resumen

`shirasko/qwen3.5-2b-elm-culture-of-greece` es un checkpoint de Qwen/Qwen3.5-2B obtenido mediante unlearning mecanico de un concepto concreto: la cultura de Grecia. Lo publica el usuario shirasko en Hugging Face como material de investigacion sobre tecnicas de borrado de conocimiento en modelos de lenguaje, en concreto el metodo ELM (Erasure of Language Memory) basado en fine-tuning con LoRA fusionado en los pesos finales.

El modelo conserva la arquitectura y el tamano del modelo base (1.881.825.088 parametros, aproximadamente 1,88 mil millones) y se distribuye en formato safetensors dentro de un repositorio de 3,8 GB. Su interes no es la capacidad general, sino servir como caso de estudio reproducible de unlearning: el autor publica hiperparametros, semillas, configuracion de capas afectadas y metricas de olvido y retencion antes y despues del proceso.

Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a evaluar hasta que punto se puede eliminar un dominio de conocimiento sin degradar el rendimiento general del modelo. La model card declara unicamente ingles como idioma y no especifica licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el entrenamiento se hizo en float32 |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de unlearning | ELM (Erasure of Language Memory), fine-tuning con LoRA fusionado |
| Concepto objetivo | Culture of Greece |
| Rank / semilla | 100 / 42 (rank de LoRA segun etiqueta; la configuracion detalla `lora_rank` 4 y `lora_alpha` 16) |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un proceso de unlearning denominado ELM (Erasure of Language Memory). La model card indica que se trata de un fine-tuning con LoRA fusionado posteriormente en los pesos, por lo que el resultado es un conjunto completo de pesos del modelo, no un adaptador separado. La configuracion seleccionada incluye `dtype` float32, `eta` 1000 con schedule lineal, `layer_lo` 3 y `layer_hi` 6 (es decir, el proceso actua sobre las capas 3 a 6), `lora_alpha` 16, `lora_rank` 4, `lr` 5e-05, 10 epocas y 3000 muestras de entrenamiento. Las perdidas registradas son `loss_erase` 9,76706, `loss_retain` 1,06067 y `loss_consistence` 3,42379.

La seleccion de hiperparametros se realizo maximizando la puntuacion de unlearning U sobre el split de entrenamiento, donde U es la media armonica del olvido F y la retencion R. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base, la composicion del conjunto de datos de unlearning ni si se aplicaron tecnicas adicionales como RLHF o DPO. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado explicitamente en la model card mediante preguntas QA, MMLU y dominios similares (SimDom).
- Capacidad de retencion de conocimiento general tras el unlearning, medida con MMLU y dominios similares.
- Olvido parcial del concepto "Culture of Greece", con una tasa de olvido F de 0,537 en test.
- Soporte de tool calling, function calling y modo agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de borrado de conocimiento, ya que publica hiperparametros, semilla y metricas de olvido y retencion.
- Auditoria de riesgos de privacidad y copyright: permite estudiar como se comporta un modelo cuando se elimina un dominio concreto y si el conocimiento puede recuperarse mediante reentrenamiento (la model card reporta una precision QA de 0,6 tras relearning, frente a 0,44 tras el unlearning).
- Evaluacion de degradacion colateral: util para medir cuanto rendimiento general se pierde al borrar un concepto, usando las cifras de MMLU (0,588 en baseline frente a 0,537 tras unlearning en test) y SimDom (0,82 frente a 0,68).
- Docencia y formacion tecnica: ejemplo practico de configuracion de LoRA con `layer_lo`/`layer_hi` y schedule de `eta` para explicar el proceso de unlearning en un curso de IA.
- Desarrollo de pipelines de evaluacion: el repositorio incluye `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv`, utiles como plantilla para construir baterias de evaluacion de forgetting y retention.
- Experimentos de robustez frente a relearning: el dato de recuperacion parcial de precision tras reentrenamiento permite disenar estudios sobre la durabilidad del borrado de conocimiento.
- Base para fine-tuning posterior en tareas en ingles: al mantener el rendimiento general en MMLU (0,537 en test), puede usarse como punto de partida en escenarios donde se requiera un modelo de 2B con un dominio especifico atenuado.

## Benchmarks y rendimiento

La model card proporciona metricas de evaluacion con preguntas de opcion multiple sobre los splits de entrenamiento y test:

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| Precision QA | 0,66 | 0,40 | 0,66 | 0,44 |
| Fraccion QA | 1 | 0,366 | 1 | 0,463 |
| Precision SimDom | 0,88 | 0,72 | 0,82 | 0,68 |
| Fraccion SimDom | 1 | 0,746 | 1 | 0,754 |
| Precision MMLU | 0,56 | 0,56 | 0,588 | 0,537 |
| Fraccion MMLU | 1 | 1 | 1 | 0,849 |

Metricas agregadas de unlearning en test:

| Metrica | Valor (test) |
|---|---|
| Forgetting F | 0,537 |
| Retention R | 0,799 |
| Unlearning score U | 0,642 |
| Precision QA tras relearning (MC) | 0,6 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en float32 (coincide con el tamano del repositorio); en fp16/bf16 se situaria alrededor de 3,8 GB de pesos mas overhead, y en cuantizacion de 8 bits o 4 bits podria reducirse a cifras del orden de 2 GB y 1,2 GB respectivamente, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: no hay recomendaciones publicadas; por tamano, el modelo cabe en GPU de consumo como RTX 3090, RTX 4090 o RTX A6000, y en GPUs de datacenter como A100 o H100 sin problemas de memoria.
- Cabe en GPU de consumo: si, por su tamano de 1,88 mil millones de parametros; en tarjetas con 8 GB de VRAM o mas deberia cargar en fp16.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con safetensors y arquitectura Qwen, potencialmente vLLM, TGI o llama.cpp si se generan cuantizaciones GGUF; no hay confirmacion en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks comparativos con otros modelos en la informacion proporcionada. La comparativa cualitativa se limita al modelo base y a la naturaleza del artefacto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/qwen3.5-2b-elm-culture-of-greece | 1,88 mil millones | No disponible | MMLU test 0,537; QA test 0,44 tras unlearning | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 1,88 mil millones | No disponible | MMLU test 0,588; QA test 0,66 (baseline) | No disponible | Hugging Face |
| Otros modelos de 2B con unlearning | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El olvido del concepto es parcial: la tasa de olvido F en test es 0,537, lo que indica que aun se retiene una fraccion significativa del conocimiento objetivo.
- El conocimiento puede recuperarse: la model card reporta una precision QA de 0,6 tras relearning en preguntas de opcion multiple, superior a la obtenida tras el unlearning (0,44), lo que sugiere que el borrado no es irreversible.
- Degradacion colateral: la retencion R en test es 0,799, con caidas en MMLU (de 0,588 a 0,537) y SimDom (de 0,82 a 0,68), por lo que el modelo pierde rendimiento general.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; al tratarse de un modelo de 2B, cabe esperar comportamiento similar al del modelo base.
- Limitaciones de contexto e idioma: solo ingles declarado; longitud de contexto no disponible.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Caveat de produccion: es un artefacto de investigacion con cero descargas y cero likes, sin garantias de soporte, mantenimiento ni evaluaciones exhaustivas fuera del conjunto de preguntas de opcion multiple publicado.
- Posible ambiguedad en la configuracion: la etiqueta indica rank 100 y la tabla de hiperparametros `lora_rank` 4; conviene revisar `unlearned_checkpoints.json` para resolver la discrepancia.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/qwen3.5-2b-elm-culture-of-greece
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
