# vdaular/comfy-MiniMax-H3-workflows

## Resumen

Este repositorio no contiene un modelo de IA en sentido estricto, sino una coleccion de workflows de ComfyUI optimizados para el modelo de generacion de video MiniMax-H3. El autor, vdaular, publica ficheros JSON de grafos de ComfyUI que orquestan inferencia en INT8, atencion sparse nativa, aceleradores como Spectrum y DMAD, LoRAs de destilacion de Pika Labs y utilidades de refinado, edicion y conversion texto-a-voz sobre el modelo base MiniMax-H3.

La relevancia de esta coleccion radica en que empaqueta configuraciones listas para ejecutar localmente tareas de image-to-video, reference-to-video, transiciones entre clips, edicion de video, refinado facial y de manos, y sintesis de voz, incorporando tecnicas de optimizacion (block sparse attention, Veda Sparse Attention, cuantizacion INT8) orientadas a reducir el consumo de VRAM frente a configuraciones en mayor precision.

El modelo subyacente, MiniMax-H3, se distribuye a traves de Comfy-Org/MiniMax-H3 y aqui se consume mediante la libreria minimax-h3 dentro de ComfyUI, con integracion documentada de llama.cpp y comfyui-llamacpp. La coleccion esta pensada para usuarios que ya disponen del modelo base y buscan flujos de trabajo reproducibles para produccion de video y audio local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (workflows para el modelo de video MiniMax-H3; el repositorio no describe la arquitectura interna del modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los workflows mencionan "Context Windows" y "Context Chain" para generar videos de 15+ segundos en un solo chunk, pero no se especifica la ventana en tokens) |
| Tipos de cuantizacion | INT8 (pesos del modelo base); el repositorio no detalla otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible para el modelo; los workflows son ficheros JSON de ComfyUI y las LoRAs se distribuyen como .safetensors |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna de MiniMax-H3 ni sobre su proceso de entrenamiento en la informacion disponible. El repositorio se limita a describir los componentes de orquestacion: atencion block sparse nativa de ComfyUI, Veda Sparse Attention como optimizacion opcional de atencion, el sampler Spectrum, los adaptadores destilados DMAD (Distribution Matching as Adversarial Distillation) con variantes de 4 y 8 pasos, y la familia Pika H3 Flex Turbo LoRA con variantes de 2 pasos (draft), 4 pasos (fast), 8 pasos (HD) y rank-32 lite para FL2VA y Ref2VA.

Como innovaciones tecnicas destacables, la coleccion integra destilacion por pasos (few-step distillation) para acelerar la generacion, atencion sparse para reducir coste computacional, y un esquema de Context Chain que permite generar videos de mas de 15 segundos en un unico chunk mediante ventanas de contexto encadenadas. Tambien incorpora refinado con seleccion de region y sujeto, y enmascarado nativo con SAM 3.1 en tiempo real para edicion de video.

## Capacidades

- Generacion de video image-to-video (I2V) con control first-last-frame (FLF) y extension (Extend).
- Generacion de video guiada por referencias (reference-to-video, R2V) con LoRA de referencia opcional.
- Generacion de transiciones entre dos videos (Bridge).
- Edicion de video todo-en-uno con recorte tipo filmstrip, enmascarado nativo SAM 3.1 y LoRA de efectos visuales (vfx_lora / vfx_edit).
- Refinado de rostros y manos con seleccion de region, rango y sujeto en escenas con multiples personas.
- Sintesis de voz (text-to-speech) en modo solo audio.
- Control mediante ControlNet Union V2V con preprocesadores OpenPose, Canny y Depth.
- Upscaling latente en segunda pasada y deflicker de video.
- Generacion de video de formato largo (15+ segundos) en un solo chunk mediante Context Chain.
- Aceleracion opcional mediante block sparse attention, Veda Sparse Attention, Spectrum, DMAD y Pika H3 Flex Turbo LoRA.
- Integracion con llama.cpp y comfyui-llamacpp segun las referencias del repositorio.

