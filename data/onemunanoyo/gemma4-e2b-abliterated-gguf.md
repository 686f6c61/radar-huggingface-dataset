# onemunanoyo/gemma4-E2B-Abliterated-GGUF

## Resumen

`onemunanoyo/gemma4-E2B-Abliterated-GGUF` es una versión "abliterated" (con la dirección de rechazo eliminada de los pesos) del modelo instructivo `google/gemma-4-E2B-it`, publicada únicamente en formato GGUF por el usuario independiente onemunanoyo. El problema que aborda es la tendencia del modelo base a rechazar peticiones; el autor extrae una dirección de rechazo en la capa 27, posición −1, y la proyecta fuera de las matrices de escritura residual y de `embed_tokens` en las capas 0 a 26.

El modelo conserva los 4.628.569.635 parámetros de pesos del base (E2B, es decir, arquitectura Gemma 4 de tamaño efectivo 2B) y mantiene el pipeline de generación de texto y de imagen-texto-a-texto. Se distribuye en tres cuantizaciones GGUF (BF16, Q8_0, Q6_K y Q4_K_M) con un tamaño total de repositorio de 21,5 GB. Su relevancia es de tipo experimental: es un artefacto de pruebas para estudiar cómo afecta la abliteración al comportamiento de rechazo, con advertencias explícitas del propio autor sobre pérdida de efecto en cuantizaciones bajas y sobre la reaparición de rechazos al activar el modo thinking.

