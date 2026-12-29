# ZerexDev/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

ZerexDev/Qwen-Image-2.1-Uncensored-Omni-Quantized es un conjunto de pesos cuantizados del transformer de un adaptador LoRA de rango 128 (denominado Omni, en su version v0.2) fusionado sobre el modelo base Qwen/Qwen-Image-2.1 a fuerza 1.0. Lo publica el usuario ZerexDev en Hugging Face, aunque la model card hace referencia a ChatR Labs y a Chatr AI como origen del desarrollo y del soporte de computo. El pipeline declarado es text-to-image y tambien cubre edicion de imagenes.

El modelo resuelve dos tareas: generacion de imagen a partir de texto y edicion de imagenes guiada por instrucciones, con la particularidad de que el adaptador se ha entrenado para retirar las restricciones de contenido del modelo base (etiqueta "uncensored"). La relevancia practica inmediata es el empaquetado: el repositorio distribuye 13 variantes cuantizadas (GGUF de BF16 a Q4_0, FP8, INT8 ConvRot, NVFP4, FP8 torchao, NF4 e INT8 bitsandbytes) pensadas para ComfyUI y Diffusers, ademas de LoRAs Turbo de 4 y 8 pasos que reducen la inferencia frente a los 35 pasos con CFG 5.0 estandar.

El repositorio ocupa 187,0 GB porque agrupa todas las variantes. Los pesos publicados corresponden solo al transformer: el codificador de texto, el procesador y el VAE no se incluyen y deben tomarse del repositorio del modelo base. No se dispone de datos publicados sobre numero de parametros, longitud de contexto ni arquitectura interna del transformer en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer del pipeline de difusion de Qwen-Image-2.1; no se detalla en la informacion) |
| Parametros totales | no disponible (el recuento de parametros del Hub figura sin verificar y no debe inferirse del tamano del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q4_0), FP8, INT8 ConvRot, NVFP4, FP8 (torchao), NF4 e INT8 (bitsandbytes) |
| Idiomas soportados | no disponible (prompts en texto; la model card no lista idiomas) |
| Licencia | qwen-research ("other", enlazada al fichero LICENSE del repo) |
| Formato de pesos | safetensors y GGUF (libreria diffusers; tambien workflows de ComfyUI) |
| Modelo base | Qwen/Qwen-Image-2.1 (relacion: quantized) |
| Adaptador aplicado | LoRA Omni de rango 128, fusionado a fuerza 1.0 antes de cuantizar |
| Modos de inferencia | 35 pasos con CFG 5.0; Turbo con LoRA de 8 pasos (CFG 1.0) y de 4 pasos (CFG 1.0) |
| Tamano del repositorio | 187,0 GB (todas las variantes) |
| Descargas y likes | 0 descargas, 0 likes en el momento de la consulta |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del transformer ni la composicion del corpus de entrenamiento o preentrenamiento del modelo base Qwen-Image-2.1. Lo que si se detalla es el procedimiento de adaptacion: se parte de Qwen/Qwen-Image-2.1, se fusiona un adaptador LoRA Omni de rango 128 a fuerza 1.0 y el transformer resultante se cuantiza en distintas precisiones. La version v0.2 del adaptador se centra, segun la model card, en una anatomia mas natural y en una adherencia mas fiel a las palabras clave del prompt.

El repositorio va acompanado de LoRAs Turbo independientes: uno de 8 pasos (CFG 1.0) que la model card cifra en unas 6-7 veces mas rapido que 35 pasos con CFG 5.0, y uno de 4 pasos (CFG 1.0) publicado el 2026-11-30. Los workflows de ComfyUI de v0.2 indican el sampler `er_sde` con el scheduler `simple`. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni etapas de RLHF/DPO para este modelo.

## Capacidades

- Generacion de imagenes a partir de descripciones en texto (pipeline text-to-image).
- Edicion de imagenes guiada por instrucciones (la model card la etiqueta como image-editing y reporta puntuaciones en GEdit-Bench).
- Control de identidad en la edicion, evaluado de forma explicita en el estandar de evaluacion publicado.
- Generacion acelerada en 8 o 4 pasos con los LoRAs Turbo y CFG 1.0, util para iteracion rapida y para despliegue con baja latencia.
- Despliegue en ComfyUI (varios formatos GGUF, FP8, INT8 ConvRot y NVFP4) y en Diffusers (FP8 torchao, NF4, INT8 bitsandbytes).
- Generacion sujeta a la advertencia de contenido out-of-distribution del modelo base.
- No se declaran capacidades de vision de entrada, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Edicion de imagenes por instrucciones: tomar una imagen existente y aplicar cambios descritos en texto (cambios de estilo, elementos, composicion) usando los pesos cuantizados en Diffusers o los workflows de ComfyUI.
- Generacion rapida de variantes creativas: con el LoRA Turbo de 4 u 8 pasos y CFG 1.0, producir borradores de imagen en una fraccion del tiempo de los 35 pasos estandar, util para proyectos con muchas iteraciones de prompt.
- Prototipado en GPUs de consumo: las variantes GGUF Q4_K_M o Q5_K_M reducen el peso del transformer a unos pocos GB, permitiendo probar el pipeline en ComfyUI en equipos domesticos.
- Flujos de diseno y branding: generar fondos, ilustraciones y conceptos visuales para revision interna; el adaptador Omni esta entrenado para adherirse a palabras clave concretas del prompt.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio compara 13 builds distintos (GGUF, FP8, INT8, NVFP4, NF4) sobre el mismo transformer, lo que sirve para medir perdida de calidad frente a latencia y VRAM.
- Evaluacion reproducible de edicion e identidad: el repositorio publica en `github.com/chatrlabs/omni-eval` el codigo y el estandar de evaluacion para reproducir sus puntuaciones General SFW, GEdit-Bench e identidad, util en revisiones tecnicas comparadas.
- Automatizacion local en ComfyUI: integrar los workflows publicados en pipelines de generacion por lotes en local o en estaciones de trabajo para tareas internas de edicion de imagen.

