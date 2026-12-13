# ThakiCloud/Qwen-Image-2.1-FewStep-v0.1

## Resumen

Qwen-Image-2.1-FewStep-v0.1 es un conjunto de dos adaptadores LoRA de destilación few-step para el modelo de generación de imágenes Qwen-Image-2.1, desarrollado por ThakiCloud. El objetivo es reducir el coste de inferencia del modelo base: en lugar de los 40 pasos de muestreo que requiere la receta oficial, estos adaptadores permiten generar imágenes en 8 o 5 pasos y sin classifier-free guidance (CFG), manteniendo o mejorando la calidad medida con PickScore.

El modelo base Qwen-Image-2.1 es un transformer de difusión (DiT) de 7B parámetros en configuración single-stream, acoplado a un codificador de texto Qwen3-VL-8B. Los adaptadores se entrenan con DMD2 (Distribution Matching Distillation 2) con simulación hacia atrás sobre el calendario sigma de despliegue, con rango 64 y aplicados sobre las capas de atención y los bloques MLP de imagen de los 32 bloques del transformer. El repositorio ocupa 0,7 GB e incluye dos ficheros safetensors de 335 MB cada uno.

La relevancia práctica es directa: reducir de 40 a 5-8 pasos multiplica el throughput de un pipeline de generación de imágenes sin cambiar el modelo base ni el pipeline de diffusers, solo cargando un LoRA. Según la model card, el adaptador de 8 pasos supera al modelo base a 40 pasos en PickScore (22,47 frente a 22,31) y al adaptador de PrunaAI en el 68% de las comparaciones por prompt. La contrapartida principal es la licencia Qwen Research, no comercial, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=64) sobre DiT single-stream de 7B (Qwen-Image-2.1) con text encoder Qwen3-VL-8B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el base se usa en bfloat16) |
| Idiomas soportados | Entrenado con prompts en ingles, coreano y chino; no se declara cobertura multilingue completa |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | safetensors (dos ficheros de 335 MB, misma estructura de claves que otros LoRA de Qwen-Image-2.1) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 64 aplicados sobre `attn.to_q/k/v/to_out.0` y `img_mlp.gate_layer/proj/out` en los 32 bloques del transformer de difusión del modelo base. La destilación emplea DMD2 con simulación hacia atrás sobre el calendario sigma de despliegue: actualizaciones de fake-score a dos escalas temporales y sin término GAN. Se realizaron 1.200 actualizaciones del generador con batch global de 4 a resolución 1024². Los objetivos de entrenamiento son las propias salidas del modelo base, sin imágenes externas.

El conjunto de prompts de entrenamiento consta de 33.000 ejemplos: prompts detallados estilo FLUX (licencia MIT), prompts cortos estilo SD y prompts sintéticos de renderizado de texto en inglés, coreano y chino (el 8% de los sorteos para el adaptador de 8 pasos). El adaptador de 8 pasos usa la lista de sigmas del propio scheduler base con shift a 1024² (exp(μ)=2,0) sobre una rejilla uniforme; el de 5 pasos usa una lista propia. Ambos se cargan sobre el pipeline de diffusers sin modificar, con `use_dynamic_shifting=False` y `shift=1.0`, y funcionan sin CFG (`true_cfg_scale=1`).

## Capacidades

- Generación de imágenes texto-a-imagen a 1024² en 8 o 5 pasos de muestreo, sin CFG.
- Renderizado de texto en imagen (OCR) con alta fidelidad: 99% de coincidencia exacta en el conjunto de evaluación de 100 prompts.
- Compatibilidad con el pipeline `QwenImage21Pipeline` de diffusers mediante `load_lora_weights`.
- Fusión del LoRA (`fuse_lora()`) y compilación del transformer para reducir latencia.
- Soporte de prompts en inglés, coreano y chino en el entrenamiento; no se garantiza generalización a otros idiomas.
- No cubre edición de imágenes: el modelo base soporta edición con hasta 10 referencias, pero los adaptadores solo se entrenaron y evaluaron en texto-a-imagen.

## Casos de uso

- Generación de imágenes a escala en producción: con 5 pasos y sin CFG, el coste por imagen cae aproximadamente un orden de magnitud frente a los 40 pasos del modelo base, lo que permite servir lotes grandes en una sola GPU.
- Prototipado rápido de conceptos visuales: el adaptador de 5 pasos prioriza el menor tiempo por imagen, adecuado para iterar sobre prompts en herramientas internas de diseño.
- Creación de carteles y rótulos con texto legible: el 99% de coincidencia OCR en el conjunto de evaluación lo hace útil para imágenes que deben contener cadenas concretas ("OPEN LATE", señalética, banners).
- Generación de material gráfico para marketing con texto incrustado: banners, portadas y miniaturas donde el texto debe renderizarse correctamente sin post-edición.
- Pipelines de aumento de datos sintéticos: generación masiva de imágenes a 1024² con semilla fija y bajo coste computacional para entrenar otros modelos.
- Demos interactivas y aplicaciones de baja latencia: al eliminar CFG y reducir pasos, el tiempo de respuesta por imagen se acerca a la interactividad en GPUs de gama alta.
- Sustitución directa del modelo base en flujos existentes de diffusers: al ser un LoRA, se integra sin cambiar el pipeline ni el codificador de texto.

