# SungJoo/cradle-dialogue-qwen4-35b-a3b

## Resumen

cradle-dialogue-qwen4-35b-a3b es un ajuste fino mediante LoRA del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario SungJoo y orientado a la deteccion de crisis de salud mental a nivel de turno en conversaciones multiturno. El modelo recibe el historial completo de un dialogo, junto con sus propias predicciones anteriores, y asigna una etiqueta de crisis unicamente al turno actual del usuario, siguiendo un esquema estructurado de etiquetas Alert-Confirm (alert_ongoing, alert_past, confirm_SI_passive_ongoing, confirm_SH_past, confirm_DV_ongoing, confirm_RA_past, entre otras).

El modelo base es un transformer MoE de Qwen con 56.823.261.843 parametros totales segun los pesos safetensors publicados, e incluye una torre de vision y una cabeza MTP (multi-token prediction) heredadas del modelo base. El ajuste fino se aplico sobre las proyecciones de atencion del modelo de lenguaje (130 modulos, 14,3 millones de parametros entrenables) y se fusiono en los pesos publicados, de modo que el modelo se carga como el base en transformers o vLLM.

Es relevante porque aborda una tarea clinica concreta (deteccion de crisis turno a turno) sobre un corpus sintetico de 3.058 dialogos y 48.557 turnos generados a partir de posts de Reddit y anotados con GPT-5. La licencia Apache 2.0 y la publicacion de los adaptadores LoRA facilitan su reproduccion e inspeccion, aunque el uso previsto es exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atencion completa y atencion lineal, torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (MoE de 256 expertos; el autor indica ~55B parametros entrenables, incluyendo un embedding n-gram de 20B) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max sequence length de 4096) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en la raiz del repo) y adaptador PEFT LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (256 expertos) que combina capas de atencion completa y capas de atencion lineal, e incorpora una torre de vision y una cabeza de prediccion multi-token (MTP). El ajuste fino se realizo con LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q/k/v/o de las capas de atencion completa y sobre in_proj_qkv, in_proj_z y out_proj de las capas de atencion lineal, alcanzando 130 modulos y 14,3 millones de parametros entrenables. El autor justifica el uso de LoRA porque un ajuste completo con AdamW sobre ~55B parametros entrenables no cabia en las 2x NVIDIA H200 disponibles.

El entrenamiento uso el corpus sintetico CRADLE-Dialogue (3.058 dialogos, 48.557 turnos generados desde Reddit con GPT-5 y anotados con etiquetas Alert-Confirm), con perdida calculada solo sobre los tokens de etiqueta, learning rate 1e-4, batch size 1 con acumulacion de gradientes 16, longitud maxima de secuencia 4096, precision bfloat16, scheduler coseno con warmup del 5% y semilla 42. Se ejecutaron 3 epocas y se publica el checkpoint de la epoca 2 (paso 3208), que obtuvo la menor perdida de validacion. El modelo se entreno con el modo de razonamiento desactivado (bloque think vacio al inicio del turno del asistente).

## Capacidades

- Clasificacion multietiqueta a nivel de turno en dialogos de salud mental, con etiquetas como none, alert_ongoing, alert_past, confirm_SI_passive_ongoing, confirm_SH_past, confirm_DV_ongoing y confirm_RA_past.
- Generacion de una unica linea de salida por llamada de inferencia, con etiquetas multiples separadas por "; ".
- Uso del historial completo del dialogo y de las predicciones previas del propio modelo como contexto para clasificar el turno actual.
- Capacidades heredadas del modelo base Qwen4 (generacion de texto, vision, tool calling, agentes) no documentadas ni validadas para esta variante ajustada.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo de razonamiento desactivado por diseno; no se entreno con etiquetas think activas.

## Casos de uso

