# Shzmr/Talk2DINO-ViTG

## Resumen

Talk2DINO-ViTG es una extensión no oficial del método Talk2DINO (paper "Talking to DINO", ICCV 2025) que adapta el enfoque original a la variante Giant de DINOv2. El paquete contiene un adaptador MLP entrenado para proyectar embeddings de texto de CLIP ViT-B/16 (512 dimensiones) al espacio de características de DINOv2 Giant (1536 dimensiones), junto con el codificador de texto de CLIP empaquetado para uso directo. No incluye ni carga el backbone DINOv2.

El modelo resuelve el problema de la segmentación abierta de vocabulario (open-vocabulary segmentation): permite asignar etiquetas arbitrarias proporcionadas por el usuario a parches de imagen comparando embeddings de texto proyectados con características espaciales de DINOv2. La innovación clave es que tanto CLIP como DINOv2 permanecen congelados durante el entrenamiento; solo se entrena un MLP pequeño, lo que reduce drásticamente el coste computacional.

Es relevante porque extiende el método original (disponible en variantes Base y Large) a un backbone de mayor capacidad (DINOv2 Giant), alcanzando 81,99% mIoU en VOC 2012 validation. El adaptador se entrenó en 100 épocas sobre pares imagen-caption de COCO 2014 con una única GPU consumer (RTX 5060 Ti de 16 GB), lo que demuestra que el enfoque es reproducible con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador MLP (2 capas lineales: 512→1536 y 1536→1536 con activación tanh) sobre CLIP ViT-B/16 text encoder congelado; proyección al espacio de DINOv2 Giant (1536 dim) |
| Parámetros totales | No disponible (el adaptador MLP es de tamaño reducido; el repo pesa 0,3 GB e incluye el text tower de CLIP) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa prompts de texto cortos para etiquetas) |
| Tipos de cuantización | No disponible (pesos en safetensors y .pth; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, combinado) y PyTorch (`vitg_mlp_infonce.pth`, solo adaptador) |

## Arquitectura y entrenamiento

El sistema sigue el diseño de Talk2DINO: un adaptador MLP que mapea embeddings de texto de CLIP ViT-B/16 (512 dim) al espacio de características de DINOv2 Giant (`dinov2_vitg14_reg`, 1536 dim). El adaptador consta de una capa lineal 512→1536 seguida de tanh y una capa lineal 1536→1536. Tanto CLIP como DINOv2 permanecen congelados; solo se entrena el MLP. En inferencia, los parches de imagen se comparan con los embeddings de texto proyectados (normalizados) mediante similitud coseno para asignar etiquetas.

El entrenamiento se realizó sobre pares imagen-caption de COCO 2014, con Adam, learning rate 1e-4, batch size 128, 100 épocas y pérdida InfoNCE. La extracción de características y el entrenamiento se ejecutaron en una NVIDIA GeForce RTX 5060 Ti de 16 GB VRAM. El paquete combinado (`model.safetensors`) incluye únicamente el text tower de CLIP más el adaptador, no el image encoder de CLIP ni DINOv2. Las salidas no están normalizadas; deben normalizarse antes de calcular similitud coseno. El modelo combinado usa `PyTorchModelHubMixin`, no `AutoModel` de Transformers.

## Capacidades

- Proyección de embeddings de texto de CLIP ViT-B/16 al espacio de características de DINOv2 Giant (512→1536 dimensiones).
- Segmentación abierta de vocabulario: asignación de etiquetas arbitrarias definidas por el usuario a parches de imagen.
- Procesamiento de prompts de texto en inglés para generar embeddings de etiquetas.
- Integración con el pipeline Talk2DINO completo (requiere cargar DINOv2 Giant por separado para la parte visual).
- No es un modelo generativo de texto ni un LLM: no tiene capacidades de razonamiento, código, matemáticas, tool calling ni agentes.
- No soporta visión directamente: el paquete no incluye el image encoder de CLIP ni DINOv2.

## Casos de uso

