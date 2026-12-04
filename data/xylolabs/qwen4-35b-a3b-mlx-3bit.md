# Xylolabs/Qwen4-35B-A3B-MLX-3bit

## Resumen

Qwen4-35B-A3B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el colectivo Xylolabs. El modelo base es una arquitectura Mixture-of-Experts (MoE) de la familia Qwen4, con 55.518.000.128 parametros totales segun los pesos en safetensors y un nombre que indica 35B de parametros y 3B activos por token (la discrepancia entre el nombre y el recuento real de safetensors es habitual en checkpoints MoE, donde se almacenan todos los expertos). Esta version comprime el modelo a 27,76 GB para hacerlo ejecutable en Apple Silicon mediante la libreria MLX.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en equipos de consumo con memoria unificada, algo inviable con los pesos en BF16. La receta de cuantizacion combina un esquema OBS (Optimal Brain Surgeon) de dos pasadas con matriz hessiana para las puertas y proyecciones up de los expertos, mantiene el `down_proj` del `switch_mlp` en 4 bits y deja las capas densas (incluido `lm_head`) en 8 bits, con un "control shield" en BF16 para preservar la precision de referencia.

El resultado es una perdida de fidelidad medible pero contenida: frente al 8-bit de MLX (KL 0,025963 en WikiText-2), esta version 3-bit alcanza KL 0,123999 con un 86,56% de acuerdo top-1, muy por encima de otras cuantizaciones de 3 bits de la comunidad. Es un artefacto orientado a inferencia local en macOS, no a entrenamiento ni a despliegue en servidores CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia Qwen4, tipo `qwen4_moe` |
| Parametros totales | 55.518.000.128 (segun safetensors); nombre comercial 35B |
| Parametros activos | 3B (segun el nombre A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | Hasta 64K en hardware de 64 GB de memoria unificada; 32K en 48 GB; 8K en 36 GB |
| Tipos de cuantizacion | 3 bits (OBS 2 pasadas en gate/up, 4 bits en `switch_mlp.down_proj`, 8 bits en capas densas y `lm_head`); tambien existe una variante 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos, identificado en los tags como `qwen4_moe`. La cuantizacion de Xylolabs no reentrena el modelo: aplica una receta de compresion post-entrenamiento sobre el checkpoint BF16 original (revision `849378c8db0d4537b7c6731738147378729d8920`). La tecnica destacable es el uso de OBS (Optimal Brain Surgeon) con informacion de segunda orden (matriz hessiana) en dos pasadas para las proyecciones gate y up de los expertos, lo que permite compensar el error de cuantizacion redistribuyendo pesos en lugar de redondear de forma independiente (RTN). El `down_proj` de cada experto se mantiene en 4 bits y las capas densas, incluida la cabeza de salida `lm_head`, se dejan en 8 bits, tambien con OBS en el caso de `lm_head`.

El checkpoint incluye un "BF16 control shield", es decir, ciertas capas o tensores se conservan en BF16 para limitar la degradacion acumulada. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Tampoco se detalla si el modelo base incorpora innovaciones como decodificacion especulativa o atencion lineal; la model card solo describe el proceso de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y el tag `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, no documentadas de forma explicita en la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local en Apple Silicon mediante MLX, con plantilla de chat incluida (`chat_template.jinja`) y `trust_remote_code=False`.

## Casos de uso

- Inferencia local en MacBook Pro o Mac mini con 36 GB de memoria unificada: el modelo cabe con contexto de 8K, lo que permite prototipar asistentes conversacionales sin conexion a la nube.
- Desarrollo y pruebas de aplicaciones LLM en macOS: al requerir solo `mlx` y `mlx-lm`, se puede integrar en entornos de desarrollo locales para validar prompts, plantillas de chat y flujos de generacion antes de desplegar en infraestructura mayor.
- Generacion de texto asistida en equipos de 48 GB: con 32K de contexto se pueden procesar documentos largos, resumir informes o mantener conversaciones con historial extenso en local.
- Analisis de documentos extensos en Mac Studio de 64 GB: los 64K de contexto permiten ingerir contratos, articulos o bases de codigo de tamano medio en una sola pasada.
- Prototipado de agentes y asistentes con privacidad de datos: al ejecutarse en local, los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint incluye metricas de KL y acuerdo top-1 frente a BF16, util para investigadores que estudien el impacto de OBS frente a RTN en modelos MoE.
- Fine-tuning ligero o adaptacion con LoRA sobre MLX: aunque no esta documentado, el formato MLX y la licencia Apache 2.0 permiten experimentar con adaptadores sobre la version cuantizada, con las limitaciones propias de un modelo de 3 bits.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16 GGUF, sobre 80 fragmentos de WikiText-2 y 40 fragmentos held-out con contexto de 512 tokens.

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, control BF16) | 59,35 GB | 0,025963 | 93,30% | 0,027813 | 93,79% |
| **MLX 3-bit (esta ficha)** | **27,76 GB** | **0,123999** | **86,56%** | **0,180726** | **86,39%** |
| Misma receta RTN (pre-OBS) | 27,76 GB | 0,173184 | 83,69% | 0,228518 | 83,79% |
| unsloth MLX-4bit | 34,90 GB | 0,055541 | 90,53% | 0,073415 | 90,74% |
| mlx-community 3bit | 25,22 GB | 0,960303 | 60,60% | 1,111659 | 62,40% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 27,76 GB de pesos; con overhead de ejecucion se recomienda al menos 36 GB de memoria unificada para contexto de 8K.
- MacBook Pro o Mac mini con 36 GB: cabe con contexto de 8K.
- MacBook Pro o Mac mini con 48 GB: cabe con contexto de 32K.
- MacBook Pro o Mac Studio con 64 GB: cabe con contexto de 64K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. Para CUDA habria que usar el modelo base o una cuantizacion GGUF/AWQ equivalente.
- Despliegue: `mlx-lm` (version con soporte `qwen4_exp`, PR #2140 o posterior) y `mlx >= 0.32.5`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | KL WikiText-2 | Licencia | Plataforma |
|---|---|---:|---:|---:|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-3bit | 55,5B totales / 3B activos | 64K (64 GB) | 27,76 GB | 0,123999 | Apache 2.0 | MLX (Apple Silicon) |
| unsloth MLX-4bit (mismo base) | 55,5B totales / 3B activos | no disponible | 34,90 GB | 0,055541 | Apache 2.0 | MLX |
| mlx-community 3bit (mismo base) | 55,5B totales / 3B activos | no disponible | 25,22 GB | 0,960303 | Apache 2.0 | MLX |
| MLX 8-bit (mismo autor) | 55,5B totales / 3B activos | no disponible | 59,35 GB | 0,025963 | Apache 2.0 | MLX |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: KL de 0,123999 frente a 0,025963 del 8-bit, con un 86,56% de acuerdo top-1. No es equivalente al modelo en BF16.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la perdida de fidelidad de la cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan del modelo base Qwen4-35B-A3B.
- Limitaciones de idioma: el listado de idiomas soportados no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, que puede imponer condiciones adicionales.
- Dependencia de versiones concretas: requiere `mlx >= 0.32.5` y una version de `mlx-lm` con soporte `qwen4_exp` (PR #2140 o posterior); versiones anteriores pueden fallar al cargar el modelo.
- Exclusivo de Apple Silicon: no es desplegable en CUDA ni en CPU convencional sin conversion previa.
- Contexto limitado por memoria: 8K en 36 GB, 32K en 48 GB y 64K en 64 GB; superar estos limites provoca errores de memoria.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validacion de la comunidad ni reportes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la receta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de soporte `qwen4_exp` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
