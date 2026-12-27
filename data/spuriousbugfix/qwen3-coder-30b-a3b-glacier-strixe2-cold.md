# spuriousbugfix/Qwen3-Coder-30B-A3B-Glacier-STRIXE2-Cold

## Resumen

Qwen3-Coder-30B-A3B-Glacier-STRIXE2-Cold es un paquete complementario de cuantizacion publicado por el usuario spuriousbugfix, derivado del modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct (desarrollado por Alibaba Qwen). No es un modelo independiente ni un GGUF autonomo: contiene los expertos frios (el 60 % de los expertos enrutados por capa) de una arquitectura MoE recompilados en contenedores STRIXE2 con FlatQuant Kronecker y cuantizacion HTQ2 a 2,25 bits por peso, pensados para acoplarse a un GGUF Q4_K_M del modelo base.

El objetivo es reducir aproximadamente a la mitad el almacenamiento de los expertos menos activos (3.696 expertos frios en 48 capas, unos 4,57 GiB) y mantener la coherencia de salida dentro de una GPU de 12 GB. Es relevante para quienes ejecutan modelos MoE de codigo en hardware de consumo, ya que permite conservar en Q4_K_M los expertos "calientes" (51 de 128 por capa) mientras se comprime agresivamente el resto, con metricas de calibracion verificadas y soporte tanto para CUDA (.NET 10) como para Vulkan/RADV.

