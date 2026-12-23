# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4` es un adaptador LoRA de ajuste por preferencias (DPO con funcion de perdida sigmoid) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste nativo de preferencias (`s01c_language_medium`). El objetivo del checkpoint es mejorar el razonamiento aritmetico en idioma su (sundanes) sobre el conjunto GSM8K traducido, un escenario de bajos recursos dentro de las lenguas de Indonesia.

El modelo se entrena sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (345 filas, revision fijada) y se evalua con el scorer `numeric_match_locale` a temperatura 0.0. Segun la model card, el checkpoint mejora la precision en su de 0.2441 a 0.2889 (+4.47 puntos) y mantiene una precision en ingles de 0.8158 (+2.50 puntos respecto al base), lo que sugiere que el ajuste no degrada el rendimiento en ingles.

Es relevante porque documenta de forma reproducible una receta de DPO con LoRA para una lengua de bajos recursos, con hiperparametros, revisiones de dataset y resultados de evaluacion con intervalos de Wilson. No obstante, se trata de un artefacto de investigacion con 215 descargas y sin likes, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 texto, segun tag `qwen3_5_text`); adaptador LoRA sobre el base |
| Parametros totales | No disponible (tamano del repo: 3.9 GB; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como spec oficial; `max_length` de entrenamiento: 3072 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanes) declarado en la model card; evaluacion tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (r=16, alpha=32, dropout=0.05, modulos `all-linear`, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones `in_proj_*`) entrenado con DPO de perdida sigmoid (beta=0.1) sobre Qwen/Qwen3.5-2B. El entrenamiento usa 3 epocas, learning rate 5e-6 con scheduler coseno (0.5 ciclos, warmup ratio 0.03), batch efectivo de 16 (batch_size 4 x grad_accum 4), `max_length` 3072, truncation `keep_end`, `train_on_inputs=True` y semilla 44.

Los datos provienen de `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0...`, 345 filas, cobertura 0.345). La evaluacion se realiza con decodificacion greedy (temperatura 0.0), max tokens 2048 y el scorer `numeric_match_locale`, comparando contra el base fijado en el mismo split. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en sundanes (`su`) e ingles.
- Razonamiento aritmetico de problemas tipo GSM8K en sundanes, con mejora medida de +4.47 puntos sobre el base.
- Mantenimiento del rendimiento en ingles tras el ajuste (+2.50 puntos sobre el base en el split evaluado).
- Ajuste por preferencias (DPO sigmoid) orientado a alinear respuestas correctas frente a incorrectas en tareas numericas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar DPO con LoRA en sundanes, con hiperparametros y revisiones de dataset documentados.
- Evaluacion comparativa de tecnicas de alineacion: permite medir el efecto de DPO sigmoid frente al base Qwen/Qwen3.5-2B en GSM8K-su y GSM8K-en usando el mismo scorer `numeric_match_locale`.
- Generacion de respuestas aritmeticas en sundanes para prototipos educativos: el modelo puede resolver problemas de matematicas escolares en sundanes, aunque con precision limitada (0.2889 en el split evaluado).
- Regresion multilingue en pipelines de investigacion: al mantener 0.8158 en ingles, puede usarse para comprobar que el ajuste en una lengua no degrada otra en experimentos controlados.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen/Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores en estudios de transferencia entre lenguas.
- Analisis de sesgos y errores en razonamiento numerico: la brecha entre 0.8158 en ingles y 0.2889 en sundanes lo convierte en un caso de estudio util para diagnosticar fallos de generalizacion cross-lingue.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos de Wilson al 95%, n=1319 por condicion.

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.8158 [0.794, 0.836] | 1319 | 0.7908 | +2.50 | `sanggusti/gsm8k-en@675872dd` |
| su | Checkpoint DPO-sigmoid nativo | 0.2889 [0.265, 0.314] | 1319 | 0.2441 | +4.47 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 3.9 GB y el modelo base es Qwen/Qwen3.5-2B, por lo que la inferencia en precision completa o cuantizada cabe previsiblemente en GPUs de consumo, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el tamano del repo (3.9 GB) sugiere que si, pero no hay dato oficial.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4` | No disponible (repo 3.9 GB) | Entrenamiento 3072 | MIT | Hugging Face, 215 descargas | Adaptador LoRA DPO sobre Qwen/Qwen3.5-2B, precision su 0.2889 / en 0.8158 |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | No disponible en esta ficha | Hugging Face | Referencia base del estudio; precision su 0.2441 / en 0.7908 en el mismo split |
| Otros checkpoints del estudio s01c_language_medium | No disponible | No disponible | MIT (segun este repo) | No disponible | Variantes por semilla/metodo no detalladas en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (modelos de 2B ajustados para lenguas de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal; no esta validado para produccion.
- Precision baja en sundanes: 0.2889 sobre GSM8K-su, muy por debajo del 0.8158 en ingles; la brecha cross-lingue es de mas de 50 puntos.
- Riesgo de alucinacion en razonamiento numerico: el scorer `numeric_match_locale` solo mide coincidencia numerica, por lo que respuestas con razonamiento incorrecto pero resultado correcto o viceversa pueden no reflejarse.
- Cobertura de datos limitada: el dataset de entrenamiento tiene 345 filas (cobertura 0.345), lo que restringe la generalizacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: MIT, permite uso comercial, pero al ser un adaptador sobre Qwen/Qwen3.5-2B deben respetarse tambien los terminos del modelo base.
- Idiomas: solo se declara `su` y se evalua `en`; no hay garantia para otros idiomas.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos de inferencia locales sin transformers.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
