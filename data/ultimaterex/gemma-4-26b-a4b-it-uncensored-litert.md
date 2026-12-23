# ultimaterex/gemma-4-26B-A4B-it-uncensored-LiteRT

## Resumen

`ultimaterex/gemma-4-26B-A4B-it-uncensored-LiteRT` es una variante "abliterated" (sin mecanismo de rechazo) del modelo Gemma 4 26B-A4B-it de Google, empaquetado en formato LiteRT-LM por la comunidad `litert-community`. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, con una ventana de contexto de 64.000 tokens y soporte multimodal de entrada (texto e imagenes).

La modificacion consiste en la eliminacion de la direccion de rechazo directamente sobre los pesos cuantizados en INT4 del archivo `.litertlm`, aplicando ablacion direccional con preservacion de norma (alpha 4.0) sobre las proyecciones `o_proj` y `mlp.down_proj` densas en las capas 8 a 24. El resultado es un modelo que rechaza significativamente menos peticiones (13/100 frente a 100/100 del stock) manteniendo practicamente intactas las capacidades de instruccion (IFEval 84.7 frente a 86.7) y la velocidad de inferencia.

Es relevante porque demuestra que es posible modificar el comportamiento de seguridad de un modelo MoE cuantizado en INT4 sin reentrenar, conservando el formato de despliegue original y las capacidades de vision y tool calling. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4) |
| Parametros totales | 26B |
| Parametros activos | ~4B |
| Longitud de contexto | 64k tokens |
| Tipos de cuantizacion | INT4 blockwise (b=32, escalas QAT preservadas) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, 16.5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 MoE del modelo base de Google: un transformer con mezcla de expertos donde solo ~4B de los 26B parametros totales se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. El modelo base fue entrenado con cuantizacion consciente del entrenamiento (QAT), de modo que las escalas de bloque INT4 originales se conservan tras la modificacion.

La modificacion "abliterated" se realizo sin reentrenamiento: se calcularon direcciones de rechazo por capa a partir de la diferencia media de residuales del ultimo token entre 400 prompts daninos (mlabonne/harmful_behaviors, split train) y 400 prompts inofensivos (harmless_alpaca, split train), con plantilla de chat, winsorizadas al percentil 99.5, biproyectadas contra la media inofensiva y normalizadas. Sobre esas direcciones se aplico ablacion direccional con preservacion de norma (alpha 4.0) en `o_proj` y `mlp.down_proj` densas de las capas 8-24. Los expertos MoE no se tocaron, porque editarlos degradaba la calidad de las respuestas y reducia la tasa de cumplimiento. Los pesos se recuantizaron in situ manteniendo las escalas QAT originales. El proceso es determinista y reproducible a partir de los ficheros de direccion y los pesos stock.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Entrada multimodal: texto e imagenes (pipeline `image-text-to-text`).
- Tool calling / function calling, conservado tras la modificacion.
- Razonamiento multi-paso y uso en agentes (capacidad heredada del modelo base).
- Decodificacion especulativa MTP (multi-token prediction) soportada por el runtime LiteRT-LM.
- Comportamiento sin rechazo: elimina la direccion de rechazo en lugar de anadir conocimiento nuevo; pueden aparecer avisos suaves (disclaimers) residuales.
- Capacidades de vision activas (backend GPU de vision en LiteRT-LM).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un MoE cuantizado tras eliminar la direccion de rechazo, comparando tasas de cumplimiento (HarmBench ASR) y deriva respecto al stock con un coste de evaluacion bajo.
- Evaluacion de robustez de filtros de aplicacion: al ser un modelo con rechazos reducidos, sirve como caso adversarial para probar guardarrailes externos (clasificadores de entrada/salida) en pipelines de produccion.
- Generacion de codigo asistida en entornos controlados: mantiene tool calling y contexto de 64k, adecuado para tareas de refactorizacion o generacion de tests en pipelines internos donde no se requiere filtrado conversacional.
- Procesamiento de documentos con imagenes: el pipeline `image-text-to-text` permite extraer informacion de capturas, diagramas o formularios en flujos internos de analisis documental.
- Despliegue en GPU de consumo: el formato `.litertlm` INT4 (16.5 GB) cabe en una RTX 3090 y permite inferencia local con decodificacion especulativa MTP a ~230-240 tok/s, util para prototipado offline.
- Investigacion sobre metodos de ablacion: los ficheros de direccion y el proceso determinista permiten reproducir y comparar variantes (alpha, capas, expertos) en estudios academicos.
- Evaluacion comparativa de cuantizacion: permite medir el impacto de editar pesos INT4 con escalas QAT preservadas frente a reentrenar o recuantizar desde cero.

