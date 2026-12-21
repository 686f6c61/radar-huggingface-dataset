# Xylolabs/Nemotron-3-Nano-4B-MLX-6bit

## Resumen

Nemotron-3-Nano-4B-MLX-6bit es una cuantizacion de 6 bits en formato MLX de los pesos BF16 de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs. El modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA, con arquitectura `nemotron_h` (etiqueta de arquitectura presente en los metadatos) y aproximadamente 4.000 millones de parametros segun el nombre del checkpoint. La version cuantizada ocupa 3,23 GB en disco y esta pensada para ejecutarse en Apple Silicon mediante `mlx-lm`.

El interes de esta ficha radica en que permite desplegar localmente un modelo de 4B con perdida de calidad muy reducida frente a la referencia BF16: la model card reporta una KL de 0,001836 en WikiText-2 y un 97,63 % de acuerdo top-1, con una comprobacion de respuestas correctas de 7/7. Frente a la variante de 4 bits del mismo autor (2,24 GB, KL 0,019778, top-1 92,65 %), la de 6 bits supone un compromiso claro entre huella de memoria y fidelidad numerica.

La relevancia actual es practica: ofrece un checkpoint conversacional y de generacion de texto ejecutable en portatiles con GPU integrada de Apple, con licencia NVIDIA Nemotron Open Model License y codigo de modelado bajo Apache-2.0. No obstante, la informacion disponible no incluye datos de contexto, idiomas, entrenamiento ni benchmarks estandar, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (etiqueta de arquitectura del repo); detalles internos no disponibles |
| Parametros totales | alrededor de 4.000 millones (segun el nombre del checkpoint y del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX, GPTQ); el mismo autor publica variantes de 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (pesos); Apache-2.0 para `configuration_nemotron_h.py` y `modeling_nemotron_h.py` |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), 3,23 GB |

## Arquitectura y entrenamiento

La informacion disponible identifica la arquitectura mediante la etiqueta `nemotron_h` y el modulo de modelado `modeling_nemotron_h.py`, pero no detalla el numero de capas, dimensiones, mecanismo de atencion ni si emplea tecnicas hibridas. El checkpoint es una conversion y cuantizacion a 6 bits mediante OBS/GPTQ de los pesos BF16 del modelo base `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` (revision `dfaf35de`).

No se dispone de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica del modelo base en la model card proporcionada; la unica innovacion descrita es el propio proceso de cuantizacion OBS/GPTQ con metricas de divergencia KL frente a la referencia BF16.

## Capacidades

- Generacion de texto y uso conversacional, segun los tags `text-generation` y `conversational`.
- Ejecucion local en Apple Silicon mediante `mlx-lm` (comando `mlx_lm.generate`).
- Fidelidad numerica alta frente al BF16: 97,63 % de acuerdo top-1 en WikiText-2 y 98,28 % en el conjunto de chat.
- Comprobacion de respuestas correctas: 7/7 en el test de verificacion del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en macOS: el checkpoint se carga con `mlx_lm` en equipos Apple Silicon y permite mantener conversaciones de texto sin conexion, aprovechando que la cuantizacion de 6 bits conserva un 98,28 % de acuerdo top-1 en el conjunto de chat respecto al BF16.
- Prototipado de aplicaciones de generacion de texto en portatil: con 3,23 GB de pesos, un MacBook con 16 GB de memoria unificada puede cargar el modelo y ejecutar inferencia interactiva para validar prompts y flujos antes de pasar a produccion.
- Evaluacion de calidad de cuantizaciones: las metricas KL y top-1 publicadas permiten comparar 4, 6 y 8 bits y elegir el punto de equilibrio entre memoria y fidelidad para un caso concreto.
- Generacion de texto por lotes en local: el modelo puede procesar tareas de redaccion, resumen o clasificacion textual en entornos sin GPU dedicada, siempre que el rendimiento requerido sea moderado.
- Integracion en pipelines de desarrollo con `mlx-lm`: al ser un checkpoint MLX nativo, se integra en scripts de Python que usan la libreria `mlx_lm` para generar texto de forma programatica.
- Base para ajuste fino ligero en Apple Silicon: el formato MLX y el tamano reducido facilitan experimentos de LoRA o adaptacion de dominio en equipos de desarrollo, aunque la licencia debe revisarse antes de uso comercial.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: alrededor de 3,2 GB solo para los pesos en 6 bits; con cache KV y overhead de ejecucion, se recomienda un minimo de 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3 y M4) con al menos 8 GB de memoria unificada; no esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama de entrada con 8 GB o mas; no aplica a GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` y API de Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Fidelidad vs BF16 | Licencia |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B MLX 6-bit | ~4B | MLX safetensors | 3,23 GB | KL 0,001836; top-1 97,63 % | NVIDIA Nemotron Open Model License |
| Xylolabs Nemotron-3-Nano-4B MLX 4-bit | ~4B | MLX safetensors | 2,24 GB | KL 0,019778; top-1 92,65 % | NVIDIA Nemotron Open Model License |
| Xylolabs Nemotron-3-Nano-4B MLX 8-bit | ~4B | MLX safetensors | 4,22 GB | KL 0,000684; top-1 98,51 % | NVIDIA Nemotron Open Model License |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | safetensors BF16 | no disponible | referencia | NVIDIA Nemotron Open Model License |

No se dispone de datos de otros modelos comparables de 4B fuera de la familia Nemotron 3 Nano en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el modelo es de 4B y no se han publicado evaluaciones de fiabilidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: los pesos se distribuyen bajo NVIDIA Nemotron Open Model License, con condiciones especificas para uso comercial que deben revisarse en el enlace de licencia; el codigo de modelado es Apache-2.0.
- Exclusividad de plataforma: el formato MLX solo es ejecutable en Apple Silicon mediante `mlx-lm`; no es directamente utilizable en GPU NVIDIA ni en entornos x86.
- La cuantizacion de 6 bits introduce una divergencia KL de 0,001836 frente al BF16; para tareas sensibles a precision numerica conviene evaluar la variante de 8 bits.
- El recuento de parametros no esta verificado y procede del nombre del checkpoint; no debe usarse para inferir requisitos exactos de memoria.
- El modelo base es de 2026 segun las fechas del repo; la informacion sobre su entrenamiento y evaluacion es escasa, lo que limita la confianza en despliegues criticos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
