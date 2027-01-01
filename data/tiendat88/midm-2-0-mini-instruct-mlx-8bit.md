# Tiendat88/Midm-2.0-Mini-Instruct-mlx-8bit

## Resumen

Midm-2.0-Mini-Instruct-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo K-intelligence/Midm-2.0-Mini-Instruct, creada por el usuario comunitario Tiendat88. Su proposito es ejecutar el modelo base en ordenadores Mac con chips Apple Silicon mediante la libreria mlx-lm, reduciendo el almacenamiento de 4,61 GB a 2,45 GB. No es una publicacion oficial de los autores originales del modelo.

El modelo resuelve el problema de desplegar un modelo conversacional de habla inglesa y coreana con requisitos de memoria reducidos en hardware Apple, sin salir del ecosistema MLX. La cuantizacion mantiene una perplejidad practicamente identica a la del original (12,85 frente a 12,84, medida sobre 13.286 tokens de texto coreano) y una tasa de coincidencia top-1 del 97,8%, lo que indica una perdida minima respecto a los pesos originales.

Es relevante ahora porque permite ejecutar inferencia local en Mac con mlx-lm de forma sencilla (`mlx_lm.chat`), con una licencia MIT heredada del modelo base. La ficha del repositorio no documenta la arquitectura, el numero de parametros ni la longitud de contexto del modelo original, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo indica `llama` en los tags y estructura de pesos safetensors) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 6-bit publicada por el mismo autor |
| Idiomas soportados | ingles (en) y coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 2,4 GB (la model card cita 2,45 GB para el 8-bit) |
| Modelo base | K-intelligence/Midm-2.0-Mini-Instruct |
| Relacion con el modelo base | cuantizado (base_model_relation: quantized) |
| Tipo de modelo | instruct / chat (pipeline: text-generation) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se documenta el numero de capas, la atencion, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Los tags del repositorio incluyen `llama`, lo que sugiere una arquitectura de tipo transformer llama, pero no hay confirmacion en la documentacion proporcionada.

La unica informacion tecnica disponible sobre el proceso de conversion es la cuantizacion post-entrenamiento a 8 bits mediante MLX. La evaluacion de fidelidad se realizo sobre 13.286 tokens de texto coreano (pasajes de Ko-StrategyQA): la perplejidad pasa de 12,84 en el original a 12,85 en la version 8-bit, la divergencia KL es de 0,0018 y la coincidencia top-1 del token predicho es del 97,8%. La variante 6-bit del mismo autor reduce el tamano a 1,87 GB con perplejidad 12,98, KL 0,0108 y coincidencia del 94,5%. Estos numeros miden la deriva frente al original y no la calidad de las respuestas; no se ha medido la deriva en idiomas distintos del coreano.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Instrucciones y chat multi-turno mediante plantilla de chat aplicada con `tokenizer.apply_chat_template`.
- Ejecucion local en Apple Silicon con la libreria mlx-lm.
- Inferencia con pesos cuantizados a 8 bits que reproducen el comportamiento del original con un 97,8% de coincidencia top-1 en coreano.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a los idiomas declarados (en y ko).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Chat local en Mac con Apple Silicon: el modelo puede invocarse con `mlx_lm.chat` o desde Python con `mlx_lm.load`, sin GPU dedicada ni servicios en la nube, al ocupar solo 2,45 GB.
- Asistentes conversacionales en coreano o ingles: las pruebas de fidelidad se hicieron sobre texto coreano y muestran una derivacion minima (97,8% de coincidencia top-1), por lo que es adecuado para tareas en esos idiomas.
- Prototipado rapido de aplicaciones de texto generativo en portatiles Mac: la carga del modelo y la generacion son directas con dos lineas de Python, utiles para pruebas de integracion y mvps.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas de perplejidad, KL y coincidencia para 8 y 6 bits, lo que permite comparar el compromiso entre tamano y deriva antes de elegir una version.
- Procesamiento de preguntas y respuestas documentales en coreano: los datos de evaluacion se basan en pasajes de Ko-StrategyQA, aunque la card advierte que no se han medido otros idiomas.
- Entornos con restricciones de memoria: en un Mac con memoria unificada limitada, la version de 2,45 GB libera espacio frente a los 4,61 GB del original.
- Pruebas academicas o de investigacion con licencia permisiva: la licencia MIT permite uso comercial y modificaciones, aunque conviene revisar la model card del modelo base para detalles adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la derivacion respecto al original:

| Metrica (13.286 tokens coreanos) | Original | MLX 8-bit | MLX 6-bit |
|---|---|---|---|
| Tamano | 4,61 GB | 2,45 GB | 1,87 GB |
| Perplejidad (menor es mejor) | 12,84 | 12,85 | 12,98 |
| Divergencia KL | – | 0,0018 | 0,0108 |
| Coincidencia top-1 | – | 97,8% | 94,5% |

La card aclara que estas cifras indican la deriva frente al original y no la calidad de las respuestas, y que no se han medido para idiomas distintos del coreano.

## Requisitos de hardware

- VRAM / memoria unificada estimada: no disponible de forma oficial; el repositorio ocupa 2,4 GB y la card indica 2,45 GB para los pesos en 8-bit, a los que habria que sumar el overhead de activaciones y contexto segun la longitud de secuencia (no documentada).
- Hardware recomendado: ordenadores Mac con Apple Silicon (requisito de la libreria MLX); no se documenta compatibilidad con CUDA.
- Compatibilidad con GPU consumer: si, en Apple Silicon; no aplica a GPUs NVIDIA/AMD segun la documentacion.
- Opciones de despliegue: mlx-lm (`mlx_lm.chat` y `mlx_lm.generate`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Idioma principal | Notas |
|---|---|---|---|---|---|
| Tiendat88/Midm-2.0-Mini-Instruct-mlx-8bit | 2,45 GB | MLX 8-bit | MIT | en, ko | Perplejidad 12,85, top-1 97,8% frente al original |
| Tiendat88/Midm-2.0-Mini-Instruct-mlx-6bit | 1,87 GB | MLX 6-bit | MIT | en, ko | Perplejidad 12,98, top-1 94,5% frente al original |
| K-intelligence/Midm-2.0-Mini-Instruct | 4,61 GB | safetensors | MIT | en, ko | Modelo original, sin cuantizar |

No se dispone de informacion sobre otros modelos de la misma categoria con datos comparables de arquitectura, contexto o benchmarks estandar.

## Limitaciones y advertencias

- La cuantizacion no es oficial: la card indica explicitamente que es una conversion comunitaria y no esta afiliada a los autores originales.
- Las metricas de calidad solo se han medido en coreano; no hay evaluacion de la deriva en ingles ni en otros idiomas.
- La model card no documenta arquitectura, numero de parametros ni longitud de contexto, lo que dificulta planificar el uso en produccion.
- No se documentan datos sobre sesgos, alucinaciones o comportamiento en tareas largas.
- La licencia MIT se hereda del modelo base; conviene consultar la ficha de K-intelligence/Midm-2.0-Mini-Instruct para condiciones de uso, limitaciones y citacion.
- Requiere Apple Silicon: no hay soporte documentado para GPU CUDA ni para otros backends de inferencia.
- El uso de la plantilla de chat es obligatorio para obtener respuestas coherentes en modelo instruct.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/Midm-2.0-Mini-Instruct-mlx-8bit
- Modelo base: https://huggingface.co/K-intelligence/Midm-2.0-Mini-Instruct
- Variante 6-bit del mismo autor: https://huggingface.co/Tiendat88/Midm-2.0-Mini-Instruct-mlx-6bit
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
