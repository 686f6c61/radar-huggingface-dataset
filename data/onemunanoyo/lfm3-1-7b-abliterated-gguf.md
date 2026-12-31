# onemunanoyo/LFM3-1.7B-Abliterated-GGUF

## Resumen

LFM3-1.7B-Abliterated-GGUF es una derivacion "abliterada" del modelo LiquidAI/LFM3-1.7B, publicado por el usuario onemunanoyo en Hugging Face. Se trata de una edicion de pesos (weight edit) sobre el modelo base, sin entrenamiento, fine-tuning ni destilacion adicionales, cuyo objetivo es eliminar la direccion de rechazo de los tensores de escritura residual en las capas 4 a 23. El resultado se distribuye en cuatro variantes GGUF cuantizadas (BF16, Q8_0, Q6_K y Q4_K_M) listas para su uso en llama.cpp.

El modelo base es un transformer tri-hibrido de 24 capas y 1.728.801.600 parametros que combina convolucion corta con compuerta (gated short-conv) y atencion deslizante/completa. El activado de modo "thinking" esta activado por defecto, con una mediana de aproximadamente 1.700 tokens de razonamiento en el conjunto de evaluacion, por lo que se recomienda un limite de generacion de al menos 4096 tokens. La relevancia de esta publicacion radica en ofrecer una variante sin rechazos para experimentacion en un modelo pequeno (1,7B) ejecutable en hardware de consumo, aunque con las restricciones de licencia de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrido de 24 capas (gated short-conv + atencion deslizante/completa) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (3,47 GB), Q8_0 (1,85 GB), Q6_K (1,49 GB), Q4_K_M (1,16 GB) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (uso comercial limitado a entidades con ingresos anuales inferiores a 10 millones USD) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base LFM3-1.7B es un transformer tri-hibrido de 24 capas que alterna capas con convolucion corta con compuerta y capas con atencion deslizante o completa. Los pesos deriva de LiquidAI/LFM3-1.7B y suman 1.728.801.600 parametros. No se ha realizado entrenamiento adicional para esta variante: la modificacion consiste unicamente en la edicion de pesos, sin fine-tuning ni destilacion.

Concretamente, se editaron 40 matrices escritoras de residuo en las capas 4 a 23: `self_attn.o_proj`, `conv.out_proj` y `feed_forward.w2`. No se tocaron `embed_tokens`, las normalizaciones, `q/k/v_proj`, `conv.in_proj`, `conv.conv`, `attn.gate_proj`, `w1/w3` ni el `lm_head` (ligado a los embeddings). El cambio relativo medio de los pesos fue de 1,87e-04, con un maximo de 3,53e-04 y un maximo valor absoluto de 2,97e-01. No se registran datos de composicion del dataset ni de etapas de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto de tipo conversacional (pipeline text-generation).
- Modo "thinking" activado por defecto, con etiquetas think y razonamiento extendido (mediana de aproximadamente 1.700 tokens en el conjunto de evaluacion); se puede desactivar mediante `"chat_template_kwargs": {"enable_thinking": false}`.
- Efecto "abliterado": eliminacion de pesos dirigidos a comportamientos de rechazo en las capas 4 a 23, que reduce las negativas de seguridad del modelo base.
- Compatibilidad con procedimientos de inferencia conversacional y plantillas de chat.
- No se dispone de informacion sobre soporte de tool calling, function calling, vision, audio ni capacidades multilingues especificas en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos de consumo: las variantes Q4_K_M (1,16 GB) y Q6_K (1,49 GB) caben en GPUs de 4-8 GB de VRAM o incluso en CPU con llama.cpp, lo que permite experimentar con el modelo en portatiles y estaciones sin GPU de gama alta.
- Investigacion sobre abliteracion y seguridad en LLMs: ofrece una variante en la que se han eliminado selectivamente los pesos de rechazo de matrices residuales, util para estudiar el efecto de la edicion de pesos en el comportamiento instructivo y la seguridad del modelo.
- Evaluacion de razonamiento cada vez mas pesado: el modo thinking por defecto y el requisito de `max_tokens >= 4096` lo situan como objeto de estudio para medir el coste de los modos de pensamiento largo en modelos de 1,7B.
- Prototipado de asistentes conversacionales sin restricciones de rechazo: en escenarios controlados de investigacion o generacion creativa donde se prefieren respuestas sin filtros de seguridad por defecto.
- Integracion en pipelines de llama.cpp: el modelo es compatible con llama.cpp b12040 o posterior, por lo que se puede embarcar en scripts y herramientas que ya usan este runtime.
- Base para estudiar la arquitectura tri-hibrida de Liquid AI: los pesos GGUF permiten inspeccionar recalcular y ejecutar un modelo hibrido de convolucion corta y atencion deslizante en entornos de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tablas de evaluacion completas en un archivo EVALUATION.md del repositorio y proporciona parametros de muestreo (temperatura 0.1, top_k 50, top_p 1.0, repetition_penalty 1.1), pero no presenta cifras concretas en el material facilitado.

