# sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" centrado en lenguas de bajos recursos. El modelo se entrena con RFT-SFT (Rejection Sampling Fine-Tuning con LoRA) sobre el dataset `sanggusti/gsm8k-su-rft` (390 filas, revision `aea949aa550a4a515552406caf98c40807848b02`), con el objetivo de mejorar el razonamiento aritmetico en GSM8K en lengua sundanera (`su`) sin degradar en exceso el rendimiento en ingles.

Es un artefacto de investigacion de nicho: 65 descargas, 0 likes, repo de 3.9 GB, creado en diciembre de 2026. Su interes no esta en ser un modelo de proposito general, sino en documentar el efecto de aplicar SFT con LoRA sobre un modelo base de 2B parametros en una lengua de bajos recursos, con evaluacion controlada de regresion en ingles (forgetting check) y con intervalos de confianza de Wilson al 95 %.

La relevancia actual es metodologica: muestra que un ajuste de 390 ejemplos puede aportar +4.62 puntos de precision en `su` (0.2441 -> 0.2904) a costa de -1.21 puntos en ingles (0.7908 -> 0.7786), lo que ilustra el clasico compromiso entre adaptacion linguistica y olvido catastrofico en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible (no hay evidencia de que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | `su` (sundanes) declarado en la model card; ingles evaluado como control de regresion |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de Hugging Face no lo indica) |
| Formato de pesos | safetensors |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Semilla | 33 |
| Tamano del repo | 3.9 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con libreria `transformers` y pipeline `text-generation`. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto del modelo base en la informacion proporcionada.

El ajuste fino se realiza con LoRA sobre modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`), lo que sugiere que el bloque base incluye proyecciones de tipo "in_proj" compatibles con atencion lineal o hibrilida, aunque no se confirma. Hiperparametros: batch size 4, learning rate 2e-4, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, 3 epocas, weight decay 0.0, max grad norm 1.0, `train_on_inputs=True`. El dataset de entrenamiento tiene 390 filas con cobertura 0.390 sobre `sanggusti/gsm8k-su-rft`.

La evaluacion usa el scorer `numeric_match_locale` con temperatura 0.0 y max tokens 2048, con intervalos de Wilson al 95 % y comparacion contra el modelo base fijado en el mismo split.

## Capacidades

- Generacion de texto en lengua sundanera (`su`) y en ingles.
- Razonamiento aritmetico orientado a problemas de tipo GSM8K (problemas de palabras con solucion numerica).
- Evaluacion con scorer numerico localizado (`numeric_match_locale`), pensado para respuestas numericas en contexto multilingue.
- Ajuste especifico para seguir formatos de respuesta evaluables numericamente (temperatura 0.0 en evaluacion).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada: solo `su` e ingles estan documentados; no hay evidencia de soporte para otras lenguas.

## Casos de uso

- Investigacion sobre adaptacion linguistica de bajos recursos: usar el checkpoint como punto de comparacion en estudios de SFT con LoRA sobre lenguas con pocos datos, replicando el protocolo de evaluacion con intervalos de Wilson.
- Evaluacion de olvido catastrofico: emplear el par base/checkpoint para medir la degradacion en ingles (-1.21 puntos) frente a la mejora en `su` (+4.62 puntos) en un split controlado de 1319 ejemplos.
- Linea base para experimentos de preference tuning: el checkpoint sirve como referencia RFT-SFT dentro de la serie `s01b_language_medium`, permitiendo comparar con variantes de seed, rango LoRA o datos.
- Generacion de respuestas aritmeticas en sundanera para prototipos de tutoria o asistencia educativa, siempre que se acepte una precision del ~29 % en GSM8K-su.
- Analisis de robustez de tokenizacion y localizacion numerica: el scorer `numeric_match_locale` permite estudiar como el modelo produce numeros en formatos locales.
- Reproduccion de experimentos: el checkpoint incluye pines de revision de datasets y configuracion de serie, lo que facilita replicar el entrenamiento en entornos de investigacion.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (forgetting check) | 0.7786 [0.755, 0.800] | 1319 | 0.7908 | -1.21 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0.2904 [0.267, 0.315] | 1319 | 0.2441 | +4.62 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo sobre la reinstanciacion pro1 | 0.2790 [0.255, 0.304] | 1319 | 0.2100 | +6.90 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parametros no esta confirmado y el tamano del repo (3.9 GB) incluye pesos y artefactos, por lo que no debe usarse para inferir VRAM.
- GPU recomendadas: no disponible. Al tratarse de un modelo de la familia Qwen3.5-2B, es razonable esperar que quepa en GPU de consumo, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: `transformers` (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3` | No disponible (base Qwen3.5-2B) | No disponible | su: 0.2904; en: 0.7786 | MIT | Hugging Face (65 descargas) |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | su: 0.2441; en: 0.7908 | No disponible en esta ficha | Hugging Face |
| `sanggusti/gsm8k-su-pro1` (variante de evaluacion) | No disponible | No disponible | su (pro1): 0.2790 frente a base 0.2100 | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (por ejemplo, otros ajustes de Qwen3.5-2B o modelos multilingues de ~2B) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion.
- Precision baja en la tarea objetivo: 0.2904 en GSM8K-su, lejos de un uso fiable en aplicaciones reales de resolucion de problemas.
- Olvido catastrofico medido: -1.21 puntos en ingles tras el ajuste, con intervalos que se solapan parcialmente con la linea base.
- Dataset de entrenamiento muy pequeno: 390 filas con cobertura 0.390, lo que limita la generalizacion.
- Sesgos conocidos: no documentados, pero el modelo hereda los sesgos del base Qwen3.5-2B y del corpus de GSM8K traducido.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas aritmeticas con precision del ~29 % el riesgo de respuestas incorrectas es alto.
- Limitaciones de contexto e idioma: solo `su` e ingles documentados; no hay datos de longitud de contexto ni de otras lenguas.
- Restricciones de licencia: MIT segun la model card, pero el campo de licencia de la ficha de Hugging Face no lo refleja; conviene verificar antes de uso comercial.
- Caveat de evaluacion: la evaluacion se realiza con temperatura 0.0 y max tokens 2048; el rendimiento en decodificacion estocastica no esta documentado.
- No se documentan cuantizaciones ni formatos GGUF, lo que dificulta el despliegue en entornos de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluacion (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion (su pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
