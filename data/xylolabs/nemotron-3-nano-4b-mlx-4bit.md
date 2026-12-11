# Xylolabs/Nemotron-3-Nano-4B-MLX-4bit

## Resumen

Nemotron-3-Nano-4B-MLX-4bit es una cuantizacion en 4 bits del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. Se trata de una conversacion de pesos orientada a inferencia local eficiente: el repositorio ocupa 2,3 GB y contiene 3.973.556.832 parametros, lo que corresponde a un modelo denso de aproximadamente 4.000 millones de parametros.

El modelo base emplea la arquitectura `nemotron_h` de NVIDIA, una familia que combina capas de atencion con mecanismos de estado (hibrida) y que se distribuye bajo la NVIDIA Nemotron Open Model License. Esta version concreta aplica una tecnica de cuantizacion denominada Full-Hessian Block-OBS combinada con GPTQ intra-bloque, incluyendo un refit de `lm_head`, para reducir el peso a 4 bits manteniendo una fidelidad alta respecto al modelo BF16 de referencia.

Su relevancia actual reside en la posibilidad de ejecutar un modelo conversacional de ~4B en Macs con memoria unificada moderada, con una perdida de calidad medida y documentada (KL de 0,0198 en WikiText-2 y 92,65 % de acuerdo top-1 con el modelo original). Es una opcion practica para prototipado y despliegue local en el ecosistema MLX, no para servidores GPU tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (`nemotron_h`), transformer hibrido con atencion y mecanismos de estado; pesos en formato MLX |
| Parametros totales | 3.973.556.832 (~3,97 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (este repo); el autor publica tambien variantes 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (los ficheros de codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` bajo Apache-2.0) |
| Formato de pesos | safetensors en formato MLX (cuantizacion 4-bit), libreria `mlx` |
| Tamano del repo | 2,3 GB (pesos 4-bit: 2,24 GB) |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (commit `dfaf35de`) |
| Metodo de cuantizacion | Full-Hessian Block-OBS + GPTQ intra-bloque, con refit de `lm_head` |
| Fecha de publicacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 emplea la arquitectura `nemotron_h`, una propuesta hibrida que combina bloques de atencion con capas de estado (del tipo SSM/Mamba) para reducir el coste computacional en secuencias largas. Esta version no reentrena el modelo: parte de los pesos BF16 del autor original y aplica una cuantizacion post-entrenamiento. El detalle del dataset de entrenamiento, el numero de tokens y las fases de alineacion (RLHF/DPO) no se recogen en la informacion disponible y deben consultarse en la model card del modelo base.

La innovacion tecnica de esta publicacion es el procedimiento de cuantizacion: Full-Hessian Block-OBS combinado con GPTQ intra-bloque, que aproxima la matriz Hessiana por bloques para minimizar el error de reconstruccion capa a capa, y ademas aplica un refit especifico sobre `lm_head` para preservar la distribucion de logits. El autor reporta metricas de fidelidad frente al modelo BF16 de referencia (control self-KL de 0,000000), incluyendo KL en WikiText-2, en un conjunto de chat y en un conjunto held-out, junto con el acuerdo top-1 y una comprobacion de respuesta (7/7).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Nemotron-3-Nano.
- Capacidad de codigo y matematicas: no documentada explicitamente en la informacion disponible, aunque es esperable en un modelo de instrucciones de esta familia; debe validarse con pruebas propias.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas no se declaran en el repo).
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el repo solo declara generacion de texto.
- Ejecucion nativa en Apple Silicon mediante MLX, con pesos ya cuantizados listos para cargar.

## Casos de uso

- Prototipado local en Mac: cargar el modelo con MLX en un Mac con memoria unificada suficiente permite iterar sobre prompts y flujos conversacionales sin depender de la nube, gracias a los 2,24 GB de pesos en 4 bits.
- Asistentes conversacionales de escritorio: integrable en aplicaciones macOS nativas que usen MLX como backend, ofreciendo respuestas multi-turno con baja huella de memoria.
- Generacion de texto en el dispositivo (on-device): util para procesar texto sensible sin enviarlo a servidores externos, ya que todo el calculo ocurre localmente.
- Evaluacion de calidad de cuantizacion: sirve como referencia practica para comparar 4/6/8 bits del mismo modelo base usando las metricas KL y top-1 publicadas por el autor.
- Filtrado y resumen de documentos: con un modelo de ~4B es viable resumir correos, notas o articulos en local para flujos personales o de pequeno equipo.
- Base para fine-tuning ligero o experimentacion: al estar en formato MLX y safetensors, puede servir de punto de partida para adaptaciones con LoRA en hardware Apple.
- Demos y pruebas de concepto: su tamano reducido permite desplegar prototipos en portatiles sin GPU dedicada, acelerando la validacion de ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval). Se recogen a continuacion:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los pesos 4-bit ocupan 2,24 GB; con overhead de runtime MLX y cache KV, se recomienda un minimo de 4-6 GB de memoria unificada disponible.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA/AMD tradicionales.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables directamente a este repo; para esas plataformas habria que usar el modelo base BF16 o una cuantizacion GGUF/AWQ equivalente.
- Cabe en consumer hardware: si, en Macs con 8 GB o mas de memoria unificada; en modelos con 16 GB o mas hay margen holgado para contextos largos.
- Despliegue: runtime MLX (`mlx-lm`); no compatible de forma nativa con vLLM, llama.cpp, Ollama o TGI, que requieren otros formatos de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-MLX-4bit | ~3,97 B | no disponible | MLX 4-bit | NVIDIA Nemotron Open Model License | Hugging Face (36 descargas) |
| Xylolabs Nemotron-3-Nano-4B-MLX-6bit | ~3,97 B | no disponible | MLX 6-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs Nemotron-3-Nano-4B-MLX-8bit | ~3,97 B | no disponible | MLX 8-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~3,97 B | no disponible | safetensors BF16 | NVIDIA Nemotron Open Model License | Hugging Face (modelo base) |

Las tres variantes de Xylolabs comparten arquitectura y licencia; la diferencia esta en el tamano (2,24 / 3,23 / 4,22 GB) y en la fidelidad medida (KL de 0,0198 / 0,0018 / 0,0007). La version BF16 es la referencia de maxima calidad y mayor peso. No se dispone de datos para comparar con modelos de otros autores de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: el 4-bit reduce el acuerdo top-1 al ~92-93 % respecto al BF16; para tareas sensibles a la precision (codigo, matematicas, extraccion de datos) puede ser preferible la variante 6-bit u 8-bit.
- Sesgos: no documentados en la informacion disponible; al heredar del modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Alucinacion: riesgo inherente a los modelos generativos de ~4B; no hay evaluaciones especificas de factualidad en la informacion disponible.
- Idiomas: no se declaran los idiomas soportados; no se puede garantizar un buen rendimiento en castellano sin pruebas propias.
- Contexto: la longitud de contexto no esta documentada en este repo; debe consultarse la model card del modelo base.
- Licencia: NVIDIA Nemotron Open Model License, que no es una licencia de codigo abierto estandar; conviene revisar sus terminos antes de uso comercial. Los ficheros de codigo acompanantes son Apache-2.0.
- Portabilidad: los pesos MLX solo se ejecutan en el ecosistema MLX (Apple); no son directamente utilizables en vLLM, llama.cpp, Ollama o TGI.
- Madurez: el repo tiene muy pocas descargas (36) y cero likes, por lo que la validacion comunitaria es practicamente inexistente.
- Fecha de publicacion futura (2026-12-07): conviene verificar la vigencia y posibles actualizaciones del repo antes de integrarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Metricas completas: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de la herramienta de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
