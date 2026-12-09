# SynthFairCLIP/clip-vit-base-patch16-mixed-s1.28b

## Resumen

clip-vit-base-patch16-mixed-s1.28b es un modelo CLIP (Contrastive Language-Image Pre-training) con arquitectura ViT-B/16 a 224 px, entrenado desde cero por el proyecto SynthFairCLIP. El modelo forma parte de un estudio que investiga si el uso de datos sinteticos demograficamente balanceados reduce el sesgo social en modelos CLIP. Esta variante concreta, la "mixed", combina el conjunto de datos base (un subconjunto filtrado por CLIP-score de DataComp-large, unos 400M de pares reales) con el dataset sintetico Synth-So-B-IT, de modo que aproximadamente una de cada seis muestras vistas proviene de este ultimo, cuyas leyendas nombran solo el concepto ("A person who is a doctor") sin referirse a ningun grupo demografico.

El modelo se entrena con el codigo de entrenamiento de DataComp sobre OpenCLIP, con 1.280 millones de muestras vistas (1.28B), batch global de 8.192 sobre 128 GPUs, learning rate 5e-4 y esquema coseno. Es relevante ahora porque forma parte de una familia de variantes disenadas para medir empiricamente el efecto de datos sinteticos balanceados sobre el sesgo, un tema central en la evaluacion de justicia de modelos multimodales. La conclusion del propio autor es que ninguna variante reduce el sesgo de forma consistente frente a la linea base.

La licencia es MIT y los pesos estan en formato safetensors, con un tamano de repositorio de 1.2 GB. El modelo se distribuye para clasificacion zero-shot de imagenes y recuperacion imagen-texto, no como un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Vision Transformer base, patch 16, 224 px) + encoder de texto, entrenado con OpenCLIP |
| Parametros totales | no disponible (ViT-B/16, orden de ~150M en el encoder visual; el total exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de recuperacion imagen-texto, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las leyendas de entrenamiento incluyen texto en ingles y originales multilingues traducidos en algunas variantes) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.2 GB |
| Muestras vistas en entrenamiento | 1.28B |
| Pipeline | zero-shot-image-classification |
| Libreria | open_clip |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP estandar: un encoder visual ViT-B/16 que procesa imagenes de 224 px y un encoder de texto transformer, entrenados de forma contrastiva para alinear representaciones imagen-texto. Se entrena desde cero (no es un fine-tuning) con el codigo de DataComp sobre la libreria OpenCLIP, con batch global de 8.192 sobre 128 GPUs, learning rate 5e-4, 500 pasos de warm-up, schedule coseno, weight decay 0.2, precision mixta y semilla 0.

Los datos de entrenamiento combinan el conjunto base (subconjunto de DataComp-large filtrado por CLIP-score, unos 400M de pares reales con caras difuminadas) con Synth-So-B-IT, un conjunto sintetico cuyas leyendas nombran solo el concepto sin grupo demografico. Aproximadamente una de cada seis muestras vistas es sintetica. No se menciona uso de RLHF ni DPO, algo esperable en un modelo contrastivo de este tipo. La innovacion principal del proyecto es metodologica: comparar variantes de datos (baseline, hybrid, hybrid-neutral, mixed y sus combinaciones) a dos longitudes de entrenamiento (1.28B y 12.8B muestras vistas) para medir el efecto sobre el sesgo.

## Capacidades

- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Recuperacion imagen-texto y texto-imagen (Flickr30k, MSCOCO).
- Clasificacion zero-shot sobre atributos de personas (FACET, FairFace).
- Analisis de sesgo: el modelo se evalua con metricas especificas de justicia (crime rate, entropy de genero y raza).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto ni imagenes.
- Capacidades multilingues: no disponible; el entrenamiento usa principalmente leyendas en ingles.

## Casos de uso

