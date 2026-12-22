# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw es una cuantizacion de precision reducida (2,0 bits por peso, STQ) del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs. El objetivo es empaquetar un modelo MoE de 422,1B parametros totales (24,1B activos) en un formato que quepa en Macs Apple Silicon de 128 GB de memoria unificada, manteniendo el drafter MTP y el encoder de vision Pixtral de 30 capas del checkpoint original.

El modelo subyacente, Mistral 5 Flash Preview, esta orientado a cargas agenticas y de programacion, con ventana de contexto de 1M tokens, entrada de texto e imagen y tres niveles de esfuerzo de razonamiento (low, high, max). La cuantizacion STQ reduce el peso de los safetensors a 103,64 GB (96,52 GiB), lo que permite ejecutar un modelo de esta escala en hardware de consumo de gama alta con arquitectura ARM en lugar de clusters de GPU.

Su relevancia practica radica en que habilita inferencia local de un modelo fronterizo de 422B en un unico equipo, a costa de una perdida medible de fidelidad respecto al checkpoint MXFP4+BF16 original (KL de 0,130 en WikiText-2 y 87,69 % de top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con drafter MTP y encoder de vision Pixtral de 30 capas |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | STQ 2,0 bpw (esta ficha); tambien disponibles GGUF, NVFP4, MLX 4-bit, MLX 3-bit, MLX 2-bit, Strata y Sushi sin STQ |
| Idiomas soportados | No disponible (la model card no publica la lista; los benchmarks mencionan texto en ingles y coreano) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other", con atribucion en NOTICE) |
| Formato de pesos | Safetensors empaquetados en formato Sushi STQ (103,64 GB / 96,52 GiB de pesos; 103,67 GB el paquete completo) |

Datos adicionales: tokenizer n4-v6 con vocabulario de aproximadamente 262k tokens; modalidades de entrada texto e imagen, salida solo texto; tamaño del repositorio 103,7 GB; biblioteca de ejecucion trellis; fecha de creacion 19 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B parametros totales y 24,1B activos por token, lo que separa la capacidad de almacenamiento de la capacidad de computo por inferencia. Fue preentrenado conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion tecnica de esta publicacion concreta es la cuantizacion STQ a 2,0 bits por peso (por debajo de 4,5 bpw), implementada sobre el runtime Sushi para Apple Silicon con soporte de `mistral5_stq_v1` en macOS 26.2 o posterior. El paquete conserva el drafter MTP (multi-token prediction), que permite decodificacion especulativa, y el encoder de vision Pixtral de 30 capas, de modo que la cuantizacion no elimina ni la aceleracion por prediccion multiple ni la capacidad multimodal. El modelo base expone ademas tres niveles de esfuerzo de razonamiento (low, high y max) seleccionables por peticion.

## Capacidades

- Generacion de texto y razonamiento en multiples pasos, con niveles de esfuerzo de razonamiento configurables (low, high, max; por defecto high).
- Programacion y tareas de codigo, con enfasis declarado del modelo base en cargas de trabajo de coding y agenticas.
- Entrada multimodal: acepta texto e imagen y produce texto (pipeline image-text-to-text), con encoder de vision Pixtral de 30 capas.
- Uso de herramientas y function calling, incluido uso de herramientas multi-paso.
- Flujos agenticos de horizonte largo, favorecidos por la ventana de 1M tokens.
- Procesamiento de documentos extensos y sesiones agenticas prolongadas gracias al contexto de 1M tokens.
- Decodificacion especulativa mediante el drafter MTP incluido en el paquete.
- Capacidades multilingues: no disponible (no se publica la lista de idiomas; los benchmarks citan ingles y coreano).

## Casos de uso

- Copiloto de programacion en local: el modelo puede integrarse en un IDE o CLI en un Mac de 128 GB, aprovechando su enfasis en codigo y su soporte de tool calling para leer ficheros, ejecutar tests y aplicar parches sin enviar codigo a la nube.
- Agentes autonomos de multiples pasos: con 1M tokens de contexto y uso de herramientas multi-paso, es adecuado para tareas largas como migraciones de codigo, auditorias de repositorios o investigacion iterativa con acumulacion de contexto.
- Analisis de documentos extensos con imagenes: la combinacion de contexto de 1M tokens y entrada de imagen permite procesar informes, contratos o manuales tecnicos con figuras y tablas en una sola sesion.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo, donde el nivel de razonamiento low reduce latencia en consultas simples y high o max se reserva para casos complejos.
- Procesamiento de documentacion tecnica y extraccion estructurada: con instrucciones de sistema claras y ejemplos few-shot, el modelo puede generar salidas en formato fijo a partir de manuales o articulos con imagenes.
- Evaluacion de modelos y experimentacion en investigacion: el paquete permite medir el impacto de la cuantizacion a 2,0 bpw frente al checkpoint original en tareas propias, con el drafter MTP activo.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse integramente en un equipo Apple Silicon sin GPU de datacenter, encaja en escenarios donde los datos no pueden salir de la organizacion.

## Benchmarks y rendimiento

Los datos publicados corresponden a la fidelidad de la cuantizacion frente al checkpoint upstream MXFP4 + BF16, medidos en NVIDIA H200 sobre ventanas de 512 tokens y 12 prompts con decodificacion greedy:

| Metrica | WikiText-2 | Chat Mistral v15 | Texto held-out (ingles/coreano) |
|---|---|---|---|
| KL | 0,130427 | 0,054347 | 0,213342 |
| Top-1 | 87,69 % | 92,27 % | 87,02 % |
| Respuestas validas | No disponible | No disponible | 12/12 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a BENCHMARKS.md y accuracy-by-size.csv para comparaciones entre formatos.

## Requisitos de hardware

- VRAM/memoria: 103,64 GB de pesos en safetensors (96,52 GiB); el paquete completo ocupa 103,67 GB. Requiere un Mac Apple Silicon con 128 GB de memoria unificada, segun la model card.
- GPU recomendadas: el formato Sushi STQ esta pensado para Apple Silicon; el modelo base sin cuantizar requiere 8xH100, 4xH200, 2xB200 o 2xB300.
- GPU de consumo: no cabe en GPUs consumer de 24 GB ni 48 GB; el objetivo de este paquete es un unico Mac de 128 GB.
- Opciones de despliegue: `sushi serve` con una build que soporte `mistral5_stq_v1` en macOS 26.2 o posterior. Para otros entornos existen variantes GGUF, NVFP4, MLX (4, 3 y 2 bits), Strata y Sushi sin STQ.
- Latencia y throughput: no disponible (no se publican cifras de rendimiento de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamaño | Licencia |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw | 422,1B totales / 24,1B activos | 1M tokens | Sushi STQ 2,0 bpw, 103,64 GB | Mistral 5 Ecosystem Open-Weight License |
| NemoChonk-Flash-422B-A24B-Preview (upstream) | 422,1B / 24,1B | 1M tokens | MXFP4 + BF16 | Mistral 5 Ecosystem Open-Weight License |
| NemoChonk-Flash-422B-A24B-Preview-MLX-2bit | 422,1B / 24,1B | 1M tokens | MLX 2-bit | Mistral 5 Ecosystem Open-Weight License |
| NemoChonk-Flash-422B-A24B-Preview-GGUF | 422,1B / 24,1B | 1M tokens | GGUF | Mistral 5 Ecosystem Open-Weight License |

La comparativa con modelos de otros fabricantes de la misma categoria (fronterizos MoE abiertos de 400B o mas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,0 bpw introduce perdida de fidelidad medible: KL de 0,130 en WikiText-2 y 0,213 en texto held-out, con top-1 de 87,69 % y 87,02 % respectivamente. No es equivalente al checkpoint original.
- La model card indica explicitamente que el modelo no esta disenado para diagnostico medico, asesoria legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se publican tasas; debe asumirse el comportamiento tipico de un modelo generativo, agravado por la cuantizacion agresiva.
- Idiomas soportados no documentados; la evaluacion de cuantizacion solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- Licencia Mistral 5 Ecosystem Open-Weight License: es una licencia "other" con atribucion obligatoria en NOTICE; deben revisarse sus terminos antes de uso comercial.
- Dependencia de plataforma: el formato Sushi STQ requiere Apple Silicon y macOS 26.2 o posterior con una build de sushi que soporte `mistral5_stq_v1`; no es portable a CUDA sin recurrir a otra variante.
- Requiere 128 GB de memoria unificada, lo que excluye la mayoria de equipos Apple Silicon del mercado.
- El modelo es una preview del modelo base; su comportamiento puede cambiar en versiones posteriores.
- La model card aparece truncada en la seccion de prompting tips, por lo que pueden faltar recomendaciones de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-sushi-stq-2.0bpw/
- Runtime Sushi: https://github.com/beamivalice/sushi
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Variante Sushi: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw/resolve/main/BENCHMARKS.md
- Datos de precision por tamaño: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw/resolve/main/accuracy-by-size.csv
- Grafica de precision frente a tamaño: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw/resolve/main/accuracy-by-size.png
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw/blob/main/NOTICE
