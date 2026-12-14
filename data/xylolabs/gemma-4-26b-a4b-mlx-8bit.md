# Xylolabs/gemma-4-26B-A4B-MLX-8bit

## Resumen

Xylolabs/gemma-4-26B-A4B-MLX-8bit es una conversion a formato MLX con cuantizacion de 8 bits del modelo google/gemma-4-26B-A4B, publicada por Xylolabs. El objetivo es permitir la ejecucion de Gemma 4 en hardware Apple Silicon mediante la libreria `mlx-lm`, manteniendo una fidelidad numerica alta respecto a los pesos originales en BF16. El repositorio ocupa 26,8 GB y esta pensado para equipos con memoria unificada de 48 GB o superior.

La nomenclatura A4B sugiere una arquitectura de mezcla de expertos con parametros activos reducidos, aunque la model card no detalla la arquitectura interna ni el numero exacto de parametros totales y activos. El modelo base es de Google, mientras que esta version es una conversion de pesos y cuantizacion realizada por Xylolabs, sin reentrenamiento.

La relevancia actual radica en la disponibilidad de pesos cuantizados de alta fidelidad para Mac: la model card reporta una divergencia KL media de 0,004689 en WikiText-2 y un 97,373% de acuerdo top-1 con los pesos BF16, lo que sitúa esta cuantizacion muy cerca del modelo original. La torre de vision se ha omitido, por lo que el modelo es exclusivamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 (detalle interno no disponible); nomenclatura A4B sugiere MoE con parametros activos reducidos, no confirmado en la model card |
| Parametros totales | no disponible (el ID indica 26B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: es una conversion de los pesos de google/gemma-4-26B-A4B al formato MLX y su cuantizacion a 8 bits. La model card no aporta detalles sobre la arquitectura interna del modelo base (numero de capas, dimension del modelo, configuracion de atencion o de mezcla de expertos), ni sobre el dataset de entrenamiento, el numero de tokens vistos o las fases de alineacion (RLHF/DPO). Toda esa informacion debe consultarse en la model card del modelo base de Google.

La innovacion tecnica de esta publicacion es la cuantizacion: se aplica un esquema de 8 bits sobre los pesos en BF16 y se valida la perdida de fidelidad con metricas de divergencia KL y acuerdo top-1 frente al original. La torre de vision del modelo base se ha eliminado deliberadamente, de modo que el resultado es un modelo solo de texto optimizado para inferencia en Apple Silicon mediante `mlx-lm`.

## Capacidades

- Generacion de texto en modo chat y completado, segun la pipeline declarada (`text-generation`).
- Razonamiento y conversacion multi-turno, heredados del modelo base Gemma 4.
- Capacidades multilingues: no detalladas en la model card; dependen del modelo base.
- Sin soporte de vision: la torre de vision fue omitida en esta conversion.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Modo de razonamiento extendido (thinking): no documentado en la model card.
- Inferencia local en Apple Silicon mediante `mlx-lm` version 0.32.2.

## Casos de uso

- Asistente de texto local en Mac: con 26,8 GB de pesos y contexto de 32K, el modelo puede gestionar conversaciones largas y documentos extensos directamente en un Mac Studio con 48 GB o mas de memoria unificada, sin depender de la nube.
- Procesamiento de documentacion tecnica: la ventana de 32K permite resumir, extraer y reescribir manuales o especificaciones de varias decenas de paginas en una sola pasada.
- Generacion y revision de texto en flujos editoriales: la alta fidelidad respecto a BF16 (97,373% de acuerdo top-1 en WikiText-2) reduce el riesgo de degradacion en tareas de redaccion y estilo frente a cuantizaciones mas agresivas.
- Prototipado de aplicaciones de IA en local: desarrolladores que trabajan en macOS pueden validar prompts, plantillas de chat y flujos conversacionales con `mlx_lm.generate` antes de desplegar en infraestructura mayor.
- Analisis de corpus privados: al ejecutarse en hardware local, permite procesar datos sensibles sin enviarlos a servicios externos, siempre que se cumplan los requisitos de memoria.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de 8 bits frente a 4 bits (14,5 GB) sobre el mismo modelo base en tareas propias.
- Base para ajuste fino ligero en Mac: al estar en formato MLX, puede servir como punto de partida para experimentos de LoRA sobre Apple Silicon, aunque la model card no lo documenta.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente a los pesos Transformers en BF16, no benchmarks de tareas estandar:

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 26,811 GB | 14,468 GB |
| WikiText-2 KL | 0,004689 | 0,030878 |
| WikiText-2 top-1 | 97,373% | 92,902% |
| Raw chat KL | 0,004118 | 0,026823 |
| Raw chat top-1 | 97,098% | 92,961% |
| Held-out KL | 0,003810 | 0,031417 |
| Held-out top-1 | 97,255% | 91,686% |
| Answer check | 6/7 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 26,8 GB solo para los pesos; se necesita margen adicional para el contexto de 32K y el estado de inferencia.
- Configuracion minima recomendada por el autor: Mac Studio M5 Max de 40 nucleos de GPU con 48 GB de memoria unificada.
- Configuraciones validadas en la model card: Mac Studio M5 Max (48, 64 y 128 GB), Mac Studio M5 Ultra (96, 256 y 512 GB).
- Para equipos de 36 GB de memoria unificada, el autor recomienda la variante de 4 bits (14,5 GB) del mismo repositorio.
- GPU NVIDIA: no aplicable; esta version usa MLX, exclusivo de Apple Silicon. Para CUDA habria que usar los pesos originales de google/gemma-4-26B-A4B.
- Despliegue: `mlx-lm` version 0.32.2 mediante `mlx_lm.generate`. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-MLX-8bit | no disponible (ID indica 26B) | 32K | MLX safetensors 8 bits | Apache 2.0 | Hugging Face, 221 descargas |
| Xylolabs/gemma-4-26B-A4B-MLX-4bit | no disponible | 32K | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B | no disponible (ID indica 26B) | no disponible | BF16 Transformers | Apache 2.0 (segun este repo) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye datos de rendimiento en tareas que permitan contrastar con modelos de otras familias.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de vision fue eliminada, por lo que no admite entradas de imagen.
- Exclusivo de Apple Silicon: los pesos estan en formato MLX y requieren `mlx-lm`; no son utilizables directamente en CUDA, ROCm ni CPU convencional.
- Requisito de memoria elevado: 26,8 GB de pesos mas el espacio para contexto hacen inviable su ejecucion en Mac con menos de 48 GB de memoria unificada.
- Perdida de fidelidad por cuantizacion: aunque baja (KL de 0,004689 en WikiText-2), existe desviacion respecto a BF16 y puede acumularse en generaciones largas.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano ni en otros idiomas sin evaluacion propia.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de veracidad en esta conversion.
- Sesgos: no documentados en la model card; deben evaluarse a partir de la documentacion del modelo base de Google.
- Soporte de tool calling, agentes y modo thinking no confirmado en esta publicacion; verificar en la model card del modelo base.
- Licencia Apache 2.0 declarada en este repositorio; conviene verificar los terminos del modelo base de Google antes de uso comercial.
- Recuento de parametros no verificado: el tamano real del modelo no debe inferirse del ID ni del tamano del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio de Xylolabs referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
