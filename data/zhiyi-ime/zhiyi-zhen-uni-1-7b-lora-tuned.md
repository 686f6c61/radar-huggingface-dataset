# zhiyi-ime/zhiyi-zhen-uni-1.7B-lora-tuned

## Resumen
zhiyi-zhen-uni-1.7B-lora-tuned es un conjunto de seis adaptadores LoRA (PEFT) entrenados sobre el modelo base Qwen/Qwen3-1.7B-Base para construir un motor de metodo de entrada (IME) chino-ingles completo. Lo desarrolla Zhiyi IME (repositorio github.com/dd1000001000/zhiyi_ime) y cubre seis tareas concretas: conversión de frase completa desde teclas, predicción de siguiente palabra, elección de palabra entre candidatos, corrección de erratas y limpieza de texto hablado, ranking de notas del usuario y mantenimiento de notas.

La propuesta técnica es inusual: los seis LoRA comparten el mismo cabezal de salida (`out_head.safetensors`, 537 MB con filas sobre 65 536 IDs de token de Qwen), de modo que se descarga el modelo base una sola vez y se conmutan los adaptadores en tiempo de inferencia. El conjunto incluye además cabezales *draft* para decodificación especulativa (`compose` y `correct`) y versiones GGUF Q8_0 para llama.cpp, lo que permite desplegarlo en servidor local con Vulkan.

Es relevante ahora porque cubre esquemas de entrada poco habituales (pinyin en todos los estilos, Wubi 86, Zhuyin en disposición Dachen, Jyutping, Cangjie 5 y 3, Quick y Array 30), admite simplificado y tradicional, code-switching chino-inglés y corrección de erratas, tareas que rara vez se empaquetan en un único conjunto reutilizable de LoRA sobre un modelo de 1,7 B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder del base Qwen3-1.7B con adaptadores LoRA PEFT (r = 64, alpha = 64) y cabezal de salida compartido |
| Parametros totales | No disponible (modelo base Qwen3-1.7B-Base; el alcance del recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama-server usa `-c 4096`) |
| Tipos de cuantizacion | GGUF Q8_0 (base y LoRA), float32 para los draft heads; adaptadores PEFT en precisión nativa |
| Idiomas soportados | zh (simplificado y tradicional) y en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA), GGUF Q8_0, float32 para draft heads |

## Arquitectura y entrenamiento
Los adaptadores se aplican sobre Qwen/Qwen3-1.7B-Base (relación `adapter`), con rango r = 64 y alpha = 64, y comparten un único cabezal de salida que restringe la generación a 65 536 IDs de token (el resto se envía a `suppress_tokens`). Cada uno de los seis adaptadores resuelve una tarea diferenciada:

| LoRA | Tarea | Salida |
|---|---|---|
| compose | Conversión de frase completa (teclas a texto) | la frase |
| predict | Predicción de siguiente palabra | una palabra |
| choice | Elección de palabra entre candidatos del IME | una puntuación por candidato |
| correct | Corrección de erratas y limpieza de texto hablado | la frase |
| rerank | Ranking de notas del usuario | `是` / `否` |
| memory | Mantenimiento de notas | `加 …` / `改2 …` / `删3` / `无` |

Todos los adaptadores salvo `memory` consumen los mismos campos opcionales: notas del usuario, texto antes y después del cursor y las palabras propias del usuario que coinciden con las teclas. Cabe destacar que la información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se describe un mecanismo de decodificación especulativa mediante cabezales *draft* específicos para `compose` y `correct` (823 MB cada uno, en float32), que reducen el número de pasadas del modelo en decodificación voraz. El LoRA `compose` se actualizó el 2026-12-29 para entradas cortas dentro de un texto (pesos previos en el commit 30414b0).

## Capacidades
- Conversión de frase completa desde teclas en pinyin (todos los estilos comunes, erratas y escritura por bloques de palabras), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Generación de chino simplificado o tradicional manteniendo el inglés en su sitio; también una línea de inglés, una fórmula o código.
- Predicción de siguiente palabra sin ninguna tecla pulsada.
- Puntuación de candidatos del motor de IME (`choice`) y del usuario (`rerank`, salida binaria `是`/`否`).
- Corrección de erratas sobre frases tecleadas y limpieza de texto con muletillas, repeticiones y autocorrecciones.
- Gestión de notas del usuario mediante ediciones codificadas (`加`, `改`, `删`, `无`).
- Soporte de decodificación especulativa con cabezales *draft* (`draft_head.py`) para `compose` y `correct`.
- No se mencionan en la información disponible capacidades de razonamiento multi-paso, tool calling, agentes, visión o audio. Las etiquetas aluden a `conversational` y `text-generation`, pero no se detallan prestaciones conversacionales.

