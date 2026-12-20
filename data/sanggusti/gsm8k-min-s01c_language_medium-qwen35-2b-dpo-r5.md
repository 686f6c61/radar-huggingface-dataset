# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (`s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el idioma min (minangkabau, Indonesia), y se evalua sobre una tarea de razonamiento aritmetico derivada de GSM8K.

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, todos los modulos lineales) entrenado durante 3 epocas con una tasa de aprendizaje de 5e-6 y beta de 0.1 sobre el conjunto `sanggusti/gsm8k-min-rft-pairs` (329 filas). Su relevancia es de investigacion: documenta el efecto de DPO sobre un modelo pequeno (2B) en un idioma de bajos recursos, con una mejora medida de +2.96 puntos porcentuales en min y +1.74 en ingles respecto al base.

El checkpoint esta pensado como artefacto de investigacion reproducible, con trazabilidad completa de hiperparametros, revisiones del dataset y exportaciones de evaluacion. No es un modelo listo para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano del repo: 3.9 GB) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (minangkabau); evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con pipeline de generacion de texto. El ajuste se realiza mediante DPO (Direct Preference Optimization) con perdida sigmoide, aplicando un adaptador LoRA de rango 16 y alpha 32 sobre todos los modulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de proyeccion de entrada/salida (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). La inclusion de modulos `in_proj_*` sugiere componentes adicionales dentro del bloque, aunque la model card no detalla la arquitectura interna del base.

El entrenamiento usa batch size efectivo de 16 (batch 4 x acumulacion 4, con per-device batch 1), learning rate 5e-6 con scheduler coseno, warmup ratio 0.03, weight decay 0.0, max grad norm 1.0, beta 0.1, dropout LoRA 0.05, 3 epocas, `train_on_inputs=True` y truncation mode `keep_end`. El dataset de preferencias es `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0.329. La semilla es 55. No se reporta numero total de tokens de entrenamiento ni composicion detallada del dataset mas alla de las filas indicadas.

## Capacidades

- Generacion de texto conversacional (`text-generation`, tag `conversational`).
- Razonamiento aritmetico de tipo GSM8K, evaluado con el scorer `numeric_match_locale` (coincidencia numerica con localizacion).
- Ajuste especifico para el idioma min (minangkabau), con evaluacion tambien en ingles.
- Capacidad de preferencia aprendida mediante DPO sigmoide sobre pares de respuestas.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas segun la evaluacion, con rendimiento en min de 0.3071 y en ingles de 0.8082.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 55, hiperparametros documentados) para medir el efecto de DPO sigmoide sobre un base de 2B en min.
- Evaluacion de tecnicas LoRA sobre modelos pequenos: al aplicar LoRA r=16 sobre todos los modulos lineales, permite estudiar el compromiso entre capacidad de adaptacion y coste de entrenamiento en un modelo de 2B.
- Generacion de respuestas aritmeticas en min: el modelo alcanza 0.3071 de accuracy en el split `gsm8k-min`, util para prototipos de tutoria o asistencia matematica en ese idioma, siempre con validacion humana.
- Regresion controlada en ingles: al mantener 0.8082 de accuracy en `gsm8k-en` tras el ajuste, puede usarse para estudiar el olvido catastrofico al especializar un modelo en un idioma minoritario.
- Reproducibilidad de estudios: las rutas de linaje (`configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`) permiten replicar el experimento completo en un pipeline de investigacion.
- Punto de partida para ajustes posteriores: el adaptador DPO puede combinarse o continuarse con otros adaptadores sobre Qwen3.5-2B en entornos de investigacion con presupuesto de GPU limitado.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048, intervalos de Wilson al 95%. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de accuracy.

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8082 [0.786, 0.829] | 1319 | 0.7908 | +1.74 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint nativo DPO-sigmoid | 0.3071 [0.283, 0.332] | 1319 | 0.2775 | +2.96 | `sanggusti/gsm8k-min@d468efb6` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros del repo no esta confirmado y la model card no indica el tamano del base. El tamano del repo es de 3.9 GB, dato que no debe usarse para inferir VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del tamano real del base `Qwen/Qwen3.5-2B` y de la cuantizacion, datos no confirmados.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, pero no se detalla soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5` | No disponible (base 2B) | No disponible (max_length entrenamiento 3072) | GSM8K-min 0.3071, GSM8K-en 0.8082 | MIT | Hugging Face, 78 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre del base) | No disponible | GSM8K-min 0.2775, GSM8K-en 0.7908 | No disponible en la informacion | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (segun este checkpoint) | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que no esta validado para produccion.
- Rendimiento bajo en el idioma objetivo: accuracy de 0.3071 en `gsm8k-min`, insuficiente para uso autonomo sin supervision humana.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un ajuste sobre un dataset de 329 filas, el riesgo de sobreajuste y de sesgo de muestra es alto.
- Riesgo de alucinacion: no evaluado en la model card; en tareas aritmeticas y de generacion abierta debe asumirse riesgo y validar con el scorer `numeric_match_locale` o revision humana.
- Limitaciones de contexto e idioma: la evaluacion cubre solo min e ingles; no hay datos de otros idiomas ni de tareas fuera de GSM8K.
- Restricciones de licencia: licencia MIT, permite uso comercial segun los terminos de la licencia, pero el modelo base `Qwen/Qwen3.5-2B` puede tener sus propias condiciones que deben verificarse antes de uso comercial.
- Caveat de parametros: el recuento de parametros del repo no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.
- Trazabilidad: la evaluacion se limita a un unico scorer y a dos splits; los intervalos de Wilson al 95% indican incertidumbre no despreciable en el split min (0.283-0.332).

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de preferencias: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
