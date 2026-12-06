# quantum-suite/Gemma-4-E4B-it-Quantum-MLX

## Resumen

Gemma-4-E4B-it-Quantum-MLX es una conversión cuantizada del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario quantum-suite. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es una redistribución en formato MLX de los pesos originales de Google, cuantizados de forma afín (affine) en 8, 6 y 4 bits con tamaño de grupo 64. El paquete incluye el modelo completo, es decir, la torre de lenguaje junto con las torres de visión y audio, y está pensado para ejecutarse en Apple Silicon mediante MLX y mlx-vlm.

El modelo base, Gemma 4 E4B instruction-tuned, es un modelo de Google DeepMind (documentado en el informe técnico arXiv:2607.02770) con licencia Apache-2.0 y sin gating. La variante Quantum se emplea como reescritor de prompts dentro del ecosistema Quantum Suite: en Quantum Image Studio y Quantum Music Composer expande una idea breve en un prompt detallado. La model card es explícita al señalar que no es un lanzamiento oficial de Google.

La relevancia de esta ficha es acotada: no hay resultados de benchmarks publicados, el repositorio no tiene descargas ni likes, y la validación se limita a una prueba de humo de 64 tokens. Su interés práctico está en ofrecer copias de pesos listas para MLX con manifiestos de integridad (SHA-256) y tres niveles de cuantización que caben en 12 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje + torre de visión + torre de audio), convertido a MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín MLX (group size 64) en 8, 6 y 4 bits; resto de tensores en bfloat16 |
| Idiomas soportados | no disponible (la validación solo menciona generación de texto coherente en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), empaquetado uint32 con escalas y sesgos bfloat16; manifiestos quantum-model.json |

Detalles adicionales de las variantes:

| Variante | Tamano del modelo | Descarga total | Memoria unificada recomendada |
|---|---|---|---|
| q8 (8 bits) | 8,88 GB | 8,91 GB | 12 GB |
| q6 (6 bits) | 7,01 GB | 7,05 GB | 12 GB |
| q4 (4 bits) | 5,15 GB | 5,18 GB | 12 GB |

El repositorio completo ocupa 21,07 GB. Los ficheros de tokenizer, plantilla de chat y configuraciones de procesador y generación (0,03 GB) son compartidos en `common/`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Gemma 4 E4B instruction-tuned de Google DeepMind, un modelo multimodal que combina una torre de lenguaje con torres de visión y audio, según describe la model card del autor de la conversión. No se dispone de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería al informe técnico de Gemma 4 (arXiv:2607.02770), que no forma parte del material proporcionado.

La innovación técnica de esta publicación no está en el entrenamiento, sino en el proceso de conversión. Se utilizó mlx-vlm 0.6.4 con MLX 0.32.0 y el comando `mlx_vlm convert --q-bits 8|6|4 --q-group-size 64` en modo afín con dtype base bfloat16. Se cuantizaron 347 tensores de pesos lineales 2-D y embeddings aceptados por el predicado por defecto del conversor; las normas, las partes no cuantizadas de las torres de visión y audio y los escalares permanecen en bfloat16. Los pesos se re-fragmentaron (q8 y q6 en 2 shards, q4 en un único fichero) y se añadió un índice nuevo. No hubo entrenamiento, fine-tuning ni merging. La variante q4 es byte a byte idéntica a la copia de mlx-community/gemma-4-e4b-it-4bit que las aplicaciones ya cargaban.

## Capacidades

