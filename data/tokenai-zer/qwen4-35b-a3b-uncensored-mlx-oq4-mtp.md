# TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp es una cuantizacion no oficial en formato MLX del modelo Qwen4-35B-A3B Uncensored de AtomicChat, preparada por TokenAI-zer para su ejecucion en Apple Silicon. Se trata de un modelo MoE multimodal (image-text-to-text) con 40 capas que combina Gated DeltaNet y Qwen Sparse Attention en proporcion 3:1, 256 expertos enrutados con top-8 mas un experto compartido, y una tabla de embeddings n-gram en la capa 2. El checkpoint declara 56.823 millones de parametros totales, aunque el modelo base se denomina "35B-A3B", lo que sugiere aproximadamente 35.000 millones de parametros activos o efectivos en el language model.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones oQ4 documentadas para oMLX con soporte de decodificacion especulativa MTP (Multi-Token Prediction) y vision encoder intacto. El autor publica mediciones de velocidad reales sobre un MacBook Pro con Apple M5 Max (40 nucleos GPU, 128 GB de memoria unificada), alcanzando una media de 129,1 tok/s en decodificacion con el cabezal MTP activo y una tasa de aceptacion de borradores del 72-80%.

El modelo conserva la licencia Apache 2.0 del modelo base, soporta ingles y chino, y esta pensado para despliegue local en hardware Apple. No es un modelo oficial de Qwen ni de Alibaba Cloud: TokenAI-zer se declara independiente de AtomicChat, Qwen y Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE hibrida: Gated DeltaNet + Qwen Sparse Attention 3:1, 40 capas) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (denominacion comercial "35B-A3B") |
| Longitud de contexto | 1.048.576 tokens en config; contexto usable limitado por memoria |
| Tipos de cuantizacion | oMLX oQ4 (Affine 4-bit grupo 64 por defecto; tabla n-gram en grupo 32; MTP head en 4-bit grupo 64; vision encoder en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (7 shards, 32,80 GiB) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) con 256 expertos enrutados, top-8 por token mas un experto compartido, sobre 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention en proporcion 3:1. El hidden size es de 2048 y se incorpora una tabla de embeddings n-gram en la capa 2 (20.480 millones de pesos logicos, almacenados en Affine 4-bit grupo 32). El modelo incluye un vision encoder de 0,447 mil millones de parametros en BF16 y un cabezal MTP de 0,859 mil millones de parametros en Affine 4-bit grupo 64, preservado para decodificacion especulativa Lightning MTP de oMLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion se realizo a partir de los pesos BF16 fusionados de AtomicChat (revision 95e7771c7eddf10c46201b6f425bf03d353b175c). El checkpoint completo tiene 4,958 bits efectivos por peso: el language model 4,80, la tabla n-gram 5,00, el cabezal MTP 4,75 y el vision encoder 16,00. La cuantizacion es con perdida (lossy) y el autor lo advierte explicitamente.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento configurable (`reasoning_effort`).
- Generacion de codigo: la prueba de velocidad del autor usa como prompt una funcion Python para fusionar intervalos solapados con type hints, docstring y tests de pytest.
- Vision: pipeline image-text-to-text con vision encoder BF16 preservado.
- Decodificacion especulativa MTP: cabezal de prediccion multi-token que acelera la generacion (aceptacion de borradores del 72-80% en las pruebas publicadas).
- Capacidades multilingues limitadas a ingles y chino.
- Modelo "uncensored": el autor no detalla el proceso de desbloqueo, pero la denominacion indica menor alineacion de rechazo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el modelo puede generar funciones completas con type hints, docstrings y tests, como demuestra el prompt de la prueba de velocidad, y su ventana de 1.048.576 tokens permite cargar repositorios enteros como contexto si la memoria lo permite.
- Prototipado de agentes con vision en Mac: al conservar el vision encoder en BF16, permite flujos image-text-to-text (capturas de pantalla, diagramas, documentos escaneados) sin depender de la nube.
- Investigacion sobre modelos sin censura: util para estudiar comportamiento de modelos con alineacion reducida en entornos controlados, con la advertencia de que la licencia Apache 2.0 no exime de responsabilidad sobre el contenido generado.
- Evaluacion de decodificacion especulativa: el cabezal MTP y las metricas publicadas de aceptacion de borradores lo convierten en un banco de pruebas para estudiar tecnicas de aceleracion en oMLX.
- Generacion de texto en ingles y chino: traduccion, resumen y redaccion bilingue en local, aprovechando la ventana de contexto larga para documentos extensos.
- Despliegue de bajo consumo energetico en portatiles Apple: con 32,82 GiB de directorio y ~129 tok/s en un M5 Max, encaja en flujos de trabajo sobre bateria donde no se quiere depender de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de velocidad de decodificacion:

