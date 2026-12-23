# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r6

## Resumen

Checkpoint de ajuste fino derivado de Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de preferencia nativa denominado s01c_language_medium. El modelo aplica DiscOpop, una variante de optimizacion por preferencias que combina DPO con una perdida SFT sobre la respuesta elegida, mediante adaptadores LoRA sobre todas las capas lineales del modelo base. El objetivo declarado es mejorar el rendimiento en razonamiento matematico en sundanes (codigo de idioma `su`), un idioma de bajos recursos, usando el conjunto de pares `sanggusti/gsm8k-su-rft-pairs` (345 filas).

Se trata de un artefacto de investigacion con licencia MIT, pensado para reproducir experimentos de ajuste por preferencias en idiomas de bajos recursos y no como un modelo listo para produccion. La evaluacion publicada muestra una mejora de +1,97 puntos de precision en sundanes (de 0,2441 a 0,2638) a costa de una caida de -0,45 puntos en ingles (de 0,7908 a 0,7862), lo que sugiere un ligero compromiso entre el idioma objetivo y el rendimiento general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 texto, segun tag `qwen3_5_text`); ajuste mediante LoRA |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`) declarado en la model card; el modelo base Qwen3.5-2B es multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 en su variante de 2.000 millones de parametros orientada a texto. Sobre el se aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo `all-linear` (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj e in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj). El metodo de entrenamiento es DiscOpop, que combina una perdida DPO (beta 0,1, tau 0,05) con una perdida SFT sobre la respuesta elegida, ambas con peso 1,0.

El entrenamiento se realizo durante 3 epocas con tasa de aprendizaje 5e-6, programador coseno con 0,5 ciclos, warmup del 3 %, batch efectivo de 16 (batch 4 con acumulacion de gradiente 4), longitud maxima de 3072 tokens con truncado `keep_end`, `train_on_inputs` activado y semilla 66. El conjunto de datos es `sanggusti/gsm8k-su-rft-pairs` (revision 3dd765e), con 345 filas y cobertura 0,345. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y maximo de 2048 tokens generados.

## Capacidades

- Generacion de texto y razonamiento matematico basico, heredados del modelo base Qwen3.5-2B.
- Resolucion de problemas aritmeticos de tipo GSM8K evaluada mediante coincidencia numerica con localizacion.
- Capacidad multilingue del modelo base, con enfasis declarado en sundanes (`su`).
- Conversacion (tag `conversational`) y generacion de texto en un solo turno o multi-turno.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion academica sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de partida para reproducir el estudio s01c_language_medium y comparar variantes de DiscOpop con DPO puro o SFT convencional.
- Evaluacion de regresion multilingue: permite medir el compromiso entre rendimiento en sundanes y en ingles, util para calibrar si el ajuste por preferencias en un idioma minoritario degrada capacidades generales del modelo base.
- Generacion de datos sinteticos de matematicas en sundanes: el modelo puede usarse como generador de candidatos de respuesta sobre problemas GSM8K traducidos, con filtrado posterior por coincidencia numerica.
- Prototipado de tutores de matematicas en sundanes: con una precision del 26,38 % en el conjunto evaluado, solo es adecuado como base para experimentos de investigacion y no para despliegue real en aula.
- Aprendizaje de tecnicas LoRA sobre modelos pequenos: los hiperparametros publicados (r 16, alpha 32, all-linear, lr 5e-6) sirven como receta reproducible para estudiantes y desarrolladores que quieran ajustar modelos de 2B en GPU de consumo.
- Benchmark interno de metodos de alineacion: el checkpoint puede integrarse en una bateria de evaluacion junto con otros checkpoints de la misma serie para comparar variantes de loss y datos.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7862 [0,763, 0,807] | 1319 | 0,7908 | -0,45 | `sanggusti/gsm8k-en@675872dd` |
| su | DiscOpop nativo en sundanes | 0,2638 [0,241, 0,288] | 1319 | 0,2441 | +1,97 | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son de Wilson al 95 %. La referencia base es el modelo Qwen/Qwen3.5-2B fijado por revision, evaluado sobre la misma particion. El delta se expresa en puntos de precision. No se han publicado resultados de MMLU, HumanEval, GSM8K completo ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 2B parametros y el repositorio ocupa 3,9 GB en safetensors, pero el recuento de parametros del checkpoint no esta verificado y no se debe inferir el tamano de pesos a partir de el.
- GPU recomendadas: no disponible. Para un modelo de 2B en precision completa se suele necesitar una GPU con al menos 8-12 GB de VRAM, pero esto es una estimacion generica no confirmada por el autor.
- Cabe en GPU de consumo: no disponible de forma explicita; el modelo base de 2B es compatible con GPU de consumo en cuantizacion de 4 bits, pero no se documentan cuantizaciones para este checkpoint.
- Opciones de despliegue: transformers (libreria declarada), con compatibilidad de endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en sundanes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r6 | No disponible (base 2B) | No disponible | 0,2638 (GSM8K-su) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2441 (GSM8K-su) | No disponible | Hugging Face |
| Otros checkpoints de la serie s01c | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Precision baja en sundanes: 0,2638 sobre 1319 ejemplos, lejos de un rendimiento utilizable en produccion.
- Regresion en ingles: pierde 0,45 puntos respecto al modelo base, lo que indica un compromiso entre idiomas.
- Riesgo de alucinacion: inherente a un modelo de 2B ajustado con datos limitados (345 filas); no se documentan mitigaciones.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: no se documenta la ventana de contexto del checkpoint; la longitud maxima de entrenamiento fue de 3072 tokens.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de redistribuir o desplegar.
- Cobertura de datos limitada: el conjunto de entrenamiento cubre 0,345 del total, lo que puede introducir sesgos de seleccion.
- No se documentan cuantizaciones, requisitos de hardware ni latencias, por lo que cualquier despliegue requiere caracterizacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
