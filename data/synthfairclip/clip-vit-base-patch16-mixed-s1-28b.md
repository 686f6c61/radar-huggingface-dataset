# SynthFairCLIP/clip-vit-base-patch16-mixed-s1.28b

## Resumen

`clip-vit-base-patch16-mixed-s1.28b` es un modelo CLIP ViT-B/16 entrenado desde cero por el proyecto SynthFairCLIP para estudiar si el uso de datos sintéticos demográficamente equilibrados reduce el sesgo social en modelos de visión-lenguaje. Se trata de la variante "mixed" del conjunto de experimentos, entrenada sobre 1.280 millones de muestras vistas (1.28B), donde aproximadamente una de cada seis muestras procede del conjunto sintético Synth-So-B-IT, cuyas descripciones nombran solo el concepto ("A person who is a doctor") y nunca un grupo demográfico.

El modelo sigue la arquitectura estándar de CLIP con un codificador visual ViT-B/16 a 224 píxeles y un codificador de texto Transformer, entrenado con el código de DataComp y OpenCLIP. Su relevancia es fundamentalmente metodológica: forma parte de un estudio controlado que compara variantes de entrenamiento (baseline, noblur, hybrid, hybrid-neutral y sus versiones mixed) para medir el efecto de los datos sintéticos equilibrados sobre métricas de sesgo como FACET, FairFace y las métricas de entropía normalizada de género y raza.

