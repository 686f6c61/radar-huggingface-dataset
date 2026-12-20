# samurai-hps/Nemotron-3.5-Bolt-74B-Derisked-NVFP4-LiLiCorr-Basalt

## Resumen

Nemotron-3.5-Bolt-74B-Derisked-NVFP4-LiLiCorr-Basalt es un paquete nativo del motor de inferencia Basalt que empaqueta el modelo NVIDIA Nemotron 3.5 Bolt (74.000 millones de parametros totales, 9.000 millones activos) en una version cuantizada en NVFP4 y modificada por Blackfrost AI, con el drafter LiLiCorr de NVIDIA embebido para decodificacion especulativa. El modelo original es un hibrido Mamba-2 / atencion / MoE desarrollado por NVIDIA, de proposito general y solo texto, con una ventana de contexto de 262.144 tokens.

El paquete ha sido convertido por el usuario samurai-hps a partir de Blackfrost-AI/NVIDIA-Nemotron-3.5-Bolt-74B-DERISKED-NVFP4 y del drafter nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr. Su relevancia practica reside en que permite ejecutar un modelo MoE de 74B con expertos enrutados en RAM del sistema y el resto en una unica GPU Blackwell (por ejemplo, RTX 5090 de 32 GB), alcanzando velocidades de decodificacion de hasta 166 tok/s gracias al drafter embebido.

Es importante senalar que se trata de una conversion no oficial, experimental y sin afiliacion con NVIDIA, Blackfrost ni el proyecto Basalt. Requiere aplicar un parche local sobre el PR abierto #2338 de Basalt y compilar el motor manualmente; el paquete no carga en GGUF, vLLM ni Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / atencion / MoE |
| Parametros totales | 74B |
| Parametros activos | 9B (MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16, group size 16) en expertos enrutados; drafter LiLiCorr en BF16 (1.113B parametros) |
| Idiomas soportados | no disponible (solo texto; el autor muestra pruebas en ingles y portugues) |
| Licencia | openmdw-1.1 (etiquetada como "other" en la model card) |
| Formato de pesos | `.basalt` version 2 (44,61 GiB); no compatible con safetensors, GGUF, vLLM ni Transformers |
| Libreria / motor | Basalt 0.10.0 (fuente) + PR #2338 + parche local |
| Drafter | NVIDIA LiLiCorr, hasta 7 borradores por ventana |
| Tamano del repositorio | 47,9 GB |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que combina capas Mamba-2 (SSM), capas de atencion y capas MoE, segun los tags de la model card (`mamba2`, `moe`). El modelo original de NVIDIA se distribuye en BF16; Blackfrost AI aplico una edicion de pesos no revelada ("derisking") y cuantizacion NVFP4 con ModelOpt (W4A16, group size 16) solo sobre los expertos enrutados. El drafter LiLiCorr, de 1.113B parametros, fue entrenado por NVIDIA para el modelo original de 24 GB y se ha embebido en este paquete para acelerar la decodificacion especulativa con hasta 7 borradores por ventana.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La conversion aqui descrita no implica ningun entrenamiento adicional ni edicion de pesos mas alla del cambio de formato a `.basalt`. La innovacion tecnica destacable de este paquete es la integracion del drafter LiLiCorr en el motor Basalt y el soporte de arquitectura `nemotronh` mediante el PR abierto #2338 mas un parche local de 26 archivos (+1.301 / -64 lineas).

## Capacidades

- Generacion de texto en ingles y portugues (segun las pruebas del autor); otros idiomas no estan documentados.
- Razonamiento y resolucion de problemas matematicos (se muestran velocidades de decodificacion con problemas de palabras).
- Generacion de codigo: clases Python y tests asociados, segun las pruebas del autor.
- Decodificacion especulativa con LiLiCorr embebido, con hasta 7 borradores por ventana.
- Modo "thinking" desactivado en las pruebas del autor (no se confirma soporte de etiquetas think).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Solo texto en este paquete.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede generar clases Python y pruebas unitarias con una velocidad de decodificacion de ~155 tok/s en una RTX 5090 con LiLiCorr, lo que lo hace adecuado para pipelines de generacion asistida de codigo donde importa el throughput.
- Razonamiento matematico interactivo: con 262.144 tokens de contexto, puede manejar problemas de palabras y derivaciones largas manteniendo el contexto completo, con ~166 tok/s en temperatura 0.
- Asistente de documentacion tecnica: la ventana de 262K tokens permite ingerir documentacion extensa y generar explicaciones en ingles con ~124 tok/s.
- Generacion de contenido en portugues: el autor demuestra generacion de historias cortas en portugues a ~80 tok/s, util para aplicaciones de contenido en ese idioma.
- Investigacion sobre decodificacion especulativa: el paquete sirve como banco de pruebas para evaluar el drafter LiLiCorr y el impacto de la aceptacion de borradores segun el tipo de texto (77% en matematicas frente a 36% en portugues).
- Experimentacion con arquitecturas hibridas Mamba-2/MoE: util para investigadores que quieran estudiar el comportamiento de modelos hibridos con expertos en RAM del sistema y GPU Blackwell.
- Despliegue en un solo equipo: al mantener los expertos enrutados en RAM (34,7 GiB) y 8,9 GiB en la GPU, permite ejecutar un MoE de 74B en una estacion de trabajo con una RTX 5090 y 96 GB de RAM.

