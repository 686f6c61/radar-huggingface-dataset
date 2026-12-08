# TheDrainFlorist/Qwen3.5-397B-A17B-VQ-2.4bpw

## Resumen

Qwen3.5-397B-A17B-VQ-2.4bpw es una compilacion cuantizada mediante vector quantization (VQ) del modelo Qwen3.5-397B-A17B de Alibaba Qwen, publicada por el usuario independiente TheDrainFlorist. Su objetivo es hacer viable la inferencia de un modelo de escala frontera (397B parametros nominales, 17B activos por token, arquitectura MoE) en una unica maquina Apple Silicon con 128 GB de memoria unificada, sin necesidad de cluster ni de parches sobre la libreria. El resultado son 95,7 GiB de pesos de texto que, junto con la torre de vision en bf16 (+0,85 GiB) y una cabeza draft MTP opcional (+5,4 GiB), suman una descarga completa de 101,9 GiB.

La relevancia de esta ficha es doble. Por un lado, demuestra que la cuantizacion a ~2,4 bits por peso con preservacion de calidad es ya una via practica para servir modelos de casi 400B en hardware de consumo profesional. Por otro lado, el autor publica un instrumento de medida basado en divergencia KL contra el profesor bf16, con resultados por rung de cuantizacion, lo que permite comparar objetivamente compilaciones de distinto tamano.