## Requisitos de hardware

- VRAM estimada para inferencia (ademas de la memoria para contexto): BF16 aproximadamente 3,5 GB; Q8_0 aproximadamente 1,9 GB; Q6_K aproximadamente 1,5 GB; Q4_K_M aproximadamente 1,2 GB. Los tamanos indican el archivo de pesos, no el requisito total de RAM o VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M/Q6_K; 8 GB o mas para Q8_0; 8-12 GB para BF16 con contexto razonable.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo GTX 1650, RTX 3050, RTX 4060 o superiores) para cuantizaciones 4-6 bits; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (probado, requiere b12040 o posterior; versiones anteriores fallan con "unknown model architecture: 'lfm3'"). No se confirma compatibilidad con vLLM, Ollama, TGI u otros en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota de generacion: el modo thinking de mediana aproximadamente 1.700 tokens implica que con `max_tokens` de 2048 la respuesta se corta a mitad del razonamiento; se recomienda 4096 o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B-Abliterated-GGUF | 1,73B | No disponible | LFM Open License v1.0 (comercial limitada a <10M USD de ingresos) | Derivado abliterado, GGUF, llama.cpp |
| LiquidAI/LFM3-1.7B | 1,73B | No disponible | LFM Open License v1.0 | Modelo base sin modificacion de pesos |
| No disponible | - | - | - | No se han proporcionado datos de otros modelos comparables en la informacion |

La unica comparacion directa con datos disponibles es con el modelo base LiquidAI/LFM3-1.7B, del que esta ficha es una version abliterada y cuantizada a GGUF; los demas modelos de la misma categoria no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos para eliminar rechazos reduce las salvaguardas de seguridad del modelo base; el comportamiento en dominios sensibles debe evaluarse antes de cualquier uso.
- No se ofrecen resultados de benchmarks en la informacion disponible; no hay evidencia publicada de que el rendimiento se mantenga respecto al modelo base.
- La licencia LFM Open License v1.0 restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones USD; Liquid AI no respalda ni da soporte a esta version modificada.
- El modo thinking activado por defecto con mediana de aproximadamente 1.700 tokens puede provocar truncamientos si no se configura `max_tokens >= 4096`; se ha de tener en cuenta para presupuestos de latencia y coste.
- Compatibilidad de runtime limitada a llama.cpp b12040 o posterior; versiones anteriores fallan con un error de arquitectura desconocida.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion especifico de esta variante.
- Los tamanos de archivo indicados (GB decimales) no equivalen a requisitos de RAM o VRAM; el uso real incluye el contexto y el overhead del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante BF16: https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/LFM3-1.7B-Abliterated-BF16.gguf
- Variante Q8_0: https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/LFM3-1.7B-Abliterated-Q8_0.gguf
- Variante Q6_K: https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/LFM3-1.7B-Abliterated-Q6_K.gguf
- Variante Q4_K_M: https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/LFM3-1.7B-Abliterated-Q4_K_M.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifest de artefactos: https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/MANIFEST.json
- Instrucciones de uso (USAGE.md): https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/USAGE.md
- Tablas de evaluacion (EVALUATION.md): https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/EVALUATION.md
- Nota de modificaciones (NOTICE-MODIFICATIONS.md): https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/NOTICE-MODIFICATIONS.md
- Licencia (LICENSE): https://huggingface.co/onemunanoyo/LFM3-1.7B-Abliterated-GGUF/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/onemunanoyo