## Benchmarks y rendimiento

Evaluación sobre 500 prompts a 1024² con la misma semilla por prompt: PartiPrompts (200, estratificado), DrawBench (200) y renderizado de texto (100, inglés/coreano/chino). PickScore y CLIP-H son medias sobre las 500 imágenes; el OCR se mide sobre el subconjunto de texto, transcrito con Qwen3-VL-8B y contado como acierto si la cadena solicitada aparece en la transcripción.

| Modelo | Pasos | PickScore | CLIP-H | OCR exacto | CER OCR | Victorias PickScore vs Pruna |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1 (receta oficial) | 40 | 22,31 | 35,02 | 95% | 3,2% | — |
| Qwen-Image-2.1 sin adaptador | 8 | 21,47 | 34,24 | 81% | 9,6% | 17% |
| PrunaAI/Pruna-Qwen-Image-2.1 | 8 | 22,02 | 35,00 | 91% | 4,4% | — |
| Este repo, 8 pasos | 8 | 22,47 | 34,66 | 99% | 0,5% | 68% |
| Qwen-Image-2.1 sin adaptador | 5 | 21,35 | 34,29 | 82% | 10,2% | 14% |
| PrunaAI/Pruna-Qwen-Image-2.1 | 5 | 21,94 | 35,10 | 87% | 6,2% | — |
| Este repo, 5 pasos | 5 | 22,34 | 34,35 | 99% | 0,1% | 69% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base de 7B en bfloat16 requiere en torno a 14-16 GB solo para los pesos del transformer, más el codificador de texto Qwen3-VL-8B y los latentes de imagen. Los adaptadores LoRA añaden 335 MB.
- GPU recomendadas: no especificadas por el autor; por tamaño del base, encajan A100, H100, L40S y RTX 4090.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con el base en bfloat16; en GPUs de 16 GB requeriría cuantización u offloading, no documentado por el autor.
- Despliegue: diffusers (`QwenImage21Pipeline` + `load_lora_weights`), con opción de `fuse_lora()` y compilación del transformer para la ruta más rápida. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no se publican cifras absolutas de tiempo por imagen; la model card solo indica que el adaptador de 5 pasos tiene menor tiempo por imagen que el de 8.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | PickScore | CLIP-H | OCR exacto | Licencia |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1 (base, receta oficial) | DiT 7B | 40 | 22,31 | 35,02 | 95% | Qwen Research (no comercial) |
| PrunaAI/Pruna-Qwen-Image-2.1 | LoRA destilado | 5 / 8 | 21,94 / 22,02 | 35,10 / 35,00 | 87% / 91% | No disponible |
| Este repo (FewStep v0.1) | LoRA destilado r=64 | 5 / 8 | 22,34 / 22,47 | 34,35 / 34,66 | 99% / 99% | Qwen Research (no comercial) |
| ThakiImage-FewStep-v0.2 | LoRA destilado | 5 | No disponible | No disponible | No disponible | Qwen Research (no comercial) |

## Limitaciones y advertencias

- Solo texto-a-imagen: el modelo base soporta edición con hasta 10 referencias, pero la calidad de edición con estos adaptadores no está verificada.
- Los resultados de OCR están parcialmente en distribución: los 100 prompts de evaluación son combinaciones retenidas de portador, estilo y palabra, pero comparten plantillas y vocabulario con los de entrenamiento. Falta una medición fuera de distribución (LongText-Bench).
- CLIP-H por debajo de PrunaAI y del modelo base en ambos adaptadores (34,66 y 34,35 frente a 35,00-35,10), lo que sugiere menor alineación semántica global pese al mejor PickScore.
- Entrenado y evaluado únicamente a 1024²; otras resoluciones no se han probado.
- Licencia Qwen Research (no comercial), heredada del modelo base: restringe el uso comercial del adaptador y del modelo resultante.
- Riesgo de alucinación visual y de texto: aunque el OCR es alto en el conjunto evaluado, no hay garantía de fidelidad en cadenas fuera del vocabulario de entrenamiento.
- Sesgos: no documentados por el autor; al derivar del modelo base, hereda los sesgos de sus datos de entrenamiento.
- El snippet de uso autogenerado de Hugging Face no es correcto: hay que fijar `use_dynamic_shifting=False`, `shift=1.0` y las listas de sigmas propias; de lo contrario la calidad cae.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Model card en coreano: https://huggingface.co/ThakiCloud/Qwen-Image-2.1-FewStep-v0.1/blob/main/MODEL_CARD.ko.md
- Colección de destilación few-step: https://huggingface.co/collections/ThakiCloud/qwen-image-21-few-step-distillation-6ab84f9aeaeed75d3a78e38a
- ThakiImage-FewStep-v0.2: https://huggingface.co/ThakiCloud/ThakiImage-FewStep-v0.2
- ThakiImage-Edit-FewStep-v0.1: https://huggingface.co/ThakiCloud/ThakiImage-Edit-FewStep-v0.1
- Adaptador comparable de PrunaAI: https://huggingface.co/PrunaAI/Pruna-Qwen-Image-2.1