El modelo base es un transformer MoE de Qwen con capacidades declaradas de generacion de texto, codigo y vision, bajo licencia Apache 2.0. Esta compilacion concreta esta etiquetada solo para ingles y se distribuye en formato MLX safetensors, orientada a `mlx-lm` y a pipelines multi-Mac con exo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con torre de vision y cabeza MTP opcional |
| Parametros totales | 120.175.818.952 (segun safetensors del repo cuantizado); el nombre comercial del base indica 397B |
| Parametros activos | 17B (segun denominacion del modelo base A17B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization a ~2,4 bits por peso, grupos de 64 elementos, formato vq-skipzero; torre de vision en bf16; cabeza MTP en q6 |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con `model.py` incluido en el bundle |
| Tamano de pesos de texto | 95,7 GiB |
| Tamano total de descarga | 101,9 GiB (texto + vision + MTP) |
| Libreria | mlx |
| Hardware objetivo | Apple Silicon con 128 GB de memoria unificada |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-397B-A17B es un transformer con mezcla de expertos: 397B parametros totales y 17B activos por token, lo que permite un coste de computo por token muy inferior al de un denso equivalente. Esta compilacion no reentrena el modelo; aplica vector quantization sobre los pesos del profesor bf16. El proceso agrupa pesos en bloques de 64 elementos y sustituye cada bloque por un codigo de libro mas una escala, alcanzando una media de 2,4 bits por peso. La revision vq-skipzero elimina las filas muertas (pesos del orden de 1e-29) que representaban el 12,43% de los grupos de 64 elementos, reduciendo los pesos de texto de 107,96 a 95,66 GiB sin alterar las filas vivas, que son byte a byte identicas a la revision anterior.

El autor documenta una correccion importante: en la revision inicial, los modulos de expertos de las capas 57, 58 y 59 (9 de 180) no se habian cuantizado con VQ y caian al esquema affine de 3 bits con grupo 64, por un error de rango en el ajuste. Eso hacia que esas capas tuvieran mas bits de los nominales y que las cifras de calidad publicadas fueran ligeramente optimistas. La revision del 20 de septiembre de 2026 reajusta esos 9 modulos a la geometria VQ del rung, de modo que la compilacion es uniforme en las 60 capas, algo mas pequena y algo peor en calidad, como era de esperar. El bundle incluye un `model.py` propio con kernels especificos para geometrias de libro de codigos grande, relajacion de subvectores irregulares y una memoizacion de routing; el autor afirma que estos cambios son identicos a nivel de bit o equivalentes a 1 ULP y que no alteran la calidad de salida.

## Capacidades

- Generacion de texto conversacional y de formato largo, con pipeline `text-generation`.
- Generacion de codigo: el autor evalua la calidad de cuantizacion sobre un corpus de codigo publico, lo que indica que el modelo base esta entrenado para codigo.
- Vision: el bundle incluye la torre de vision en bf16 (+0,85 GiB) y el autor declara que la generacion de imagenes y texto se reverifico tras la reconstruccion.
- Decodificacion especulativa mediante cabeza MTP opcional (+5,4 GiB), compatible con la rama `mtp-stage1` del fork de exo.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades multilingues: los metadatos del repo declaran solo ingles.
- Modo de razonamiento extendido (thinking): no documentado en la informacion disponible.

## Casos de uso

- Inferencia local de un modelo de escala frontera en un unico Mac de 128 GB: el caso central del proyecto. Un desarrollador con un Mac Studio o MacBook Pro de gama alta puede ejecutar el modelo con `mlx-lm` sin infraestructura adicional, lo que habilita prototipado de agentes y evaluacion de calidad sin coste de API.
- Generacion de codigo en local para entornos con requisitos de privacidad: al ejecutarse integramente en la maquina del usuario, el modelo es adecuado para asistencia de programacion sobre repositorios propietarios que no pueden enviarse a servicios en la nube.
- Analisis de documentos con componente visual: la torre de vision permite procesar capturas, diagramas y documentos escaneados junto con texto, util para extraccion de informacion en flujos internos.
- Servicio multi-Mac con exo: el autor documenta un pipeline de 2 nodos con exo para servir el modelo, lo que permite repartir la carga entre varias maquinas Apple Silicon en un laboratorio o pequeno equipo.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo sirve como referencia practica para investigadores que quieran medir el impacto de VQ frente a affine quantization a bits comparables, usando el instrumento KL del autor.
- Despliegue con decodificacion especulativa en escenarios de baja concurrencia: con la cabeza MTP activada, el modelo acelera la generacion en cargas secuenciales, adecuado para asistentes interactivos de un solo usuario.
- Fine-tuning o evaluacion de modelos derivados: al estar bajo Apache 2.0 y en safetensors, puede servir de base para experimentos de adaptacion, aunque el formato MLX y la cuantizacion VQ limitan la compatibilidad con toolchains estandar.

## Benchmarks y rendimiento

El autor publica una tabla de divergencia KL contra el profesor bf16, medida sobre 12288 tokens en tres corpus (prosa, codigo publico y literario), con la misma cache y las mismas posiciones para todos los rungs. Los valores son milinats por token; menor es mejor. La columna top-1 es la coincidencia de token top-1 con el profesor.

| Compilacion | GiB (texto) | Prosa | Codigo | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-2.2bpw (v2, mixta) | 88,7 | 276,4 | 98,6 | 183,1 | 186,0 | 84,8% |
| VQ-2.4bpw (esta) | 95,7 | 230,4 | 87,7 | 134,1 | 150,7 | 86,2% |
| VQ-2.6bpw | 105,5 | 164,1 | 58,1 | 60,5 | 94,2 | 88,5% |
| spicyneuron 2.6bit (affine) | 120,6 | 332,1 | 98,4 | 241,0 | 223,8 | 83,5% |
| VQ-3.1bpw | 125,3 | 91,4 | 32,3 | 16,3 | 46,7 | 91,7% |

El dato mas relevante es la comparacion con la compilacion affine de 2,6 bits: esta ocupa 120,6 GiB y obtiene un KL de 223,8 de media, mientras que el rung VQ de 2,4 bits ocupa 95,7 GiB y obtiene 150,7, es decir, mejor en los tres corpus con 24,9 GiB menos. El autor advierte ademas que la perplejidad no es monotona en calidad en esta familia y recomienda ordenar por KL, no por perplejidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 128 GB de memoria unificada en Apple Silicon para los pesos de texto (95,7 GiB) mas overhead de runtime; el autor reporta un pico de memoria residente de 107,06 GB tras la revision vq-skipzero, frente a 119,87 GB en la revision anterior.
- Descarga completa: 101,9 GiB incluyendo torre de vision y cabeza MTP.
- GPU: no aplica en el sentido tradicional; el modelo esta pensado para GPU integradas de Apple Silicon. No hay soporte documentado para CUDA, A100, H100 ni RTX 4090 en esta compilacion.
- Cabe en consumer GPU: si, en el sentido de un Mac de 128 GB; no en GPUs de consumo con 24 GB o menos.
- Despliegue: `mlx-lm` estandar, con el `model.py` incluido en el bundle; pipelines multi-nodo con exo (fork `mtp-stage1` para decodificacion especulativa); el autor menciona instrucciones de ejecucion multi-Mac y de vision a traves de Knurlogic.
- Latencia y throughput: no disponibles como cifras absolutas. El autor documenta mejoras de prefill de hasta 1,46x en geometrias de libro de codigos grande y 1,34x en la relajacion de subvectores, pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-VQ-2.4bpw | 397B totales / 17B activos (nominal) | no disponible | MLX safetensors VQ 2,4 bpw, Mac 128 GB | Apache 2.0 | Hugging Face, 35 descargas |
| Qwen3.5-397B-A17B (bf16) | 397B totales / 17B activos | no disponible | safetensors bf16, requiere infraestructura multi-GPU | Apache 2.0 | Hugging Face (modelo base) |
| spicyneuron 2.6bit (affine) | mismo base | no disponible | affine 3-bit grupo 64, 120,6 GiB texto | Apache 2.0 | referenciado en la model card |
| VQ-3.1bpw (misma familia) | mismo base | no disponible | MLX VQ 3,1 bpw, 125,3 GiB texto | Apache 2.0 | referenciado en la model card |

La comparativa relevante es interna a la escalera de cuantizacion del mismo autor: el rung de 2,4 bpw ofrece el mejor equilibrio entre tamano y KL dentro de lo que cabe en 128 GB, superando a la compilacion affine de 2,6 bits en calidad y en tamano. No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado solo para ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- La cuantizacion a 2,4 bits introduce perdida medible frente al profesor bf16: 150,7 milinats de KL de media y 86,2% de coincidencia top-1. No es equivalente al modelo original.
- La revision inicial contenia un error de ajuste en las capas 57-59 que inflaba ligeramente las cifras de calidad; las cifras actuales corresponden a los pesos corregidos, pero conviene verificar la revision descargada.
- El formato VQ y el `model.py` propio limitan la portabilidad: no es compatible con vLLM, TGI, llama.cpp ni Ollama en su forma actual; requiere MLX y el runtime incluido.
- La decodificacion especulativa con MTP obliga a exo a servir peticiones de forma secuencial, por lo que no es adecuada para cargas concurrentes o multi-agente.
- El modelo base puede alucinar y presentar sesgos heredados de sus datos de entrenamiento; no se documentan evaluaciones de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la compilacion cuantizada ni sobre su idoneidad para produccion.
- El numero de descargas (35) y de likes (0) indica una adopcion muy limitada; no hay validacion independiente de los resultados reportados.
- No se dispone de informacion sobre longitud de contexto, soporte de tool calling ni modo de razonamiento del modelo base en los materiales consultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.5-397B-A17B-VQ-2.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Knurlogic (runtime e instrucciones): https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
