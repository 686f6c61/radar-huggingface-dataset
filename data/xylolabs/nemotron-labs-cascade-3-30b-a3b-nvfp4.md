# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-NVFP4 es una cuantizacion en formato NVFP4 del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA Labs, un Mixture-of-Experts (MoE) abierto de 30.000 millones de parametros totales con 3.000 millones de parametros activos por token. La version cuantizada la publica Xylolabs usando ModelOpt NVFP4 (group_size=16, input_scale calibrado) y reduce el peso del repositorio a 21,0 GB, manteniendo en BF16 las capas Mamba-2, atencion, expertos compartidos, embeddings y salida, mientras los 5.888 matrices de expertos MoE enrutados se almacenan en NVFP4 con calibracion hessiana.

El modelo base esta post-entrenado a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo punto de partida que Nemotron-Cascade-2, y se especializa en programacion agentica mediante Cascade RL y multi-domain on-policy distillation (MOPD) sobre casi un millon de entornos y tareas que cubren ingenieria de software, uso de terminal, front-end, ciberseguridad y creacion 3D.

La relevancia de esta variante es practica: permite servir un MoE de 30B con 3B activos en aproximadamente 21 GB de pesos, lo que lo hace viable en GPU de gama alta de consumo o en nodos de inferencia con VRAM limitada, manteniendo una fidelidad respecto al modelo original medida en divergencia KL media de 0,0479 (W4A16) y 0,1213 (W4A4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas Mamba-2 y atencion (arquitectura `nemotron_h`) |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), group_size=16, input_scale calibrado; capas no MoE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiqueta `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (formato ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 30B parametros totales con 3B activos, construido sobre la arquitectura `nemotron_h`, que combina capas Mamba-2 con capas de atencion. En esta version cuantizada, las 5.888 matrices de expertos MoE enrutados se almacenan en NVFP4 con calibracion hessiana, mientras que las capas Mamba-2, atencion, expertos compartidos, embeddings y capa de salida permanecen en BF16. Esta mezcla preserva la precision en las capas mas sensibles y comprime solo el bloque de expertos, que concentra la mayor parte de los parametros.

El post-entrenamiento parte de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y emplea Cascade RL junto con multi-domain on-policy distillation (MOPD). El entrenamiento agentico se escalo con cerca de un millon de entornos y tareas repartidos entre ingenieria de software (SWE), uso de terminal, programacion front-end, ciberseguridad y creacion 3D. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y resolucion de problemas, con resultados reportados en GPQA-Diamond.
- Programacion agentica: resolucion de incidencias en repositorios (SWE Verified, SWE Multilingual, SWE Pro V1/V2, DeepSWE).
- Uso de terminal y entornos de linea de comandos.
- Programacion front-end.
- Tareas de ciberseguridad y creacion 3D, segun los dominios de entrenamiento declarados.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion, aunque el entrenamiento agentico lo sugiere.
- Razonamiento multi-paso y uso en agentes: si, derivado del entrenamiento con Cascade RL sobre entornos.
- Capacidades multilingues: parcialmente confirmadas por el benchmark SWE Multilingual (73,1), pero sin lista de idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Resolucion automatica de incidencias en repositorios: el modelo puede recibir un issue y un snapshot del repositorio, localizar el fallo y proponer un parche, gracias a su entrenamiento especifico en SWE Verified y SWE Multilingual.
- Agentes de terminal y automatizacion de operaciones: puede ejecutar comandos y encadenar pasos en entornos de linea de comandos, un dominio cubierto explicitamente en el entrenamiento.
- Asistencia de programacion front-end: generacion y modificacion de componentes y estilos dentro de un flujo de desarrollo web.
- Analisis y respuesta a incidentes de ciberseguridad: el modelo ha sido entrenado en dominios de seguridad, por lo que puede apoyar triaje de alertas y revision de configuraciones.
- Generacion de activos y scripts 3D: el entrenamiento incluye creacion 3D, lo que permite asistir en la generacion de geometria o scripts de escena.
- Despliegue en infraestructura con VRAM limitada: al ocupar unos 21 GB en NVFP4, puede servirse en una unica GPU de gama alta de consumo o en nodos con 24 GB o mas, con vLLM y `--quantization modelopt_fp4`.
- Evaluacion comparativa de cuantizacion: util para equipos que quieran medir el impacto de NVFP4 frente al modelo BF16 original usando las metricas de KL y Top-1 publicadas.

## Benchmarks y rendimiento

Resultados del modelo base Nemotron-Labs-Cascade-3-30B-A3B frente a alternativas, segun la model card:

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |
| SWE Pro V2 (Hard) | — | — | — | 77,9 | — | 79,2 |
| DeepSWE v1.1 | — | 42,2 | no disponible en el extracto | no disponible | no disponible | no disponible |

Metricas de fidelidad de la cuantizacion NVFP4 respecto al modelo original:

| Modo de evaluacion | Tamano (GB) | KL media | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| NVFP4 W4A16 | 20,93 | 0,0479 | 90,30 % | 7/7 |
| NVFP4 W4A4 | 20,93 | 0,1213 | 84,76 % | 6/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 21,0 GB en NVFP4; con cache KV y margen de ejecucion se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: NVIDIA H100, A100 80 GB, L40S o RTX 4090 (24 GB) para el modo W4A16; el soporte NVFP4 depende de arquitectura Blackwell o de kernels compatibles en vLLM.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 5090 con 24 GB o mas, siempre que el backend soporte `modelopt_fp4`.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --trust-remote-code`; llama.cpp, Ollama y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-NVFP4 | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face |
| Qwen3.6 35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible |
| Qwen3.8 27B | 27B | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible |
| Inkling2 Mini 26B-A5B | 26B totales / 5B activos | no disponible | no disponible | no disponible |

En los benchmarks agenticos reportados, Cascade-3-30B-A3B supera a Qwen3.6 35B-A3B en SWE Verified (75,7 frente a 73,4), SWE Multilingual (73,1 frente a 67,2) y SWE Pro V1 (59,4 frente a 49,5), y queda por debajo de Muse Glimmer-30B en SWE Verified (75,7 frente a 76,0) y de Inkling2 Mini en SWE Verified (79,2) y SWE Multilingual (73,7).

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad medible: KL media de 0,0479 en W4A16 y 0,1213 en W4A4, con Top-1 del 90,30 % y 84,76 % respectivamente.
- El modo W4A4 reduce notablemente la precision frente a W4A16; para produccion sensible conviene validar el modo elegido.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La longitud de contexto no esta publicada en la informacion disponible, lo que impide planificar cargas con ventanas largas.
- Los idiomas soportados no estan listados; el soporte multilingue solo se infiere del benchmark SWE Multilingual.
- La licencia OpenMDW 1.1 es una licencia "other" con condiciones propias; es necesario revisar sus terminos antes de uso comercial.
- Requiere `--trust-remote-code` en vLLM y kernels compatibles con `modelopt_fp4`, lo que limita los backends de despliegue.
- Riesgo de alucinacion en tareas de codigo y seguridad no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de preentrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
