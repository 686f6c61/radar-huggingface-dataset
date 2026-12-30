# Xylolabs/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una cuantizacion de 6 bits, solo texto, del modelo Qwen/Qwen4-35B-A3B (arquitectura Qwen4 MoE, nomenclatura 35B-A3B: 35.000 millones de parametros totales y 3.000 millones activos) en formato MLX, creada por Xylolabs para su ejecucion en Apple Silicon mediante `mlx-lm` y `oMLX`. El repositorio ocupa 47,1 GB y anade un drafter MTP de 8 bits (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*`) para decodificacion especulativa.

El modelo base apuesta por un diseno hibrido de atencion lineal y atencion dispersa, con embeddings de n-gramas y una ventana de contexto nativa de 1.000.000 de tokens, orientado a cargas agenticas de largo horizonte. La relevancia de esta variante radica en que permite ejecutar en local un MoE de 35B con una perdida de calidad medida inferior al punto porcentual en top-1 frente a la referencia BF16 (93,21 % frente a 93,37 % en WikiText-2; 93,65 % en el conjunto held-out de coreano, codigo y prosa), a cambio de reducir el peso de 60,26 GB (8 bits) a 47,09 GB (6 bits). La licencia es Apache 2.0 y la vision del modelo base solo incluye el tramo final de la model card en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida (atencion lineal + atencion dispersa), con embeddings de n-gramas |
| Parametros totales | 35B segun nomenclatura (recuento sin verificar; no se infiere de el el tamano de pesos) |
| Parametros activos | 3B segun nomenclatura A3B |
| Longitud de contexto | Nativa de 1.000.000 de tokens en el modelo base; probada en 128K (Mac Studio M5 Max, 128 GB) y 256K (M5 Ultra, 256 GB) |
| Tipos de cuantizacion | MLX 6 bits (esta variante); la familia Xylolabs ofrece 8, 6, 4 y 3 bits; el drafter MTP es de 8 bits |
| Idiomas soportados | no disponible en la model card (el conjunto held-out incluye coreano y code) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx`; tambien `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4 combina atencion lineal y atencion dispersa dentro de una arquitectura MoE, lo que reduce el coste y el tamano de cache en secuencias largas y permite la ventana nativa de 1.000.000 de tokens. Los embeddings de n-gramas mejoran la calidad sin anadir computo ni memoria de acelerador. La model card del base menciona tecnicas de entrenamiento y post-entrenamiento sin detallar el numero de tokens ni la composicion del dataset, ni si se empleo RLHF o DPO: no disponible en la informacion proporcionada.

La variante de Xylolabs es un proceso de conversion y cuantizacion: convierte los pesos de texto a MLX, los cuantiza a 6 bits y publica un drafter MTP de 8 bits (913 MB, 76 tensores `mtp.*` extraidos del commit `e45bb9529f`) para decodificacion especulativa en `oMLX >= 0.8.6rc1` (requiere `mtp_enabled = true`). Las mediciones de divergencia KL y acuerdo top-1 demuestran que la cuantizacion a 6 bits degrada muy poco respecto a BF16 y que los saltos son no lineales entre 4 y 3 bits.

## Capacidades

- Generacion de texto conversacional y de proposito general (`text-generation`, `conversational`).
- Razonamiento y codigo: el conjunto held-out de evaluacion incluye codigo, prosa y coreano.
- Capacidades agenticas de largo horizonte: el modelo base se disena expresamente para aplicaciones agenticas sostenidas y las referencias de la model card citan herramientas integradas en el servicio gestionado Qwen Cloud (`qwen4-35b-a3b`).
- Contexto muy largo: hasta 1M nativo; en las configuraciones MLX se documenta 128K y 256K.
- Decodificacion especulativa mediante drafter MTP de 8 bits (solo con `oMLX`).
- No se documenta soporte de vision, audio ni tool calling explicito para esta variante MLX: no disponible.

## Casos de uso

- Asistentes agenticos en local sobre Apple Silicon: cargar el 6 bits con `mlx-lm` y usar el drafter MTP en `oMLX` para tareas de varios pasos (revision de repos, extraccion de informacion, planificacion) sin salida a la nube.
- Analisis de documentos extensos: informes tecnicos o expedientes de cientos de miles de tokens aprovechando la ventana heredada de 1M y la atencion lineal, que reduce la memoria de la cache KV frente a transformers densos.
- Generacion de codigo en portatiles Mac: el MoE activa 3B por token, por lo que el coste de computo por paso es sensiblemente inferior al de un modelo denso de 35B.
- Traduccion y localizacion con foco en coreano: el held-out de evaluacion incluye coreano, lo que aporta una referencia empirica de calidad (KL 0,033112, top-1 93,65 %).
- Evaluacion y comparativa de cuantizaciones: el repositorio publica `accuracy-by-size.csv` con KL y top-1 por tamano, util para decidir entre 8, 6, 4 y 3 bits segun el presupuesto de memoria unificada.
- Prototipado de pipelines de inferencia: ejecucion con `mlx_lm.generate` o `omlx serve` para experimentar con decodificacion especulativa antes de trasladar el prompt engineering a despliegue en servidor.

