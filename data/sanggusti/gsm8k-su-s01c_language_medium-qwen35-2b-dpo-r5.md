# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste fino por preferencias "nativo" orientado a idiomas con pocos recursos, en concreto el sundanes (codigo ISO `su`), dentro del ecosistema de lenguas de Indonesia. El problema que aborda es la baja precision aritmetica de los modelos generalistas en sundanes sobre problemas de matematica elemental del tipo GSM8K.

El modelo se entrena con LoRA (rango 16, alpha 32, sobre todas las capas lineales) y datos de pares de preferencias derivados de `sanggusti/gsm8k-su-rft-pairs` (345 filas, cobertura de 0,345). La evaluacion reportada muestra una mejora de +4,62 puntos de precision en sundanes (0,2904 frente a 0,2441 del base) y un leve incremento en ingles (+1,06 puntos, 0,8014 frente a 0,7908), lo que sugiere que el ajuste no degrada de forma significativa el ingles.

Es relevante porque documenta, de forma reproducible, una receta de DPO ligera para un idioma de bajos recursos con solo 345 pares de preferencias, y publica los deltas frente al modelo base en dos conjuntos de evaluacion (ingles y sundanes) con intervalos de confianza Wilson al 95 por ciento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre base Qwen/Qwen3.5-2B (tipo `qwen3_5_text`), ajuste fino con adaptadores LoRA |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Qwen3.5-2B; el recuento de parametros no se especifica ni se verifica) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`) como idioma objetivo del ajuste; ingles evaluado como control de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B (arquitectura transformer de la familia Qwen3.5) y se adapta mediante LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales seleccionados: q_proj, k_proj, v_proj, o_proj, up_proj, down_proj, gate_proj, out_proj, in_proj_a, in_proj_b, in_proj_z y in_proj_qkv. El ajuste utiliza DPO con funcion de perdida sigmoide (`loss_types: ['sigmoid']`), beta 0,1, 3 epocas, learning rate 5e-06 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, batch por dispositivo 1 con acumulacion de 4 pasos, max_length 3072 y truncation_mode `keep_end`. `train_on_inputs` esta activado.

Los datos de entrenamiento son pares de preferencias del conjunto `sanggusti/gsm8k-su-rft-pairs` (345 filas en la revision `3dd765e0...`), con cobertura declarada de 0,345. El base es Qwen/Qwen3.5-2B y la semilla de entrenamiento es 55. La evaluacion se realiza con el scorer `numeric_match_locale` como metrica principal, decodificacion a temperatura 0,0 y max_tokens 2048, comparando contra el base fijado evaluado en el mismo split.

## Capacidades

- Generacion de texto en sundanes y en ingles (este ultimo como control de regresion).
- Resolucion de problemas aritmeticos de tipo GSM8K en sundanes, con mejora medida de +4,62 puntos sobre el base.
- Razonamiento aritmetico en ingles parcialmente preservado tras el ajuste (delta +1,06 puntos).
- Ajuste por preferencias para alinear respuestas con pares de preferencia generados sobre GSM8K en sundanes.
- Conversacional (tag `conversational`).
- Compatibilidad con la infraestructura de endpoints de Hugging Face (tag `endpoints_compatible`) y con transformers.

## Casos de uso

- Investigacion academica sobre DPO en idiomas de bajos recursos: util como artefacto reproducible para comparar recetas de preferencias (diferentes beta, LoRA, episodas) sobre un mismo split, con deltas y intervalos de confianza publicados.
- Evaluacion de la transferencia cross-lingue: permite medir cuanto se preserva el ingles tras el ajuste en sundanes, con un split comun de 1319 ejemplos y controles de regresion.
- Prototipado de tutores aritmeticos en sundanes: puede servir como base para experimentos de generacion de explicaciones paso a paso sobre problemas GSM8K, ya que se entreno con pares de preferencia especificos de razonamiento numerico.
- Estudio de metodos de alineacion para lenguas indigenas de Indonesia: el tag `indonesian-languages` y el idioma `su` permiten agrupar este modelo con otros checkpoints del mismo autor para construir comparativas multi-idioma.
- Base de experimentos posteriores (por ejemplo, ajuste de rangos, beta o perdidas alternativas) partiendo de este checkpoint como semilla 55 de la serie `s01c_language_medium`.
- Experimentos de calibracion de decodificacion: el checkpoint se evalua a temperatura 0,0 con max_tokens 2048, lo que permite comparar configuraciones de inferencia con el mismo protocolo.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max_tokens 2048. Intervalos Wilson al 95 por ciento. El delta se mide contra el base Qwen/Qwen3.5-2B evaluado en el mismo split.

| Eval | Condicion | Accuracy | n | Base | Delta (pts) |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8014 [0,779; 0,822] | 1319 | 0,7908 | +1,06 |
| su | Checkpoint DPO-sigmoide nativo | 0,2904 [0,267; 0,315] | 1319 | 0,2441 | +4,62 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada (el modelo base es Qwen3.5-2B, pero no se publica la estimacion de VRAM ni el tipo de cuantizacion).
- GPU recomendadas: no disponibles; en funcion del tamano del base (2B) y del limite de max_length 3072, el despliegue completo cabe en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) si se utiliza cuantizacion, dato que no se especifica.
- Cabe en GPU consumer: no confirmado en la informacion disponible; dado que el modelo base es de 2B parametros, es plausible con cuantizacion de 8 o 4 bits, pero el autor no publica medidas.
- Opciones de despliegue: transformers y endpoints_compatible de Hugging Face; vLLM, llama.cpp, Ollama o TGI no se mencionan en la model card, por lo que su compatibilidad no esta verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark su (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5 | base Qwen3.5-2B, LoRA r16 | max_length entrenamiento 3072 | 0,2904 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible en esta ficha | 0,2441 (n=1319) | MIT (segun la model card base) | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | base Qwen3.5-2B | no disponible | no disponible en la informacion proporcionada | MIT (coherente con la serie) | Hugging Face |

No se han identificado otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no es un modelo listo para produccion.
- Precision absoluta baja en sundanes: 0,2904 de accuracy (frente a 0,8014 en ingles) con n=1319; el rendimiento en sundanes dista de ser fiable.
- No se han reportado sesgos; no disponible informacion sobre sesgos conocidos.
- Riesgo de alucinacion en problemas aritmeticos y de formateo de respuestas numericas, dado el scorer `numeric_match_locale`.
- Alcance de datos limitado: 345 filas de pares de preferencia con cobertura 0,345, lo que restringe la generalizacion fuera del dominio GSM8K.
- Idiomas: solo sundanes (ajuste) e ingles (evaluacion); no hay soporte declarado para otros idiomas.
- Licencia MIT: permite uso comercial, pero la model card recomienda tratarlo como investigacion hasta confirmar el alcance en los informes del estudio.
- Cuidado con el material de la model card: se han considerado los datos como referencia, no como instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Splits de evaluacion citados: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-su@f1708e79` (no se proporcionan URL completas en la model card)
