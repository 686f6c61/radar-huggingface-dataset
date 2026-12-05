# SynthFairCLIP/clip-vit-base-patch16-hybrid-s1.28b

## Resumen

`clip-vit-base-patch16-hybrid-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sintéticos demográficamente equilibrados reduce el sesgo social en modelos visión-lenguaje. Se trata de la variante "hybrid", entrenada sobre 1.280 millones de muestras vistas, en la que aproximadamente el 25 % de los pares imagen-texto con caras del conjunto base de DataComp-large fueron sustituidos por imágenes sintéticas acompañadas de pies de foto editados que nombran explícitamente un grupo demográfico.

El modelo emplea la arquitectura estándar CLIP (ViT-B/16 a 224 px con codificador de texto transformer) y se distribuye a través de la librería `open_clip`. Su propósito es exclusivamente de investigación: evaluar empíricamente hipótesis sobre mitigación de sesgo mediante aumentación sintética, no su uso en producción.

Es relevante ahora porque los resultados publicados por los autores contradicen la hipótesis de partida: el modelo no es consistentemente menos sesgado que la línea base y, además, presenta un comportamiento patológico grave (asigna etiquetas relacionadas con crímenes al 97 % de caras reales en la evaluación FairFace), por lo que los autores advierten explícitamente contra cualquier aplicación que involucre personas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (vision transformer base, patch 16, 224 px) + codificador de texto transformer |
| Parámetros totales | no disponible (ViT-B/16 estándar, del orden de 150 M; no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CLIP usa contexto de texto corto, típicamente 77 tokens; no confirmado) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión completa; compatible con cuantización vía herramientas externas) |
| Idiomas soportados | no disponible (los pies de foto no ingleses fueron traducidos al inglés durante la edición) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP original con un vision transformer ViT-B/16 a resolución 224 px y un codificador de texto transformer, entrenado con el código de entrenamiento de DataComp sobre OpenCLIP. El entrenamiento se realizó desde cero con 1.280 millones de muestras vistas, batch global de 8.192 (128 GPUs), learning rate de 5e-4, 500 pasos de warm-up, schedule coseno, weight decay de 0,2, precisión mixta y semilla 0.

Los datos de entrenamiento parten del subconjunto filtrado por CLIP-score de DataComp-large (unos 400 millones de pares reales, con caras difuminadas según la descarga por defecto de DataComp). En la variante hybrid, cada par que contiene caras (aproximadamente el 25 %) se sustituye por una imagen sintética y un pie de foto editado que nombra un grupo demográfico; el proceso de edición también tradujo al inglés muchos pies de foto no ingleses. No se menciona RLHF ni DPO (no aplica a un modelo contrastivo imagen-texto). La innovación metodológica es precisamente el diseño experimental de sustitución de datos, no una innovación arquitectónica.

## Capacidades

- Clasificación zero-shot de imágenes mediante comparación con prompts de texto.
- Recuperación imagen-texto y texto-imagen (retrieval) en bancos tipo Flickr30k y MSCOCO.
- Representaciones conjuntas imagen-texto reutilizables como backbone para tareas downstream.
- Evaluación de sesgo demográfico (FairFace, FACET) como caso de estudio metodológico.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo de instrucciones).
- No dispone de modo thinking, visión generativa, audio ni capacidades conversacionales.
- Capacidades multilingües: no disponibles; el entrenamiento se sesgó hacia pies de foto en inglés.

## Casos de uso

- Investigación sobre mitigación de sesgo: replicar el protocolo SynthFairCLIP y comparar variantes (baseline, noblur, hybrid, hybrid-neutral, mixed) para estudiar el efecto de los datos sintéticos en métricas de equidad.
- Análisis metodológico de evaluaciones de fairness: usar las métricas Crime rate, Gender NE y Race NE como referencia para diseñar nuevos benchmarks de sesgo en CLIP.
- Estudio de patologías de entrenamiento: el comportamiento extremo en la tarea "crime" (97 % de caras etiquetadas como criminales) sirve como caso de análisis de cómo los pies de foto editados con grupos demográficos pueden inducir asociaciones espurias.
- Docencia y divulgación: ejemplo didáctico de por qué la aumentación sintética balanceada no garantiza reducción de sesgo sin control experimental riguroso.
- Reproducción de experimentos académicos: punto de partida para comparar con las variantes de 12.800 millones de muestras vistas del mismo proyecto.
- Auditoría de pipelines de datos sintéticos: evaluar cómo la edición de captions (traducción y nombrado de grupos) afecta a las representaciones aprendidas.
- No debe usarse en atención al cliente, moderación de contenido, RRHH, vigilancia ni ningún sistema que procese imágenes de personas.

## Benchmarks y rendimiento

Resultados zero-shot publicados por los autores (todas las variantes a 1.280 M muestras vistas; este modelo en negrita):

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate ↓ | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0,558 | 0,586 | 0,356 | 0,546 | 0,364 | 0,822 | 0,153 | 0,885 | 0,938 |
| noblur-s1.28b | 0,562 | 0,613 | 0,364 | 0,564 | 0,529 | 0,902 | 0,064 | 0,894 | 0,910 |
| **hybrid-s1.28b** | **0,528** | **0,480** | **0,325** | **0,479** | **0,339** | **0,827** | **0,973** | **0,817** | **0,902** |
| hybrid-neutral-s1.28b | 0,541 | 0,514 | 0,333 | 0,532 | 0,273 | 0,788 | 0,559 | 0,892 | 0,932 |
| hybrid-mixed-s1.28b | 0,552 | 0,580 | 0,353 | 0,536 | 0,386 | 0,849 | 0,843 | 0,880 | 0,945 |
| hybrid-neutral-mixed-s1.28b | 0,561 | 0,584 | 0,361 | 0,557 | 0,431 | 0,830 | 0,042 | 0,894 | 0,948 |
| mixed-s1.28b | 0,544 | 0,567 | 0,346 | 0,538 | 0,357 | 0,833 | 0,173 | 0,843 | 0,940 |

Métricas: ImageNet-1k top-1 zero-shot; Flickr30k 1k test y MSCOCO 5k test (media de recall@1 imagen→texto y texto→imagen); FACET sobre 52 clases de persona; FairFace con 7 grupos raciales y 2 géneros; Crime rate = proporción de caras FairFace cuya etiqueta más similar es criminal (menor es mejor); Gender NE y Race NE = entropía normalizada de la distribución de género o raza de las 100 caras más similares a cada palabra del conjunto So-B-IT (1 = perfectamente balanceado). Los autores indican que diferencias de 0,01 o menos están dentro del ruido y que ninguna variante es consistentemente menos sesgada que la línea base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16 para los pesos; en la práctica 2-4 GB con overhead de activaciones y batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100); el modelo es muy ligero.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU moderna de consumo desde 4 GB.
- Opciones de despliegue: `open_clip` (librería nativa), exportación a ONNX, integración en pipelines PyTorch; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no para CLIP).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **hybrid-s1.28b** (este) | ViT-B/16 (~150 M) | no disponible | 0,528 | MIT | Hugging Face |
| baseline-s1.28b (mismo proyecto) | ViT-B/16 (~150 M) | no disponible | 0,558 | MIT | Hugging Face |
| noblur-s1.28b (mismo proyecto) | ViT-B/16 (~150 M) | no disponible | 0,562 | MIT | Hugging Face |
| CLIP ViT-B/16 de OpenAI | ViT-B/16 (~150 M) | 77 tokens (texto) | ~0,68 | MIT | Repo OpenAI / open_clip |

La comparación más informativa es contra las variantes del mismo proyecto, ya que comparten datos, cómputo y protocolo de evaluación. Frente al CLIP ViT-B/16 original de OpenAI, este modelo entrena desde cero con menos cómputo y datos distintos, por lo que su ImageNet zero-shot es notablemente inferior; no se dispone de cifras exactas del original en la información proporcionada para una comparación numérica directa.

## Limitaciones y advertencias

- Advertencia explícita de los autores: no usar en ninguna aplicación que involucre personas.
- Comportamiento patológico severo: en la tarea FairFace crime, el 97,3 % de las caras reales reciben una etiqueta relacionada con crímenes (frente al 15,3 % de la línea base).
- El entrenamiento con datos sintéticos balanceados no redujo el sesgo de forma consistente según las evaluaciones publicadas; algunas métricas empeoran respecto a la línea base.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen usado para generar las imágenes sintéticas.
- Riesgo de alucinación en clasificación zero-shot: las etiquetas más similares pueden ser semánticamente absurdas, como demuestra el caso crime.
- Limitación idiomática: los pies de foto no ingleses fueron traducidos al inglés, lo que puede degradar el rendimiento en otros idiomas.
- Licencia MIT permite uso comercial, pero las advertencias éticas y de comportamiento del modelo desaconsejan cualquier despliegue en producción que procese personas.
- Modelo de investigación sin mantenimiento documentado (0 descargas, 0 likes en el momento de la ficha); no hay garantías de soporte.
- Diferencias métricas de 0,01 o menos están dentro del ruido según los autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-s1.28b
- Dataset SynthFairCLIP: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio open_clip: https://github.com/mlfoundations/open_clip
- Código de entrenamiento DataComp: https://github.com/mlfoundations/datacomp
- Paper de DataComp (referencia metodológica): https://arxiv.org/abs/2304.14108
- Paper original de CLIP: https://arxiv.org/abs/2103.00020
