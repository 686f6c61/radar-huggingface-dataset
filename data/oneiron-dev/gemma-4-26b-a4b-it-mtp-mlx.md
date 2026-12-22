# oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX

## Resumen
`oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX` es un modelo borrador (drafter) para decodificación especulativa, empaquetado en formato MLX y optimizado para Apple Silicon. No es un modelo generativo autónomo: se ejecuta junto a `google/gemma-4-26B-A4B-it` (el modelo objetivo) y predice los siguientes tokens para que el modelo grande los verifique en un solo paso, acelerando la inferencia. El autor reporta una mejora de 1,58x en velocidad de generación (71,64 tok/s en modo plano frente a 113,28 tok/s con el drafter) medida en un Apple M4 Max con decodificación greedy.

El repositorio ocupa 0,3 GB e incluye el drafter, pesos en safetensors y un motor Python propio (`mlx_gemma4_mtp_engine.py`, `gemma4_weights.py`, `safetensors_np.py`) necesario para obtener la aceleración, ya que un cargador MLX genérico no la consigue. El modelo base es Gemma 4 26B A4B (arquitectura MoE con 26B parámetros totales y ~4B activos, según la nomenclatura A4B), aunque los datos específicos de arquitectura del drafter no se detallan en la información disponible.

Su relevancia radica en que la decodificación especulativa es una de las técnicas más efectivas para reducir la latencia en inferencia local, y este repositorio ofrece una implementación lista para MLX con mediciones reproducibles, además de una variante GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (drafter para decodificación especulativa sobre Gemma 4 26B A4B; el modelo base es MoE) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (según tags del repo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo es un drafter de tipo MTP (multi-token prediction) diseñado específicamente para `google/gemma-4-26B-A4B-it`. Su función es proponer hasta 4 tokens por adelantado (`n_max=4`) que el modelo objetivo verifica en una sola pasada, aceptando los que coinciden y descartando el resto. El repositorio incluye un motor de inferencia propio que implementa "ordered-view probe routing" y enruta las propuestas del drafter hacia el modelo objetivo.

No se dispone de información sobre el proceso de entrenamiento del drafter: no se detallan datos de entrenamiento, número de tokens, ni si se empleó destilación, RLHF o DPO. El modelo base Gemma 4 26B A4B sí es un modelo instruido (`-it`), pero los detalles de su entrenamiento no aparecen en la información proporcionada. La innovación técnica destacable es la integración de decodificación especulativa con profundidad de borrador ajustada (`n_max=4`) y un motor de ejecución empaquetado que garantiza la aceleración medida.

## Capacidades
- Predicción especulativa de tokens para acelerar la generación del modelo objetivo Gemma 4 26B A4B en MLX.
- Propuesta de hasta 4 tokens por paso (`n_max=4`) con verificación en una sola pasada por parte del modelo objetivo.
- Decodificación greedy con preservación de la salida: en las 32 pruebas del autor, el texto generado con y sin drafter fue idéntico.
- Ejecución en Apple Silicon mediante MLX (requiere Python y MLX 0.33.0).
- No es un modelo de propósito general: no realiza generación de texto, razonamiento, código, matemáticas, visión ni tool calling por sí mismo.
- No soporta agentes ni razonamiento multi-paso de forma autónoma.
- Capacidades multilingües limitadas al inglés (según el campo `language`).
- No dispone de modo de pensamiento (thinking mode), visión ni audio.

## Casos de uso
- Aceleración de inferencia local en Mac: ejecutar Gemma 4 26B A4B en un Apple M4 Max con MLX y obtener 113,28 tok/s frente a 71,64 tok/s en modo plano, gracias a la decodificación especulativa con profundidad 4.
- Generación de código interactiva en local: el script incluido permite generar funciones (por ejemplo, un comprobador de palíndromos) con latencia reducida, adecuado para asistentes de programación en estaciones de trabajo Apple Silicon.
- Despliegue de asistentes conversacionales de baja latencia: al reducir el tiempo por token, mejora la experiencia en chat multi-turno siempre que el contexto se mantenga dentro de los límites del modelo objetivo (no medidos aquí).
- Evaluación y benchmarking de decodificación especulativa: el repositorio incluye datos de benchmark reproducibles (32 prompts, bloques A/B/B/A, bootstrap estratificado) útiles para investigadores que comparan drafters.
- Integración en pipelines de generación por lotes en Mac: aunque las mediciones son de un prompt a la vez, el drafter puede emplearse en tareas de generación de texto por lotes donde la latencia importa.
- Comparación de implementaciones de drafters: el autor compara este drafter con el de `mlx-community` (108,76 tok/s), lo que permite elegir la variante más rápida en un entorno MLX.
- Uso en entornos no Apple: existe una variante GGUF equivalente (`gemma-4-26B-A4B-it-MTP-GGUF`) para llama.cpp, orientada a despliegues fuera de Mac.

## Benchmarks y rendimiento
Datos medidos por el autor en Apple M4 Max con MLX, run `M4-20261219-1832-06`, 32 prompts held-out, greedy (`temperature=0`), hasta 256 tokens nuevos, bloques A/B/B/A, 10.000 remuestreos bootstrap estratificados:

| Brazo | n_max | tok/s generados | vs Plain [IC 95%] | vs mlx-community [IC 95%] | Long. aceptada | ms/ronda | Bytes del asistente | Diferencias greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `plain` (solo objetivo) | 0 | 71,64 | baseline | — | 1,00 | 14,03 | 0 | 0/32 |
| `plain_aa` (repetición en frío) | 0 | 72,00 | — | — | 1,00 | 13,96 | 0 | 0/32 |
| MTP (este drafter) | 4 | 113,28 | 1,58x | — | no disponible | no disponible | no disponible | 0/32 |
| `mlx-community` | 5 | 108,76 | — | — | no disponible | no disponible | no disponible | no disponible |

Nota: la tabla del README está parcialmente truncada en la información proporcionada; los valores de las filas MTP y `mlx-community` se citan del texto y de las imágenes descriptivas del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/memoria: el autor reporta ~19,9 GB de memoria combinada para Gemma 4 26B A4B (4-bit MLX) más el drafter en un M4 Max de 64 GB.
- GPU recomendadas: Apple Silicon (M4 Max medido); no se han probado otras Mac según el autor.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente (se recomienda al menos 32 GB; el autor usó 64 GB).
- Opciones de despliegue: MLX con el script incluido (`mlx_gemma4_mtp_engine.py`); para entornos no Apple, la variante GGUF con llama.cpp. No es compatible con vLLM, TGI ni Ollama en esta forma.
- Latencia y throughput: 113,28 tok/s con drafter frente a 71,64 tok/s sin drafter (M4 Max, greedy, un prompt a la vez, texto solo, hasta 256 tokens nuevos).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX` | Drafter MTP para Gemma 4 26B A4B (MLX) | No disponible | No disponible | 113,28 (M4 Max) | Apache 2.0 | Hugging Face, MLX |
| `mlx-community/gemma-4-26B-A4B-it-qat-assistant-4bit` | Drafter para Gemma 4 26B A4B (MLX) | No disponible | No disponible | 108,76 (M4 Max) | No disponible | Hugging Face, MLX |
| `oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF` | Drafter MTP para Gemma 4 26B A4B (GGUF) | No disponible | No disponible | No disponible | No disponible | Hugging Face, llama.cpp |
| `google/gemma-4-26B-A4B-it` (modelo objetivo) | MoE instruido | 26B totales, ~4B activos | No disponible | 71,64 sin drafter (M4 Max) | No disponible | Hugging Face |

El drafter de `oneiron-dev` es ligeramente más rápido que el de `mlx-community` (113,28 frente a 108,76 tok/s) con profundidad de borrador 4 frente a 5. La variante GGUF cubre el caso de uso fuera de Apple Silicon.

## Limitaciones y advertencias
- No es un modelo autónomo: solo funciona junto a `google/gemma-4-26B-A4B-it` y no es compatible con otros modelos.
- Requiere el script Python incluido; un cargador MLX genérico no obtiene la aceleración medida.
- Las mediciones se realizaron con un prompt a la vez, solo texto, en un M4 Max; no se midieron sampling, contextos largos, imágenes ni otras Mac.
- La preservación exacta de la salida (0/32 diferencias greedy) es una observación del test del autor y no una garantía para todos los prompts.
- Idioma limitado al inglés según los metadatos.
- No se dispone de información sobre sesgos, riesgo de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La fecha de creación del repositorio (diciembre de 2026) y el modelo base Gemma 4 indican que se trata de material muy reciente; la disponibilidad de documentación adicional puede ser limitada.

## Enlaces
- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter de mlx-community: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-assistant-4bit
- Variante GGUF: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-GGUF
- Metadatos JSON del release: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-MLX/resolve/main/oneiron-release.json
