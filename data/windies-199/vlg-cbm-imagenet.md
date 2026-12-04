# windies-199/VLG-CBM-ImageNet

## Resumen

VLG-CBM (Vision-Language Guided Concept Bottleneck Model) es un modelo de clasificación de imágenes interpretable por diseño, desarrollado por Divyansh Srivastava, Ge Yan y Tsui-Wei Weng (Trustworthy ML Lab, UC San Diego) y presentado en NeurIPS 2024. El checkpoint publicado en Hugging Face corresponde a los pesos de ImageNet con backbone ResNet-50, la variante del paper que no depende de CLIP.

El modelo resuelve un problema clásico de los Concept Bottleneck Models: la pérdida de precisión frente a modelos caja negra. VLG-CBM introduce una capa cuello de botella de 4300 conceptos aprendidos con anotaciones de Grounding DINO y una capa final lineal dispersa entrenada con GLM-SAGA, que permite controlar explícitamente el número de conceptos efectivos (NEC) por clase. La predicción pasa por conceptos intermedios legibles, de modo que cada decisión es trazable.

Con un ResNet-50 congelado como extractor, el modelo alcanza un 73,98% de Top-1 en ImageNet val promediando NEC de 5 a 30, y hasta un 74,46% con NEC=30. Es relevante para investigadores que necesitan modelos de visión auditables sin renunciar a una precisión razonable, y como referencia metodológica para el entrenamiento de CBMs guiados por visión-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-50 congelado) + capa cuello de botella lineal (2048 a 4300) + capa final lineal dispersa (4300 a 1000) |
| Parametros totales | no disponible (el backbone ResNet-50 tiene ~25,6 M; CBL 2048x4300 y capa final 4300x1000 dispersa) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | no disponible (pesos PyTorch .pt en fp32) |
| Idiomas soportados | no aplica (clasificacion de imagenes en ingles, etiquetas ImageNet) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dict (.pt) |

## Arquitectura y entrenamiento

La arquitectura es un CBM de tres etapas. El backbone es un ResNet-50 preentrenado en ImageNet y congelado; las características se extraen de `layer4` y se agregan con global average pooling a 2048 dimensiones. La capa cuello de botella (CBL) es una capa lineal de 2048 a 4300 conceptos, entrenada con pérdida BCE (peso positivo 8000), SGD con lr 0.01, weight decay 1e-5, batch size 64 y 10 épocas, usando un 10% del train de ImageNet como validación. Los conceptos se anotan con Grounding DINO con umbral de confianza 0.15, y se aplica un crop-to-concept con probabilidad 0.5.

La capa final es una capa lineal dispersa de 4300 conceptos a 1000 clases, entrenada con GLM-SAGA (step size 0.1, 80 iteraciones por lambda, alpha 0.99) y podada a un NEC exacto. El NEC es el número medio de pesos no nulos por clase en la capa final, lo que controla directamente la interpretabilidad: con NEC=5 cada clase depende de solo 5 conceptos. La predicción se calcula como `logits = W_g @ ((CBL(backbone(x)) - mean) / std) + b_g`, con normalización de las activaciones de concepto. Semilla 6885.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Razonamiento interpretable: produce 4300 activaciones de concepto intermedias que explican la predicción.
- Control explícito del grado de interpretabilidad mediante el parámetro NEC (5 a 30 conceptos efectivos por clase).
- Trazabilidad de la decisión: cada clase se asocia a un conjunto disperso y pequeño de conceptos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Investigación en interpretabilidad: analizar qué conceptos activan cada clase y comparar el efecto del NEC sobre la precisión y la legibilidad del modelo.
- Auditoría de sistemas de visión: en dominios regulados, usar las activaciones de concepto para justificar por qué una imagen se clasificó en una categoría concreta.
- Detección de sesgos y atajos: inspeccionar los conceptos asociados a clases sensibles para identificar dependencias espurias.
- Docencia y divulgación: mostrar de forma tangible cómo un modelo conecta regiones de la imagen con conceptos semánticos y con la etiqueta final.
- Baseline para nuevos CBMs: servir de referencia reproducible (NEC=5 a 30) al comparar métodos de cuello de botella de concepto.
- Prototipado de clasificación con requisitos de explicabilidad: sustituir una caja negra por un modelo cuyo comportamiento intermedio es inspeccionable, aceptando el coste de precisión frente a un ResNet-50 estándar.
- Estudio de destilación de conocimiento desde modelos visión-lenguaje: usar los conceptos anotados por Grounding DINO como señal supervisada en nuevos pipelines.

