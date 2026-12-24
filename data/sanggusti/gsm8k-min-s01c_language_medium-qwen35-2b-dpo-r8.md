# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el idioma `min` (minangkabau), con el objetivo de mejorar el razonamiento aritmetico en ese idioma sin degradar el rendimiento en ingles.

El adaptador se entreno con LoRA (r=16, alpha=32) sobre todos los modulos lineales, incluidas las proyecciones de atencion y las proyecciones del bloque SSM (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que confirma que el base emplea una arquitectura hibrida con componentes de espacio de estado. El conjunto de datos de preferencias utilizado es `sanggusti/gsm8k-min-rft-pairs` (329 filas, cobertura 0.329) y el entrenamiento se realizo durante 3 epocas con una longitud maxima de 3072 tokens.

El resultado reportado por el autor muestra una mejora de +3,94 puntos de exactitud en minangkabau (0,3169 frente a 0,2775 del base) y una mejora marginal de +0,91 puntos en ingles (0,7998 frente a 0,7908), medidos con el scorer `numeric_match_locale` sobre 1319 ejemplos por condicion. Es un artefacto de investigacion con licencia MIT y 138 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con componentes SSM (inferido de los modulos objetivo LoRA: `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`); tipo `qwen3_5_text` |
| Parametros totales | no disponible (el alcance del recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precision de entrenamiento) |
| Idiomas soportados | `min` (minangkabau) declarado; el modelo base Qwen3.5-2B soporta multilingue, pero el autor no detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA fusionado o anotado sobre `Qwen/Qwen3.5-2B`. Los modulos objetivo del adaptador incluyen las proyecciones estandar de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) junto con proyecciones especificas de un bloque de espacio de estado (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que indica que el modelo base combina atencion con capas SSM o Mamba-like. El adaptador tiene rango 16, alpha 32, dropout 0,05 y se aplica a todos los modulos lineales.

El entrenamiento se realizo con DPO de perdida sigmoide sobre el dataset `sanggusti/gsm8k-min-rft-pairs` en su revision `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas y cobertura 0,329. Hiperparametros: batch efectivo 16 (batch_size 4 con 4 pasos de acumulacion y per_device_batch_size 1), learning rate 5e-6 con scheduler coseno, warmup ratio 0,03, 3 epocas, max_length 3072, beta 0,1, weight_decay 0,0 y max_grad_norm 1,0. La semilla es 88 y `train_on_inputs` esta activado. El truncado usa `keep_end`, de modo que se conservan los tokens finales de las secuencias largas.

La evaluacion se realizo con temperatura 0,0, max tokens 2048 y el scorer `numeric_match_locale`, con intervalos de confianza Wilson al 95 %. El objetivo declarado del estudio es mejorar el razonamiento aritmetico en minangkabau sin causar regresion en ingles.

## Capacidades

- Generacion de texto conversacional con el formato de chat de la familia Qwen3.5.
- Razonamiento aritmetico de tipo GSM8K, entrenado especificamente para preguntas y respuestas en minangkabau.
- Mantenimiento parcial de capacidades en ingles tras el ajuste (0,7998 de exactitud en el test en ingles).
- Capacidad de razonamiento multilingue heredada del modelo base Qwen3.5-2B.
- Comportamiento de preferencia: el entrenamiento DPO favorece respuestas correctas frente a incorrectas en el dominio matematico.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, modo thinking, vision o audio; el tag indica `text-generation` y la arquitectura es de texto.

## Casos de uso

- Evaluacion de tecnicas de DPO para idiomas de bajos recursos: sirve como punto de comparacion reproducible (semilla 88, dataset fijado por revision) en estudios de preferencia sobre minangkabau, con medicion en GSM8K-min.
- Tutor de matematicas basicas en minangkabau: el modelo puede resolver problemas aritmeticos escolares en ese idioma, aunque con una exactitud del 31,69 %, adecuada solo para entornos experimentales o de asistencia con verificacion humana.
- Clasificacion o filtrado de respuestas candidatas: dado que la mejora se mide por exactitud numerica, puede usarse como re-ranker en una tuberia que genere varias candidatas y seleccione la mas plausible numericamente.
- Investigacion sobre regresion entre idiomas: permite medir el equilibrio entre mejora en la lengua de destino (+3,94) y deriva en ingles (+0,91) dentro de experimentos de ajuste multilingue.
- Prototipado de asistentes conversacionales en minangkabau: para validar formatos de respuesta, plantillas de chat y flujos conversacionales antes de escalar a un modelo mayor.
- Referencia en benchmarks internos: puede integrarse en un banco de pruebas automatizado con `numeric_match_locale` para monitorizar comparaciones entre checkpoints de la serie `s01c_language_medium`.

## Benchmarks y rendimiento

Evaluacion reportada por el autor con el scorer `numeric_match_locale`, temperatura 0,0 y max tokens 2048. Intervalos Wilson al 95 %.

| Benchmark | Condicion | Exactitud | n | Base | Delta (pp) | Datos |
|---|---|---|---|---|---|---|
| GSM8K-en | Regresion en ingles, checkpoint DPO | 0,7998 [0,777, 0,821] | 1319 | 0,7908 | +0,91 | `sanggusti/gsm8k-en@675872dd` |
| GSM8K-min | Checkpoint nativo DPO-sigmoide | 0,3169 [0,292, 0,343] | 1319 | 0,2775 | +3,94 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision porque el recuento de parametros sin verificar y el tamano del repo (3,9 GB, que probablemente incluye optimizador o adaptadores adicionales) no permiten inferir con fiabilidad. El modelo base es Qwen3.5-2B, por lo que en precision BF16 la inferencia deberia situarse en el rango de 4-5 GB de VRAM y en cuantizacion 4 bits en torno a 1,5-2 GB, pero esto es una estimacion derivada del base, no un dato del autor.
- GPU recomendadas: para el checkpoint completo, una GPU consumer con 6-8 GB o mas deberia ser suficiente segun la estimacion anterior; para el adaptador LoRA, cualquier GPU con 4-6 GB puede cargarlo junto al base en precision reducida.
- Cabe en GPU consumer: previsiblemente si (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque el fabricante no aporta datos.
- Opciones de despliegue: transformers (libreria declarada), formato safetensors; compatible con endpoints compatibles (`endpoints_compatible`). No hay publicacion de pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8`) | no disponible (base 2B) | no disponible (entrenamiento 3072) | GSM8K-en 0,7998; GSM8K-min 0,3169 | MIT | Hugging Face, 138 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | no disponible | GSM8K-en 0,7908; GSM8K-min 0,2775 | segun Qwen (no detallada aqui) | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | MIT (segun esta ficha) | no disponible |
| Alternativas de ajuste DPO para idiomas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion; el propio autor remite a los informes del estudio para acotar su alcance.
- Exactitud en minangkabau de solo 0,3169: no es apto para uso en produccion sin verificacion humana.
- Entrenamiento sobre un dataset pequeno (329 filas) y 3 epocas: riesgo alto de sobreajuste al dominio GSM8K y de alucinacion fuera de ese tipo de tareas.
- Sesgos no analizados: no hay informacion sobre sesgos sociales, linguisticos o de genero del checkpoint.
- Riesgo de alucinacion en respuestas abiertas: el ajuste DPO optimiza preferencias en un dominio estrecho (pares de respuestas aritmeticas) y no refuerza la factualidad general.
- Limitaciones de longitud: la longitud maxima de entrenamiento es de 3072 tokens con truncado `keep_end`, por lo que contextos mas largos pueden degradar la calidad.
- Cobertura del dataset de 0,329: aproximadamente un tercio del corpus de referencia fue utilizado en el entrenamiento, lo que puede favorecer memorizacion parcial.
- La licencia MIT permite uso comercial, pero la condicion del modelo base Qwen3.5-2B debe respetarse; no se detalla en la informacion disponible.
- El recuento de parametros esta sin verificar y no debe usarse para derivar requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Repositorio y documentacion del estudio (configs, logs, ledger): no disponible como URL; la model card cita `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json` y `docs/experiments.md` (seccion 3)
