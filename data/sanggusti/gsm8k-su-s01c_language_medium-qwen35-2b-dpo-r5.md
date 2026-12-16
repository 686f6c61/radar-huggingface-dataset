# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste nativo de preferencias denominado `s01c_language_medium`, orientado a lenguas de bajos recursos, en concreto el idioma `su` (sunda), y evaluado sobre el conjunto de problemas aritmeticos GSM8K.

El modelo se distribuye como artefacto de investigacion: un adaptador LoRA entrenado con `r=16`, `lora_alpha=32` y modulos lineales completos, con 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs` y 3 epocas. El objetivo declarado es medir si el ajuste por preferencias mejora el razonamiento aritmetico en sundanes sin degradar el rendimiento en ingles.

Su relevancia radica en la metodologia y en los resultados reportados: la exactitud en `su` sube de 0,2441 a 0,2904 (+4,62 puntos) mientras que en ingles sube de 0,7908 a 0,8014 (+1,06 puntos), lo que sugiere una mejora conjunta y no un simple intercambio entre idiomas. El repositorio ocupa 3,9 GB y las descargas son muy bajas (44), coherente con un artefacto de investigacion incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B (familia `qwen3_5_text`, transformers); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (la longitud maxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | `su` (sundanes) como idioma objetivo; evaluacion de regresion en `en` |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Metodo de ajuste | DPO con perdida sigmoid, LoRA (`r=16`, `alpha=32`, `dropout=0.05`) |
| Dataset de entrenamiento | `sanggusti/gsm8k-su-rft-pairs` (345 filas, cobertura 0,345) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 en su variante de 2B parametros y modalidad texto. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion ni composicion del corpus de preentrenamiento del modelo base.

El ajuste se realiza mediante DPO (Direct Preference Optimization) con funcion de perdida `sigmoid`, `beta=0.1`, learning rate `5e-06`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `batch_size=4`, `gradient_accumulation_steps=4` y 3 epocas. El adaptador LoRA se aplica sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`), con `train_on_inputs=True`, `truncation_mode=keep_end` y `max_length=3072`. La semilla empleada es 55. No se menciona el uso de RLHF adicional, DPO iterativo ni decodificacion especulativa.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K en sundanes y en ingles.
- Razonamiento numerico de varios pasos, evaluado con el scorer `numeric_match_locale` (comparacion numerica con normalizacion por locale).
- Ajuste por preferencias orientado a reducir respuestas no deseadas en un idioma de bajos recursos.
- Capacidad multilingue limitada al par `su`/`en` segun la evaluacion reportada.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito.
- No se documenta soporte de etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 55, hiperparametros fijados) para medir el efecto de DPO sigmoid frente al modelo base en `su`.
- Evaluacion de regresion multilingue: permite comprobar que el ajuste en sundanes no degrada el rendimiento en ingles, con una ganancia reportada de +1,06 puntos en GSM8K-en.
- Generacion de conjuntos de datos sinteticos en sundanes: el modelo puede producir soluciones paso a paso de problemas aritmeticos que luego se filtran con el scorer `numeric_match_locale`.
- Tutorizacion basica de matematicas elementales en sundanes: util en entornos educativos de bajos recursos donde no existen modelos ajustados al idioma, siempre con supervision humana por la exactitud del 29 %.
- Banco de pruebas para tecnicas de alineacion: al estar entrenado con LoRA y DPO sigmoid, es adecuado para estudiar el efecto de `beta`, `lora_r` y la composicion del dataset de preferencias.
- Integracion en pipelines de evaluacion automatizada: el checkpoint se carga con `transformers` y se evalua con temperatura 0.0 y `max_tokens=2048`, lo que facilita la reproducibilidad en CI de investigacion.
- Estudio de transferencia entre idiomas: comparar la curva de aprendizaje en `su` frente a `en` para analizar si el ajuste por preferencias en un idioma de bajos recursos mejora o perjudica al idioma dominante.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, `max_tokens=2048`, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado sobre el mismo split; delta en puntos de exactitud.

| Evaluacion | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8014 [0,779; 0,822] | 1319 | 0,7908 | +1,06 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO sigmoid nativo | 0,2904 [0,267; 0,315] | 1319 | 0,2441 | +4,62 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta comprobado y no debe inferirse del tamano del repositorio (3,9 GB, que incluye pesos y posibles artefactos de entrenamiento).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamano real del modelo base Qwen3.5-2B y de la cuantizacion aplicada.
- Opciones de despliegue: carga mediante `transformers` (libreria declarada). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5` | No disponible (base Qwen3.5-2B) | No disponible | en 0,8014; su 0,2904 | MIT | Hugging Face, 44 descargas |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | en 0,7908; su 0,2441 | No disponible en esta ficha | Hugging Face |
| Alternativas de ajuste DPO en lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros checkpoints de la misma serie (`s01c_language_medium`) ni con modelos de tamano equivalente ajustados en sundanes.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para delimitar su alcance.
- Exactitud baja en sundanes: 0,2904 sobre GSM8K-su, insuficiente para uso en produccion sin revision humana.
- Riesgo de alucinacion en razonamiento aritmetico: al tratarse de un modelo de 2B ajustado con solo 345 filas, la tasa de errores de calculo y de saltos logicos es elevada.
- Cobertura de datos limitada: el dataset de entrenamiento cubre el 34,5 % del split (345 filas), lo que puede introducir sesgos hacia los tipos de problema presentes en esas filas.
- Idiomas: solo se evalua `su` y `en`; no hay evidencia de comportamiento en castellano ni en otras lenguas.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face aparece como no disponible; conviene verificar la licencia del modelo base Qwen3.5-2B antes de uso comercial.
- Contexto: la longitud maxima de entrenamiento fue 3072 tokens; no se documenta la ventana de contexto efectiva del checkpoint.
- Sin garantias de soporte de tool calling ni de modo de razonamiento explicito.
- Descargas muy bajas (44) y ausencia de validacion externa: no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
