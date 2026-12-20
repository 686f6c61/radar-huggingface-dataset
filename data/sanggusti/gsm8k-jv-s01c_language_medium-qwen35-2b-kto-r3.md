# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

Checkpoint de ajuste fino con KTO (Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de preference tuning nativo para lenguas de bajos recursos (en concreto javanés, codigo `jv`). El modelo parte de Qwen3.5-2B y aplica un adaptador LoRA entrenado sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (325 filas) para mejorar el rendimiento en problemas matemáticos de tipo GSM8K expresados en javanés.

Se trata de un artefacto de investigación, no de un modelo de produccion generalista. Su relevancia radica en que documenta un experimento reproducible de ajuste de preferencias con KTO en un idioma de bajos recursos, incluyendo evaluacion comparativa frente al modelo base tanto en javanes (donde mejora +4,55 puntos de accuracy) como en ingles (donde no se observa regresion, delta 0,00). El repo ocupa 3,9 GB y se distribuye en formato safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`) como idioma objetivo; el modelo base Qwen3.5-2B es multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un LoRA (r=16, alpha=32, dropout=0,05) aplicado sobre todos los modulos lineales del transformer Qwen3.5-2B, incluyendo proyecciones de atencion y de las capas recurrentes/lineales (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El ajuste se realizo con KTO (`loss_type: kto`, beta=0,1) sobre el dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a`, 325 filas, cobertura 0,325), durante 3 epocas con learning rate 5e-06, scheduler coseno (0,5 ciclos), warmup ratio 0,03, batch efectivo 4 (per_device 2, gradient accumulation 2), max_length 3072 y `train_on_inputs=True`.

La evaluacion emplea el scorer `numeric_match_locale` con decodificacion greedy (temperatura 0,0) y 2048 tokens maximos, con intervalos de confianza Wilson al 95 %. El checkpoint corresponde a la serie `s01c_language_medium`, semilla 33. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base ni sobre el proceso de RLHF/DPO original de Qwen3.5-2B.

## Capacidades

- Generacion de texto conversacional en javanes y en los idiomas cubiertos por el modelo base.
- Resolucion de problemas matematicos de tipo GSM8K (aritmetica de varios pasos) en javanes, con mejora medida de +4,55 puntos de accuracy sobre el base.
- Razonamiento numerico con evaluacion por coincidencia numerica localizada (`numeric_match_locale`).
- Capacidad multilingue heredada de Qwen3.5-2B; el checkpoint preserva el rendimiento en ingles (0,7908 de accuracy, sin regresion).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Ajuste de preferencias orientado a respuestas aceptables frente a no aceptables (KTO), lo que puede influir en el estilo de respuesta.

## Casos de uso

- Investigacion en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de KTO con LoRA sobre un modelo base de 2B en javanes, con evaluacion dual (jv/en) documentada.
- Evaluacion de regresion multilingue: permite verificar que un ajuste en javanes no degrada el rendimiento en ingles (delta 0,00 en GSM8K-en), util para disenar pipelines de ajuste que preserven capacidades del idioma original.
- Generacion de respuestas matematicas en javanes para conjuntos de datos educativos: el modelo puede producir soluciones paso a paso a problemas aritmeticos en javanes, aprovechando la mejora de +4,55 puntos sobre el base.
- Baseline para experimentos de ablacion: al estar fijados semilla (33), hiperparametros y revisiones de dataset, sirve como referencia controlada en estudios comparativos de metodos de alineamiento (KTO frente a DPO, RFT, etc.).
- Prototipado de asistentes conversacionales en javanes de bajo coste: al derivar de un modelo de 2B, puede desplegarse en entornos con recursos limitados para pruebas de concepto de atencion o tutoria en javanes.
- Analisis de sesgo y calidad linguistica: util para medir como un ajuste de preferencias con solo 325 filas afecta a la fluidez y correccion en un idioma de bajos recursos, antes de escalar a datasets mayores.
- Docencia y replicacion: el repositorio documenta linaje, configuracion de serie y pines de datos, lo que facilita la replicacion del experimento en cursos o laboratorios de NLP.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos Wilson 95 %):

| Eval | Condicion | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7908 [0,768; 0,812] | 1319 | 0,7908 | +0,00 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | KTO nativo | 0,2805 [0,257; 0,305] | 1319 | 0,2350 | +4,55 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 3,9 GB (incluye el adaptador y artefactos del checkpoint); no se debe inferir el tamano de pesos a partir del recuento de parametros del Hub.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo es compatible con `transformers` y con endpoints del Hub (`endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3 | no disponible (base Qwen3.5-2B) | no disponible (entrenamiento 3072) | 0,2805 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre del modelo) | no disponible | 0,2350 (n=1319) | no disponible | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | no disponible | no disponible | no disponible | MIT (segun este repo) | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta pensado para produccion generalista.
- Rendimiento absoluto bajo en javanes: accuracy de 0,2805 (IC 95 %: 0,257-0,305) en GSM8K-jv, insuficiente para uso en produccion sin validacion adicional.
- Dataset de entrenamiento muy pequeno (325 filas, cobertura 0,325), lo que limita la generalizacion y aumenta el riesgo de sobreajuste al conjunto de evaluacion o al dominio GSM8K.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; al derivar de un modelo de 2B, el riesgo de errores en razonamiento matematico es relevante.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Idiomas: solo se evalua javanes e ingles; el comportamiento en otros idiomas no esta documentado.
- Etiquetas think: no se menciona modo de razonamiento explicito en la informacion disponible.
- No se documenta soporte de tool calling, agentes ni vision; no asumir estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