## Benchmarks y rendimiento

Datos de calidad de cuantizacion medidos en `mlx-lm` frente a la referencia BF16 (no son benchmarks downstream como MMLU o HumanEval; la model card no publica esos resultados):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 8 bits activa | 60,26 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % |
| **6 bits (este repo)** | **47,09 GB** | **0,029675** | **93,21 %** | **0,015203** | **0,033112** | **93,65 %** |
| 4 bits activa | 35,73 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % |
| 3 bits activa | 28,67 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % |

WikiText-2 se midio sobre 80 chunks, Chat sobre 40 y Held-out (coreano/codigo/prosa) sobre 40. Entre 8 y 6 bits la perdida de top-1 es de 0,16-0,40 puntos; entre 4 y 3 bits se multiplica.

## Requisitos de hardware

- Huella del reparto: 47,09 GB de pesos en 6 bits mas el drafter MTP de 913 MB; el repositorio completo ocupa 47,1 GB.
- MacBook Pro / Mac Studio M4 o M5 Max con 64 GB de memoria unificada: cabe, pero requiere elevar el limite de memoria de la GPU de macOS.
- Mac Studio M5 Max con 128 GB: contexto de 128K.
- Mac Studio M5 Ultra con 256 GB: contexto de 256K.
- GPU CUDA (A100, H100, RTX 4090): los pesos MLX estan pensados para Apple Silicon; no hay un formato GGUF o safetensors de PyTorch publicado en este repositorio para inferencia CUDA. Para GPU se ha de recurrir al modelo base Qwen/Qwen4-35B-A3B.
- Otros Mac con 32 GB: no es suficiente para 47,1 GB; las alternativas de la familia son las variantes de 4 bits (35,73 GB) o 3 bits (28,67 GB).
- Herramientas de despliegue: `mlx >= 0.32.5` y `mlx-lm` con soporte Qwen4 (PR #2140); `oMLX >= 0.8.6rc1` para decodificacion especulativa MTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Calidad (top-1 WikiText-2 / held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B MLX 8-bit | 60,26 GB | 1M nativa | 93,37 % / 94,05 % | Apache 2.0 | HF |
| **Xylolabs Qwen4-35B-A3B MLX 6-bit** | **47,09 GB** | 1M nativa | **93,21 % / 93,65 %** | Apache 2.0 | HF |
| Xylolabs Qwen4-35B-A3B MLX 4-bit | 35,73 GB | 1M nativa | 90,36 % / 91,72 % | Apache 2.0 | HF |
| Xylolabs Qwen4-35B-A3B MLX 3-bit | 28,67 GB | 1M nativa | 86,54 % / 86,83 % | Apache 2.0 | HF |
| Qwen/Qwen4-35B-A3B (base BF16) | no disponible | 1M nativa | referencia | Apache 2.0 | HF, Qwen Cloud |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo entrenado desde cero: hereda y anade sesgos derivados del proceso de cuantizacion; la divergencia KL crece de forma marcada por debajo de 4 bits.
- Riesgo de alucinacion: no se publican evaluaciones especificas de fiabilidad ni de calibracion; en tareas factuales de produccion conviene verificar salidas.
- Restriccion de plataforma: los pesos solo son ejecutables en Apple Silicon con MLX; no hay conversion a GGUF ni pesos para vLLM, SGLang o TGI en este repositorio.
- Requisitos de memoria exigentes: 47,1 GB de pesos obligan a equipos de 64 GB como minimo y a subir el limite de memoria de la GPU de macOS en configuraciones de 64 GB.
- Versiones fragiles: requiere `mlx >= 0.32.5` y una rama de PR de `mlx-lm`; el MTP solo opera en `oMLX >= 0.8.6rc1` con `mtp_enabled = true`.
- Idiomas: la lista de idiomas soportados figura como no disponible; la unica evidencia empilica es coreano, codigo y prosa en el conjunto held-out.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion y aviso de cambios.
- La model card solo incluye la parte final de la documentacion del modelo base; faltan datos de entrenamiento, idiomas y benchmarks downstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Informe de precision del repositorio: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit/blob/main/accuracy-by-size.csv