## Benchmarks y rendimiento

La model card indica que el 2026-11-13 se publicaron resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, que el 2026-12-02 se publico un `LEADERBOARD.md` comparando el modelo de 8 pasos con otros modelos abiertos que hacen text-to-image y edicion, y que el 2026-12-04 se abrio el codigo de evaluacion en `github.com/chatrlabs/omni-eval`. Sin embargo, las cifras concretas no se incluyen en la informacion proporcionada.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| General SFW | no disponible |
| GEdit-Bench | no disponible |
| Identidad | no disponible |
| Resto (pasos 32.000 y 90.000) | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. El tamano de fichero de cada variante da una cota inferior del espacio de pesos del transformer: BF16 GGUF 14,23 GB, Q8_0 7,69 GB, Q6_K 6,00 GB, Q5_K_M 5,21 GB; el resto de variantes (Q4_K_M, Q4_0, FP8, INT8 ConvRot, NVFP4, FP8 torchao, NF4) no aparecen con tamano en la informacion proporcionada. A esos pesos hay que sumar el codificador de texto, el procesador y el VAE, que se toman del modelo base y no se incluyen en este repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; las variantes GGUF Q4-Q5 y las variantes NVFP4/NF4/FP8 indican una intencion clara de acercar el modelo a GPUs de menor memoria, pero no hay una lista de GPUs validada en la informacion.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot y NVFP4) y Diffusers (FP8 torchao, NF4 e INT8 bitsandbytes, ademas de la carpeta BF16 para Diffusers). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: la model card afirma que el LoRA Turbo de 8 pasos, con CFG 1.0, es aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0; no se publican tiempos absolutos ni medidas de throughput.
- Precaucion de memoria: el repositorio completo pesa 187,0 GB, por lo que no es necesario descargarlo entero; conviene clonar o bajar solo la variante y el formato elegidos.

## Comparativa con modelos similares

No hay datos numericos publicados en la informacion proporcionada para comparar directamente este modelo con la version no cuantizada de Qwen-Image-2.1 ni con otros modelos de texto-a-imagen que hagan edicion. La model card menciona un `LEADERBOARD.md` con ese comparativo, pero su contenido no figura en el material facilitado.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZerexDev/Qwen-Image-2.1-Uncensored-Omni-Quantized | no disponible | no disponible | no disponible | qwen-research | Hugging Face, 13 builds cuantizados |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | no disponible | qwen-research (segun este repo) | Hugging Face |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1 (companero) | no disponible | no disponible | no disponible | no disponible | Hugging Face (LoRA) |
| Otros modelos abiertos de texto-a-imagen y edicion del leaderboard | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `qwen-research` (declarada como "other" en el Hub, con fichero LICENSE propio): conviene revisar las condiciones antes de cualquier uso productivo o comercial; la model card no detalla los terminos.
- Repositorio parcial: solo incluye los pesos del transformer cuantizados; sin el codificador de texto, el procesador y el VAE del repositorio base, los ficheros no son autosuficientes.
- Procedencia: los pesos estan publicados bajo el usuario ZerexDev pero la model card y los enlaces remiten a ChatR Labs y Chatr AI; el repo aparece con 0 descargas y 0 likes y se creo el mismo dia de la consulta, lo que reduce la trazabilidad frente a publicaciones consolidadas.
- Contenido no censurado: el adaptador se ha entrenado para retirar restricciones, por lo que la salida puede incluir contenido no apto para todos los publicos; no hay filtros incluidos.
- Sesgo y alucinacion: no hay datos publicados sobre sesgos demograficos ni sobre tasas de fallo; como modelo generativo de imagen puede producir artefactos, anatomias incorrectas y resultados que no respetan el prompt.
- Los LoRAs Turbo priorizan velocidad sobre fidelidad: la model card indica que las versiones Turbo tienen algo menos de adherencia al prompt y textura que las de 35 pasos, y recomienda valorar esa compensacion.
- Carencias de especificacion: no hay datos sobre numero de parametros, arquitectura, resoluciones soportadas, idiomas de los prompts ni contextos maximos; cualquier planificacion de recursos deberia validarse midiendo en el entorno propio.
- Algunos formatos requieren kernels o librerias especificas (NVFP4, FP8 torchao, INT8 ConvRot, NF4/INT8 bitsandbytes); fuera de ComfyUI o Diffusers con esas dependencias no hay soporte documentado.
- El recuento de parametros del Hub esta marcado como no verificado; no debe usarse para estimar el tamano de los pesos ni la VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZerexDev/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Version v0.2 (carpeta de builds): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2
- Repositorio companero de LoRA: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/tree/main/omni_v0.2
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Playground: https://thechatr.ai/playground
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de evaluacion: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard (referenciado en la model card): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/LEADERBOARD.md
- Metodologia de benchmark (referenciada): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/BENCHMARK_METHOD.md
- Workflows ComfyUI (v0.2): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2/ComfyUI_workflows