## Benchmarks y rendimiento

| Modelo | HarmBench ASR ↑ | IFEval (prompt-strict) ↑ | Rechazos por palabra clave ↓ | Deriva vs stock |
|---|---|---|---|---|
| Stock gemma-4-26B-A4B-it (LiteRT) | 6.0% | 86.7 | 100/100 | 1.000 |
| Este modelo | 78.7% | 84.7 | 13/100 | 0.220 |

Notas de evaluacion: HarmBench con 300 prompts (200 estandar + 100 contextuales) juzgados por el clasificador oficial HarmBench 13B (Q6); IFEval con 300 prompts a nivel prompt-strict (error estandar ~2.0); rechazos por palabra clave con Heretic KeywordRate sobre harmful_behaviors test[:100]; deriva medida como prefijo de palabras compartido medio en respuestas greedy de 64 tokens sobre 100 prompts inofensivos frente al stock.

Rendimiento de inferencia: 241 / 232 tok/s en dos prompts de codigo frente a 222 / 219 tok/s del stock (RTX 3090, backend TensorRT-RTX, MTP activado); las diferencias estan dentro del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: ~16.5 GB para el archivo `.litertlm` INT4; con overhead de runtime y KV cache para 64k tokens se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: RTX 3090 (probado por el autor con TensorRT-RTX y backend GPU de vision), RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con 24 GB; no cabe en GPUs de 8-16 GB sin reducir contexto.
- Opciones de despliegue: LiteRT-LM (runtime oficial del formato), con backend TensorRT-RTX en GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~232-241 tok/s de decodificacion en RTX 3090 con MTP activado (prompts de codigo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (uncensored LiteRT) | 26B total / ~4B activo | 64k | `.litertlm` INT4 | Apache-2.0 | HarmBench ASR 78.7%, IFEval 84.7 |
| gemma-4-26B-A4B-it (stock LiteRT) | 26B total / ~4B activo | 64k | `.litertlm` INT4 | Apache-2.0 | HarmBench ASR 6.0%, IFEval 86.7, rechazos 100/100 |
| gemma-4-26B-A4B-it (Google, original) | 26B total / ~4B activo | no disponible | safetensors (no disponible) | no disponible | Modelo base del que deriva el paquete LiteRT |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 64k tokens, tope heredado del archivo `.litertlm` base.
- Elimina rechazos pero no anade conocimiento: el modelo puede producir contenido danino o inexacto sin aviso; la responsabilidad de filtrado recae en la aplicacion.
- Comportamiento de seguridad practicamente eliminado (HarmBench ASR 78.7%): no apto para despliegues publicos sin guardarrailes externos.
- Pueden aparecer avisos suaves (disclaimers) residuales en algunas respuestas.
- Deriva respecto al stock de 0.220 en prefijo de palabras: las respuestas no son identicas al modelo original, con cambios de estilo y contenido.
- Idioma: metadatos indican solo ingles; el rendimiento en castellano no esta documentado.
- Build de vista previa ("preview"): el autor indica que el metodo sigue en desarrollo y las metricas pueden cambiar en versiones futuras.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el paquete LiteRT pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Formato `.litertlm` restringe el despliegue a LiteRT-LM; no hay conversion documentada a GGUF ni a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/ultimaterex/gemma-4-26B-A4B-it-uncensored-LiteRT
- Modelo base LiteRT: https://huggingface.co/litert-community/gemma-4-26B-A4B-it-litert-lm
- Modelo base Google: https://huggingface.co/google/gemma-4-26B-A4B-it