## Benchmarks y rendimiento

Resultados en ImageNet val (50.000 imágenes), Top-1 accuracy según NEC:

| NEC | Top-1 accuracy |
|---|---|
| 5 | 73,15% |
| 10 | 73,75% |
| 15 | 74,06% |
| 20 | 74,10% |
| 25 | 74,37% |
| 30 | 74,46% |
| Media (NEC=5,10,...,30) | 73,98% |

La configuración `final.pt` (NEC≈3,8) alcanza 72,79% y no es la reportada en el paper. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 a 2 GB en fp32 para el conjunto ResNet-50 + CBL + capa final; el repo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: PyTorch nativo (código del repositorio VLG-CBM); exportación a ONNX o TorchScript posible; no hay soporte directo en vLLM, llama.cpp, Ollama ni TGI por ser un modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada; dependerá del backbone ResNet-50 y del batch.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/entrada | Top-1 ImageNet | Interpretabilidad | Licencia |
|---|---|---|---|---|---|
| VLG-CBM (ResNet-50) | ResNet-50 + CBL + capa dispersa | 224x224 | 73,98% (media NEC 5-30) | Alta (conceptos explícitos) | no disponible |
| ResNet-50 estándar | CNN | 224x224 | ~76,1% | Nula | BSD-3 (torchvision) |
| CBM clásico (Koh et al.) | ResNet + conceptos | 224x224 | típicamente por debajo de 73% | Alta | según implementación |
| CLIP zero-shot (ViT-B/32) | Transformer visión-lenguaje | 224x224 | ~68% en ImageNet | Baja | MIT (pesos OpenAI) |

La comparativa con CBMs clásicos y CLIP se ofrece como referencia de categoría; los valores exactos de CBM clásico no están disponibles en la información proporcionada y deben verificarse en las fuentes originales.

## Limitaciones y advertencias

- Solo clasifica las 1000 clases de ImageNet-1k; no es un modelo generalista.
- La precisión es inferior a la de un ResNet-50 estándar (~76%), un coste inherente a la interpretabilidad.
- Los 4300 conceptos provienen de anotaciones automáticas de Grounding DINO con umbral 0.15, por lo que heredan sus errores y sesgos.
- Riesgo de conceptos espurios o correlaciones no causales entre conceptos y clases, especialmente con NEC bajo.
- No hay información sobre sesgos demográficos ni sobre el rendimiento en dominios fuera de ImageNet.
- La licencia no está declarada; antes de uso comercial debe contactarse con los autores.
- El checkpoint `final.pt` no reproduce la configuración del paper; para reproducibilidad deben usarse los ficheros `W_g@NEC=...` y `b_g@NEC=...`.
- No incluye tokenizador, generación de texto ni API de chat; la integración requiere el código del repositorio y preprocesado específico (Resize 256, CenterCrop 224, normalización ImageNet).

## Enlaces

- Hugging Face: https://huggingface.co/windies-199/VLG-CBM-ImageNet
- Paper (arXiv): https://arxiv.org/abs/2408.01432
- Repositorio de código: https://github.com/Trustworthy-ML-Lab/VLG-CBM
- NeurIPS 2024 (proceedings): https://proceedings.neurips.cc/paper_files/paper/2024
