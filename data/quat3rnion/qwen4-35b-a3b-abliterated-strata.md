# Quat3rnion/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una distribucion cuantizada del checkpoint Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Quat3rnion. El modelo parte de una version "abliterated" en BF16 (es decir, con las direcciones de rechazo suprimidas mediante edicion de pesos) y la convierte al formato propietario `.strata` mediante el codec Strata Balanced, un esquema de compresion nativo orientado a ejecucion con expertos respaldados en SSD. Incluye ademas un fichero PLE separado en cuantizacion IQ4_NL y un sidecar de vision extraido del repositorio oficial strata-engine.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un entrenamiento adicional, sino de un empaquetado de inferencia para el runtime `strata-q4-lite`. El checkpoint declara 20.480.395.008 parametros reales en safetensors, aunque el nombre comercial del modelo base alude a 35B totales con 3B activos (arquitectura MoE). La discrepancia entre el nombre y el recuento real de parametros conviene tenerla presente al planificar despliegues.

El modelo esta pensado para ejecucion local en GPU de consumo con apoyo de SSD: la prueba publicada usa una RTX 5070 Ti de 16 GiB con presupuesto de VRAM de 8 GiB y lecturas de expertos desde disco. La licencia es Apache-2.0 segun la etiqueta del repositorio, aunque la model card no detalla condiciones adicionales derivadas de la edicion abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun etiquetas del repositorio; detalles de capas no disponibles) |
| Parametros totales | 20.480.395.008 (safetensors reales); nombre comercial 35B |
| Parametros activos | 3B (segun nombre del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | No disponible como spec del modelo; la prueba de runtime usa max-ctx 256 |
| Tipos de cuantizacion | Strata Balanced (checkpoint `.strata`), IQ4_NL (PLE en GGUF), BF16 en el modelo fuente |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata` (22,6 GB), GGUF IQ4_NL para PLE (11,5 GB), `.strata` para vision (893 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 3B parametros activos por token, segun la nomenclatura del checkpoint original de Qwen. Sobre esa base, el autor publica una variante "abliterated" en BF16 que suprime las direcciones de rechazo editando los pesos, y posteriormente aplica el codec Strata Balanced para producir el checkpoint `.strata`. No se ha realizado ningun entrenamiento adicional ni merge con otros modelos: la model card indica explicitamente que el build Strata "no es un merge y no cuantiza directamente los pesos originales", sino que aplica el schedule del codec sobre la fuente BF16 editada.

El PLE (probablemente un modulo de embeddings o proyeccion lateral, la model card no lo desarrolla) se distribuye por separado en IQ4_NL y reutiliza filas donantes de la misma fuente, omitiendo unicamente 498 filas de padding inalcanzables. El sidecar de vision contiene exactamente los 333 tensores `model.visual.*` del checkpoint BF16, byte a byte identicos, con una configuracion de profundidad 27, hidden 1152, 16 cabezas, ffn 4304, patch 16, merge 2, temporal 2 y pos 2304. No hay datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generacion de texto autoregresiva en el runtime `strata-q4-lite`, con decodificacion greedy validada en la prueba publicada.
- Razonamiento y conversacion multi-turno heredados del modelo base Qwen4-35B-A3B (no evaluados en esta distribucion).
- Entrada de imagen mediante el sidecar de vision: el motor acepta peticiones `GEN` con clave `image=<path>` y placeholders `<|image_pad|>` delimitados por etiquetas de vision start/end.
- Procesamiento de imagen en GPU: la prueba codifico 1000 filas de imagen en 2,81 s en una RTX 4090 Laptop.
- Ejecucion con expertos respaldados en SSD: el motor gestiona lecturas de expertos bajo demanda con presupuesto de VRAM configurable.
- Modo elastic de memoria (`--elastic on`) para ajustar el uso de VRAM y RAM dentro de limites definidos por el usuario.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un MoE de gran tamano en GPU de consumo: gracias al esquema de expertos en SSD y al presupuesto de VRAM configurable (8 GiB en la prueba), se puede ejecutar un modelo de ~20B parametros reales en tarjetas de 16 GiB como la RTX 5070 Ti o la RTX 4090 Laptop.
- Procesamiento de imagenes en local: el sidecar de vision permite enviar imagenes al motor y obtener descripciones textuales; util para tareas de OCR ligero o verificacion visual en entornos sin conexion, aunque la validacion publicada se limita a una sola imagen de prueba.
- Investigacion sobre edicion abliterated: el checkpoint sirve para estudiar el efecto de la supresion de direcciones de rechazo sobre la perplejidad y la calidad de generacion, con una evaluacion pareada publicada (PPL +1,10% frente al BF16 editado, acuerdo top-1 del 85,68%).
- Despliegue en estaciones de trabajo con almacenamiento NVMe: el runtime esta disenado para lecturas de expertos desde SSD, por lo que encaja en equipos con disco rapido y VRAM limitada, como laboratorios o puestos de desarrollo.
- Pruebas de integracion del runtime Strata: el repositorio incluye comandos de referencia y un caso golden de imagen, lo que facilita validar instalaciones de `strata-q4-lite` antes de desplegar otros modelos en el mismo motor.
- Evaluacion de calidad de cuantizacion: los datos de PPL, acuerdo top-1 y KL permiten comparar el efecto del codec Strata frente al BF16 de origen en un corpus controlado (WikiText-2), como paso previo a decidir si la cuantizacion es aceptable para una tarea concreta.

## Benchmarks y rendimiento

| Medida | Resultado | Umbral declarado |
|---|---:|---:|
| Filas validas (WikiText-2, 12 ventanas de 32 tokens) | 384 | 384 |
| PPL BF16 editado / nativo | 14,79468 / 14,63303 (+1,10%) | ≤ 1,25 |
| Acuerdo top-1 estricto | 329 / 384 (85,6771%) | ≥ 75% |
| KL media (editado BF16 ‖ nativo), nats | 0,104023 | ≤ 0,20 |

La evaluacion es una prueba pareada de contexto corto y teacher-forced sobre WikiText-2; la propia model card advierte que no establece paridad con el modelo original, calidad de rechazo, calidad general de chat ni rendimiento GGUF. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GiB de presupuesto en la prueba publicada (`--vram-budget 8`), con 1536 MiB de reserva y 4096 MiB de RAM asignados.
- GPU validadas: RTX 5070 Ti (16 GiB) para texto y RTX 4090 Laptop (16 GB VRAM, 15 GB RAM) para la prueba de vision.
- Cabe en GPU de consumo de 16 GiB con expertos en SSD; no se han publicado pruebas en GPUs de 8 GiB o menos.
- Almacenamiento: se requieren los 22,6 GB del checkpoint `.strata` mas 11,5 GB del PLE y 893 MB del sidecar de vision; el runtime hace lecturas de expertos desde SSD (2.178 lecturas, 5,00 GiB, en la prueba greedy).
- Runtime: binario nativo `strata-q4-lite 0.1.75.1` (paquete CUDA 13; build CUDA 12.9 para la prueba de vision). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se publica el tiempo de codificacion de imagen (2,81 s para 1000 filas) y el numero de lecturas de disco por ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | 20,48B reales (3B activos nominales) | No disponible | `.strata` + GGUF PLE | Apache-2.0 | Runtime propietario, expertos en SSD |
| Qwen4-35B-A3B (original) | 35B nominales (3B activos) | No disponible | safetensors BF16 | No disponible en la informacion | Checkpoint de referencia sin editar |
| Qwen4-35B-A3B-BF16-abliterated | 35B nominales (3B activos) | No disponible | safetensors BF16 | No disponible en la informacion | Fuente directa de los pesos de texto editados |
| Qwen4-35B-A3B-Strata (strata-engine) | 35B nominales (3B activos) | No disponible | `.strata` | Apache-2.0 | Build oficial del que se extrae el sidecar de vision |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la prueba de perplejidad pareada frente al BF16 editado.

## Limitaciones y advertencias

- La edicion abliterated suprime las direcciones de rechazo: el modelo puede generar contenido que el checkpoint original rechazaria, con implicaciones legales y de seguridad en produccion.
- La evaluacion publicada es de contexto corto (32 tokens objetivo por ventana, max-ctx 256 en la prueba de runtime) y teacher-forced; no valida calidad conversacional ni contextos largos.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de calidad multilingue.
- El formato `.strata` requiere el runtime `strata-q4-lite`, un binario nativo no estandar; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- El rendimiento depende del SSD: la prueba realizo 2.178 lecturas de expertos (5,00 GiB) por ejecucion greedy; un disco lento degradara la latencia de forma significativa.
- La prueba de vision cubre una sola imagen sintetica y no mide calidad visual general.
- La licencia Apache-2.0 figura en la etiqueta del repositorio, pero la model card no detalla condiciones adicionales; conviene verificar la licencia del checkpoint base Qwen antes de uso comercial.
- El nombre del modelo (35B-A3B) no coincide con el recuento real de parametros en safetensors (20,48B); planificar memoria y almacenamiento con el dato real.
- Riesgo de alucinacion: no evaluado en esta distribucion; se hereda el comportamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Strata
- Modelo fuente BF16 abliterated: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated/tree/ef7fef290f00f6ee7677fd324508a32acf41d4d1
- Checkpoint original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Build oficial Strata (origen del sidecar de vision): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/tree/e41f3637798568c4e0f7844bf14c217bbbe0f69e
- Corpus WikiText-2 usado en la evaluacion: https://raw.githubusercontent.com/pytorch/examples/d5678bc8ac0cdd79dbd5e44d4130271018bcec4e/word_language_model/data/wikitext-2/valid.txt
