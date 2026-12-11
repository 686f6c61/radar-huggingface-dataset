# scottlowry/Swift-Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) con 35.038B parametros en el modelo de lenguaje y 20.480B adicionales en una tabla de embeddings N-gram. El checkpoint completo, tal como se distribuye, suma 56.823B parametros logicos almacenados en 32.797 GiB. Lo publica el usuario scottlowry en Hugging Face, no el desarrollador original del modelo base.

La pieza central es el proceso de cuantizacion: se ha usado oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion de precision mixta que asigna distintos esquemas (4, 6 y 8 bits afines, mas BF16) segun la sensibilidad de cada tensor. El resultado es una media efectiva de 4.958 bits por peso en el checkpoint completo, o 4.934 bits excluyendo la tabla de embeddings N-gram. El formato es MLX, pensado para ejecucion en Apple Silicon.

Es relevante para quien quiera ejecutar un MoE de gran tamano en hardware de Apple con un consumo de memoria contenido (unos 33 GiB de pesos), incorporando ademas una cabeza MTP (multi-token prediction) para decodificacion especulativa. La informacion disponible sobre el modelo base (entrenamiento, licencia, idiomas, benchmarks) es muy limitada, por lo que muchos campos de esta ficha quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe), con cabeza MTP y vision |
| Parametros totales | 56.823.261.843 (56.823B logicos; 35.038B en el LM, 20.480B en embeddings N-gram, 0.447B vision, 0.859B cabeza MTP) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit group 64, affine 6-bit group 64, affine 8-bit group 128, affine 8-bit group 64, BF16, N-gram affine 4-bit group 32; media 4.958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE), segun el tag `qwen4_moe`. La distribucion de pesos revela cuatro componentes diferenciados: el modelo de lenguaje (35.038B parametros logicos), una tabla de embeddings N-gram de 20.480B parametros, un modulo de vision (0.447B) y una cabeza de prediccion multi-token MTP (0.859B). La tabla N-gram, almacenada en affine 4-bit group 32 (5.00 bits/peso efectivos), representa el 36% de los pesos logicos y 11.921 GiB del almacenamiento; su naturaleza exacta (embedding de n-gramas para lookup o compresion) no se detalla en la informacion disponible.

La cuantizacion oQ asigna precision de forma selectiva: el grueso de los pesos del LM va en 4-bit group 64 (33.018B, 4.50 bits/peso), mientras que una fraccion pequena se mantiene en 6-bit (0.509B), 8-bit (2.218B en group 64 y 0.129B en group 128) y BF16 (0.470B). No hay informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO. La presencia de una cabeza MTP sugiere soporte de decodificacion especulativa, pero no se documentan detalles de su entrenamiento.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin detalle publicado en la informacion disponible.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0.447B parametros, por lo que se espera soporte de entrada de imagenes.
- Prediccion multi-token (MTP): cabeza dedicada de 0.859B parametros, orientada a decodificacion especulativa y aceleracion de inferencia.
- Embeddings N-gram: tabla de 20.480B parametros logicos integrada en el checkpoint.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 32.797 GiB permiten ejecutar el modelo en equipos con memoria unificada de 64 GB o superior, aprovechando la cuantizacion mixta para reducir el consumo sin perder precision en capas sensibles.
- Prototipado de aplicaciones multimodales en Mac: el modulo de vision incluido permite experimentar con tareas imagen-texto en un entorno de desarrollo local, sin depender de GPUs dedicadas.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio de la distribucion de bits por tensor (4/6/8 bits y BF16) y su impacto en calidad, comparandolo con el modelo sin cuantizar.
- Aceleracion de inferencia con MTP: la cabeza de prediccion multi-token puede evaluarse para decodificacion especulativa en pipelines de generacion de texto de baja latencia.
- Evaluacion de embeddings N-gram: la tabla de 20.480B parametros permite estudiar el uso de componentes de lookup en modelos MoE y su coste de memoria.
- Despliegue en entornos de investigacion con memoria limitada: al ocupar unos 33 GiB, cabe en estaciones de trabajo Apple de gama alta donde un checkpoint BF16 completo no cabria.
- Fine-tuning o evaluacion comparativa: como artefacto de referencia para medir degradacion de calidad respecto al modelo base en tareas de texto y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 32.797 GiB de pesos; se recomienda al menos 40-48 GB de memoria unificada para dejar margen a cache KV y overhead.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (M2 Ultra, M3 Max/M4 Max con 64 GB o mas). No es compatible de forma nativa con CUDA al estar en formato MLX.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB (RTX 4090); si en configuraciones Apple de 64 GB o superiores.
- Opciones de despliegue: MLX (libreria nativa), oMLX; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ4e-mtp | 56.823B logicos (35.038B LM) | no disponible | MLX safetensors | no disponible | Cuantizacion mixta 4.958 bits/peso, MTP, vision |
| Qwen4-35B-A3B (base) | ~35B LM | no disponible | safetensors | no disponible | Modelo original sin cuantizar; referencia de calidad |
| Alternativas MLX de tamano similar | no disponible | no disponible | MLX | no disponible | No se dispone de datos verificables |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas; los datos de benchmarks del modelo base no estan publicados en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion mixta a 4.958 bits/peso puede introducir degradacion de calidad respecto al modelo base, especialmente en tareas de razonamiento complejo y matematicas; no se han publicado evaluaciones que lo cuantifiquen.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; hay que verificar la licencia del modelo Qwen4-35B-A3B original antes de desplegarlo en produccion.
- El checkpoint esta en formato MLX y no es directamente portable a CUDA, vLLM o llama.cpp sin conversion adicional.
- Riesgo de alucinacion inherente al modelo base, sin datos especificos sobre su magnitud.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano.
- El repositorio registra 0 descargas y 0 likes, y fue creado el 2026-12-11; es un artefacto reciente y sin validacion comunitaria.
- La tabla de embeddings N-gram (20.480B parametros) consume 11.921 GiB y su funcion exacta no esta documentada, lo que complica la evaluacion de su impacto en el rendimiento.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Swift-Qwen4-35B-A3B-oQ4e-mtp
- oQ (herramienta de cuantizacion): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible
