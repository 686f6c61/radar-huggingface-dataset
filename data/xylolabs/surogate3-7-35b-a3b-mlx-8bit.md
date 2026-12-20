# Xylolabs/Surogate3.7-35B-A3B-MLX-8bit

## Resumen

Surogate3.7-35B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple MLX del modelo base surogate/Surogate3.7-35B-A3B, publicada por Xylolabs. El modelo base emplea una arquitectura de mezcla de expertos (MoE) del tipo qwen3_5_moe, con un total de 35B parametros y unos 3B parametros activos por token, segun indica el propio identificador del modelo. Esta version cuantizada esta pensada para ejecutarse en Apple Silicon mediante la libreria ml-explore/mlx-lm.

El modelo resuelve el problema de desplegar un MoE de 35B parametros en equipos con memoria unificada de 64 GB o superior, manteniendo una fidelidad alta respecto a la referencia BF16: 0,0127 de divergencia KL media y 95,15 % de acuerdo top-1 en WikiText-2. La cuantizacion usa 8 bits afines con grupo de 64 y normas, escalas y sesgos en BF16. El pipeline declarado es image-text-to-text, por lo que el modelo base parece ser multimodal, aunque la model card no detalla la parte de vision.

La relevancia actual radica en que permite ejecutar localmente en Mac un modelo MoE multimodal con 32K de contexto, con una alternativa de 4 bits (21,39 GB) para equipos con menos memoria. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen3_5_moe (transformer con mezcla de expertos) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afines con grupo de 64, normas/escalas/sesgos en BF16; existe variante 4 bits OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos identificado como qwen3_5_moe, con 35B parametros totales y aproximadamente 3B activos por token. Esta version es una cuantizacion post-entrenamiento realizada por Xylolabs para el runtime MLX de Apple, con pesos de 8 bits afines agrupados en bloques de 64 y parametros de normalizacion, escalas y sesgos mantenidos en BF16. El repositorio ocupa 36,8 GB, coherente con un modelo de 35B a 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base mas alla de su naturaleza MoE. Tampoco se detalla la arquitectura del componente de vision, pese a que el pipeline declarado es image-text-to-text. La model card unicamente documenta la metodologia de cuantizacion y la evaluacion de fidelidad frente a BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta conversational).
- Entrada image-text-to-text: el modelo base admite imagenes junto con texto, aunque la model card no detalla el modulo de vision.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 35B, aunque no se documentan explicitamente.
- Soporte multilingue: no disponible.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado.
- Ejecucion local en Apple Silicon mediante MLX (mlx-lm).

## Casos de uso

- Inferencia local en Mac: ejecutar un MoE de 35B en un MacBook Pro o Mac Studio con 64 GB de memoria unificada usando `mlx_lm.generate`, con 32K de contexto, sin depender de la nube.
- Asistente conversacional multimodal: procesar imagenes junto con texto (capturas, diagramas, documentos escaneados) en un flujo local con la etiqueta image-text-to-text del pipeline.
- Prototipado y evaluacion de investigacion: comparar el comportamiento del modelo a 8 bits frente a la referencia BF16 usando las metricas de divergencia KL y acuerdo top-1 publicadas.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en flujos de desarrollo con codigo propietario.
- Despliegue con restricciones de memoria: usar la variante 4 bits (21,39 GB) en equipos con menos memoria unificada, aceptando una perdida de fidelidad (KL 0,0267 en WikiText-2).
- Analisis de documentos largos: aprovechar la ventana de 32K tokens para resumir o extraer informacion de textos extensos en local.
- Educacion y demos: ejecutar el modelo en portatiles Apple Silicon para demostraciones sin infraestructura de GPU.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,83 GB | 0,012688 | 95,15 % | 0,014562 | 95,72 % |
| Xylolabs MLX 4-bit (OBS) | 21,39 GB | 0,026673 | 93,07 % | 0,041799 | 92,94 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 64 GB o superior para la variante 8 bits (36,83 GB de pesos). La model card indica 64 GB (MacBook Pro / Mac Studio), 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra), todos con 32K de contexto.
- GPU: exclusivamente Apple Silicon (MLX). No hay soporte documentado para GPU NVIDIA o AMD en esta publicacion.
- Consumer GPU (NVIDIA/AMD): no aplica; el formato MLX esta orientado a Apple Silicon.
- Variante 4 bits: 21,39 GB, apta para equipos Apple con menos memoria unificada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), con guia en modelzoo.xylolabs.com. No se documenta vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Surogate3.7-35B-A3B-MLX-8bit | 35B (3B activos) | 32K | MLX safetensors 8 bits | Apache 2.0 | Fidelidad KL 0,0127 en WikiText-2 |
| Xylolabs/Surogate3.7-35B-A3B-MLX-4bit | 35B (3B activos) | 32K | MLX safetensors 4 bits | Apache 2.0 | 21,39 GB, KL 0,0267 |
| surogate/Surogate3.7-35B-A3B (base) | 35B (3B activos) | no disponible | BF16 | Apache 2.0 | Referencia sin cuantizar |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo compatible con Apple Silicon via MLX; no se puede ejecutar en GPU NVIDIA/AMD ni con runtimes como vLLM o llama.cpp.
- Requiere al menos 64 GB de memoria unificada para la variante 8 bits; la 4 bits reduce el requisito a unos 21,4 GB de pesos.
- La cuantizacion introduce degradacion: el acuerdo top-1 baja del 100 % al 95,15 % en WikiText-2 (8 bits) y al 93,07 % (4 bits).
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento en tareas de razonamiento o codigo.
- No se documenta el modulo de vision pese al pipeline image-text-to-text; el soporte multimodal real no esta verificado.
- El recuento de parametros (35B totales / 3B activos) proviene del nombre del modelo y no esta verificado por el autor.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base por si hubiera condiciones adicionales no reflejadas aqui.
- El contexto de 32K es modesto frente a modelos actuales con ventanas de 128K o mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Variante 4 bits: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
