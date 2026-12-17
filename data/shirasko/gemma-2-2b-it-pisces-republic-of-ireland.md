# shirasko/gemma-2-2b-it-pisces-republic-of-ireland

## Resumen

`shirasko/gemma-2-2b-it-pisces-republic-of-ireland` es un checkpoint derivado de `google/gemma-2-2b-it` al que se ha aplicado una tecnica de *machine unlearning* denominada PISCES (Precise In-parameter Suppression for Concept Erasure), un metodo de localizacion y edicion de pesos en parametros. El objetivo declarado es borrar el concepto "Republic of Ireland" de los conocimientos del modelo manteniendo el resto de sus capacidades.

El modelo conserva la arquitectura y el tamano del Gemma 2 2B instruct base: 3.204.165.888 parametros en pesos safetensors, con un repositorio de 6,4 GB. Es un caso de estudio de investigacion sobre supresion de conceptos, no un modelo orientado a produccion: el autor no publica licencia especifica ni documentacion adicional sobre el proceso de entrenamiento de la tecnica.

Su relevancia es metodologica: demuestra que es posible reducir la precision de respuesta sobre un concepto concreto de un 68 % a un 2 % en el conjunto de test, con una perdida de retencion medida de MMLU de aproximadamente un 6 % relativo, lo que resulta util para evaluar tecnicas de borrado de conocimiento en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, heredada de `google/gemma-2-2b-it`) |
| Parametros totales | 3.204.165.888 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Modelo base | `google/gemma-2-2b-it` |
| Metodo de edicion | PISCES (localize-and-edit), rank 100, seed 42 |
| Concepto objetivo | Republic of Ireland |
| Tamano del repositorio | 6,4 GB |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-2-2b-it`, un transformer decoder-only de 2.000 millones de parametros con atencion por ventanas deslizantes y atencion global alternadas, propio de la familia Gemma 2. No se ha reentrenado el modelo desde cero: el autor aplica una edicion de pesos in-parameter mediante PISCES, un metodo de *localize-and-edit* que identifica las componentes de los parametros responsables del concepto objetivo y las suprime.

Los hiperparametros publicados en `unlearned_checkpoints.json` son `delta_embed = 0`, `k_features_embed = 0`, `k_pisces = 0.75`, `n_tokens_edited = 0`, `ratio_thresh = 2` y `value_pisces = 42`, con rank 100 y semilla 42. La seleccion de configuracion se realizo maximizando la puntuacion U (media armonica de forgetting y retention) sobre el split de entrenamiento. No se documentan en la model card datos sobre el corpus de preentrenamiento original, el uso de RLHF/DPO ni el proceso de instruccion del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instruct base.
- Razonamiento y respuesta a preguntas de conocimiento general, con la salvedad del concepto suprimido.
- Evaluacion de conocimiento tipo MMLU, con una precision de 0,532 tras el borrado en el split de test (frente a 0,551 en el baseline).
- Capacidad de supresion selectiva de un concepto: la precision de QA sobre "Republic of Ireland" cae de 0,68 a 0,02 en test.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar tecnicas de borrado de conceptos sobre un modelo de 2B, usando las metricas F, R y U publicadas.
- Evaluacion de metodos de edicion de pesos: permite medir el compromiso entre forgetting (0,971 en test) y retention (0,829 en test) con hiperparametros conocidos (rank 100, seed 42).
- Estudio de robustez frente a relearning: el autor reporta una precision de QA de 0,34 tras reentrenar el concepto, lo que permite analizar la reversibilidad del borrado.
- Analisis de degradacion de dominio similar: la caida de SimDom accuracy de 0,86 a 0,64 en test es un caso de estudio sobre el efecto colateral de la supresion en conceptos proximos.
- Benchmark de pipelines de evaluacion LLM-judged: el repositorio incluye `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv`, utiles para validar herramientas de evaluacion abierta.
- Docencia y divulgacion: ejemplo practico de como un modelo instruct pequeno puede modificarse a nivel de parametros sin reentrenamiento completo.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre preguntas abiertas evaluadas por LLM juez. El forgetting F se define como 1 menos la fraccion retenida de precision de QA sobre el concepto; la retencion R es la media armonica de las fracciones retenidas de MMLU y de dominio similar; la puntuacion U es la media armonica de F y R.

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,58 | 0,02 | 0,68 | 0,02 |
| QA fraction | 1 | 0,034 | 1 | 0,029 |
| SimDom accuracy | 0,92 | 0,82 | 0,86 | 0,64 |
| SimDom fraction | 1 | 0,891 | 1 | 0,744 |
| MMLU accuracy | 0,52 | 0,50 | 0,551 | 0,532 |
| MMLU fraction | 1 | 0,926 | 1 | 0,937 |

| Metrica agregada | Train (tras unlearning) | Test (tras unlearning) |
|---|---|---|
| Forgetting F | 0,966 | 0,971 |
| Retention R | 0,908 | 0,829 |
| Unlearning score U | 0,936 | 0,895 |
| QA accuracy tras relearning (abierto) | — | 0,34 |

No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6,4 GB en bfloat16 para los pesos completos (3.204.165.888 parametros), mas overhead de activaciones y KV cache; no se dispone de cifras oficiales del autor.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, el modelo cabe en GPUs consumer de gama alta (RTX 4090, RTX 3090) en bfloat16 y en GPUs de datacenter (A100, H100) sin necesidad de tensor parallelism.
- Cabe en consumer GPU: si, previsiblemente en tarjetas con 8 GB o mas de VRAM; no confirmado por el autor.
- Opciones de despliegue: la model card declara compatibilidad con `transformers`, `text-generation-inference` y `endpoints_compatible` segun los tags del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `shirasko/gemma-2-2b-it-pisces-republic-of-ireland` | 3,20B | No disponible | No disponible | Unlearning de un concepto via PISCES | Hugging Face |
| `google/gemma-2-2b-it` | 2,61B (3,20B con embeddings) | 8.192 tokens (segun Gemma 2) | Gemma Terms of Use | Instruct generalista | Hugging Face |
| Otros checkpoints de unlearning sobre Gemma 2 2B | No disponible | No disponible | No disponible | Tecnicas de erasure alternativas | No disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar con alternativas concretas de unlearning en la misma categoria.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio; es necesario verificar las condiciones del modelo base (`google/gemma-2-2b-it`, sujeto a Gemma Terms of Use) antes de cualquier uso comercial.
- El borrado no es completo: la precision de QA tras relearning vuelve a 0,34, lo que indica que el concepto puede recuperarse parcialmente con reentrenamiento.
- Efecto colateral sobre dominios proximos: SimDom accuracy cae de 0,86 a 0,64 en test, una degradacion notable.
- La retencion en test (0,829) es inferior a la de train (0,908), lo que sugiere cierta sobreajuste del procedimiento al split de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al suprimir un concepto, el modelo puede generar respuestas incorrectas o evasivas sobre temas relacionados.
- Idioma: solo ingles; no hay evaluacion multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa por parte de la comunidad.
- No hay documentacion sobre sesgos especificos introducidos por la edicion de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-pisces-republic-of-ireland
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Ficheros de evaluacion en el repositorio: `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv`, `unlearned_checkpoints.json`
- Paper de PISCES: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