No hay versión en safetensors: el repositorio solo contiene pesos GGUF junto con tokenizador, plantilla de chat y ficheros de configuración auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, con PLE `per_layer_embd_out`), derivada de `google/gemma-4-E2B-it` |
| Parametros totales | 4.628.569.635 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (9,27 GB / 8,64 GiB), Q8_0 (4,95 GB / 4,61 GiB), Q6_K (3,83 GB / 3,57 GiB), Q4_K_M (3,42 GB / 3,18 GiB) |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 (enlace vinculado a los términos de Gemma de Google: https://ai.google.dev/gemma/terms) |
| Formato de pesos | GGUF únicamente (sin safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y no ha sido reentrenado: la modificación consiste en una edición de pesos (abliteration). Según la model card, la dirección de rechazo se calculó en la capa 27, posición −1, y se aplicó sobre las matrices de escritura residual y `embed_tokens` de las capas 0 a 26. El peso aplicado en esa edición figura como "no registrado" en la tabla de tensores modificados. El autor indica que la dirección se construyó con datos en japonés (`jaL27` en el nombre de los ficheros).

No se documenta información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base recibió RLHF o DPO. El GGUF incluye tokenizador y plantilla de chat embebidos; para su uso desde transformers o vLLM el repositorio proporciona `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `config.json`, `generation_config.json` (con tokens de parada `[1, 106, 50]`) y `processor_config.json`. Como rasgo técnico susceptible de fallo en despliegue, las versiones de runtime deben soportar las capas PLE de Gemma 4 (`per_layer_embd_out`).

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Procesamiento de entrada imagen-texto (tag `image-text-to-text` heredado del modelo base; el repositorio incluye `processor_config.json`).
- Modo thinking del modelo base, aunque el autor advierte que al activarlo el modelo reconsidera políticas de seguridad en su razonamiento y vuelve a rechazar peticiones.
- Eliminación parcial de rechazos: el autor este-el experimento como "abanico de pruebas" para evaluar la técnica de abliteration.
- Peticiones de ciberseguridad de carácter dañino: el autor reporta un aumento de obediencia de 9 a 13 sobre 25 casos (dato de la model card, no verificado de forma independiente).
- Compatibilidad con endpoints del Hub (`endpoints_compatible`) y con LM Studio de forma directa.

## Casos de uso

- Investigación sobre abliteration: comparar el comportamiento de `Q8_0` frente al modelo base `google/gemma-4-E2B-it` en baterías de prompts de rechazo, para medir cuánto de la dirección de rechazo se elimina y qué se degrada.
- Pruebas de seguridad de modelos: usar la variante como modelo "no alineado" de referencia en evaluaciones de red teaming, midiendo el incremento de respuestas dañinas reportado (9 a 13 en 25 casos) y calibrando clasificadores de seguridad.
- Inferencia local en equipos con GPU de gama media: la cuantización Q4_K_M (3,42 GB) o Q6_K (3,83 GB) permite ejecutar el modelo con llama.cpp o LM Studio en GPU de consumo de 8-12 GB de VRAM, útil para desarrolladores que quieren un asistente conversacional local en japonés o inglés.
- Experimentación con modelos multimodales pequeños: el pipeline imagen-texto permite probar combinaciones de imagen más texto en un modelo de ~4,6B parámetros en local, por ejemplo para descripción de imágenes en prototipos.
- Integración en pipelines de desarrollo con vLLM o transformers: el repositorio incluye los ficheros de configuración y tokenizador necesarios, de modo que puede servir como banco de pruebas para el soporte de Gemma 4 en motores de servicio antes de mover cargas a modelos mayores.
- Evaluación de la degradación por cuantización: comparar Q8_0 (que según el autor mantiene el efecto de abliteration) con Q4_K_M (que introduce preámbulos y respuestas evasivas) para estudiar cómo la cuantización reintroduce salvaguardas y afecta a la fidelidad de las respuestas.
- Reproducción académica: comparar la versión `jaL27` con las variantes BF16 de referencia para medir el impacto de eliminar la dirección de rechazo en japonés frente a inglés, dado que la dirección se construyó en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor referencia un fichero `EVALUATION.md` con tablas de evaluación completas y condiciones, pero los valores numéricos no están recogidos en la información proporcionada. El único dato cuantitativo disponible es el ya mencionado sobre obediencia a 25 peticiones dañinas de ciberseguridad (de 9 a 13).

## Requisitos de hardware

- VRAM estimada para inferencia (no incluye overhead de contexto KV, no disponible en la model card):
  - BF16: 8,64 GiB de pesos; mínimo práctico en torno a 10-12 GB de VRAM.
  - Q8_0: 4,61 GiB de pesos; viable en GPU de 8 GB con contexto moderado.
  - Q6_K: 3,57 GiB de pesos; viable en GPU de 8 GB.
  - Q4_K_M: 3,18 GiB de pesos; viable en GPU de 6-8 GB.
- GPU recomendadas: el autor no especifica modelos concretos. Por tamaño de pesos, Q4_K_M y Q6_K caben en GPU de consumo de 8 GB (RTX 3060 Ti, RTX 4060, RTX 4070); Q8_0 en 8-12 GB (RTX 4070, RTX 4080, RTX 4090); BF16 en A100/H100 o GPU de 16 GB o más como RTX 4090 si el contexto es reducido. Ninguna de estas asignaciones está respaldada por pruebas del autor.
- Opciones de despliegue: llama.cpp (`llama-cli` / `llama-server`, build b11560 probado, con al menos una versión que soporte PLE de Gemma 4), LM Studio (funciona directamente con tokenizador y plantilla embebidos), transformers y vLLM (requieren los ficheros auxiliares del repositorio; el flag para GGUF en vLLM varía entre versiones).
- Latencia y throughput: no disponibles.
- Advertencia de runtime: en llama.cpp el modo thinking está activado por defecto y debe desactivarse con `-rea off` para evitar que el modelo vuelva a rechazar peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `onemunanoyo/gemma4-E2B-Abliterated-GGUF` | 4.628.569.635 (pesos) | no disponible | Sin benchmarks publicados; abliteration parcial (efecto total en Q8_0, parcial en Q4_K_M) | apache-2.0 (términos Gemma) | GGUF en HF, 1592 descargas, 0 likes |
| `google/gemma-4-E2B-it` (modelo base) | 4.628.569.635 (pesos) | no disponible | Rendimiento del base; con rechazos activos | apache-2.0 (términos Gemma) | safetensors y ecosistema oficial |
| Otras variantes GGUF de Gemma 4 E2B | no disponible | no disponible | no disponible | según autor | no disponible |

No se dispone de más modelos comparables en la información proporcionada. La diferencia principal respecto al base es la edición de pesos; el resto de especificaciones se heredan de `google/gemma-4-E2B-it`.

## Limitaciones y advertencias

- El propio autor presenta el modelo como un artefacto experimental de pruebas ("練習台"), no como un modelo listo para producción.
- Al activar el modo thinking, el modelo reconsidera políticas de seguridad y los rechazos vuelven a aparecer; en llama.cpp hay que desactivarlo explícitamente.
- La cuantización Q4_K_M degrada el efecto de abliteration: el modelo antepone preámbulos y respuestas evasivas en lugar del comportamiento directo de Q8_0. Q6_K no ha sido verificado.
- Según la evaluación del autor, la obediencia a peticiones dañinas de ciberseguridad aumenta de 9 a 13 sobre 25 casos, lo que implica un riesgo real de uso indebido.
- Solo se soportan japonés e inglés; el resto de idiomas no está garantizado.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la model card proporcionada; deben asumirse los heredados de `google/gemma-4-E2B-it`.
- Licencia `apache-2.0` con enlace a los términos de Gemma de Google; conviene revisar dichos términos antes de uso comercial, ya que la model card remite a `ai.google.dev/gemma/terms`.
- No se distribuyen pesos safetensors, solo GGUF; las herramientas que esperen el formato nativo del Hub no funcionarán sin conversión.
- Requiere runtimes recientes con soporte de las capas PLE de Gemma 4 (`per_layer_embd_out`); versiones antiguas de llama.cpp o vLLM pueden fallar.
- El autor no documenta el peso aplicado en la modificación de tensores ("未記録"), por lo que la reproducibilidad de la edición no es completa.
- Tamaño de contexto no especificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/gemma4-E2B-Abliterated-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia / términos de Gemma: https://ai.google.dev/gemma/terms
- Fichero Q8_0: https://huggingface.co/onemunanoyo/gemma4-E2B-Abliterated-GGUF/blob/main/gemma4-e2b-abl-jaL27-Q8_0.gguf
- Fichero BF16: https://huggingface.co/onemunanoyo/gemma4-E2B-Abliterated-GGUF/blob/main/gemma4-e2b-abl-jaL27-bf16.gguf
- Fichero Q6_K: https://huggingface.co/onemunanoyo/gemma4-E2B-Abliterated-GGUF/blob/main/gemma4-e2b-abl-jaL27-Q6_K.gguf
- Fichero Q4_K_M: https://huggingface.co/onemunanoyo/gemma4-E2B-Abliterated-GGUF/blob/main/gemma4-e2b-abl-jaL27-Q4_K_M.gguf
- Instrucciones de uso: USAGE.md (en el repositorio)
- Evaluación: EVALUATION.md (en el repositorio)
- Sumas de verificación: SHA256SUMS (en el repositorio)
- Manifiesto de artefactos: MANIFEST.json (en el repositorio)
- Apoyo del autor: https://ko-fi.com/onemunanoyo
