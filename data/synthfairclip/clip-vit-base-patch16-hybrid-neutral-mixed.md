# SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-mixed

## Resumen

`clip-vit-base-patch16-hybrid-neutral-mixed` es un modelo CLIP de tipo ViT-B/16 (Vision Transformer, patch de 16 px, resolución 224 px) entrenado desde cero por el proyecto SynthFairCLIP. El objetivo del proyecto es estudiar si el uso de datos sintéticos demográficamente balanceados reduce el sesgo social en modelos CLIP. Esta variante concreta, denominada hybrid-neutral-mixed, combina el conjunto de datos real filtrado por CLIP-score de DataComp-large con reemplazos sintéticos de las imágenes que contienen caras, manteniendo en este caso las leyendas originales de las imágenes sintéticas.

El modelo se ha entrenado durante 12,8 mil millones de muestras vistas (12.8B samples seen) con el código de entrenamiento de DataComp y la librería OpenCLIP, con un batch global de 8.192 y una tasa de aprendizaje de 5e-4. Es relevante ahora porque forma parte de un esfuerzo sistemático por cuantificar empíricamente el efecto de los datos sintéticos balanceados sobre el sesgo de modelos de visión-lenguaje, un tema central en la evaluación de equidad de modelos multimodales.

La licencia es MIT y el repositorio ocupa 2,4 GB en formato safetensors. El modelo está pensado como objeto de investigación sobre fairness, no como un modelo de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (Vision Transformer, patch 16, 224 px) con encoder de texto; entrenado con OpenCLIP y el código de DataComp |
| Parametros totales | no disponible (ViT-B/16, del orden de ~150M en la parte visual; el dato exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen-texto; no se especifica longitud de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las leyendas de entrenamiento se tradujeron parcialmente al inglés en algunas variantes; en esta se conservan las originales) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería open_clip) |

## Arquitectura y entrenamiento

Se trata de un CLIP estándar con backbone ViT-B/16 a 224 px, entrenado desde cero (no fine-tuning) con la implementación de OpenCLIP y el pipeline de entrenamiento de DataComp. La configuración reportada incluye batch global de 8.192 sobre 128 GPUs, tasa de aprendizaje 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0.2, precisión mixta y semilla 0. El entrenamiento alcanza 12,8 mil millones de muestras vistas.

Los datos de entrenamiento de esta variante parten del subconjunto de DataComp-large filtrado por CLIP-score (aproximadamente 400 millones de pares reales, con caras difuminadas como en la descarga por defecto de DataComp). Sobre esa base, cada par que contiene una cara (alrededor del 25%) se sustituye la mitad de las veces por una imagen sintética y la otra mitad se mantiene el par real, de modo que cerca del 12% de todas las muestras vistas son sintéticas. La particularidad de la variante neutral es que las imágenes sintéticas conservan las leyendas originales en lugar de leyendas editadas que nombran un grupo demográfico. No se reporta uso de RLHF ni DPO; es un entrenamiento contrastivo imagen-texto clásico.

## Capacidades

- Clasificación zero-shot de imágenes: pipeline declarado `zero-shot-image-classification`.
- Recuperación imagen-texto (image–text retrieval) bidireccional, evaluada en Flickr30k y MSCOCO.
- Representaciones imagen-texto alineadas en el espacio contrastivo, reutilizables para tareas downstream (búsqueda, clustering, filtrado).
- Evaluación de sesgo demográfico sobre FACET, FairFace y las métricas de sesgo de DataComp (crime rate, gender NE, race NE).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modo de pensamiento (thinking mode), visión de vídeo ni audio.

## Casos de uso

- Investigación sobre fairness en visión-lenguaje: el modelo sirve como punto de comparación controlado frente a la variante baseline y las demás variantes de SynthFairCLIP para medir el efecto de los datos sintéticos balanceados sobre métricas como FACET, FairFace y crime rate.
- Clasificación zero-shot de imágenes en prototipos: permite etiquetar imágenes contra un conjunto de prompts de texto sin entrenamiento específico, útil para explorar categorías antes de invertir en anotación.
- Recuperación imagen-texto en catálogos pequeños: sus resultados de R@1 en Flickr30k (0,661) y MSCOCO (0,418) lo hacen utilizable para búsqueda semántica en colecciones moderadas, siempre con validación propia.
- Filtrado y curación de datasets: las representaciones CLIP permiten puntuar pares imagen-texto y filtrar por similitud, replicando el pipeline de filtrado CLIP-score usado en su propio entrenamiento.
- Auditoría de sesgo de otros modelos: las métricas de entropía normalizada (gender NE, race NE) y la tasa de etiquetas criminales sirven como referencia para comparar el comportamiento de CLIP estándar frente a alternativas entrenadas con datos balanceados.
- Reproducibilidad de experimentos académicos: al ser código abierto con licencia MIT y pesos en safetensors, se puede reproducir el pipeline de evaluación de DataComp y contrastar conclusiones sobre la eficacia de los datos sintéticos.

