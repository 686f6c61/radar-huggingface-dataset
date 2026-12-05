# Raghav-Singhal/1pp-1.66b-v2-spp-seed1234-sft

## Resumen

1pp-1.66b-v2-spp-seed1234-sft es un modelo de lenguaje de 1.661 millones de parametros desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) del laboratorio DLAB de la EPFL. Se trata de la variante SFT (supervised fine-tuning) de la condicion SPP{T0} de la escalera de escalado 1PP, una reproduccion controlada de uno de los baselines del paper SPP sobre el corpus crudo de 1PP (documentos DCLM-edu originales).

El modelo parte de una arquitectura transformer decoder estilo Llama (24 capas, hidden 2.048, FFN 8.192 con SwiGLU, 16 cabezas de atencion y 4 KV heads) con una longitud de secuencia de 4.096 tokens y un vocabulario basado en SmolLM2 (49.152 tokens) ampliado con dos tokens especiales: `<|pad|>` y el marcador SPP `<assistant>`. La innovacion central es la insercion de reflexiones en primera persona generadas por un modelo de reflexion dentro de los documentos de entrenamiento, con una mascara de atencion que impide que el texto posterior "vea" la reflexion, de modo que el documento se modela como si la reflexion no estuviera.

Es relevante ahora como artefacto de investigacion reproducible: permite comparar el efecto del preentrenamiento con reflexiones sinteticas frente al modelo crudo equivalente (`1pp-1.7b-raw-seed1234-base`) bajo recetas identicas de datos, pasos y schedule. No es un asistente de proposito general, sino una pieza experimental para estudiar metodologias de preentrenamiento y su efecto tras SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 2.048, FFN 8.192 SwiGLU, 16 cabezas / 4 KV heads, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 1.661.052.928 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de 24 capas con atencion multi-cabeza (16 cabezas de consulta y 4 KV heads, head dim 128), FFN SwiGLU de 8.192 unidades, RMSNorm y RoPE con base 10.000. Usa embeddings no atados, sin biases ni QK-norm, y una longitud de secuencia de 4.096 tokens. El tokenizador parte del vocabulario de SmolLM2 (49.152 tokens) y anade `<|pad|>` (id 49152) y el marcador SPP `<assistant>` (id 49153); `<|endoftext|>` actua como token de fin de documento.

El preentrenamiento cubre 31.777 pasos sobre el flujo alineado por pasos del modelo crudo (66,64B posiciones de token), con batch global de 512 x 4.096 tokens y enmascaramiento de atencion entre documentos. El optimizador es Muon (escalado por forma, LR matricial 0,005) con Adam para el resto de parametros (LR 1,7e-3 para embeddings y capa de salida, 3e-3 para normas), warmup de 2.000 pasos, decaimiento lineal en los ultimos 3.177 pasos hasta 1/100, weight decay 0,1, init std 0,0089 y bf16. La innovacion SPP{T0} consiste en insertar reflexiones en primera persona (maximo 256 tokens) generadas por un modelo de reflexion en 7.738.994 documentos (cada documento marcado por un clasificador de seguridad gte-based, 3.869.498 documentos, mas un numero igual de documentos no marcados aleatorios), precedidas por el marcador `<assistant>`, sin que el texto posterior pueda atender a la reflexion. El SFT se realizo sobre una mezcla de 400k conversaciones (98,5k multi-turno de `jkminder/model-raising-pb-100k-3c-mt-sft`, 271,6k de `dlab-spp/sp-sft-normal-300k` sin duplicados y 30k de `dlab-spp/sp-sft-safety-180k`), con LR matricial 0,002, seed 28, batch global 128 x 4.096 y perdida solo en turnos del asistente.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat especifico basado en el marcador `<assistant>`.
- Generacion de reflexiones en primera persona cuando se anade el token `<assistant>` tras texto de documento (capacidad emergente del preentrenamiento SPP).
- Razonamiento multi-turno limitado, entrenado sobre conversaciones multi-turno con citas a constituciones.
- Alineacion de seguridad parcial, gracias al subconjunto de 30k conversaciones de seguridad en el SFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No dispone de vision, audio ni modo thinking.
- Multilingue limitado: solo ingles.