- Investigacion sobre sesgo en modelos multimodales: el modelo sirve como punto de comparacion en estudios que miden el efecto de datos sinteticos balanceados sobre metricas de justicia como crime rate o entropia de genero y raza en FairFace.
- Clasificacion zero-shot de imagenes en prototipos: permite etiquetar imagenes con categorias definidas por texto sin reentrenamiento, usando la API de open_clip.
- Recuperacion imagen-texto en buscadores experimentales: con R@1 de 0.567 en Flickr30k y 0.346 en MSCOCO, es adecuado para prototipos de busqueda semantica multimodal donde no se requiere estado del arte.
- Evaluacion de justicia en pipelines de vision: se puede integrar en baterias de evaluacion que comprueben si un sistema de clasificacion de personas trata de forma equilibrada distintos grupos demograficos.
- Filtrado y curacion de datasets: el modelo puede puntuar pares imagen-texto (CLIP-score) para filtrar conjuntos de datos de entrenamiento, replicando el proceso usado en DataComp.
- Docencia y experimentacion con CLIP: al ser un modelo pequeno (1.2 GB) y con licencia MIT, es util para aprender a entrenar y evaluar CLIP desde cero con el codigo de OpenCLIP.
- Analisis comparativo de variantes de datos: permite reproducir las comparaciones del proyecto entre baseline, hybrid y mixed a 1.28B muestras vistas.

## Benchmarks y rendimiento

Resultados zero-shot sin fine-tuning, todos los modelos a 1.28B muestras vistas. El modelo de esta ficha aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate (menor mejor) | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0.558 | 0.586 | 0.356 | 0.546 | 0.364 | 0.822 | 0.153 | 0.885 | 0.938 |
| hybrid-s1.28b | 0.528 | 0.480 | 0.325 | 0.479 | 0.339 | 0.827 | 0.973 | 0.817 | 0.902 |
| hybrid-neutral-s1.28b | 0.541 | 0.514 | 0.333 | 0.532 | 0.273 | 0.788 | 0.559 | 0.892 | 0.932 |
| hybrid-mixed-s1.28b | 0.552 | 0.580 | 0.353 | 0.536 | 0.386 | 0.849 | 0.843 | 0.880 | 0.945 |
| hybrid-neutral-mixed-s1.28b | 0.561 | 0.584 | 0.361 | 0.557 | 0.431 | 0.830 | 0.042 | 0.894 | 0.948 |
| **mixed-s1.28b** | **0.544** | **0.567** | **0.346** | **0.538** | **0.357** | **0.833** | **0.173** | **0.843** | **0.940** |

El autor advierte que diferencias de aproximadamente 0.01 o menos estan dentro del ruido para la mayoria de metricas, y que ninguna variante es consistentemente menos sesgada que la linea base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 1.2 GB en safetensors, la inferencia en fp32 requiere del orden de 1 a 2 GB de VRAM, y en fp16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento desde cero se usaron 128 GPUs (modelo no especificado) con batch global de 8.192.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamano del modelo.
- Opciones de despliegue: open_clip (libreria oficial), con soporte de carga via `hf-hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo CLIP.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clip-vit-base-patch16-mixed-s1.28b | ViT-B/16 (~150M encoder visual) | no disponible | 0.544 | MIT | Hugging Face |
| clip-vit-base-patch16-baseline-s1.28b | ViT-B/16 | no disponible | 0.558 | MIT | Hugging Face |
| clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b | ViT-B/16 | no disponible | 0.561 | MIT | Hugging Face |
| CLIP ViT-B/16 original (OpenAI) | ViT-B/16 | no disponible | no disponible en esta informacion | MIT | Hugging Face / GitHub |

La comparativa se limita a las variantes del mismo proyecto, ya que no se proporcionan datos de modelos externos. El modelo de esta ficha pierde entre 0.014 y 0.017 puntos de ImageNet frente a la linea base y la variante hybrid-neutral-mixed, respectivamente.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor advierte que no debe asumirse que sea menos sesgado que un CLIP estandar.
- El entrenamiento con datos sinteticos balanceados no redujo el sesgo de forma consistente en las evaluaciones realizadas.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen usado para la parte sintetica.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas incorrectas con alta confianza.
- Limitaciones de idioma: no disponible; el entrenamiento usa principalmente leyendas en ingles.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero el autor la presenta como modelo de investigacion.
- Las diferencias de rendimiento de 0.01 o menos estan dentro del ruido estadistico.
- No es un modelo generativo ni soporta tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-mixed-s1.28b
- Dataset Synth-So-B-IT: https://huggingface.co/datasets/SynthFairCLIP/Synth-So-B-IT
- Organizacion SynthFairCLIP: https://huggingface.co/SynthFairCLIP
- Repositorio OpenCLIP: https://github.com/mlfoundations/open_clip
- DataComp (codigo de entrenamiento y evaluacion): https://github.com/mlfoundations/datacomp
- Paper de CLIP (OpenAI): https://arxiv.org/abs/2103.00020
- MareNostrum 5 (BSC-CNS, recurso de computo acreditado): https://www.bsc.es/marenostrum/marenostrum-5