- Segmentación abierta de vocabulario en imágenes: dado un conjunto de etiquetas definidas por el usuario (por ejemplo, "a cat", "a bicycle"), el modelo proyecta esos textos al espacio DINOv2 y permite comparar con parches de imagen para segmentar objetos sin entrenamiento específico por clase.
- Anotación automática de datasets: generar máscaras preliminares sobre imágenes nuevas usando etiquetas textuales, acelerando el etiquetado manual en pipelines de visión por computador.
- Prototipado de sistemas de búsqueda visual por texto: comparar embeddings de texto proyectados con características de parches de imagen para recuperar regiones que coincidan con una descripción textual.
- Investigación en métodos de alineación texto-imagen: el adaptador sirve como componente reutilizable para experimentar con proyecciones entre espacios de CLIP y DINOv2 sin reentrenar los backbones.
- Evaluación comparativa de backbones: al estar disponible para DINOv2 Giant (junto a las variantes Base y Large originales), permite estudiar cómo escala el rendimiento de segmentación con el tamaño del backbone.
- Integración en pipelines de visión con recursos limitados: el adaptador es pequeño y se entrena en una GPU consumer de 16 GB, lo que facilita su reproducción y ajuste en entornos con hardware modesto.
- Extracción de características de texto para tareas downstream: usar `Talk2DINOText.encode_text()` para obtener embeddings de texto en el espacio DINOv2 Giant que alimenten otros módulos de segmentación o clasificación.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| VOC 2012 validation (1.449 imágenes, 20 clases foreground, PAMR, background excluido) | mIoU | 81,99% |
| VOC 2012 validation | Macro F1 | 89,65% |

La evaluación se realizó con el backbone DINOv2 Giant separado. El macro F1 se deriva de los IoU por clase redondeados. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El adaptador MLP es muy pequeño; la carga del paquete combinado (0,3 GB) requiere poca memoria.
- Para la inferencia completa de segmentación es necesario cargar DINOv2 Giant (`dinov2_vitg14_reg`) por separado, que es el componente que domina el consumo de VRAM (no se especifica en la información disponible).
- El entrenamiento del adaptador se realizó en una NVIDIA GeForce RTX 5060 Ti de 16 GB VRAM.
- No se documentan requisitos de VRAM para inferencia completa ni throughput/latencia.
- Opciones de despliegue: PyTorch con `PyTorchModelHubMixin` (no compatible con `AutoModel` de Transformers); el adaptador solo puede cargarse con PyTorch y OpenAI CLIP.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un LLM).

## Comparativa con modelos similares

| Modelo | Backbone DINOv2 | Dimensiones de salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Talk2DINO-ViTG (este) | Giant (`vitg14_reg`) | 1536 | Apache 2.0 | Hugging Face (Shzmr) |
| Talk2DINO-ViTB (original) | Base | No disponible | No disponible | Hugging Face (lorebianchi98) |
| Talk2DINO-ViTL (original) | Large | No disponible | No disponible | Hugging Face (lorebianchi98) |

Las variantes originales Base y Large fueron publicadas por los autores de Talk2DINO; esta extensión Giant es un entrenamiento independiente no oficial. No se dispone de datos de benchmarks de las variantes Base y Large en la información proporcionada para comparar rendimiento.

## Limitaciones y advertencias

- Extensión no oficial: no es un release de los autores originales de Talk2DINO; el crédito del método corresponde a Luca Barsellotti y colaboradores.
- El paquete no incluye ni carga DINOv2; es imprescindible cargar el backbone `dinov2_vitg14_reg` por separado para la segmentación completa.
- El modelo combinado incluye solo el text tower de CLIP, no su image encoder.
- Las salidas no están normalizadas; deben normalizarse antes de calcular similitud coseno, o los resultados serán incorrectos.
- Solo soporta inglés en los prompts de texto.
- No es compatible con `AutoModel` de Transformers; requiere el código Python incluido en el repositorio.
- El adaptador se entrenó únicamente sobre COCO 2014; su generalización a dominios muy distintos no está documentada.
- Riesgo de alucinación no aplica en el sentido de LLM, pero la asignación de etiquetas depende de la calidad de los embeddings y puede producir segmentaciones erróneas en clases ambiguas o poco representadas.
- La licencia Apache 2.0 permite uso comercial, pero el uso de DINOv2 (cargado por separado) está sujeto a su propia licencia.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Shzmr/Talk2DINO-ViTG
- Repositorio Giant extension: https://github.com/shzmr/Talk2DINO
- Repositorio original Talk2DINO: https://github.com/lorebianchi98/Talk2DINO
- Paper "Talking to DINO" (ICCV 2025): https://arxiv.org/abs/2411.19331
- Checkpoint del adaptador Giant: https://github.com/shzmr/Talk2DINO/blob/main/weights/vitg_mlp_infonce.pth
- Talk2DINO-ViTB (original): https://huggingface.co/lorebianchi98/Talk2DINO-ViTB
- Talk2DINO-ViTL (original): https://huggingface.co/lorebianchi98/Talk2DINO-ViTL
- OpenAI CLIP: https://github.com/openai/CLIP
- DINOv2: https://github.com/facebookresearch/dinov2
- Curvas de entrenamiento y tablas de evaluación: https://github.com/shzmr/Talk2DINO/blob/main/weights/README.md
- Pérdidas por época: https://github.com/shzmr/Talk2DINO/blob/main/weights/results/training.csv
- Licencia del repositorio: https://github.com/shzmr/Talk2DINO/blob/main/LICENSE
