# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r3

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r3` es un checkpoint de ajuste fino por preferencias publicado por el usuario sanggusti, derivado del modelo base Qwen/Qwen3.5-2B. No es un modelo preentrenado desde cero, sino un adaptador LoRA fusionado (el repositorio pesa 3,9 GB en safetensors) entrenado con el metodo DiscOpop, que combina perdida DPO con perdida SFT sobre la respuesta elegida, sobre un conjunto de 329 pares de preferencia del dataset `sanggusti/gsm8k-min-rft-pairs`.

El objetivo del experimento es el ajuste nativo de preferencias para el idioma min (minangkabau, una lengua regional de Indonesia) en tareas aritmeticas de tipo GSM8K, dentro de una serie de estudio denominada `s01c_language_medium`. El resultado medido es modesto pero positivo: la precision en `min` pasa de 0,2775 del base a 0,2851 (+0,76 puntos) sobre 1319 ejemplos, mientras que el rendimiento en ingles se mantiene practicamente intacto (0,7900 frente a 0,7908, -0,08 puntos).

Su relevancia es principalmente metodologica: sirve como artefacto de investigacion reproducible (semilla 33, hiperparametros completos, revisiones de dataset fijadas) para estudiar si el ajuste por preferencias en lenguas de bajos recursos degrada o no las capacidades del modelo base en ingles. No esta pensado como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | Min (minangkabau) como idioma de entrenamiento; evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de proyeccion de entrada `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El metodo de entrenamiento es DiscOpop, una variante de preferencia que suma la perdida DPO (beta 0,1, tau 0,05) y la perdida SFT sobre la respuesta elegida, con pesos iguales [1.0, 1.0].

Los datos son 329 filas del dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188...`), con cobertura 0,329. El entrenamiento duro 3 epocas con learning rate 5e-6, scheduler coseno (0,5 ciclos, warmup 0,03), batch efectivo de 4 (batch 4 con acumulacion de gradiente 4 y batch por dispositivo 1), `max_grad_norm` 1,0, `weight_decay` 0,0, `max_length` 3072, truncado `keep_end` y `train_on_inputs` activado. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del corpus mas alla del dataset de pares.

## Capacidades

- Generacion de texto conversacional en min (minangkabau) y en menor medida en ingles, heredada del modelo base.
- Razonamiento aritmetico de tipo GSM8K (problemas verbales de matematicas de nivel escolar), evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a respuestas elegidas, lo que favorece formatos de respuesta concretos.
- Capacidades del modelo base Qwen3.5-2B (generacion de codigo, tool calling, agentes): no verificadas en este checkpoint, que solo reporta evaluacion aritmetica.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste de preferencias en lenguas de bajos recursos: punto de partida reproducible para comparar DiscOpop frente a DPO puro o SFT en min, con semilla e hiperparametros fijados.
- Evaluacion de regresion multilingue: medir si el ajuste en min degrada el rendimiento en ingles; el propio autor reporta -0,08 puntos, lo que permite usar este checkpoint como linea base en estudios de olvido catastrofico.
- Generacion de respuestas aritmeticas en min: asistente educativo para problemas de matematicas escolares en minangkabau, con la advertencia de que la precision es del 28,5 %.
- Experimentos de destilacion de preferencias: usar los pares de `gsm8k-min-rft-pairs` y este adaptador para estudiar tecnicas de alineacion con muy pocos datos (329 filas).
- Benchmarking de infraestructura de inferencia: al ser un modelo de 2B en safetensors, sirve para validar pipelines de transformers y endpoints compatibles en entornos de investigacion.
- Reproduccion de estudios: el linaje documentado (configs, revisiones de datos, ledger de experimentos) permite replicar el entrenamiento y auditar resultados.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048 e intervalos de Wilson al 95 %:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7900 [0,767; 0,811] | 1319 | 0,7908 | -0,08 |
| min | Checkpoint DiscOpop nativo | 0,2851 [0,261; 0,310] | 1319 | 0,2775 | +0,76 |

Datos de evaluacion: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-min@d468efb6`. No hay resultados publicados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 3,9 GB en safetensors y el base es de 2B, por lo que la inferencia en fp16 requiere del orden de 4-5 GB mas la cache KV, pero el tamaño exacto de pesos no esta confirmado.
- GPU recomendadas: no especificadas por el autor; por tamano del base, una GPU consumer de 8-12 GB seria suficiente en fp16, y GPUs de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: previsiblemente si (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay medicion publicada.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; no se publican variantes GGUF para llama.cpp u Ollama, ni configuracion para vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA DiscOpop) | Base 2B, adaptador no verificado | No disponible (entreno a 3072) | GSM8K min 0,2851; en 0,7900 | MIT | Hugging Face, 106 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | GSM8K min 0,2775; en 0,7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B | No disponible | No disponible | MIT (segun este repo) | No disponible |

No se dispone de datos de modelos comparables de otros autores para el idioma min en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo etiqueta como "research artifact" y remite a los informes del estudio para el alcance; no esta validado para produccion.
- Precision baja en la tarea objetivo: 0,2851 en GSM8K-min, lejos de ser utilizable sin supervision humana.
- Entrenado con solo 329 filas, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al formato de los pares de preferencia.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; en un modelo de 2B con ajuste en un idioma de bajos recursos el riesgo es relevante.
- Sesgos: no documentados; los sesgos del modelo base Qwen3.5-2B se heredan y no se analizan en la model card.
- Cobertura linguistica limitada a min (y evaluacion en ingles); no hay datos de otros idiomas.
- Licencia MIT permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse antes de redistribuir.
- El recuento de parametros del checkpoint no esta verificado y no debe inferirse de los 3,9 GB del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales.