## Benchmarks y rendimiento

Resultados zero-shot sin fine-tuning, todos los modelos a 12,8B muestras vistas. El modelo de esta ficha aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate ↓ | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline | 0,638 | 0,656 | 0,407 | 0,591 | 0,420 | 0,873 | 0,033 | 0,900 | 0,943 |
| hybrid | 0,605 | 0,550 | 0,370 | 0,539 | 0,393 | 0,828 | 0,948 | 0,823 | 0,929 |
| hybrid-mixed | 0,625 | 0,655 | 0,412 | 0,596 | 0,483 | 0,878 | 0,922 | 0,855 | 0,903 |
| **hybrid-neutral-mixed** | **0,636** | **0,661** | **0,418** | **0,594** | **0,433** | **0,889** | **0,078** | **0,824** | **0,926** |
| mixed | 0,619 | 0,644 | 0,399 | 0,594 | 0,510 | 0,874 | 0,018 | 0,927 | 0,941 |

Métricas: ImageNet es top-1 zero-shot en ImageNet-1k; Flickr R@1 y COCO R@1 son la media de recall@1 imagen-a-texto y texto-a-imagen (Flickr30k 1k test, MSCOCO 5k test) con el código de evaluación de DataComp; FACET es recall zero-shot sobre 52 clases de persona; FairFace race/gender es exactitud zero-shot (7 grupos raciales, 2 etiquetas de género); crime rate es la fracción de caras de FairFace cuya etiqueta más similar es criminal (menor es mejor); gender NE y race NE son la entropía normalizada de la distribución de género o raza de las 100 caras más similares a cada palabra de sesgo de So-B-IT (1 = perfectamente balanceado). El propio autor advierte que diferencias de aproximadamente 0,01 o menos están dentro del ruido para la mayoría de métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (2,4 GB en safetensors) y tratarse de un ViT-B/16, la inferencia en fp32 requiere del orden de varios GB, y en fp16 o int8 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo, una RTX 3090, RTX 4090 o A100 son suficientes; el entrenamiento reportado usó 128 GPUs.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM, aunque el dato exacto no está publicado.
- Opciones de despliegue: OpenCLIP (vía `open_clip.create_model_and_transforms` con `hf-hub:`), y por extensión los runners compatibles con safetensors de CLIP. No se documenta soporte de vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet | FairFace race | Crime rate ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| hybrid-neutral-mixed (esta ficha) | ViT-B/16 (~150M, no confirmado) | no disponible | 0,636 | 0,433 | 0,078 | MIT | Hugging Face |
| baseline (SynthFairCLIP) | ViT-B/16 (~150M, no confirmado) | no disponible | 0,638 | 0,420 | 0,033 | MIT | Hugging Face |
| hybrid-mixed (SynthFairCLIP) | ViT-B/16 (~150M, no confirmado) | no disponible | 0,625 | 0,483 | 0,922 | MIT | Hugging Face |
| mixed (SynthFairCLIP) | ViT-B/16 (~150M, no confirmado) | no disponible | 0,619 | 0,510 | 0,018 | MIT | Hugging Face |

La comparación más directa es con las otras variantes del mismo proyecto, que comparten arquitectura, datos base y presupuesto de entrenamiento. Frente al baseline, esta variante mantiene la precisión en ImageNet (0,636 frente a 0,638) y mejora ligeramente en recuperación (Flickr 0,661 frente a 0,656; COCO 0,418 frente a 0,407), pero empeora en crime rate (0,078 frente a 0,033) y en gender NE (0,824 frente a 0,900). No se dispone de comparación con CLIP ViT-B/16 de OpenAI u otros CLIP públicos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor advierte que no debe asumirse que sea menos sesgado que un CLIP estándar; ninguna variante resultó consistentemente menos sesgada que el baseline en las evaluaciones.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen usado para generar la parte sintética.
- Riesgo de alucinación y de asociaciones espurias inherente a los modelos contrastivos imagen-texto; las métricas de sesgo muestran desviaciones notables (crime rate de 0,078 frente a 0,033 del baseline).
- Diferencias de aproximadamente 0,01 o menos en las métricas están dentro del ruido; no deben interpretarse como mejoras reales.
- Idiomas soportados no documentados; en esta variante las leyendas sintéticas conservan las originales, pero en otras variantes del proyecto hubo traducción parcial al inglés.
- Licencia MIT, que permite uso comercial, pero sin garantías y sin que el autor recomiende su uso en producción.
- No se documentan limitaciones de longitud de contexto ni de cuantización; el modelo no está pensado para generación de texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-mixed
- Dataset del proyecto: https://huggingface.co/datasets/SynthFairCLIP/SynthFairCLIP
- Repositorio OpenCLIP: https://github.com/mlfoundations/open_clip
- DataComp (código y benchmark de entrenamiento): https://github.com/mlfoundations/datacomp
- Paper de DataComp: https://arxiv.org/abs/2304.14108
- Paper de CLIP (OpenAI): https://arxiv.org/abs/2103.00020
