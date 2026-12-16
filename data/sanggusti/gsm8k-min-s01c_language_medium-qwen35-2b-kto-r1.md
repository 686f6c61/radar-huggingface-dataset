# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de ajuste fino por preferencias (KTO) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias nativo (`s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el idioma `min` (minangkabau), con semilla 11. El modelo resuelve un problema acotado: mejorar el rendimiento en aritmética de nivel escolar (GSM8K) en ese idioma sin degradar en exceso el rendimiento en ingles.

El ajuste se realizo con LoRA (r=16, alpha=32, todos los modulos lineales) y KTO (`beta=0.1`) sobre un conjunto de 329 pares de preferencia derivados de GSM8K en `min`, con una longitud maxima de 3072 tokens, 3 epocas y tasa de aprendizaje 5e-6. El resultado reportado por el autor es una mejora de +4,85 puntos de exactitud numerica en `min` (de 0,2775 a 0,3260) a costa de una caida de -1,59 puntos en ingles (de 0,7908 a 0,7748).

Es relevante ahora como artefacto de investigacion reproducible: documenta hiperparametros, revisiones de dataset, intervalos de confianza de Wilson y la referencia del modelo base, lo que permite auditar el efecto real del ajuste. No es un modelo de proposito general ni un lanzamiento de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (arquitectura del modelo base Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; tamano del repo 3,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; ingles evaluado como regresion |
| Licencia | MIT (segun frontmatter de la model card); la metadata de Hugging Face no la declara |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`. La presencia de modulos `in_proj_*` sugiere componentes de estado o atencion lineal en el bloque base, aunque la model card no describe la arquitectura interna.

El metodo de alineacion es KTO (`loss_type: kto`, `beta: 0.1`) sobre el dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`, 329 filas, cobertura 0,329). Hiperparametros: `batch_size=4`, `per_device_batch_size=2`, `gradient_accumulation_steps=2`, `learning_rate=5e-6`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `n_epochs=3`, `train_on_inputs=True`. No se mencionan tecnicas como decodificacion especulativa ni RLHF adicional.

## Capacidades

- Generacion de texto en el dominio de problemas aritmeticos de nivel escolar (GSM8K) en idioma `min`.
- Razonamiento numerico de un solo paso y multi-paso dentro del formato de evaluacion `numeric_match_locale`.
- Capacidad multilingue limitada: ingles preservado parcialmente (0,7748 de exactitud tras el ajuste).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso fuera del formato de evaluacion.
- No se documenta vision, audio, modo de pensamiento ni etiquetas think.
- El ajuste LoRA se aplica sobre el modelo base, por lo que hereda las capacidades de `Qwen/Qwen3.5-2B` no verificadas en esta ficha.

## Casos de uso

- Investigacion de alineacion en idiomas de bajos recursos: sirve como punto de comparacion reproducible para medir el efecto de KTO frente a otros metodos (DPO, RFT) sobre el mismo base y dataset, gracias a la documentacion de hiperparametros y revisiones fijadas.
- Evaluacion de regresion multilingue: permite cuantificar el coste en ingles (-1,59 puntos) de mejorar el rendimiento en `min`, util para disenar estrategias de ajuste con presupuesto de degradacion controlado.
- Generacion de respuestas aritmeticas en minangkabau: el modelo puede resolver problemas de GSM8K en `min` con una exactitud del 32,6 %, adecuado para prototipos de tutoria escolar en ese idioma.
- Analisis de sesgo de idioma: al comparar las condiciones `en` y `min` sobre el mismo split (n=1319), sirve para estudiar la brecha de rendimiento entre idiomas de altos y bajos recursos.
- Reproduccion de experimentos: los pines de dataset y la configuracion de serie (`configs/series/s01c_language_medium.yaml`) permiten replicar el entrenamiento en entornos de investigacion con GPU unica.
- Base para ajustes posteriores: al ser un checkpoint LoRA sobre Qwen3.5-2B, puede servir como inicializacion para experimentos adicionales de preferencia en `min` o en idiomas relacionados.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (primario), temperatura de decodificacion 0,0, maximo 2048 tokens e intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7748 [0,752, 0,797] | 1319 | 0,7908 | -1,59 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint KTO nativo | 0,3260 [0,301, 0,352] | 1319 | 0,2775 | +4,85 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y la model card no ofrece cifras; el tamano del repo es de 3,9 GB, lo que da una cota superior del almacenamiento de pesos, no de la VRAM necesaria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la libreria `transformers` y pesos safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1` | no disponible (base Qwen3.5-2B) | no disponible | 0,3260 en `min`; 0,7748 en `en` | MIT (segun model card) | Hugging Face, 149 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | no disponible | 0,2775 en `min`; 0,7908 en `en` | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (modelos de 2B ajustados para idiomas de bajos recursos), por lo que se indica "no disponible" en esos campos.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta validado para produccion.
- Exactitud baja en el idioma objetivo: 0,3260 en `min` implica que aproximadamente dos de cada tres problemas se resuelven de forma incorrecta.
- Regresion en ingles: el ajuste degrada la exactitud en ingles en 1,59 puntos, lo que debe tenerse en cuenta si se usa en entornos multilingues.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de 2B ajustados con LoRA sobre dominios estrechos tienden a degradar su comportamiento fuera de distribucion.
- Cobertura de datos limitada: solo 329 filas de entrenamiento (cobertura 0,329), lo que restringe la generalizacion.
- Licencia: la model card declara MIT, pero la metadata de Hugging Face no la expone; conviene verificar antes de uso comercial.
- Idiomas: solo se declara `min`; no hay evaluacion en castellano ni en otros idiomas.
- Sin datos de cuantizacion, contexto maximo de inferencia ni requisitos de hardware documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
