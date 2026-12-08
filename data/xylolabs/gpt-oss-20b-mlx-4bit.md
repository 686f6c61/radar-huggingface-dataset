# Xylolabs/gpt-oss-20b-MLX-4bit

## Resumen

gpt-oss-20b-MLX-4bit es una cuantizacion a 4 bits del modelo openai/gpt-oss-20b, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple. El modelo original es un transformer de tipo mixture-of-experts (MoE) desarrollado por OpenAI y liberado bajo licencia Apache 2.0, pensado para inferencia local en hardware de consumo. Esta version reduce el peso del repositorio a unos 11,5 GB, lo que permite ejecutar un modelo de 20.900 millones de parametros totales en equipos Apple Silicon con memoria unificada.

La relevancia de esta ficha radica en que combina tres factores poco habituales: pesos abiertos de OpenAI, licencia permisiva para uso comercial y un formato optimizado para Mac. La cuantizacion no es generica: Xylolabs publica metricas de divergencia KL y de acuerdo top-1 frente a los pesos originales, lo que permite evaluar la perdida de calidad de forma cuantitativa antes de desplegar.

El modelo conserva la arquitectura MoE del original (solo una fraccion de parametros se activa por token), lo que explica que un modelo de casi 21.000 millones de parametros pueda ejecutarse en un unico equipo con 128 GB de memoria unificada y una ventana de contexto declarada de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), pesos cuantizados a 4 bits para MLX |
| Parametros totales | 20.914.755.648 (20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la model card) |
| Tipos de cuantizacion | 4 bits (esta version); existe una variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es openai/gpt-oss-20b, un transformer con capas de mezcla de expertos. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de OpenAI, que no se incluye en la informacion disponible. Lo que si se documenta es el esquema de cuantizacion: los expertos del modelo original estaban en formato MXFP4 y el resto de pesos en BF16, y esta version aplica cuantizacion de 4 bits sobre ese conjunto.

La innovacion tecnica destacable de esta publicacion no es la arquitectura, sino el proceso de cuantizacion y su validacion. Xylolabs reporta divergencia KL y acuerdo top-1 frente a los pesos originales sobre tres conjuntos (WikiText-2, Chat y Held-out), y documenta una revision del 2 de diciembre de 2026 en la que los pesos 4 bits se reemplazaron mejorando la KL de WikiText-2 de 0,354894 a 0,114787 y la de Chat de 0,704089 a 0,145192. Es decir, hay trazabilidad del proceso de ajuste de la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y respuesta a preguntas generales, heredado del modelo base.
- Generacion de codigo y tareas de instrucciones, en la medida en que el modelo base las soporte (no se detalla en la model card de esta cuantizacion).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara lista de idiomas.
- Modo thinking: no disponible en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Inferencia local en Mac para desarrollo: un equipo Apple Silicon con 128 GB de memoria unificada puede cargar el modelo con `mlx-lm` y usarlo como asistente de codigo o de redaccion sin enviar datos a la nube. El tamaño de 11,5 GB y la ventana de 32K lo hacen viable en un portatil de gama alta.
- Prototipado de aplicaciones conversacionales: permite construir y probar un chatbot multi-turno en local antes de moverlo a infraestructura de produccion, gracias a que el formato MLX arranca con un unico comando de `mlx_lm.generate`.
- Procesamiento de documentos largos en local: con 32K tokens de contexto se pueden resumir o analizar informes, contratos o transcripciones sin trocear en exceso, en un entorno donde los datos no salen del equipo.
- Evaluacion comparativa de cuantizaciones: las metricas de KL y top-1 publicadas permiten a un equipo decidir entre la variante 4 bits (11,47 GB) y la 8 bits (12,08 GB) en funcion del compromiso entre memoria y fidelidad al modelo original.
- Educacion e investigacion: sirve para estudiar el comportamiento de un MoE cuantizado y medir el impacto real de la cuantizacion sobre la calidad, usando los conjuntos de referencia documentados.
- Generacion de texto por lotes en estaciones de trabajo Apple: para tareas de clasificacion, etiquetado o redaccion asistida en un parque de Macs, sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

Los datos publicados son metricas de fidelidad de la cuantizacion frente a los pesos originales, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Metrica | Xylolabs MLX 4-bit | Xylolabs MLX 8-bit |
|---|---:|---:|
| Tamano | 11,47 GB | 12,08 GB |
| WikiText-2 KL | 0,114787 | 0,069925 |
| WikiText-2 top-1 | 78,07% | 85,127% |
| Chat KL | 0,145192 | 0,103656 |
| Chat top-1 | 77,14% | 89,745% |
| Held-out KL | 0,115458 | 0,074301 |
| Held-out top-1 | 77,76% | 83,039% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 11,5 GB de pesos; con overhead de contexto y cache conviene reservar bastante mas. La model card recomienda equipos Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M). No se documenta soporte para A100, H100 ni RTX 4090 en esta publicacion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se indica compatibilidad con GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (comando `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-4bit | 20,9 mil millones | 32K | MLX safetensors 4 bits | Apache 2.0 | 11,47 GB, top-1 WikiText-2 78,07% |
| Xylolabs/gpt-oss-20b-MLX-8bit | 20,9 mil millones | 32K | MLX safetensors 8 bits | Apache 2.0 | 12,08 GB, top-1 WikiText-2 85,127% |
| openai/gpt-oss-20b (original) | 20,9 mil millones | no disponible en esta ficha | safetensors (MXFP4/BF16) | Apache 2.0 | Referencia de calidad; mayor peso en disco |

No se dispone de datos de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad medible: el acuerdo top-1 cae al 78,07% en WikiText-2 y al 77,14% en Chat, frente al 85,127% y 89,745% de la variante 8 bits. Para tareas sensibles a la precision conviene evaluar la version 8 bits.
- No se documentan sesgos conocidos, riesgos de alucinacion ni evaluaciones de seguridad especificas para esta cuantizacion; habria que remitirse al modelo base.
- La model card no declara idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano sin una evaluacion propia.
- El formato es exclusivo de MLX: no es portable a ecosistemas CUDA sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a los ficheros `LICENSE`, `USAGE_POLICY` y `NOTICE`, que conviene revisar antes de desplegar en produccion.
- El modelo se publico en noviembre de 2026 y se actualizo en diciembre del mismo ano; el historial de revisiones muestra que los pesos han cambiado, por lo que conviene fijar una revision concreta en produccion.
- El numero de descargas (542) y de likes (0) es bajo, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit/blob/main/BENCHMARKS.md