## Casos de uso
- IME de escritorio y móvil con backend local: se carga el base una vez y se conmuta entre `compose`, `predict` y `choice` según la tecla pulsada, con latencia controlada mediante la cuantización Q8_0 (~2,2 GB de base más 74 MB por LoRA en GGUF).
- Autocompletado de frase en editores y chat interno: `compose` convierte secuencias de pinyin con errores tipográficos y mezcla de inglés en una frase completa, lo que reduce el número de selecciones manuales del usuario.
- Corrección ortográfica en pipelines de texto dictado: `correct` limpia frases con muletillas, repeticiones y autocorrecciones antes de enviarlas a un downstream (chat, correo, CRM).
- Reordenación de candidatos en IME existentes: `choice` puntúa los candidatos producidos por un motor de diccionario y coloca primero el más probable, sin sustituir el motor de teclado.
- Asistente de notas y memoria ligera: `rerank` decide si una nota recuperada por búsqueda vectorial es relevante en el contexto actual y `memory` propone añadir, modificar o borrar notas a partir de lo escrito.
- Escritura en cantonés o en chino tradicional: con Jyutping, Cangjie o Zhuyin (Dachen) y salida tradicional, sirve para usuarios de Hong Kong, Macao o Taiwán que escriben con esquemas no pinyin sobre simplificado.
- Despliegue en servidor llama.cpp: un único `llama-server` con los seis LoRA (`--lora-init-without-apply`) y selección por `id` en cada petición, con muestreo voraz (`top_k = 1, temperature = 0`) para resultados deterministas, útil en entornos con GPU consumer vía Vulkan.
- Pruebas de decodificación especulativa: `draft_head` de `compose` y `correct` permite medir el ahorro de pasadas del modelo en decodificación voraz (parámetro `k = 4` en el ejemplo).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección "figures" sobre precisión de `compose` tras su actualización, pero no se incluye ningún dato numérico en el material proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información. Como referencia, el repositorio publica un GGUF Q8_0 del base con el cabezal compartido de aproximadamente 2,2 GB, más 74 MB por LoRA en GGUF Q8_0.
- Dado el tamaño del modelo base (Qwen3-1.7B-Base) y la cuantización Q8_0, la carga completa es del orden de unos pocos GB, pero el dato exacto de VRAM no está verificado en la información proporcionada.
- GPU recomendadas: no disponibles en la información. El autor ha probado llama.cpp b11480 con `llama-server` y Vulkan, lo que indica compatibilidad con GPUs de consumo.
- Opciones de despliegue documentadas: `transformers` + `peft` (con `zhiyi_uni.py`) y `llama.cpp` (`llama-server` con base Q8_0 y múltiples LoRA). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El código de decodificación especulativa reporta el número de pasadas del modelo (`passes`) como métrica, pero no se han publicado cifras.

## Comparativa con modelos similares
No hay datos de benchmarks en la información proporcionada que permitan comparar rendimiento con otros modelos. A continuación se indican comparaciones estructurales verificadas:

| Modelo | Tamaño | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zhiyi-zhen-uni-1.7B-lora-tuned | base Qwen3-1.7B + 6 LoRA | no disponible | Apache-2.0 | PEFT safetensors, GGUF Q8_0 | IME chino-inglés multimodal de tareas |
| zhiyi-zhen-uni-0.5B-lora-tuned | base Qwen2.5-0.5B | no disponible | no disponible | PEFT | Mismo autor y mismo formato de entrada; variante más pequeña |
| Qwen/Qwen3-1.7B-Base | 1,7 B | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base sin especializar |

No se dispone de comparativas con otros modelos específicos de IME chino ni de puntuaciones (MMLU, HumanEval, GSM8K u otras) para este modelo.

## Limitaciones y advertencias
- El cabezal compartido restringe la salida a 65 536 IDs de token; un símbolo o palabra rara fuera del cabezal puede dividirse en tokens más pequeños o perderse.
- Tokenizador: la model card advierte que el tokenizador de Hugging Face aplica normalización NFC, mientras que llama.cpp no lo hace, por lo que hay que normalizar a NFC antes de enviar texto.
- En llama.cpp no existe bias de salida para esta arquitectura, así que los IDs fuera del cabezal no se prohíben (sus filas son cero). Si se quiere garantía, hay que pedir `"return_tokens": true` y reintentar con `"logit_bias": [[id, false]]` para los IDs fuera del cabezal.
- En `choice`, `predict`, `rerank` y la puerta de `memory`, las log-probabilidades deben normalizarse solo sobre los IDs del cabezal, porque las filas a cero participan en el softmax del servidor.
- Los prompts del IME son cadenas planas sin plantilla de chat ni token BOS; el LoRA `memory` no consume los mismos campos opcionales que el resto.
- Los cabezales *draft* solo existen para `compose` y `correct` y requieren decodificación voraz.
- La información proporcionada no detalla sesgos conocidos, riesgo de alucinación ni cifras de precisión, por lo que no se pueden reportar valores verificados.
- Licencia Apache-2.0: no se indican restricciones específicas adicionales en la información disponible, aunque conviene revisar el texto completo de la licencia en el repositorio.
- Estado del modelo reciente (creado el 2026-12-20 y actualizado el 2026-12-29), con 164 descargas y 0 *likes* en el momento del registro; el LoRA `compose` se modificó el 2026-12-29.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-1.7B-lora-tuned
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Variante 0.5B del mismo conjunto: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Referencia arXiv asociada en las etiquetas: arxiv:2503.01840