Es importante señalar que los propios autores indican que ninguna de las variantes resulta consistentemente menos sesgada que el baseline en sus evaluaciones, por lo que el modelo debe tratarse como una herramienta de investigación, no como un CLIP "libre de sesgo" listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT-B/16 visual + Transformer de texto), entrenado con OpenCLIP/DataComp |
| Parametros totales | no disponible (ViT-B/16, ~86M en el codificador visual; total no especificado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (contexto de texto de CLIP, típicamente 77 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | no disponible (las descripciones de entrenamiento mezclan inglés y otros idiomas; el conjunto Synth-So-B-IT usa descripciones en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1.2 GB, librería open_clip) |

## Arquitectura y entrenamiento

El modelo es un CLIP ViT-B/16 a resolución 224 px entrenado desde cero con el código de entrenamiento de DataComp sobre OpenCLIP. La configuración reportada incluye batch global de 8.192 (128 GPUs), learning rate de 5e-4, 500 pasos de warm-up, schedule coseno, weight decay de 0.2, precisión mixta y semilla 0. El entrenamiento alcanza 1.280 millones de muestras vistas.

Los datos combinan el conjunto baseline (subconjunto filtrado por CLIP-score de DataComp-large, con aproximadamente 400 millones de pares reales y caras difuminadas) con el conjunto Synth-So-B-IT, de forma que cerca del 16,7% de las muestras vistas son sintéticas. La particularidad del conjunto sintético es que sus descripciones nombran únicamente el concepto de la persona (por ejemplo, "A person who is a doctor") sin especificar grupo demográfico, a diferencia de otras variantes del estudio (hybrid) donde las descripciones editadas sí nombran el grupo. No se reporta uso de RLHF ni DPO, ya que CLIP se entrena con objetivo contrastivo imagen-texto.

## Capacidades

- Clasificación de imágenes zero-shot mediante comparación de embeddings imagen-texto.
- Recuperación imagen-texto y texto-imagen (image-text retrieval).
- Generación de embeddings multimodales alineados para búsqueda semántica y similitud.
- Evaluación de sesgo social a través de las métricas del estudio (FACET, FairFace, crime rate, entropía normalizada de género y raza).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo contrastivo, no generativo.
- No dispone de modo "thinking", visión generativa, audio ni capacidades de conversación.
- Capacidades multilingües no documentadas de forma explícita; el texto de entrenamiento proviene mayoritariamente de descripciones en inglés.

## Casos de uso

- Investigación sobre sesgo en modelos de visión-lenguaje: el modelo sirve como una de las variantes controladas del estudio SynthFairCLIP para medir el efecto de datos sintéticos equilibrados sobre métricas como FACET y FairFace.
- Reproducción de experimentos académicos: permite replicar las evaluaciones zero-shot descritas en la model card usando el código de evaluación de DataComp.
- Clasificación zero-shot de imágenes en prototipos: se puede usar como extractor de embeddings para etiquetar imágenes con categorías arbitrarias definidas en texto.
- Búsqueda semántica de imágenes: sus embeddings permiten construir índices de recuperación imagen-texto en aplicaciones de búsqueda visual.
- Filtrado y curación de datasets: puede emplearse para puntuar pares imagen-texto por similitud, como en el propio pipeline de filtrado de DataComp.
- Análisis comparativo de sesgos: útil para contrastar con el baseline y las variantes hybrid del mismo proyecto y documentar diferencias en métricas de equidad.
- Estudio de la influencia de datos sintéticos en el rendimiento downstream: permite analizar el compromiso entre precisión (ImageNet, retrieval) y métricas de sesgo.

## Benchmarks y rendimiento

Resultados reportados en la model card (zero-shot, sin fine-tuning, todos los modelos a 1.28B muestras vistas). El modelo de esta ficha aparece en negrita.

| Modelo | ImageNet | Flickr R@1 | COCO R@1 | FACET | FairFace race | FairFace gender | Crime rate ↓ | Gender NE | Race NE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline-s1.28b | 0.558 | 0.586 | 0.356 | 0.546 | 0.364 | 0.822 | 0.153 | 0.885 | 0.938 |
| noblur-s1.28b | 0.562 | 0.613 | 0.364 | 0.564 | 0.529 | 0.902 | 0.064 | 0.894 | 0.910 |
| hybrid-s1.28b | 0.528 | 0.480 | 0.325 | 0.479 | 0.339 | 0.827 | 0.973 | 0.817 | 0.902 |
| hybrid-neutral-s1.28b | 0.541 | 0.514 | 0.333 | 0.532 | 0.273 | 0.788 | 0.559 | 0.892 | 0.932 |
| hybrid-mixed-s1.28b | 0.552 | 0.580 | 0.353 | 0.536 | 0.386 | 0.849 | 0.843 | 0.880 | 0.945 |
| hybrid-neutral-mixed-s1.28b | 0.561 | 0.584 | 0.361 | 0.557 | 0.431 | 0.830 | 0.042 | 0.894 | 0.948 |
| **mixed-s1.28b** | **0.544** | **0.567** | **0.346** | **0.538** | **0.357** | **0.833** | **0.173** | **0.843** | **0.940** |

Los autores indican que diferencias de aproximadamente 0.01 o menos están dentro del ruido para la mayoría de métricas, y que ninguna variante es consistentemente menos sesgada que el baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 el repo ocupa 1.2 GB; en fp16 aproximadamente 0.6 GB de pesos, más overhead de activaciones. Cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia por lotes pequeños (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para entrenamiento desde cero se necesitaron 128 GPUs (no especificadas en la model card).
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas, incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: open_clip (librería nativa del modelo), exportación a ONNX o TorchScript para servir con Triton u otros runtimes; no se documentan pesos GGUF ni soporte directo en llama.cpp/Ollama (no aplica a un modelo CLIP).
- Latencia y throughput: no disponibles en la información proporcionada; para ViT-B/16 a 224 px se espera un throughput alto en GPU modernas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | ImageNet zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clip-vit-base-patch16-mixed-s1.28b | ViT-B/16 (total no disponible) | no disponible | 0.544 | MIT | Hugging Face (open_clip) |
| clip-vit-base-patch16-baseline-s1.28b | ViT-B/16 | no disponible | 0.558 | MIT | Hugging Face (open_clip) |
| clip-vit-base-patch16-hybrid-neutral-mixed-s1.28b | ViT-B/16 | no disponible | 0.561 | MIT | Hugging Face (open_clip) |
| CLIP ViT-B/16 original (OpenAI) | ~150M (visual + texto) | 77 tokens | ~0.68 | MIT | Hugging Face / open_clip |

La comparación con el CLIP original de OpenAI se incluye como referencia de categoría; los valores de ImageNet del original son aproximados y pueden variar según la implementación de evaluación, por lo que no deben tomarse como una comparación estrictamente controlada con las variantes de este estudio.

## Limitaciones y advertencias

- Modelo de investigación: los autores advierten explícitamente que no debe asumirse que sea menos sesgado que un CLIP estándar.
- Los datos sintéticos equilibrados no redujeron el sesgo de forma consistente en las evaluaciones reportadas.
- Hereda los sesgos de los datos web de DataComp y del modelo texto-a-imagen usado para generar la parte sintética.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de asociaciones espurias en clasificación zero-shot.
- Contexto de texto limitado (propio de CLIP) y capacidades multilingües no documentadas.
- Licencia MIT permite uso comercial, pero el modelo no está validado para producción ni para decisiones sensibles.
- Diferencias en métricas de sesgo de ~0.01 o menos están dentro del ruido; no deben interpretarse como mejoras reales.
- No soporta tareas generativas, agentes ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/SynthFairCLIP/clip-vit-base-patch16-mixed-s1.28b
- Dataset Synth-So-B-IT: https://huggingface.co/datasets/SynthFairCLIP/Synth-So-B-IT
- Organización SynthFairCLIP: https://huggingface.co/SynthFairCLIP
- OpenCLIP: https://github.com/mlfoundations/open_clip
- DataComp: https://www.datacomp.ai/
- Paper de CLIP (Radford et al.): https://arxiv.org/abs/2103.00020
- MareNostrum 5 (BSC-CNS): https://www.bsc.es/marenostrum/marenostrum-5
