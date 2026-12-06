# scottlowry/Qwen3.5-122B-A10B-oQ6e-mtp

## Resumen

Qwen3.5-122B-A10B-oQ6e-mtp es una cuantizacion mixta de precision del modelo base Qwen/Qwen3.5-122B-A10B, publicada por el usuario scottlowry. Se trata de un checkpoint de 125.086.497.008 parametros totales (122.112B corresponden al modelo de lenguaje, 0.451B a la torre de vision y 2.524B a la cabeza MTP) empaquetado en formato MLX, es decir, orientado a la inferencia en hardware Apple Silicon. La cuantizacion se ha realizado con la herramienta oQ de oMLX (version v0.7.4.dev1), que aplica precision mixta por capas en lugar de un esquema uniforme.

El modelo base pertenece a la familia Qwen3.5 en su variante MoE con 122B de parametros totales y 10B activos por token (el sufijo A10B lo indica). La cuantizacion resultante tiene un promedio efectivo de 6.637 bits por peso, con la mayor parte de las matrices en affine 6-bit con grupo de 64 (94.639% de los pesos logicos), un pequeno porcentaje en 8-bit y un residuo en BF16. El checkpoint ocupa 96.647 GiB en almacenamiento, lo que lo hace viable en equipos con memoria unificada de 128 GB o superior.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE de gran tamano en Macs de gama alta mediante MLX, con una perdida de precision controlada y con soporte de decodificacion especulativa a traves de la cabeza MTP incluida. Es una ficha de interes para desarrolladores que trabajan en entornos Apple y quieren evaluar modelos grandes sin depender de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con torre de vision y cabeza MTP |
| Parametros totales | 125.086.497.008 (122.112B lenguaje + 0.451B vision + 2.524B MTP) |
| Parametros activos | 10B (segun el sufijo A10B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 6-bit grupo 64, affine 8-bit grupo 64, affine 8-bit grupo 128, BF16; promedio 6.637 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |
| Tamano del repo | 103.8 GB (96.647 GiB de pesos) |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3.5-122B-A10B |
| Descargas | 83 |
| Fecha de creacion | 2026-10-12 |
| Ultima actualizacion | 2026-11-11 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen3.5, con 122B de parametros en el modelo de lenguaje y 10B activos por token. La ficha del checkpoint cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se ha proporcionado. Lo que si se puede afirmar es que el checkpoint incluye una torre de vision de 0.451B de parametros, lo que confirma capacidades multimodales de entrada de imagen, y una cabeza MTP (multi-token prediction) de 2.524B que habilita decodificacion especulativa.

La innovacion tecnica de esta publicacion es la cuantizacion mixta de oQ: en lugar de aplicar un unico esquema de bits a todas las matrices, asigna precision de forma selectiva. El 94.639% de los pesos logicos (118.380B) queda en affine 6-bit con grupo de 64, con un coste de 6.50 bits/peso efectivos; un 4.583% (5.733B) sube a affine 8-bit grupo 64 (8.50 bits/peso); un 0.370% (0.462B) usa affine 8-bit grupo 128 (8.25 bits/peso); y un 0.408% (0.511B) se mantiene en BF16 (16 bits/peso). El resultado global es de 6.637 bits/peso, un equilibrio entre compresion y fidelidad numerica. La cabeza MTP se conserva en el checkpoint para permitir decodificacion especulativa en MLX, lo que reduce la latencia de generacion al proponer varios tokens por paso.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Qwen3.5 MoE.
- Procesamiento de imagenes gracias a la torre de vision de 0.451B de parametros incluida en el checkpoint.
- Decodificacion especulativa mediante la cabeza MTP de 2.524B, que acelera la generacion en MLX.
- Capacidades de codigo y matematicas propias de la familia Qwen3.5 (no verificadas en esta ficha por falta de benchmarks).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el checkpoint esta en formato MLX y ocupa 96.647 GiB, por lo que se puede cargar en un Mac Studio o MacBook Pro con 128 GB de memoria unificada y ejecutar el modelo sin GPU dedicada.
- Asistente de codigo en el escritorio: con 10B de parametros activos por token, el coste computacional por token es contenido, lo que permite usar el modelo como asistente de programacion integrado en el IDE en un equipo local.
- Procesamiento de documentos con imagenes: la torre de vision permite pasar capturas, diagramas o paginas escaneadas junto con texto para tareas de extraccion y resumen, todo en local sin enviar datos a la nube.
- Generacion acelerada por decodificacion especulativa: la cabeza MTP incluida permite reducir la latencia en tareas de generacion larga, adecuada para resumen de documentos extensos o generacion de informes.
- Prototipado de agentes con contexto largo: el modelo base MoE de 122B esta pensado para ventanas de contexto amplias (longitud exacta no disponible), lo que encaja en pipelines de agentes que acumulan historial y resultados de herramientas.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion mixta documentada bit a bit, sirve para medir la degradacion de calidad frente al modelo base en BF16 en tareas de razonamiento y codigo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con MLX, los datos no salen del equipo, lo que resulta util en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del checkpoint cuantizado solo documenta la distribucion de bits y el almacenamiento, no metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 96.647 GiB para los pesos en el esquema de cuantizacion mixta; se recomienda un minimo de 128 GB de memoria unificada para dejar margen a la cache KV y a las activaciones.
- Hardware objetivo: Apple Silicon con MLX (series M2 Ultra, M3 Ultra y M4 Max con 128 GB o mas). El formato safetensors MLX no es directamente compatible con CUDA sin conversion.
- Cabe en GPU de consumo: no en el sentido habitual; 96.647 GiB excede la VRAM de una RTX 4090 (24 GB) o de varias en configuracion estandar. Solo es viable en equipos con memoria unificada grande o en configuraciones multi-GPU con conversion de formato.
- Opciones de despliegue: MLX y mlx-lm son las vias nativas; para otros entornos habria que convertir los pesos a GGUF u otro formato, lo que no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles. La presencia de la cabeza MTP sugiere mejoras de latencia por decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-oQ6e-mtp (este) | 125.086B | 10B | no disponible | 6.637 bits/peso promedio | no disponible | safetensors MLX |
| Qwen/Qwen3.5-122B-A10B (base) | 122B lenguaje | 10B | no disponible | BF16 | no disponible | safetensors |
| Otras cuantizaciones del mismo base | 122B lenguaje | 10B | no disponible | variable (GGUF, AWQ, etc.) | segun autor | GGUF, safetensors |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparacion se limita a parametros, formato y esquema de cuantizacion.

## Limitaciones y advertencias

- La cuantizacion a 6.637 bits/peso promedio introduce degradacion numerica respecto al modelo base en BF16; el impacto exacto en calidad no esta medido en la informacion disponible.
- La licencia no esta indicada en la ficha del checkpoint; antes de un uso comercial hay que verificar la licencia del modelo base Qwen/Qwen3.5-122B-A10B, que tampoco se detalla aqui.
- El formato MLX limita el despliegue a ecosistema Apple; no es portable directamente a vLLM, TGI o llama.cpp sin conversion.
- El checkpoint se actualizo el 2026-11-11 con oMLX v0.7.4.dev1; versiones anteriores pueden tener pesos distintos, por lo que conviene descargar la revision actual.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran tamano; no se aportan evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue sin datos del modelo base.
- Con 96.647 GiB de pesos, el margen de memoria en equipos de 128 GB es ajustado; la cache KV para contextos largos puede agotar la memoria disponible.
- Es un checkpoint comunitario con 83 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Qwen3.5-122B-A10B-oQ6e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
