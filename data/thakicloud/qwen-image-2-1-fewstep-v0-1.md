# ThakiCloud/Qwen-Image-2.1-FewStep-v0.1

## Resumen

Qwen-Image-2.1-FewStep-v0.1 es un conjunto de dos adaptadores LoRA (rango 64) desarrollados por ThakiCloud que destilan el modelo de generacion de imagen a texto Qwen/Qwen-Image-2.1 para reducir el numero de pasos de inferencia de 40 a 8 o 5 sin necesidad de CFG (classifier-free guidance). El modelo base es un DiT single-stream de 7B parametros acompanado de un codificador de texto Qwen3-VL-8B, y los adaptadores se cargan sobre el pipeline de diffusers sin modificar la arquitectura subyacente.

La relevancia de esta ficha radica en que propone una alternativa de inferencia rapida para Qwen-Image-2.1 manteniendo, segun sus autores, una calidad superior a la del modelo base a 40 pasos en PickScore y superando a los adaptadores de PrunaAI en los conjuntos de prompts evaluados. El metodo empleado es DMD2 (distribution matching distillation) con simulacion hacia atras sobre el schedule sigma de despliegue, sin termino GAN.

El repositorio ocupa 0,7 GB e incluye dos ficheros safetensors de 335 MB cada uno (`qif_qwen_image_2.1_8step_v0.1.safetensors` y `qif_qwen_image_2.1_5step_v0.1.safetensors`). La licencia es Qwen Research License (no comercial), heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=64) sobre DiT single-stream de 7B + codificador de texto Qwen3-VL-8B |
| Parametros totales | No disponible para los adaptadores (el modelo base tiene 7B en el DiT) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible (prompts de entrenamiento en ingles, coreano y chino) |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | safetensors (dos ficheros de 335 MB cada uno) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre las capas `attn.to_q/k/v/to_out.0` e `img_mlp.gate_layer/proj/out` de los 32 bloques del transformer del modelo base Qwen-Image-2.1, con rango 64. El entrenamiento emplea DMD2 con simulacion hacia atras sobre el schedule sigma de despliegue, actualizaciones de fake-score a dos escalas temporales y sin termino GAN. Se realizaron 1.200 actualizaciones del generador con batch global de 4 a resolucion 1024x1024.

El conjunto de prompts de entrenamiento consta de 33.000 ejemplos: prompts detallados estilo FLUX (licencia MIT), prompts cortos estilo SD y prompts sinteticos de renderizado de texto en ingles, coreano y chino (el 8% de las muestras para el adaptador de 8 pasos). Los objetivos de destilacion son el propio modelo base, sin imagenes externas. El adaptador de 8 pasos usa una lista sigma derivada del shift del scheduler base a 1024x1024 (exp(mu)=2,0) sobre una rejilla uniforme; el de 5 pasos emplea una lista sigma propia.

## Capacidades

- Generacion de imagen a texto (text-to-image) a 1024x1024 con 8 o 5 pasos de inferencia sin CFG.
- Renderizado de texto en imagen en ingles, coreano y chino (evaluado con OCR sobre 100 prompts).
- Carga directa sobre el pipeline `QwenImage21Pipeline` de diffusers mediante `load_lora_weights`.
- Compatibilidad con fusion de LoRA (`pipe.fuse_lora()`) y compilacion del transformer para reducir latencia.
- No soporta edicion de imagen con el adaptador cargado (no verificado por el autor).
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Generacion rapida de imagenes en produccion: el adaptador de 5 pasos permite obtener imagenes a 1024x1024 con un coste de inferencia muy inferior al del modelo base a 40 pasos, adecuado para pipelines donde la latencia es critica.
- Renderizado de carteles y rotulos con texto: los prompts de renderizado de texto en ingles, coreano y chino permiten generar carteles con cadenas legibles, util para prototipado de diseno grafico.
- Exploracion creativa iterativa: al reducir el numero de pasos, el usuario puede generar muchas variaciones por prompt en menos tiempo, lo que facilita la seleccion de semillas y estilos.
- Generacion de ilustraciones para articulos o documentacion: a 8 pasos con PickScore superior al base a 40 pasos, es adecuado para contenido editorial donde se prioriza calidad percibida sobre fidelidad literal al prompt.
- Prototipado de interfaces y mockups: la resolucion 1024x1024 y la carga como LoRA sobre diffusers permiten integrar el modelo en herramientas internas de diseno sin cambiar el pipeline existente.
- Evaluacion comparativa de tecnicas de destilacion: al estar publicados los ficheros safetensors y las listas sigma, sirve como referencia reproducible para investigacion en destilacion few-step.
- Generacion de fondos y texturas para videojuegos o aplicaciones: la inferencia sin CFG simplifica el pipeline y reduce el consumo de VRAM frente al modelo base a 40 pasos.

