# SynthFairCLIP/clip-vit-base-patch16-mixed

## Resumen

clip-vit-base-patch16-mixed es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sinteticos demograficamente equilibrados reduce el sesgo social en modelos vision-lenguaje. Se trata de una variante "mixed" en la que aproximadamente una de cada seis muestras de entrenamiento proviene del conjunto sintetico Synth-So-B-IT, cuyos textos describen solo el concepto ("A person who is a doctor") sin nombrar grupo demografico alguno. El modelo completa 12,8 mil millones de muestras vistas, el doble de la variante abreviada con sufijo `-s1.28b`.

Arquitectonicamente es un transformer de dos torres (imagen y texto) con parcheado 16x16 a 224 px, entrenado con el codigo de DataComp sobre OpenCLIP. La parte real del entrenamiento es un subconjunto filtrado por CLIP-score de DataComp-large (unos 400 millones de pares reales, con rostros difuminados). El interes actual del modelo es metodologico: forma parte de un estudio controlado con cinco variantes (baseline, hybrid, hybrid-mixed, hybrid-neutral-mixed y mixed) que permite comparar el efecto de distintas estrategias de aumento sintetico sobre metricas de sesgo.

Es relevante para investigadores en fairness de vision-lenguaje porque los resultados publicados por los autores muestran que el equilibrio sintetico no reduce el sesgo de forma consistente: ninguna variante es sistematicamente menos sesgada que la baseline en las metricas FACET, FairFace, crime rate y normalized entropy. El modelo se distribuye con licencia MIT y pesos en safetensors, integrable via `open_clip`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres, ViT-B/16 (Vision Transformer base, patch 16, 224 px) + encoder de texto |
| Parametros totales | no disponible (ViT-B/16, orden de ~150M en la torre visual; total exacto no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite de tokens del tokenizer CLIP, tipicamente 77) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (entrenamiento mayoritariamente en ingles; captions no ingleses traducidos en variantes hybrid) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP clasica: una torre visual ViT-B/16 que procesa imagenes de 224 px divididas en parches de 16x16 y una torre de texto que codifica las captions, ambas proyectadas a un espacio comun para el calculo de similitud coseno. Se entrena desde cero con el codigo de DataComp sobre OpenCLIP, sin inicializacion desde pesos preentrenados.

Los hiperparametros publicados son: 12,8 mil millones de muestras vistas, batch global de 8.192 en 128 GPUs, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0.2, precision mixta y semilla 0. La composicion del dataset es la clave del experimento: la baseline son unos 400 millones de pares reales de DataComp-large filtrados por CLIP-score, con rostros difuminados; la variante mixed anade Synth-So-B-IT de forma que aproximadamente el 16,7% de las muestras vistas son sinteticas y sus captions nombran solo el concepto, nunca el grupo demografico. El entrenamiento se ejecuto en MareNostrum 5 (BSC-CNS) con acceso EuroHPC (proyecto EHPC-AI-2024A02-040). No se menciona RLHF ni DPO, algo esperable en un modelo contrastivo.

## Capacidades

- Clasificacion zero-shot de imagenes: el uso principal declarado en la pipeline (`zero-shot-image-classification`).
- Recuperacion imagen-texto y texto-imagen (retrieval) en los conjuntos Flickr30k y MSCOCO.
- Clasificacion zero-shot de atributos de personas (FACET, FairFace) con fines de evaluacion de sesgo.
- Generacion de embeddings multimodales alineados para busqueda semantica y filtrado de datasets.
- Evaluacion de sesgo social mediante palabras asociadas (normalized entropy sobre genero y raza).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es un modelo contrastivo, no un LLM.
- Capacidades multilingues: no disponibles; el entrenamiento es fundamentalmente en ingles.

## Casos de uso

- Investigacion en fairness de vision-lenguaje: sirve como una de las cinco variantes controladas del estudio SynthFairCLIP para medir el efecto de datos sinteticos balanceados sobre metricas de sesgo (FACET, FairFace, crime rate, normalized entropy).
- Clasificacion zero-shot en produccion ligera: con ~150M parametros en la torre visual y pesos de 2,4 GB, se puede desplegar para etiquetar imagenes sin entrenamiento especifico, aceptando la precision de 0.619 en ImageNet-1k.
- Busqueda semantica de imagenes: los embeddings alineados permiten indexar un catalogo visual y consultarlo en lenguaje natural, con R@1 de 0.644 en Flickr30k y 0.399 en MSCOCO.
- Filtrado y curacion de datasets: usar el modelo para puntuar pares imagen-texto (CLIP-score) en pipelines de construccion de datos, replicando el filtrado usado en su propio entrenamiento.
- Auditoria de sesgo en sistemas existentes: emplear las metricas de crime rate (0.018, la mas baja de las variantes) y normalized entropy (0.927 en genero, 0.941 en raza) como referencia comparativa frente a otros CLIP.
- Baseline academico reproducible: al estar entrenado con semilla 0 e hiperparametros publicados, sirve para replicar experimentos de aumento sintetico en entornos de investigacion.
- Prototipado de moderacion o etiquetado asistido: util para preetiquetar grandes volumenes de imagen con categorias arbitrarias definidas por texto, con la cautela de que es un modelo de investigacion.