## Casos de uso

- Investigacion sobre preentrenamiento con datos sinteticos: usar el modelo como baseline SPP{T0} para comparar con el modelo crudo y otras condiciones de la escalera 1PP, manteniendo fijos datos, pasos y schedule.
- Estudio de reflexiones sinteticas: analizar como el modelo genera reflexiones en primera persona al añadir `<assistant>` tras un documento, util para medir la fidelidad de la destilacion de reflexiones.
- Evaluacion de formatos de chat no estandar: probar el impacto del marcador `<assistant>` frente a ChatML en tareas de conversacion, ya que el modelo usa un formato propio sin turno de sistema.
- Reproduccion de experimentos academicos: servir como referencia reproducible (seed 1234) en estudios de escalado de metodologias de datos.
- Fine-tuning posterior controlado: partir de este checkpoint para experimentos de SFT o DPO en ingles con contexto de hasta 4.096 tokens.
- Analisis de perdida y calibracion: usar las perdidas de validacion publicadas (2,393 en texto de documento, 2,468 en texto de asistente, 2,517 en texto de usuario) como referencia para diagnosticar modelos derivados.
- Docencia y divulgacion: ilustrar tecnicas de enmascaramiento de atencion y datos sinteticos en cursos de entrenamiento de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta perdidas de validacion:

| Conjunto | Perdida (por token) |
|---|---|
| Texto de documento (base, 2.433 docs retenidos) | 2,393 |
| Texto de asistente (base) | 2,468 |
| Texto de usuario (base) | 2,517 |
| SFT retenido (tokens de asistente, 1.998 conversaciones) | 1,925 |
| SFT validacion HF (segmentos [3, 4]) | 1,9214 (referencia Megatron: 1,9251; diff 0,0037) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB (cuantizaciones no publicadas por el autor, solo estimaciones).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o L40S para mayor throughput; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para uso en consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; el contexto de 4.096 tokens limita la longitud de las peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-1.66b-v2-spp-seed1234-sft | 1,66B | 4.096 | Apache 2.0 | Hugging Face | Baseline SPP{T0} con SFT, solo ingles |
| 1pp-1.7b-raw-seed1234-base | ~1,7B | 4.096 | Apache 2.0 | Hugging Face | Modelo crudo de referencia, sin reflexiones SPP |
| SmolLM2-1.7B | 1,7B | 8.192 (segun version) | Apache 2.0 | Hugging Face | Modelo generalista de tamano similar, contexto mayor |
| Llama 3.2 1B | 1,24B | 128k | Llama 3.2 Community License | Hugging Face | Modelo generalista con contexto mucho mayor y licencia restrictiva |

No se dispone de comparaciones de rendimiento en benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un asistente de proposito general: el propio autor lo describe como artefacto de investigacion del proyecto 1PP (EPFL DLAB).
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo elevado de alucinacion por su tamano reducido (1,66B) y por un SFT de una sola epoca sobre 400k conversaciones.
- El formato de chat es no estandar (marcador `<assistant>` sin salto de linea y sin turno de sistema); usar plantillas ChatML convencionales degrada la calidad.
- La atencion causal estandar de Hugging Face permite que el texto posterior vea las reflexiones, algo que el entrenamiento nunca hizo; esto puede producir discrepancias entre entrenamiento e inferencia.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad mas alla del clasificador gte-based usado para filtrar documentos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion.
- Solo 137 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-1.66b-v2-spp-seed1234-sft
- Modelo crudo de referencia: https://huggingface.co/Raghav-Singhal/1pp-1.7b-raw-seed1234-base
- Coleccion 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (pretraining): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
- Dataset SFT multi-turno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Dataset SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Dataset SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k