## Benchmarks y rendimiento

Evaluacion sobre 500 prompts a 1024x1024 con la misma semilla por prompt: PartiPrompts (200, estratificado), DrawBench (200) y renderizado de texto (100, en/ko/zh). PickScore y CLIP-H son medias sobre las 500 imagenes; OCR se mide sobre el subconjunto de renderizado de texto, transcrito por Qwen3-VL-8B y contado como acierto cuando la cadena solicitada aparece en la transcripcion.

| Modelo | Pasos | PickScore | CLIP-H | OCR exacto | OCR CER | PickScore win vs Pruna (mismos pasos) |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1 (receta oficial) | 40 | 22,31 | 35,02 | 95% | 3,2% | — |
| Qwen-Image-2.1 sin adaptador | 8 | 21,47 | 34,24 | 81% | 9,6% | 17% |
| PrunaAI/Pruna-Qwen-Image-2.1 | 8 | 22,0 | No disponible | No disponible | No disponible | — |

El autor indica que los adaptadores superan al modelo base a 40 pasos en PickScore y a los adaptadores de PrunaAI en todos los conjuntos de prompts medidos, pero la tabla proporcionada en la model card esta truncada y no incluye las filas completas de los adaptadores de 8 y 5 pasos ni los valores de CLIP-H y OCR de PrunaAI. No se ha comparado con el modelo oficial `Qwen/Qwen-Image-2.1-Turbo` (8 pasos con schedule integrado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 7B parametros en el DiT mas el codificador de texto Qwen3-VL-8B, por lo que se requiere una GPU con al menos 16-24 GB en bfloat16 para cargar ambos componentes.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, cabria en A100, H100, RTX 4090 y RTX A6000.
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) en bfloat16; no confirmado por el autor.
- Opciones de despliegue: diffusers con `QwenImage21Pipeline`, carga de LoRA con `load_lora_weights`, fusion con `fuse_lora()` y compilacion del transformer (`torch.compile`).
- Latencia y throughput estimados: no disponibles. El autor menciona que el adaptador de 5 pasos ofrece menor tiempo por imagen que el de 8 pasos, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1-FewStep-v0.1 (8 pasos) | LoRA r=64 sobre DiT 7B | 8 | 1024x1024 | PickScore superior al base a 40 pasos segun el autor | Qwen Research (no comercial) | Hugging Face, diffusers |
| Qwen-Image-2.1 (base) | DiT 7B + Qwen3-VL-8B | 40 | 1024x1024 | PickScore 22,31; CLIP-H 35,02; OCR 95% | Qwen Research (no comercial) | Hugging Face, diffusers |
| PrunaAI/Pruna-Qwen-Image-2.1 | LoRA sobre Qwen-Image-2.1 | 5 y 8 | 1024x1024 | PickScore 22,0 a 8 pasos | No disponible | Hugging Face |
| Qwen/Qwen-Image-2.1-Turbo | No disponible | 8 | 1024x1024 | No comparado por el autor | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo text-to-image: el modelo base soporta edicion de imagen con hasta 10 referencias, pero los adaptadores se entrenaron y evaluaron solo en T2I; la calidad de edicion con el adaptador cargado no esta verificada.
- Los numeros de OCR son parcialmente in-distribution: los 100 prompts de evaluacion de renderizado de texto son combinaciones retenidas de portador, estilo y palabra, pero comparten plantillas y vocabulario con los prompts de entrenamiento. Falta una medicion fuera de distribucion (LongText-Bench).
- CLIP-H por debajo de PrunaAI y del modelo base, segun reconoce el propio autor.
- Licencia Qwen Research License (no comercial), heredada del modelo base: restringe el uso comercial.
- Resolucion de entrenamiento 1024x1024; otras resoluciones no estan probadas.
- Requiere usar la lista sigma especifica del adaptador y desactivar `use_dynamic_shifting` en el scheduler; el snippet autogenerado de Hugging Face no lo hace y produce imagenes fuera de schedule.
- No se ha comparado con el modelo oficial Qwen/Qwen-Image-2.1-Turbo, por lo que no hay afirmacion sobre cual es mejor.
- Riesgo de alucinacion en texto renderizado: el OCR exacto a 8 pasos sin adaptador es del 81% frente al 95% del base a 40 pasos.
- No hay datos publicados de sesgos, idiomas soportados mas alla de los prompts de entrenamiento, ni de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1
- Model card en coreano: https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Coleccion Qwen-Image-2.1 Few-Step Distillation: https://huggingface.co/collections/ThakiCloud/qwen-image-21-few-step-distillation-6ab84f9aeaeed75d3a78e38a
- Modelo relacionado ThakiImage-FewStep-v0.2: https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2
- Modelo relacionado ThakiImage-Edit-FewStep-v0.1: https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1