- Triaje automatizado en lineas de ayuda: el modelo puede clasificar cada turno de una conversacion de chat y marcar alertas tempranas cuando aparece ideacion suicida pasiva u otros indicadores, usando el historial completo para evitar falsos positivos por contexto.
- Monitorizacion de foros y comunidades: integrado en un pipeline de moderacion, permite etiquetar turnos de conversaciones largas y derivar los casos con etiquetas confirm_* a un equipo humano de intervencion.
- Investigacion en NLP clinico: sirve como linea base reproducible para comparar estrategias de deteccion de crisis a nivel de turno frente a versiones anteriores del mismo autor (Qwen3.8-27B y Qwen3-32B).
- Anotacion asistida de corpus: el modelo puede preetiquetar dialogos nuevos y reducir el coste de anotacion manual, con revision humana posterior dada la naturaleza sensible de las etiquetas.
- Evaluacion de sistemas de dialogo: se puede usar como clasificador de seguridad para medir si un chatbot de salud mental genera respuestas en turnos que el modelo marca como alerta o confirmacion.
- Analisis retrospectivo de transcripciones: procesar conversaciones historicas para identificar patrones de riesgo y generar informes agregados con fines de investigacion, siempre con supervision clinica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta perdida de validacion sobre el split de validacion de CRADLE-Dialogue (3.529 turnos, solo tokens de etiqueta):

| Epoca | Perdida de validacion |
|---|---|
| 0 (modelo base) | 0,1635 |
| 1 | 0,0392 |
| 2 (checkpoint publicado) | 0,0375 |
| 3 | 0,0413 |

Ademas, el autor reporta una comprobacion de fusion sobre 60 turnos de validacion con decodificacion greedy: el modelo fusionado y el modelo base + adaptador coinciden en 60/60 etiquetas, y ambos coinciden con la etiqueta gold en 58/60 (el modelo base, en 55/60).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 140-160 GB de VRAM para ejecucion comoda.
- GPU recomendadas: 2x NVIDIA H200 (las usadas en entrenamiento) o 2x A100 80GB; una sola H200 o A100 80GB no es suficiente en bfloat16.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en bfloat16; requeriria cuantizacion agresiva no documentada por el autor.
- Opciones de despliegue: transformers >= 5.26 (con AutoModelForImageTextToText) y vLLM, segun indica el autor; llama.cpp, Ollama y TGI no estan documentados para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cradle-dialogue-qwen4-35b-a3b | 56,8B totales | no disponible (entrenado a 4096) | LoRA fusionado | apache-2.0 | Hugging Face |
| cradle-dialogue-qwen3.8-27b-2epoch | no disponible | no disponible | ajuste completo | no disponible | Hugging Face |
| cradle-dialogue-qwen3-32b-2epoch | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los dos modelos comparables son versiones anteriores del mismo autor sobre bases Qwen distintas; no se dispone de datos de rendimiento comparables mas alla de la perdida de validacion del propio modelo y del modelo base.

## Limitaciones y advertencias

- Modelo destinado exclusivamente a investigacion en NLP clinico y deteccion de crisis; no sustituye una evaluacion profesional de salud mental ni una intervencion en crisis.
- Entrenado sobre un corpus sintetico generado con GPT-5 a partir de Reddit, por lo que puede heredar sesgos de la plataforma y del generador, y no refleja necesariamente poblaciones clinicas reales.
- Riesgo de alucinacion y de falsos negativos o positivos en etiquetas de crisis; el propio autor reporta 2 errores en 60 turnos de validacion (58/60 correctos).
- Soporte unicamente en ingles; no se documenta comportamiento en castellano ni en otros idiomas.
- Entrenado con el modo de razonamiento desactivado; usar etiquetas think activas en inferencia puede degradar la calidad de las etiquetas.
- Requiere transformers >= 5.26 y el tokenizer de `tokenizer-compat/` para reproducir el formato de entrenamiento.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el uso previsto declarado es de investigacion; cualquier despliegue en produccion en salud mental exige supervision clinica y validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SungJoo/cradle-dialogue-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset CRADLE-Dialogue: https://huggingface.co/datasets/SungJoo/Cradle-Dialogue
- Benchmark CRADLE-Bench: https://huggingface.co/datasets/SungJoo/CRADLE-Bench
- Version Qwen3.8-27B (ajuste completo): https://huggingface.co/SungJoo/cradle-dialogue-qwen3.8-27b-2epoch
- Version Qwen3-32B: https://huggingface.co/SungJoo/cradle-dialogue-qwen3-32b-2epoch