| Variante | Directorio | Bits/peso efectivos | Decodificacion media (3 ejecuciones) |
|---|---|---|---|
| oQ4-mtp | 32,82 GiB | 4,958 | 129,1 tok/s (rango 106-154) |
| oQ6-mtp | 45,40 GiB | 6,859 | 92,1 tok/s (rango 84-98) |
| oQ8-mtp | 57,82 GiB | 8,736 | 102,2 tok/s (rango 84-127) |

Hardware de prueba: MacBook Pro, Apple M5 Max, 18 nucleos CPU, 40 nucleos GPU, 128 GB de memoria unificada, macOS 27.2.1, oMLX 0.8.6rc1. Configuracion: `reasoning_effort=low`, `max_tokens=4096`, Lightning MTP activo. En oQ4 la tabla n-gram residia en memoria con Memory Guard `balanced`; en oQ6 y oQ8 estaba mapeada desde SSD con Memory Guard `aggressive`. Tasa de aceptacion de borradores MTP en oQ4: 72,8%, 79,9% y 78,1% en las tres ejecuciones.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el directorio del modelo ocupa 32,82 GiB (35,24 GB); se necesita al menos esa cantidad de memoria unificada mas margen para el contexto y la tabla n-gram si se mantiene residente.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor valida Apple M5 Max con 128 GB. No hay datos de rendimiento en otras GPU porque el formato MLX es especifico de Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (32,82 GiB de pesos mas overhead); no aplica a GPU NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior, con Trust Remote Code activado (el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio: `tokenization_qwen4.py`, `encoding_qwen4.py`). El tokenizer usa `tiktoken`, que oMLX incluye.
- Latencia y throughput: 129,1 tok/s de media en decodificacion con oQ4 y MTP activo en M5 Max; el rango observado va de 106,2 a 154,3 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp (este) | 56,823B totales | 1.048.576 | MLX safetensors oQ4 | Apache 2.0 | Vision + MTP, Apple Silicon |
| Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp | no disponible | 1.048.576 | MLX safetensors oQ6 | Apache 2.0 | 45,40 GiB, 92,1 tok/s |
| Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp | no disponible | 1.048.576 | MLX safetensors oQ8 | Apache 2.0 | 57,82 GiB, 102,2 tok/s |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | no disponible | no disponible | GGUF / BF16 | Apache 2.0 | Modelo origen, sin cuantizar para MLX |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el chat rendering ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se confia en el origen.
- La cuantizacion es con perdida: 4,958 bits efectivos por peso en el checkpoint completo; puede degradar la calidad frente al BF16 original, especialmente en tareas de razonamiento complejo.
- Contexto usable limitado por memoria: aunque la config declara 1.048.576 tokens, el autor advierte que el contexto real depende de la memoria disponible.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- Modelo "uncensored": menor alineacion de rechazo, con riesgo de generar contenido inapropiado o danino; requiere filtros y supervision en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion.
- Solo Apple Silicon: el formato MLX no es portable a GPU NVIDIA/AMD; para otros entornos habria que recurrir al modelo base en GGUF o BF16.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y se declara independiente de AtomicChat, Qwen y Alibaba Cloud; la responsabilidad legal del uso recae en el desplegador.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp
- Variante oQ6-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16
- Licencia del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16/LICENSE