## Casos de uso

- Produccion de clips image-to-video para redes sociales: el workflow FLF/I2V permite partir de una imagen inicial y una final para generar una animacion coherente, con upscaling latente para mejorar la resolucion final.
- Creacion de transiciones entre escenas en montaje: el workflow Bridge genera un video intermedio que conecta el video A con el video B, util para inserts y transiciones en edicion.
- Edicion de video con segmentacion: el workflow All-in-One Video Edit combina recorte filmstrip, enmascarado SAM 3.1 en tiempo real y vfx_lora para sustituir o retocar elementos de un clip sin salir de ComfyUI.
- Refinado de planos con personas: el workflow Refiner permite mejorar rostros y manos seleccionando region y sujeto, lo que resulta util en planos con varios personajes donde el modelo base puede degradar detalles.
- Generacion de video de formato largo: el workflow Context Chain Ref2VA produce clips de 15 o mas segundos en un solo chunk, adecuado para demos, teasers o contenido narrativo breve.
- Doblaje y locucion automatizada: el workflow TTS genera audio de voz a partir de texto, que puede combinarse con los clips generados para producir piezas audiovisuales completas.
- Iteracion rapida en prototipado: el uso de DMAD de 4 pasos o Pika H3 Flex Turbo LoRA de 2 pasos permite generar borradores veloces antes de lanzar una pasada final en 8 pasos con mayor fidelidad.
- Control estructural de video: ControlNet Union V2V con OpenPose, Canny o Depth permite guiar la generacion segun la pose, los bordes o la profundidad de un video de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; el repositorio indica que los pesos INT8 reducen los requisitos de memoria frente a configuraciones de mayor precision, pero no cuantifica el consumo.
- GPU recomendadas: no disponible. El autor no especifica modelos concretos de GPU.
- Compatibilidad con GPU de consumo: no confirmada; la reduccion de memoria por INT8 sugiere que podria ejecutarse en GPUs de consumo con VRAM suficiente, pero no se aportan datos.
- Opciones de despliegue: ComfyUI (entorno principal), con integracion de llama.cpp y comfyui-llamacpp; no se mencionan vLLM, TGI, Ollama ni llama.cpp como motores de inferencia del modelo de video.
- Latencia y throughput: no disponibles; el autor senala que la velocidad depende de la GPU, el backend de atencion, la configuracion de muestreo y las optimizaciones activadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio contiene workflows, no pesos del modelo; requiere descargar MiniMax-H3 desde Comfy-Org/MiniMax-H3 y las LoRAs y adaptadores desde sus repositorios respectivos.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- No se especifican idiomas soportados, lo que impide garantizar calidad multilingue en la generacion de voz o texto.
- El rendimiento y la calidad dependen fuertemente de la GPU, el backend de atencion y los pasos de muestreo; el autor advierte que los ajustes de pasos, schedules y fuerza de LoRA pueden requerir calibracion manual.
- Mezclar varias LoRAs de aceleracion (DMAD, Pika H3 Flex Turbo) puede degradar la calidad; el autor recomienda no apilar aceleradores en conflicto.
- Riesgo de alucinacion visual y artefactos en rostros y manos en escenas complejas, mitigable parcialmente con el workflow Refiner.
- La generacion de video de formato largo mediante Context Chain puede introducir inconsistencias entre ventanas de contexto.
- No hay datos publicados de benchmarks, latencia ni consumo de VRAM, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vdaular/comfy-MiniMax-H3-workflows
- Modelo base MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Spectrum (ComfyUI-Spectrum-MiniMax-H3): https://github.com/xmarre/ComfyUI-Spectrum-MiniMax-H3
- DMAD (repositorio): https://github.com/Yzmblog/DMAD
- DMAD (Hugging Face): https://huggingface.co/ZhengmingYu/DMAD
- Pika H3 Flex Turbo LoRA: https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA
- Veda Sparse Attention (Minimax-H3-R2V): https://huggingface.co/Veda-Sparse/Minimax-H3-R2V