- Generación de texto y reescritura de prompts: función principal declarada en el ecosistema Quantum Suite, expandiendo ideas breves en prompts detallados.
- Procesamiento multimodal completo: el paquete incluye torres de visión y audio, aunque las aplicaciones lo usan a través de su interfaz de texto.
- Razonamiento y generación de instrucciones: al ser la variante instruction-tuned del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la única evidencia de validación es generación de inglés coherente.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Reescritura de prompts para generación de imágenes: el modelo recibe una idea corta del usuario y la expande en una descripción detallada con sujeto, estilo, iluminación y composición; es el caso de uso para el que se empaquetó dentro de Quantum Image Studio.
- Reescritura de prompts para composición musical: en Quantum Music Composer transforma una indicación breve en una especificación de género, instrumentación, tempo y ambiente.
- Prototipado local en Apple Silicon: desarrolladores que quieran probar el modelo Gemma 4 E4B completo (lenguaje, visión y audio) sin depender de PyTorch ni de la nube, cargando la variante q4 en un Mac con 12 GB de memoria unificada.
- Integración en aplicaciones MLX Swift: el cargador `qis-rewrite --gate` de Quantum Suite demuestra que los pesos se pueden cargar desde Swift con MLX LM, lo que sirve de referencia para apps nativas de macOS.
- Evaluación comparativa de cuantizaciones: al ofrecer q8, q6 y q4 del mismo modelo con manifiestos SHA-256, permite medir el impacto de la cuantización en calidad y memoria con un pipeline reproducible.
- Canalización de texto con mlx-vlm: uso mediante `python -m mlx_vlm generate` como carpeta plana para tareas de generación de texto en scripts de investigación en local.
- Distribución verificable de pesos: los ficheros `quantum-model.json` con tamaño y SHA-256 de cada fichero facilitan la auditoría de integridad en despliegues internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ninguna evaluación de calidad; la validación consiste en una prueba de humo con 64 tokens de texto coherente en inglés. Los únicos datos de rendimiento son los picos de memoria del smoke test: 8,1 GB para q8, 6,2 GB para q6 y 4,3 GB para q4.

## Requisitos de hardware

- VRAM o memoria unificada: 12 GB recomendados para las tres variantes; pico medido de 8,1 / 6,2 / 4,3 GB (q8 / q6 / q4) con generación de 64 tokens.
- Hardware objetivo: Apple Silicon exclusivamente, ya que el formato es MLX y las aplicaciones lo cargan con MLX Swift LM.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete; para PyTorch y transformers debe usarse el modelo original google/gemma-4-E4B-it.
- Opciones de despliegue: mlx-vlm 0.8.3 (probado; mlx-vlm 0.6.4, que generó los ficheros, no los recarga por un error de forma en la convolución de la torre de audio), MLX Swift LM mediante el cargador de Quantum Suite, o el almacén de modelos compartido de Quantum Suite.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-Quantum-MLX (este) | no disponible | no disponible | MLX safetensors cuantizado (8/6/4 bits) | Apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors (PyTorch) | Apache-2.0 | Hugging Face, sin gating |
| mlx-community/gemma-4-e4b-it-4bit | no disponible | no disponible | MLX safetensors 4 bits | no disponible en la información | Hugging Face; su q4 es byte a byte idéntico a esta variante |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad. La diferencia práctica frente a mlx-community es que este repositorio añade las variantes q8 y q6, manifiestos de integridad con SHA-256 y una fijación explícita del commit upstream.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Google ni de Google DeepMind; es una conversión de terceros sin aval del autor original.
- No se publican evaluaciones de calidad: la única validación es una prueba de humo de 64 tokens, insuficiente para garantizar comportamiento en producción.
- Riesgo de degradación por cuantización: las variantes q6 y q4 pueden perder precisión frente a los pesos bfloat16 originales; no se documenta el impacto.
- Compatibilidad frágil: mlx-vlm 0.6.4 no recarga los ficheros que generó; se requiere mlx-vlm 0.8.3 o el cargador propietario de Quantum Suite.
- Exclusivo de Apple Silicon: no es utilizable en GPU NVIDIA ni en entornos PyTorch estándar.
- Idiomas soportados no documentados; la evidencia de validación es solo en inglés.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible, aunque son inherentes al modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y citar el informe técnico de Gemma 4 según corresponda.
- Repositorio sin tracción (0 descargas, 0 likes) y creado en diciembre de 2026: sin historial de mantenimiento ni comunidad que lo respalde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantum-suite/Gemma-4-E4B-it-Quantum-MLX
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Commit upstream fijado: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Copia de referencia mlx-community: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