La ficha se limita a los datos publicados en el repositorio y la model card; muchos parametros heredados del modelo base no aparecen explicitamente y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE del modelo base (Qwen3-Coder-30B-A3B); el paquete contiene expertos frios recompilados (FlatQuant Kronecker 32x64 + WHT-64 + HTQ2) |
| Parametros totales | no disponible (el modelo base se denomina 30B-A3B; el paquete declara 3.696 expertos frios en 48 capas) |
| Parametros activos | no disponible (3B activos segun el nombre del modelo base; no confirmado en la ficha) |
| Longitud de contexto | 36.864 tokens (contexto ejemplificado en los comandos de arranque con `-c 36864` / `--ctx 36864`) |
| Tipos de cuantizacion | Q4_K_M para el GGUF base y HTQ2 a 2,25 bpw para los expertos frios; KV cache en TQ3 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strixe` por capa (48 ficheros), `flatquant_factors.safetensors`, metadatos JSON; requiere el GGUF Q4_K_M del modelo base |

## Arquitectura y entrenamiento

El paquete no se entrenando como un modelo nuevo, sino que aplica una transformacion de cuantizacion sobre los pesos del modelo base Qwen3-Coder-30B-A3B-Instruct. Concretamente, por cada una de las 48 capas conserva en Q4_K_M los 51 expertos enrutados "calientes" (el 40 %) y sustituye los 77 expertos "frios" (el 60 %) por contenedores ortogonales FlatQuant Kronecker (32x64) combinados con transformada de Walsh-Hadamard de orden 64 (WHT-64) y cuantizacion HTQ2 a 2,25 bits por peso. Los contenedores llevan `flags = 0x3` (`HAS_EXPERT_ID_MAP | FLATQUANT_ABSORBED`) y un stride de 1.327.104 bytes por capa.

La calibracion se realizo capa por capa sobre Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8 con prompt de calibracion "zero-leakage" (sin solapamiento con benchmarks). Las metricas publicadas muestran una reduccion de curtosis de activaciones de 4.292,58 a 8,16 (-99,8 %), de magnitud pico de 91.332,19 a 51,38 y de factor de cresta de 122,97 a 13,44, con un error maximo de ortogonalidad Kronecker de 4,17e-07. No se informa de datos sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO, ya que el proceso es unicamente de post-cuantizacion sobre el modelo base.

## Capacidades

- Generacion de codigo en multiples lenguajes (la model card verifica salidas coherentes en C# con `Vector256` y `DotProduct`).
- Razonamiento y generacion de texto heredados del modelo base Qwen3-Coder.
- Ejecucion sobre backends CUDA (.NET 10 C# con `Glacier.Cli v1.6.26+`) y Vulkan 1.4 RADV (`Glacier.Engine` / `strix-serve`, con paridad de shader verificada: cosSim = 1,0, maxAbsErr = 3,07e-08).
- Soporte de contexto largo configurable (hasta 36.864 tokens en los ejemplos de arranque).
- Gestion de cache KV con precision TQ3.
- No se describen en la informacion disponible capacidades de tool calling, agentes, multimodalidad, vision, audio o modo "thinking"; hay que consultar la documentacion del modelo base para confirmarlas.

## Casos de uso

- Inferencia local de codigo en GPU de 12 GB: combinando este paquete con el GGUF Q4_K_M del modelo base y lanzandolo con `glacier serve` o `strix-serve`, se logra un modelo MoE de 30B con 3B activos dentro de una RTX 3060 12 GB, manteniendo 29-29,5 tok/s de decodificacion frente a los 33-34 tok/s del baseline Q4_K_M.
- Asistencia de programacion en escritorio Windows: la flota verificada incluye RTX 3060 12 GB con Windows 11, por lo que es adecuado para autocompletado y generacion de funciones (por ejemplo, rutinas de punto producto vectorial) en un portatil o torre de consumo.
- Despliegue en GPUs integradas AMD: la paridad de shader verificada en Radeon 890M (Strix Point, Vulkan 1.4 RADV) permite usar el modelo en portatiles AMD con memoria unificada, sin depender exclusivamente de CUDA.
- Investigacion en cuantizacion de MoE: el paquete expone ficheros de factores ortogonales (`flatquant_factors.safetensors`), metadatos de rotacion (`flatquant_metadata.json`) y un manifiesto con hashes SHA-256 por capa, lo que facilita reproducibilidad y auditoria de la transformacion.
- Sistemas de contexto largo para analisis de codigo: con 36.864 tokens de ventana y KV en TQ3, se pueden procesar ficheros y repositorios de tamano medio en una unica pasada sin necesidad de trocear el prompt.
- Entornos con limitaciones de memoria de disco o VRAM: al recortar aproximadamente a la mitad el espacio de los expertos frios, el paquete reduce la huella de almacenamiento y el trasiego de pesos por capa, util en equipos con SSD limitado o intercambio frecuente.
- Pruebas de portabilidad CUDA/Vulkan: la misma configuracion sirve para validar kernels personalizados en C# (.NET 10) y en Vulkan comparando salidas numericas (`maxAbsErr` del orden de 3e-08).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta metricas de calibracion y de ejecucion en vivo:

| Metrica | Antes de FlatQuant | Despues de FlatQuant |
|---|---:|---:|
| Curtosis de activaciones | 4.292,58 | 8,16 (-99,8 %) |
| Magnitud pico de activacion | 91.332,19 | 51,38 |
| Factor de cresta | 122,97 | 13,44 |
| Error maximo de ortogonalidad Kronecker | — | 4,17e-07 |

Rendimiento en vivo verificado (Windows 11, RTX 3060 12 GB, `Glacier.Cli v1.6.26`, KV TQ3, 3.076 slabs):

| Metrica | Valor |
|---|---:|
| Decodificacion en caliente | 29,0-29,5 tok/s |
| Baseline Q4_K_M | 33,3-34,0 tok/s |
| Porcentaje del baseline | 85-89 % |
| Uso de VRAM | 11.364 / 12.288 MiB |
| Aciertos HTQ2 de expertos frios | 35.370 |
| Acierto de slab de expertos | 88,58 % |
| Recuerdo de "fate" | 81,61 % |
| Pruebas C# coherentes | 3/3 |

En AMD Strix Point (Radeon 890M, Vulkan 1.4 RADV, PR #75 de Glacier.Engine): cosSim = 1,00000000 y maxAbsErr = 3,073e-08 en paridad de shader.

## Requisitos de hardware

- VRAM estimada: la configuracion publicada ocupa 11.364 MiB de 12.288 MiB en una GPU de 12 GB con contexto de 36K y KV TQ3, por lo que el objetivo operativo es una GPU de 12 GB o superior con el GGUF Q4_K_M.
- GPU verificadas: NVIDIA RTX 3060 12 GB (Windows 11, CUDA via Glacier.Cli) y AMD Radeon 890M (Strix Point, Vulkan 1.4 RADV via Glacier.Engine). No se han publicado pruebas con A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con los parametros citados (36K de contexto, KV TQ3). No se indica si cabe en tarjetas de 8 GB o menos.
- Opciones de despliegue: Glacier.Cli v1.6.26+ (C# .NET 10 CUDA) y Glacier.Engine / `strix-serve` (Vulkan/Metal nativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato de paquete.
- Latencia y throughput medidos: 29,0-29,5 tok/s de decodificacion en RTX 3060 12 GB (85-89 % del baseline Q4_K_M a 33,3-34,0 tok/s), con 0 timeouts y 0 colapsos en las pruebas de 3/3 salidas C#.
- Almacenamiento: el paquete ocupa 4,9 GB (4,57 GiB), 102.191.104 bytes por capa en 48 capas, mas los factores FlatQuant (992.312 bytes). El GGUF Q4_K_M base debe descargarse aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Glacier-STRIXE2-Cold (este paquete) | 3.696 expertos frios en 48 capas (base 30B-A3B) | 36.864 tokens (configurado) | 29-29,5 tok/s en RTX 3060 12 GB | Apache-2.0 | Publicado, 0 descargas, 0 likes, 4,9 GB |
| Qwen/Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf | no disponible en la informacion | no disponible | 33,3-34,0 tok/s en RTX 3060 12 GB (baseline citado) | Apache-2.0 (heredada) | Requerido como base, no incluido |
| Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8 | no disponible en la informacion | no disponible | no disponible | Apache-2.0 (heredada) | Usado para calibracion, no incluido |
| Glacier-Gemma4-E4B-RLVR-v1-GGUF | no disponible | no disponible | no disponible | no disponible | Modelo relacionado del mismo autor |

No se dispone de datos para comparar con otros modelos de tamano o categoria similares mas alla de los enlaces indicados en la model card.

## Limitaciones y advertencias

- No es un modelo autonomo: el paquete `.strixe` necesita el GGUF Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf del modelo base para ejecutarse; no se puede cargar por separado en llama.cpp, Ollama, vLLM u otros motores que no reconozcan el formato STRIXE2.
- Requiere los motores del proyecto Glacier (Glacier.Cli v1.6.26+ o Glacier.Engine `strix-serve`); la compatibilidad con otros runtime no esta documentada.
- Se documenta una perdida de rendimiento frente al baseline Q4_K_M del 11-15 % (29-29,5 vs 33,3-34,0 tok/s), y no hay evaluaciones de calidad de generacion mas alla de las pruebas de C# y las metricas de calibracion.
- No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), ni datos de sesgo, idioma ni alucinacion para este paquete concreto. Hay que consultar la documentacion del modelo base para esas limitaciones.
- El estado actual del repositorio (0 descargas, 0 likes, creado y actualizado el mismo dia) indica que no existe validacion comunitaria ni pruebas independientes mas alla de las del autor.
- El contexto de 36.864 tokens es el valor de ejemplo empleado en los comandos; no se indica el contexto maximo nativo del modelo base ni su comportamiento en longitudes superiores.
- Aunque la licencia declarada es Apache-2.0, cualquier uso comercial debe respetar la licencia del modelo base Qwen3-Coder-30B-A3B-Instruct y sus condiciones de atribucion.
- El paquete no incluye datos sobre comportamiento en GPU de mayor VRAM (A100, H100) ni en configuraciones multi-GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spuriousbugfix/Qwen3-Coder-30B-A3B-Glacier-STRIXE2-Cold
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Modelo de calibracion (FP8): https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8
- Glacier.Engine: https://github.com/ian-cowley/Glacier.Engine
- Glacier.Inference: https://github.com/ian-cowley/Glacier.Inference
- Glacier.Serve: https://github.com/ian-cowley/Glacier.Serve
- Glacier.Tune: https://github.com/ian-cowley/Glacier.Tune
- Glacier.Cli: https://github.com/ian-cowley/Glacier.Cli
- Modelos relacionados del autor: https://huggingface.co/spuriousbugfix/Glacier-Gemma4-E4B-RLVR-v1-GGUF y https://huggingface.co/spuriousbugfix/Glacier-Gemma4-12B-RLVR-v1-GGUF