## Benchmarks y rendimiento

El autor publica resultados de velocidad de decodificacion (no de calidad) en una RTX 5090 (32 GB, 575 W, PCIe 5.0 x16), Ryzen 7 9800X3D, 96 GB RAM, Windows 11, contexto de 262.144 tokens, una peticion a la vez, thinking desactivado y hasta 700 tokens de salida:

| Prompt | Temp. | Sin drafter (tok/s) | LiLiCorr (tok/s) | Tokens por ventana | Borradores aceptados |
|---|---:|---:|---:|---:|---:|
| Problema matematico | 0 | 66,3 | 166,0 | 5,83 | 585/758 (77%) |
| Problema matematico | 1,0 | 68,4 | 149,2 | 4,70 | 557/749 (74%) |
| Clase Python y tests | 0 | 65,4 | 155,2 | 5,47 | 575/708 (81%) |
| Clase Python y tests | 1,0 | 66,0 | 145,0 | 4,64 | 549/730 (75%) |
| Explicacion en ingles | 0 | 65,2 | 124,4 | 3,52 | 501/803 (62%) |
| Explicacion en ingles | 1,0 | 66,3 | 124,4 | 3,46 | 492/776 (63%) |
| Historia corta en portugues | 0 | 65,1 | 79,7 | 2,05 | 261/734 (36%) |
| Historia corta en portugues | 1,0 | 65,8 | 79,7 | 1,87 | 327/798 (41%) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el engine mantiene 8,9 GiB de los pesos en la GPU y 34,7 GiB en RAM del sistema; el resto de la GPU se usa para copias de expertos y estado (28 GB en uso en una RTX 5090).
- GPU recomendadas: NVIDIA Blackwell (la prueba se hizo en RTX 5090 de 32 GB). No se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) con 96 GB de RAM del sistema.
- Opciones de despliegue: exclusivamente el motor Basalt 0.10.0 (fuente) con el PR #2338 en la revision `c439c31e` y el parche local del repositorio; no carga en GGUF, vLLM ni Transformers.
- Latencia y throughput: entre 79,7 y 166,0 tok/s con LiLiCorr segun el tipo de texto, y entre 65,1 y 68,4 tok/s sin drafter, en una RTX 5090 con una peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Basalt NVFP4 + LiLiCorr) | 74B totales / 9B activos | 262.144 | `.basalt` v2 | openmdw-1.1 | Experimental, requiere parche y compilacion manual |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B (BF16) | 74B / 9B | no disponible | BF16 (safetensors) | no disponible | Hugging Face, oficial de NVIDIA |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB | 74B / 9B | no disponible | NVFP4 (24 GB) | no disponible | Hugging Face, oficial de NVIDIA |
| Blackfrost-AI/NVIDIA-Nemotron-3.5-Bolt-74B-DERISKED-NVFP4 | 74B / 9B | no disponible | NVFP4 (safetensors) | no disponible | Hugging Face, comunidad |

No se dispone de datos de rendimiento de calidad para comparar frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial y experimental: no afiliada a NVIDIA, Blackfrost ni el proyecto Basalt.
- Requiere compilar Basalt manualmente con el PR abierto #2338 (revision `c439c31e`) y aplicar el parche local del repositorio; el parche no ha sido revisado ni aceptado upstream.
- No carga en GGUF, vLLM ni Transformers.
- Revisiones posteriores de Basalt pueden cambiar el formato del paquete y romper la compatibilidad.
- El "derisking" de Blackfrost AI es una edicion de pesos no revelada; no se documenta que sesgos o comportamientos puede introducir.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Idiomas soportados no documentados; solo se muestran pruebas en ingles y portugues.
- Licencia openmdw-1.1 (etiquetada como "other"): conviene revisar los terminos antes de uso comercial.
- Solo texto: no hay soporte de vision ni audio.
- Sin datos de benchmarks de calidad, por lo que no se puede validar su rendimiento frente a alternativas.
- El rendimiento con LiLiCorr depende fuertemente de la previsibilidad del texto (36% de aceptacion en portugues frente a 81% en codigo).
- El paquete no incluye informacion sobre tool calling ni uso en agentes.

## Enlaces

- Hugging Face: https://huggingface.co/samurai-hps/Nemotron-3.5-Bolt-74B-Derisked-NVFP4-LiLiCorr-Basalt
- Modelo base (Blackfrost AI): https://huggingface.co/Blackfrost-AI/NVIDIA-Nemotron-3.5-Bolt-74B-DERISKED-NVFP4
- Drafter LiLiCorr (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr
- Modelo original NVIDIA (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B
- Modelo original NVIDIA NVFP4 24GB: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR #2338 de Basalt: https://github.com/jesdga95/basalt/pull/2338
- Commit de referencia: https://github.com/jesdga95/basalt/commit/c439c31e0ca406484ed179a0beed6993af0a9a44
