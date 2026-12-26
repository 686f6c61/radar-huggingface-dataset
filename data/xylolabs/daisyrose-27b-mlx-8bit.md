# Xylolabs/DaisyRose-27B-MLX-8bit

## Resumen

DaisyRose-27B-MLX-8bit es una cuantizacion en 8 bits del modelo RadixArk/DaisyRose-27B, publicada por Xylolabs y empaquetada en formato MLX para su uso con `mlx-lm` y `oMLX` en hardware Apple Silicon. El modelo base pertenece a la familia Qwen 3.5 segun las etiquetas del repositorio, con 27.000 millones de parametros nominales y una ventana de contexto de hasta 256.000 tokens segun la tabla de asignacion de hardware de la model card.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 27B en memoria unificada de Macs con 64 GB o mas, con una perdida de calidad frente a BF16 muy contenida (KL media de 0,001034 en WikiText-2 y 97,89 % de coincidencia top-1). La model card incluye ademas un drafter MTP de 500 MB para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

El repositorio ocupa 29,1 GB, la licencia es Apache 2.0 y el recuento de descargas es de 332 en el momento de redactar esta ficha. No se dispone de informacion sobre datos de entrenamiento, idiomas soportados ni benchmarks academicos en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (según etiquetas del repositorio; detalles de capas no disponibles) |
| Parametros totales | 27B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K en equipos de 36 GB; 256K en equipos de 48 GB o mas (según la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe version 4 bits del mismo autor (16,00 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`); incluye `model-mtp.safetensors` de 500 MB para MTP |
| Tamano del repositorio | 29,1 GB |
| Modelo base | RadixArk/DaisyRose-27B |
| Version de mlx-lm requerida | 0.32.2 (segun la model card) |

## Arquitectura y entrenamiento

El modelo base es RadixArk/DaisyRose-27B, etiquetado como Qwen 3.5, una arquitectura transformer decoder-only. Esta publicacion no entrena el modelo: convierte los pesos originales a MLX y los cuantiza a 8 bits. La model card no detalla el numero de capas, dimensiones de atencion, mecanismos de atencion (GQA, atencion lineal, etc.) ni la composicion del dataset de entrenamiento, por lo que esos datos deben consultarse en la ficha del modelo base.

Como innovacion tecnica destacable, la publicacion incorpora un drafter MTP (`model-mtp.safetensors`, 500 MB, 29 tensores `language_model.mtp.*`) anadido el 2026-12-20, que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. La cuantizacion se presenta con metricas de fidelidad frente a BF16: KL media de 0,001034 en WikiText-2, 0,002293 en chat y 0,001117 en texto reservado, con coincidencia top-1 superior al 97,8 % en las tres pruebas. No hay informacion sobre si el modelo base recibio RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado `image-text-to-text` en los metadatos del repositorio.
- Ventana de contexto configurable de 128K o 256K tokens segun memoria unificada disponible.
- Decodificacion especulativa mediante drafter MTP en `oMLX >= 0.8.6rc1`.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`).
- Compatibilidad con agentes de codigo: la model card propone un prompt para que un agente de programacion ejecute el modelo en `mlx-lm`.
- No se dispone de informacion sobre tool calling, function calling, vision, audio, modo de razonamiento ni capacidades multilingues especificas.

## Casos de uso

- Asistente local de conversacion en Mac: con 64 GB de memoria unificada se puede servir la version 8 bits con 256K de contexto usando `mlx_lm.chat`, sin depender de API externa ni de red.
- Analisis de documentos largos en local: el contexto de 128K-256K permite cargar informes, contratos o bases de codigo extensas en un Mac Studio con 48 GB o mas de memoria unificada.
- Desarrollo asistido por agentes en Apple Silicon: la model card incluye un flujo de arranque rapido pensado para que un agente de codigo lance el modelo con `mlx-lm==0.32.2`, lo que facilita integrarlo en entornos de desarrollo on-premise.
- Prototipado de aplicaciones de imagen y texto: el pipeline declarado `image-text-to-text` sugiere uso en tareas de entendimiento imagen-texto, aunque la model card describe los pesos como "text-only MLX weights" y no detalla el componente de vision.
- Servicio local con `oMLX`: la opcion `omlx serve --model-dir ./models` permite exponer el modelo como servidor local, con `mtp_enabled = true` para reducir latencia en generaciones largas mediante decodificacion especulativa.
- Comparacion de calidad de cuantizaciones: las metricas KL y top-1 publicadas frente a BF16 permiten elegir entre la version 8 bits (29,08 GB) y la version 4 bits (16,00 GB) segun la memoria disponible, con una diferencia de aproximadamente 4 puntos de top-1 en WikiText-2.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a los pesos BF16, no benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,08 GB | 0,001034 | 97,89 % | 0,002293 | 98,62 % | 0,001117 | 98,54 % |
| Xylolabs MLX 4-bit | 16,00 GB | 0,019141 | 93,52 % | 0,030330 | 94,82 % | 0,037781 | 93,60 % |

No se han publicado resultados de benchmarks de capacidades (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima segun la model card: 36 GB para la version 4 bits con contexto de 128K; 48 GB para 4 bits con 256K; 64 GB para 8 bits con 256K.
- La model card asigna la version 8 bits a Mac Studio M5 Max de 40 nucleos GPU con 64 GB o 128 GB, y a Mac Studio M5 Ultra con 96 GB, 256 GB o 512 GB.
- No esta pensada para GPU NVIDIA: es una conversion MLX, ligada al ecosistema Apple Silicon.
- Despliegue recomendado: `mlx-lm==0.32.2` (generacion y chat) u `oMLX >= 0.8.6rc1` (servidor local con MTP).
- Descarga previa puede hacerse con `hf download Xylolabs/DaisyRose-27B-MLX-8bit --local-dir ./models/DaisyRose-27B-MLX-8bit`.
- No se dispone de cifras de latencia o throughput tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano pesos | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/DaisyRose-27B-MLX-8bit | 27B | 128K-256K | 29,08 GB | Apache 2.0 | KL 0,001034 vs BF16 (WikiText-2) |
| Xylolabs/DaisyRose-27B-MLX-4bit | 27B | 128K-256K | 16,00 GB | Apache 2.0 | KL 0,019141 vs BF16 (WikiText-2) |
| RadixArk/DaisyRose-27B (BF16 original) | 27B | no disponible | no disponible | Apache 2.0 | Referencia de fidelidad para las cuantizaciones |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de 27B parametros no esta verificado por el repositorio; la model card advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de la etiqueta.
- Solo funciona en hardware Apple Silicon con MLX; no es portable a CUDA, vLLM, TGI ni llama.cpp.
- La model card describe los pesos como "text-only", aunque los metadatos declaran el pipeline `image-text-to-text`; hay que verificar si el componente multimodal se conserva tras la conversion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de capacidades ni evaluaciones de seguridad en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas sin evaluacion propia.
- La cuantizacion introduce degradacion frente a BF16 (KL de 0,001034 en WikiText-2 para 8 bits); en tareas sensibles a la precision conviene validar con la version BF16 del modelo base.
- Sesgos desconocidos: no hay informacion sobre datos de entrenamiento ni evaluaciones de sesgo del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que la conversion y cuantizacion son obra propia y remite a `NOTICE` para atribuciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-8bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Version 4 bits del mismo autor: https://huggingface.co/Xylolabs/DaisyRose-27B-MLX-4bit
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/daisyrose-27b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (activos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
