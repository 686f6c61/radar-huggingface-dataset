# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de preference tuning nativo para lenguas de bajos recursos. La variante concreta corresponde a la configuracion `s01c_language_medium`, entrenada con el idioma `min` (minangkabau) y la semilla 77, usando el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (329 filas) derivado de GSM8K.

El objetivo del experimento es mejorar el rendimiento aritmetico en minangkabau sin degradar en exceso el ingles: segun la evaluacion del autor con el scorer `numeric_match_locale`, el checkpoint gana 6,22 puntos de exactitud en `min` (0,3397 frente a 0,2775 del base) a costa de una perdida de 2,27 puntos en `en` (0,7680 frente a 0,7908). Es un artefacto de investigacion, no un modelo listo para produccion, y su interes radica en documentar el compromiso entre idioma de destino y regresion en ingles en modelos de ~2B parametros.

El modelo se distribuye con la libreria transformers, pesos safetensors (repositorio de 3,9 GB) y licencia MIT, y esta etiquetado como compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B, tag `qwen3_5_text`); ajuste fino con LoRA + KTO |
| Parametros totales | No disponible (el recuento de parametros de la metadata no esta verificado; no debe inferirse del tamano del repo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length` 3072) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | `min` (minangkabau) segun la model card; el modelo base Qwen3.5-2B no tiene lista de idiomas detallada en la informacion disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un adaptador LoRA de rango 16 (`lora_r` 16, `lora_alpha` 32, `lora_dropout` 0.05) sobre todos los modulos lineales, incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones del mecanismo de atencion lineal (`in_proj_z`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `out_proj`). El ajuste se realiza con KTO (`loss_type` kto, `beta` 0.1), un metodo de optimizacion por preferencias que aprende de pares de respuestas deseables e indeseables sin necesidad de un modelo de recompensa separado.

El entrenamiento usa `sanggusti/gsm8k-min-rft-pairs` en la revision `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas y cobertura 0,329. Los hiperparametros publicados son: batch por dispositivo 2, `batch_size` efectivo 4, acumulacion de gradientes 2, learning rate 5e-6, scheduler coseno con `scheduler_num_cycles` 0.5 y `min_lr_ratio` 0.0, warmup ratio 0.03, weight decay 0.0, `max_grad_norm` 1.0, `max_length` 3072, 3 epocas y `train_on_inputs` True. La evaluacion se hizo con `numeric_match_locale` como scorer primario, temperatura 0.0 y 2048 tokens maximos, con intervalos de confianza Wilson al 95 %.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos (GSM8K) en minangkabau e ingles.
- Razonamiento paso a paso y cadenas de pensamiento heredadas del modelo base Qwen3.5-2B.
- Capacidad conversacional (tag `conversational`).
- Ajuste especifico a preferencias en el dominio GSM8K para el idioma `min`.
- Soporte multilingue limitado: la model card solo declara `min`; el ingles se evalua como control de regresion.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en preference tuning multilingue: sirve como punto de comparacion reproducible (configuracion `s01c_language_medium`, semilla 77) para estudiar el efecto de KTO sobre idiomas de bajos recursos.
- Evaluacion de regresion bilingue: permite medir el compromiso entre la mejora en `min` (+6,22 puntos) y la caida en `en` (-2,27 puntos) en pipelines de evaluacion como los descritos en el linaje del estudio.
- Tutor de problemas aritmeticos en minangkabau: un asistente educativo que plantea o resuelve problemas elementales de GSM8K en ese idioma, con la advertencia de una exactitud del 33,97 %, insuficiente para datos criticos.
- Generacion de datos sinteticos para idiomas indonesios de bajos recursos: producir respuestas de referencia para ampliar corpus de entrenamiento con revision humana posterior.
- Prototipos de investigacion con LoRA: al partir de un adaptador de rango 16, puede reutilizarse como base para nuevos experimentos de preferencias sobre el mismo dominio.
- Ajuste fino posterior en dominio especifico: los pesos safetensors y la licencia MIT permiten continuar el ajuste para una tarea concreta, siempre que el idioma y el dominio esten alineados con lo entrenado.
- Benchmark interno de metodologia: comparar KTO frente a otros metodos (DPO, RFT) usando este checkpoint como linea base del estudio.

## Benchmarks y rendimiento

Evaluacion publicada por el autor con `numeric_match_locale`, temperatura 0.0 y 2048 tokens maximos; intervalos Wilson al 95 %:

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.7680 [0.744, 0.790] | 1319 | 0.7908 | -2.27 |
| min | Checkpoint KTO nativo | 0.3397 [0.315, 0.366] | 1319 | 0.2775 | +6.22 |

Conjuntos de evaluacion: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-min@d468efb6`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El identifica un modelo base de 2B parametros y un repositorio de 3,9 GB en safetensors, pero la informacion indica que no debe inferirse el tamano de pesos ni la VRAM a partir del recuento de parametros.
- GPU recomendadas: no disponible; para un modelo base de 2B, el despliegue tipico requiere GPUs consumer con al menos 8-16 GB, pero esta estimacion no esta respaldada por datos de la ficha del modelo.
- GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: libreria transformers (formato safetensors); el tag `endpoints_compatible` indica compatibilidad con endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la evaluacion se realizo con temperatura 0.0 y 2048 tokens maximos, sin metricas de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Base | Metodo | Idiomas | Contexto | Licencia | Exactitud GSM8K | Disponibilidad |
|---|---|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7 | Qwen3.5-2B | LoRA + KTO | `min` (y `en` como control) | No disponible | MIT | min 0.3397; en 0.7680 | Hugging Face (repo publico) |
| Qwen/Qwen3.5-2B (referencia base del estudio) | - | Preentrenamiento | No detallados | No disponible | No disponible en la informacion | min 0.2775; en 0.7908 | Hugging Face |
| Otros checkpoints de la misma serie `s01c_language_medium` | Qwen3.5-2B | Preference tuning (variantes y semillas) | Variable | No disponible | MIT (presumible, segun la ficha) | No disponibles | No disponibles |

No se identifican en la informacion proporcionada otros modelos comparables de la misma tarea (GSM8K en minangkabau) con datos publicados.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta validado para produccion.
- Exactitud baja en minangkabau: 33,97 % en GSM8K-min, lejos de un uso fiable sin supervision humana.
- Regresion en ingles: el ajuste reduce la exactitud en `en` en 2,27 puntos respecto al base (0,7680 frente a 0,7908).
- Riesgo de alucinacion: al ser un modelo de 2B ajustado por preferencias sobre un conjunto de 329 filas, la probabilidad de respuestas incorrectas o inventadas en aritmetica es alta; usar verificacion numerica externa.
- Cobertura de datos limitada: solo 329 filas de entrenamiento, lo que restringe la generalizacion fuera del dominio GSM8K.
- Idiomas: la model card solo declara `min`; el resto de idiomas soportados por el base Qwen3.5-2B no esta documentado en esta ficha.
- Contexto y cuantizacion: no se documentan la longitud de contexto final ni versiones cuantizadas (GGUF, etc.), lo que complica el despliegue en entornos con recursos limitados.
- Licencia MIT: permite uso comercial, pero la responsabilidad de evaluar el comportamiento del modelo en produccion recae en el integrador.
- Recuento de parametros sin verificar: la metadata advierte de que el conteo no esta confirmado, por lo que no deben extraerse conclusiones de tamanos de pesos o de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Conjunto de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Conjunto de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la informacion proporcionada.
