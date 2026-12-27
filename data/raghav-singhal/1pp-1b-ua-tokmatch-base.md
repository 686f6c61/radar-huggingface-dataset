# Raghav-Singhal/1pp-1b-ua-tokmatch-base

## Resumen

`1pp-1b-ua-tokmatch-base` es un modelo de lenguaje de 981.545.472 parametros desarrollado por Raghav-Singhal (proyecto 1PP, EPFL DLAB) como parte de un estudio sistematico 3 × 3 sobre preentrenamiento con "una persona" (one-persona-pretraining). Es la rama "token-matched" del modelo `1pp-1b-ua-base`: parte de su checkpoint de step 12.000 y continua con un horario mas corto hasta el step 17.396, acumulando 33,745B tokens supervisados.

Se trata de un transformer decoder de estilo Llama con 24 capas, dimension oculta de 1.536, FFN de 6.144 (SwiGLU), 12 cabezas de atencion y 4 cabezas KV, contexto de 4.096 tokens y tokenizer basado en el vocabulario de SmolLM2 (49.152 tokens). Es un modelo base (no un asistente), entrenado sobre conversaciones reescritas con perdida sobre turnos de usuario y asistente.

Su relevancia es experimental: permite responder si la ventaja de la condicion user+assistant se debe simplemente al numero de tokens supervisados. Al igualar esos tokens, esta rama vio el 55% de los documentos y del computo de la ejecucion con perdida solo sobre asistente. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 1.536, FFN 6.144 SwiGLU, 12 cabezas / 4 KV, head dim 128, RMSNorm, RoPE base 10.000, embeddings sin atar, sin biases, sin QK-norm) |
| Parametros totales | 981.545.472 (≈0,98B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documenta cuantizacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 2,0 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder densa de tipo Llama: 24 bloques, dimension oculta 1.536, FFN de 6.144 con activacion SwiGLU, 12 cabezas de atencion y 4 cabezas KV (GQA), dimension de cabeza 128, RMSNorm, RoPE con base 10.000, embeddings de entrada y salida sin atar, sin terminos de sesgo y sin QK-norm. Emplea el vocabulario de SmolLM2 (49.152 tokens) mas el token `<|pad|>`; `<|endoftext|>` actua como token de fin de documento.

El entrenamiento parte de los mismos 47,8M documentos fuente (66,2B tokens en formato original; 63,0B como conversaciones reescritas) en el mismo orden, con enmascaramiento de atencion entre documentos y empaquetado best-fit con asignacion de documentos alineada a step. Esta rama token-matched reanuda desde el step 12.000 de `1pp-1b-ua-base` con la misma semilla, estado del optimizador y orden de batches, bajo un horario mas corto (10% de decaimiento lineal) que termina en el step 17.396, con 33,745B tokens supervisados. Optimizador Muon (escalado por forma, LR de matriz 0.005) con Adam para embeddings y normas, warmup de 2.000 pasos, fase constante, decaimiento lineal en el ultimo 10% hasta 1/100, weight decay 0,1 y bf16. La perdida se aplica sobre turnos de usuario y asistente (sin perdida en `<|endoftext|>`).

## Capacidades

- Generacion de texto autoregresiva en ingles, en formato de conversacion ChatML sin turno de sistema.
- Modelo base: las condiciones de conversacion producen texto con formato de chat; la linea base cruda produce texto plano.
- Finaliza la generacion en `<|im_end|>` (id 2) o `<|endoftext|>` (id 0), ambos listados en `eos_token_id`.
- Contexto de 4.096 tokens con atencion causal estandar.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento dedicado ni capacidades multimodales (vision/audio).
- Capacidad multilingue: solo ingles declarado.
- No es un asistente de proposito general; es un artefacto de investigacion.

## Casos de uso

- Estudio controlado de preentrenamiento: evaluar si la ventaja de la condicion user+assistant depende del numero de tokens supervisados, gracias al diseno token-matched con 33,745B tokens y el mismo orden de batches.
- Investigacion de enmascaramiento de perdida: analizar el efecto de aplicar perdida sobre turnos de usuario y asistente frente a solo asistente en el mismo presupuesto de datos.
- Reproduccion de experimentos 1PP: servir como punto de comparacion entre las tres condiciones y tres tamanos (0,5B, 1B, 1,7B) sobre los mismos 47,8M documentos.
- Generacion de texto en ingles con plantilla ChatML sin sistema: prototipar respuestas conversacionales base antes de un ajuste posterior.
- Validacion de pipelines de entrenamiento: comparar las perdidas de validacion de los pesos HF frente al checkpoint de Megatron (1.5403 vs 1.5417 y 3.2917 vs 3.2892).
- Fine-tuning como base de partida: usar el modelo como checkpoint inicial para tareas derivadas de investigacion con licencia permisiva (Apache 2.0).
- Analisis de perdidas por segmento de texto (asistente 1.542, usuario 1.435, documento 3.289) para estudios de comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta perdidas de validacion (por token, 2.433 documentos reservados, checkpoint final):

| Conjunto | Perdida |
|---|---|
| Texto de asistente | 1.542 |
| Texto de usuario | 1.435 |
| Texto de documento | 3.289 |

Verificacion de correspondencia entre pesos HF y checkpoint de Megatron:

| Conjunto | HF loss | Referencia Megatron | Diferencia abs. |
|---|---|---|---|
| val50m segments [3] | 1.5403 | 1.5417 | 0.0014 |
| raw_val50m segments [8] | 3.2917 | 3.2892 | 0.0025 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 981,5M de parametros, un peso en bf16 ocupa ≈2,0 GB, y un despliegue tipico con overhead de activaciones para 4.096 tokens requiere mas que la suma de pesos. No se documentan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no documentada oficialmente; por tamano (0,98B) es candidato a ejecutarse en GPU de consumo, pero no se especifica hardware probado.
- Opciones de despliegue: compatible con `transformers` y con `text-generation-inference` segun los tags del Hub; no se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-1b-ua-tokmatch-base (este) | 0,98B | 4.096 | Apache 2.0 | HF (13 descargas, 0 likes) | Rama token-matched, base de investigacion, solo ingles |
| 1pp-1b-ua-base | ≈0,98B (misma base) | 4.096 | Apache 2.0 | HF (referenciado en la model card) | Ejecucion completa de la condicion user+assistant |
| 1pp-0.5B y 1pp-1.7B (mismo estudio) | 0,5B / 1,7B | no disponible en detalle | Apache 2.0 | HF coleccion 1pp | Otros tamanos del diseno 3 × 3 |
| SmolLM2 (vocabulario tomado) | no comparable en esta fuente | no disponible | no disponible | no disponible | Solo se usa su tokenizer (49.152 tokens) |

No se proporcionan datos de benchmarks para establecer comparativas de rendimiento frente a alternativas de la misma categoria; los unicos modelos directamente comparables son las demas ramas del propio estudio 1PP.

## Limitaciones y advertencias

- Modelo base de investigacion: la model card declara explicitamente que no es un asistente de proposito general.
- Solo ingles declarado; no hay soporte documentado de otros idiomas.
- Entrenado sin turno de sistema en el formato de chat (ChatML sin linea `system`), por lo que los modelos nunca vieron un turno de sistema.
- Contexto limitado a 4.096 tokens, restringiendo usos de ventana larga.
- No se ha documentado soporte de tool calling, agentes ni modos de razonamiento.
- Riesgo de alucinacion y sesgos no evaluados en la model card; no hay benchmarks publicados.
- No se documentan datos de cuantizacion ni de despliegue en GPU de consumo.
- Licencia Apache 2.0 permite uso comercial, pero el autor lo presenta como artefacto de investigacion sin garantias de calidad conversacional.
- Repositorio con baja adopcion (13 descargas, 0 likes) y sin validacion externa mas alla del control de perdidas frente a Megatron.

## Enlaces

- Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-1b-ua-tokmatch-base
- Modelo de referencia `1pp-1b-ua-base`: https://huggingface.co/Raghav-Singhal/1pp-1b-ua-base
- Coleccion 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (wandb): https://wandb.ai/raghav_singhal/1pp-training
- Logs de SFT (wandb): https://wandb.ai/raghav_singhal/1pp-sft
