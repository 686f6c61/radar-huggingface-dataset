# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino mediante LoRA (RFT-SFT) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario `sanggusti` como parte de un estudio de ajuste de preferencias nativo (serie `s01c_language_medium`, semilla 88). El objetivo del ajuste es mejorar el razonamiento aritmetico con problemas de tipo GSM8K en indonesio (`id`), en un contexto de investigacion sobre lenguas de bajos recursos (`low-resource`, `indonesian-languages`).

El modelo parte de los pesos de Qwen/Qwen3.5-2B (2B parametros) y se entrena con el conjunto de datos `sanggusti/gsm8k-id-rft` (807 filas, revision `d5054fad...`). El autor documenta mejoras de exactitud en indonesio y en lenguas relacionadas (javanés, sundanés, minangkabau, banjar, banyumasan) frente al modelo base, sin regresar en ingles segun los datos reportados.

Es relevante como ejemplo de adaptacion de un modelo grande (familia Qwen3.5) a una tarea numerica concreta y a un idioma de bajos recursos con recursos computacionales minimos, usando LoRA de rango 16 y 3 epocas sobre un dataset de menos de 1.000 ejemplos. El alcance declarado es experimental ("research artifact").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`); ajuste LoRA sobre base Qwen/Qwen3.5-2B |
| Parametros totales | 2B (según `base_model: Qwen/Qwen3.5-2B`; el recuento exacto del checkpoint no esta verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; no se indica GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | indonesio (`id`) como idioma objetivo; evaluado tambien en en, jv, su, min, ban, bjn |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano de repo 3.9 GB) |

Notas de la ficha: el recuento de parametros del checkpoint no esta verificado por el autor. Tamano de repo 3.9 GB con pesos en safetensors.

## Arquitectura y entrenamiento

El checkpoint se obtiene aplicando LoRA (rango 16, alpha 32, dropout 0.05) sobre el modelo Qwen/Qwen3.5-2B. Los modulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, todos lineales. El resto de hiperparametros: batch size 4, learning rate 2e-4, scheduler coseno con 0.5 ciclos, warmup 3 %, weight decay 0.0, max grad norm 1.0, 3 epocas, semilla 88, train_on_inputs=True.

El entrenamiento usa el dataset `sanggusti/gsm8k-id-rft` (807 filas, cobertura 0.807) en indonesio. La evaluacion se realiza con el scorer `numeric_match_locale` (temperatura 0.0, max tokens 2048) sobre conjuntos GSM8K en distintos idiomas, con intervalos de Wilson al 95 %. La innovacion tecnica del estudio es lo que el autor denomina "native-preference-tuning" con SFT por LoRA y evaluacion multilingue cruzada para medir transferencia de bajos recursos y olvido en ingles.

## Capacidades

- Generacion de texto conversacional en indonesio, orientada a problemas matematicos de tipo GSM8K.
- Resolucion de problemas aritmeticos con razonamiento paso a paso (formato de respuesta numerica).
- Transferencia parcial a lenguas relacionadas del archipielago indonesio: javanes (jv), sundanés (su), minangkabau (min), banjar (ban) y banyumasan (bjn).
- Capacidad de razonamiento numerico en ingles preservada: la evaluacion reporta 0.7908 de exactitud en `gsm8k-en`, sin variacion respecto al base.
- Generacion conversacional general heredada del base Qwen3.5-2B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso arbitrario: no disponible.
- Capacidades multilingues amplias (mas alla del indonesio): no documentadas; solo se dispone de las evaluaciones en `en`, `id`, `jv`, `su`, `min`, `ban` y `bjn`.
- Modo pensamiento (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Evaluacion de transferencia multilingue en investigacion: el checkpoint estaba disenado para medir como un SFT en indonesio mejora GSM8K en lenguas indonesias relacionadas (+4.55 puntos en banjar, +7.35 en javanes), lo que lo hace idoneo para estudios comparativos de under-transfer y forgetting.
- Tutoria de matematicas basicas en indonesio: el modelo responde a problemas numericos GSM8K en `id` con precision ~0.70 (frente a 0.66 del base), util como base para prototipos de asistente educativo en ese idioma.
- Prototipado de pipelines de razonamiento numerico de bajo coste: con 2B parametros y LoRA r=16, puede desplegarse en un solo GPU consumer o en CPU para pruebas de integracion en sistemas de QA numerico.
- Benchmarking de LoRA SFT vs otros metodos: sirve como referencia reproducible (semilla fija 88, hiperparametros publicados) para comparar metodos de entrenamiento de preferencia en lenguas de bajos recursos.
- Validacion de tecnicas de evaluacion localizada (`numeric_match_locale`) e intervalos de Wilson para modelos pequenos: util como elemento de comparacion en articulos y auditorias.
- Deteccion de regresion en ingles: el modelo mantiene exactamente el rendimiento del base en `gsm8k-en` (0.7908), por lo que puede usarse como baseline controlado para estudiar olvido catastrofico.
- Aplicaciones de extraccion de respuestas numericas en lengua indonesia: en pipelines con validacion adicional, puede actuar como componente de razonamiento ligero para tablas, facturas o formularios expresados en ese idioma.

## Benchmarks y rendimiento

Datos publicados por el autor (scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson 95 %, n=1319 por conjunto):

| Eval | Condicion | Accuracy | Base | Delta (pp) |
|---|---|---|---|---|
| ban (banjar) | pivot indonesio | 0.2267 [0.205, 0.250] | 0.1827 | +4.40 |
| bjn (banyumasan) | pivot indonesio | 0.3904 [0.364, 0.417] | 0.3450 | +4.55 |
| en (ingles) | control de olvido | 0.7908 [0.768, 0.812] | 0.7908 | +0.00 |
| id (indonesio) | nativo (train = eval) | 0.6998 [0.674, 0.724] | 0.6619 | +3.79 |
| id pro1 | reinstanciacion pro1 | 0.6528 [0.627, 0.678] | 0.6096 | +4.32 |
| jv (javanes) | pivot indonesio | 0.3086 [0.284, 0.334] | 0.2350 | +7.35 |
| min (minangkabau) | pivot indonesio | 0.3222 [0.298, 0.348] | 0.2775 | +4.47 |
| su (sundanés) | pivot indonesio | 0.2699 [0.247, 0.295] | 0.2441 | +2.58 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. Los numeros anteriores son exactitud en GSM8K traducido, no benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: al partir de Qwen/Qwen3.5-2B, una carga en fp16 de 2B parametros requiere del orden de 4–5 GB de VRAM (no calculado a partir de un recuento verificado del checkpoint; el repo ocupa 3.9 GB).
- GPU recomendadas: una RTX 4090 (24 GB) ejecuta comodamente el modelo; A100 40/80 GB y H100 no son necesarios pero son validos para despliegues con batching o evaluacion a gran escala.
- Cabe en consumer GPU: si, en GPU de 8–12 GB con cuantizacion int8/4-bit o en fp16 en 8 GB+ si se dispone de memoria suficiente.
- Opciones de despliegue: transformers (libreria declarada en la ficha), vLLM, TGI y llama.cpp/Ollama solo si se generan pesos GGUF a partir del checkpoint safetensors.
- Latencia y throughput estimados: no disponibles; no hay datos publicados en la ficha.
- Almacenamiento: 3.9 GB de repo, mas overhead de descarga y cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-ID | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti/gsm8k-id-...-r8) | 2B | no disponible | 0.6998 | MIT | Hugging Face (77 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0.6619 | MIT (segun ficha) | Hugging Face |
| Qwen3.5-2B + otros LoRA RFT-SFT del mismo estudio | 2B | no disponible | no disponible | MIT | series internas del autor |
| Modelos SOTA de razonamiento (p. ej. familia Qwen3/DeepSeek) | >7B | no disponible | no disponible | variable | Hugging Face |

No se dispone de comparativas con modelos fuera del estudio del autor. Los datos mas directos son el delta frente al base del mismo modelo.

## Limitaciones y advertencias

- Artefacto de investigacion: la ficha del autor indica explicitamente "Research artifact; see the study reports for scope". No debe usarse en produccion sin evaluacion independiente.
- Riesgo de alucinacion en respuestas numericamente plausibles pero incorrectas: el scorer solo verifica coincidencia numerica, no la razonabilidad del razonamiento intermedio.
- Los datos de evaluacion tienen intervalos de confianza amplios (por ejemplo 0.2267 [0.205, 0.250] en banjar), con n=1319; las mejoras de +2.58 pp en sundanés pueden no ser estadisticamente significativas.
- El dataset de entrenamiento tiene solo 807 filas (cobertura 0.807), lo que limita la generalizacion fuera de GSM8K.
- Rendimiento muy bajo en lenguas indonesias distintas del indonesio: javanes 0.31, sundanés 0.27, banjar 0.23, pese a las mejoras.
- Dependencia del idioma de entrenamiento: el modelo esta ajustado en `id`; su capacidad fuera de ese idioma no esta documentada salvo en los conjuntos GSM8K medidos.
- No hay informacion sobre capacidades de tool calling, agentes, vision ni audio; asumir que no las tiene.
- No se han publicado datos de sesgo, toxicidad ni evaluaciones de seguridad.
- No se han publicado datos de cuantizacion ni de despliegue; hay que comprobar la calidad tras cuantizar.
- La licencia MIT permite uso comercial, pero el autor no asume garantia alguna y lo etiqueta como investigacion.
- La exactitud en `gsm8k-en` se mantiene (0.7908), pero el modelo no se ha ajustado en ingles y no se ha validado para tareas generales en ese idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion id: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion jv: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion su: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion ban: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluacion bjn: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion id pro1: https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
- Referencias de linaje citadas por el autor (sin URL directa en la ficha): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`, `docs/experiments.md` seccion 3.
- Paper, blog y demos: no disponibles en la informacion proporcionada.
