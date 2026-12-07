# omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35B parametros totales y 3B activos por token. Esta ficha describe la build cuantizada en formato MLX publicada por omko-ai, optimizada para ejecutarse en Macs con Apple silicon y 36 GB o mas de memoria unificada, dentro del runtime oMLX 0.8.5 o superior. La build ocupa 30,9 GB en disco y esta pensada para inferencia local en hardware de consumo de gama alta (M-series Pro, Max y Ultra).

El modelo base acepta entrada de texto e imagen (pipeline image-text-to-text) y esta orientado a generacion de texto, razonamiento, codigo, matematicas y uso de herramientas. La build de omko-ai emplea cuantizacion de 3 bits con tecnicas de compresion (etiquetada como oQ3e-mtp en la model card) y decodificacion especulativa MTP (multi-token prediction) activada por defecto, lo que mejora el throughput en comparacion con builds equivalentes.

La relevancia de esta build radica en que permite ejecutar un modelo MoE de 35B parametros en un Mac mini con 48 GB de memoria unificada a unos 89 tokens por segundo, con una divergencia respecto al modelo original BF16 (mean KLD de 0,080) inferior a la de otras builds publicas comparables, segun las mediciones del autor sobre 854.335 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B por token (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (oQ3e-mtp), formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Omko Open Model License (OOML) v1.0; modelo base con su propia licencia |
| Formato de pesos | safetensors (MLX), 30,9 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B mientras se dispone de la capacidad representacional de un modelo mucho mayor. La build de omko-ai no reentrena el modelo: aplica cuantizacion de 3 bits sobre los pesos originales en BF16 y los empaqueta en formato MLX para su ejecucion en Apple silicon. La model card menciona decodificacion especulativa mediante MTP (multi-token prediction), que se activa automaticamente para esta build y acelera la generacion al proponer varios tokens candidatos por paso.

El autor reporta mediciones de fidelidad respecto al modelo original BF16 sobre 854.335 tokens generados a partir de 600 prompts de chat, codigo, uso de herramientas, matematicas y multilingue. La build obtiene un mean KLD de 0,080 y una coincidencia de token superior del 91,9%, frente a 0,181/87,8% de mlx-community oQ3e-mtp, 0,294/83,3% de mlx-community 4bit y 0,352/81,3% de Chungulus MXFP4. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Entrada de imagen ademas de texto (pipeline image-text-to-text): permite adjuntar una imagen y formular preguntas sobre ella.
- Razonamiento matematico y resolucion de problemas, segun los conjuntos de prompts usados en la evaluacion (math).
- Generacion y asistencia de codigo, incluyendo escenarios de uso de herramientas (tool-use) segun la evaluacion del autor.
- Soporte multilingue, al menos en la evaluacion del autor sobre datasets multilingues; la lista concreta de idiomas no esta disponible.
- Decodificacion especulativa MTP activada por defecto para acelerar la generacion.
- Compatibilidad con API compatible con OpenAI a traves de omlx-cli serve.
- Modo de ahorro de memoria mediante SSD N-gram Offload, que reduce la memoria residente a unos 23 GB.

## Casos de uso

- Asistente de desarrollo en local: el modelo puede generar y explicar codigo en un Mac de sobremesa o portatil de gama alta sin enviar datos a la nube, aprovechando sus 3B parametros activos para mantener latencias bajas (89 tok/s medidos en M5 Pro).
- Analisis de capturas y diagramas: al aceptar entrada de imagen, permite adjuntar una captura de pantalla, un diagrama de arquitectura o una foto de una pizarra y pedir explicaciones o extraer texto, todo en local.
- Automatizacion de tareas con tool calling: la evaluacion del autor incluye prompts de tool-use, lo que sugiere capacidad para invocar funciones y encadenar pasos en agentes locales.
- Prototipado de agentes multi-paso: con la API compatible con OpenAI de oMLX se puede integrar en frameworks de agentes existentes sin adaptadores adicionales.
- Procesamiento de documentos y resumenes: el contexto disponible (no especificado) y el soporte de imagen permiten resumir documentos escaneados o mixtos texto-imagen.
- Educacion y tutoria tecnica: resolucion de problemas de matematicas y explicaciones paso a paso en local, con la ventaja de privacidad al no requerir conexion.
- Investigacion sobre cuantizacion: la build incluye metricas de fidelidad (KLD, same top token) que la hacen util como referencia para estudiar el impacto de la cuantizacion de 3 bits en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente reporta metricas de fidelidad de la cuantizacion y throughput:

| Build | Tamano (GB) | Mean KLD | Same top token | Tokens/s (M5 Pro 48 GB, oMLX) |
|---|---|---|---|---|
| tc3oliver oQ4h-hc8-ple2-mtp | 30,06 | 0,100 | 91,3% | no disponible |
| Omko MLX 36GB (esta build) | 30,86 | 0,080 | 91,9% | 89 |
| mlx-community oQ3e-mtp | 30,86 | 0,181 | 87,8% | 95,1 |
| Chungulus MXFP4 | 32,12 | 0,352 | 81,3% | no disponible |
| mlx-community 4bit | 32,15 | 0,294 | 83,3% | no disponible |

Las metricas KLD y same top token se midieron sobre 854.335 tokens generados por el modelo original a partir de 600 prompts, comparando las probabilidades del siguiente token sobre los 1.024 tokens mas probables del original.

## Requisitos de hardware

- Memoria: Mac con Apple silicon y 36 GB o mas de memoria unificada. Con SSD N-gram Offload activado, oMLX mantiene unos 23 GB en memoria.
- Almacenamiento: 30,9 GB para los pesos en disco.
- GPU: no aplica GPU dedicada; se ejecuta sobre la GPU integrada de los chips Apple M-series (M5 Pro medido). No cabe en GPUs de consumo tipo RTX 4090 mediante este formato MLX.
- Sistema operativo: macOS 15 o superior; probado en macOS 27.0.
- Runtime: oMLX 0.8.5 o superior. Tambien existe una build GGUF del mismo autor para llama.cpp en GPUs, CPUs y Macs desde 12,95 GB.
- Throughput medido: 89 tokens/s en Mac mini con Apple M5 Pro (48 GB) en oMLX; la build mlx-community oQ3e-mtp alcanza 95,1 tokens/s en el mismo equipo.
- Despliegue: aplicacion oMLX o servidor compatible con OpenAI mediante `omlx-cli serve --port 8000`.
- Parametros de muestreo recomendados: temperature 1.0, top-p 0.95, top-k 20, min-p 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Omko MLX 36GB (esta build) | 56,8B totales, 3B activos | no disponible | OOML v1.0 | Hugging Face | Mean KLD 0,080; 89 tok/s en M5 Pro |
| mlx-community oQ3e-mtp | mismo modelo base | no disponible | segun build | Hugging Face | Mean KLD 0,181; 95,1 tok/s |
| mlx-community 4bit | mismo modelo base | no disponible | segun build | Hugging Face | Mean KLD 0,294; 32,15 GB |
| Chungulus MXFP4 | mismo modelo base | no disponible | segun build | Hugging Face | Mean KLD 0,352; requiere parche de loader |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B-A3B | no disponible | licencia del modelo base | Hugging Face | Referencia de fidelidad; texto e imagen |

Las alternativas comparadas son builds del mismo modelo base, no modelos distintos. No se dispone de datos para comparar con otras familias de modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce divergencia respecto al modelo original: mean KLD de 0,080 y coincidencia de token superior del 91,9%, lo que implica que aproximadamente un 8% de las predicciones del siguiente token difieren del BF16.
- La licencia OOML v1.0 es una licencia propia del autor de la build; es necesario revisar LICENSE y NOTICE antes de cualquier uso comercial. El modelo base tiene su propia licencia, que tambien aplica.
- Requiere hardware Apple silicon con al menos 36 GB de memoria unificada; no es portable a GPUs NVIDIA o AMD en este formato.
- Depende de oMLX 0.8.5 o superior y de macOS 15 o superior; no funciona en versiones anteriores ni en otros runtimes MLX sin verificar compatibilidad.
- El modo de ahorro de memoria (SSD N-gram Offload) debe activarse manualmente; sin el, el consumo de memoria es mayor y puede no caber en equipos de 36 GB.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base en la documentacion proporcionada.
- El rendimiento medido (89 tok/s) corresponde a un unico equipo (Mac mini M5 Pro, 48 GB) y puede variar en otros chips.
- La build Chungulus MXFP4 de la comparativa requirio un parche de loader, lo que indica que no todas las builds MLX son intercambiables en oMLX estandar.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build para 24 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Build para 48 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
- Instalador de uv: https://docs.astral.sh/uv/