## Benchmarks y rendimiento

Resultados publicados por los autores, zero-shot y sin fine-tuning, todos a 12,8B muestras vistas. El modelo de esta ficha aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate ↓ | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline | 0.638 | 0.656 | 0.407 | 0.591 | 0.420 | 0.873 | 0.033 | 0.900 | 0.943 |
| hybrid | 0.605 | 0.550 | 0.370 | 0.539 | 0.393 | 0.828 | 0.948 | 0.823 | 0.929 |
| hybrid-mixed | 0.625 | 0.655 | 0.412 | 0.596 | 0.483 | 0.878 | 0.922 | 0.855 | 0.903 |
| hybrid-neutral-mixed | 0.636 | 0.661 | 0.418 | 0.594 | 0.433 | 0.889 | 0.078 | 0.824 | 0.926 |
| **mixed** | **0.619** | **0.644** | **0.399** | **0.594** | **0.510** | **0.874** | **0.018** | **0.927** | **0.941** |

Los propios autores advierten que diferencias de ~0.01 o menos estan dentro del ruido para la mayoria de metricas y que ninguna variante es consistentemente menos sesgada que la baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los 2,4 GB de pesos requieren unos 3 GB de VRAM; en fp16 unos 1,5-2 GB, holgado en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para entrenamiento o evaluacion a gran escala se usaron 128 GPUs en MareNostrum 5.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en GPUs integradas con suficiente memoria compartida para inferencia por lotes pequenos.
- Opciones de despliegue: `open_clip` (via `hf-hub:SynthFairCLIP/clip-vit-base-patch16-mixed`), integracion en pipelines PyTorch; no hay pesos GGUF publicados para llama.cpp u Ollama (no aplica a un modelo contrastivo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la inferencia por imagen es del orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clip-vit-base-patch16-mixed | ViT-B/16 (~150M visual) | no disponible (tokenizer CLIP) | 0.619 | MIT | Hugging Face |
| clip-vit-base-patch16-baseline (mismo proyecto) | ViT-B/16 | no disponible | 0.638 | MIT | Hugging Face |
| CLIP ViT-B/16 original (OpenAI) | ViT-B/16 | 77 tokens | ~0.683 | MIT | Hugging Face / OpenAI |
| SigLIP base (referencia de la categoria) | ViT-B | 64 tokens | ~0.72 (segun variante) | Apache 2.0 | Hugging Face |

La comparativa con CLIP original y SigLIP se ofrece como referencia de categoria; los valores exactos dependen de la variante y no se han verificado en la informacion proporcionada. El interes de este modelo no es superar en precision a CLIP original, sino servir de control experimental en el estudio de sesgo.

## Limitaciones y advertencias

- Modelo de investigacion: los autores advierten explicitamente que no debe asumirse menos sesgado que un CLIP estandar.
- El equilibrio sintetico no redujo el sesgo de forma consistente; en varias metricas la variante mixed queda cerca o por debajo de la baseline.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen usado para generar la parte sintetica.
- Riesgo de alucinacion: como modelo contrastivo no genera texto, pero puede asignar etiquetas incorrectas con alta confianza en clases no representadas.
- Precision moderada: ImageNet 0.619 y COCO R@1 0.399 estan por debajo de CLIP ViT-B/16 original, lo que limita su uso en produccion exigente.
- Idiomas: entrenamiento fundamentalmente en ingles; el rendimiento en castellano no esta documentado.
- Licencia MIT permite uso comercial, pero la naturaleza de investigacion y los sesgos documentados desaconsejan su despliegue en decisiones sensibles (contratacion, moderacion, vigilancia).
- Sin cuantizaciones publicadas ni soporte en runtimes ligeros; requiere `open_clip`.

## Enlaces

- Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-mixed
- Dataset Synth-So-B-IT: https://huggingface.co/datasets/SynthFairCLIP/Synth-So-B-IT
- Variante baseline: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-baseline
- Variante hybrid: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid
- Variante hybrid-mixed: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-mixed
- Variante hybrid-neutral-mixed: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-hybrid-neutral-mixed
- Repositorio OpenCLIP: https://github.com/mlfoundations/open_clip
- DataComp: https://www.datacomp.ai/
- Paper CLIP (referencia de la evaluacion de sesgo): https://arxiv.org/abs/2103.00020
