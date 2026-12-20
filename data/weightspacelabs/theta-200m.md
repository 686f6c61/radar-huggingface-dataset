# weightspacelabs/theta-200M

## Resumen

Theta-200M es el checkpoint de 200 millones de parámetros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no procesa texto ni imágenes: aprende de las propias redes neuronales, codificando y decodificando sus pesos directamente en un espacio latente compacto y diferenciable.

El modelo resuelve un problema específico del aprendizaje en espacio de pesos (weight space learning): comprimir los pesos de una red neuronal en una representación latente de baja dimensión que permita comparar, reconstruir y optimizar redes. Está pensado como una herramienta de infraestructura para investigadores que trabajan en meta-aprendizaje, inicialización de redes, optimización de pesos y análisis de modelos.

Es relevante ahora porque forma parte de la primera familia de modelos fundacionales de espacio de pesos publicada con checkpoints abiertos (200M, 1B y 3B), entrenada sobre 50.000 modelos de pesos abiertos curados a partir de más de 3,2 millones de modelos de Hugging Face. Su licencia MIT y su tamaño moderado lo hacen accesible para experimentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (encoder-decoder de espacio de pesos, según la model card) |
| Parámetros totales | 200M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada son pesos de redes, no tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

Theta-200M es un transformer de 200 millones de parámetros entrenado para codificar los pesos de una red neuronal en un vector latente compacto y decodificarlos de vuelta a pesos funcionales. La familia Theta se entrenó sobre 50.000 modelos de pesos abiertos, seleccionados de un conjunto de más de 3,2 millones de modelos disponibles en Hugging Face. El checkpoint mayor de la familia, Theta-3B, es un transformer de 3.000 millones de parámetros.

El entrenamiento se centra en la reconstrucción de pesos: el modelo aprende a comprimir y restaurar los parámetros de redes como ResNet-18, ResNet-50, ViT-S y GPT-2 pequeños. Aunque el objetivo de entrenamiento es únicamente la reconstrucción, los latentes resultantes muestran propiedades útiles: redes relacionadas se agrupan en el espacio latente, y la optimización directamente en el espacio latente puede acelerar el entrenamiento frente a Adam sobre los pesos. La model card no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se usaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Codificación de pesos de redes neuronales en un espacio latente compacto y diferenciable.
- Decodificación de latentes de vuelta a pesos funcionales de una red.
- Reconstrucción de redes con precisión variable según el tamaño del modelo y la arquitectura objetivo.
- Refinamiento en espacio latente: pasos adicionales de optimización sobre los latentes mejoran la precisión de la red reconstruida.
- Optimización de pesos en espacio latente con aceleración frente a Adam (1,33× de media geométrica en el checkpoint de 200M).
- Agrupación de redes relacionadas en el espacio latente (propiedad emergente, no entrenada explícitamente).
- Soporte de pipelines de codificación, decodificación, condicionamiento y guardado mediante la librería `wsl-theta`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni agentes, ni capacidades multilingües.

## Casos de uso

- Compresión de checkpoints: codificar los pesos de una red en un latente compacto para almacenar o transmitir modelos con menor huella, decodificándolos cuando se necesiten.
- Inicialización de redes: usar el decodificador para generar pesos iniciales de una red a partir de un latente, evitando inicializaciones aleatorias en entrenamientos desde cero.
- Optimización en espacio latente: entrenar una red optimizando sus latentes en lugar de sus pesos directamente, logrando convergencia más rápida que Adam en tareas como una CNN de CIFAR-10 (2,25× de aceleración con Theta-200M).
- Análisis y comparación de modelos: proyectar checkpoints en el espacio latente para medir similitud entre redes, detectar familias de modelos o estudiar la geometría del espacio de pesos.
- Investigación en meta-aprendizaje: usar Theta como backbone para experimentos de weight space learning, benchmarking o aprendizaje de optimizadores.
- Refinamiento de modelos reconstruidos: aplicar pasos de refinamiento en latente para recuperar precisión perdida tras la reconstrucción (por ejemplo, en ResNet-18 sobre CIFAR-10 se pasa de 79,0% a 80,6% top-1 con 10 pasos).
- Búsqueda y recuperación de modelos: indexar latentes de una colección de checkpoints para recuperar redes similares a una consulta dada.

## Benchmarks y rendimiento

Resultados de reconstrucción y refinamiento en red (top-1 accuracy, media de 6 redes; originales: 77,7%):

| Modelo | Reconstrucción top-1 | Tras 10 pasos de refinamiento | Aceleración vs Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33× |
| Theta-1B | 47,7% | 55,1% | 1,23× |
| Theta-3B | 55,0% | 65,3% | 1,46× |

Resultados por red (top-1 accuracy, reconstrucción → tras 10 pasos de refinamiento):

| Red | Original | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3% | 79,0 → 80,6% | 82,0 → 82,7% | 83,0 → 84,4% |
| ResNet-18, CIFAR-100 (no vista) | 69,6% | 59,1 → 63,2% | 58,2 → 65,9% | 60,3 → 65,4% |
| ViT-S, CIFAR-10 (no vista) | 85,1% | 39,2 → 60,9% | 64,1 → 74,7% | 73,3 → 81,8% |
| ResNet-18, ImageNet | 69,7% | 34,0 → 42,6% | 45,8 → 54,1% | 52,3 → 62,4% |
| ResNet-50, ImageNet | 76,3% | 16,2 → 19,9% | 35,8 → 52,7% | 60,4 → 67,4% |
| ViT-S, ImageNet | 79,4% | 0,1 → 0,1% | 0,3 → 0,6% | 0,8 → 30,6% |
| GPT-2 (6 capas × 128), LM1B: loss ↓ | 4,75 | 7,69 → 6,28 | 7,55 → 6,21 | 6,49 → 5,75 |

Optimización en espacio latente (pasos para alcanzar la misma precisión de test, mediana de 10 semillas):

| Tarea | Adam | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| CNN CIFAR-10 (66% test) | 7.934 | 3.534 (2,25×) | 5.037 (1,58×) | 3.766 (2,11×) |
| Tiny ViT, CIFAR-10 | 3.060 | 2.860 (1,07×) | 3.150 (0,97×) | 2.540 (1,20×) |
| Higgs MLP | 1.730 | 1.780 (0,97×) | 1.430 (1,21×) | 1.400 (1,24×) |
| Media geométrica | — | 1,33× | 1,23× | 1,46× |

Con la restricción de shell, Theta-200M entrena la CNN en 2.822 pasos (2,81×).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 200M de parámetros en precisión completa (fp32) serían aproximadamente 0,8 GB de pesos, más el coste de codificar los pesos de la red objetivo.
- GPU recomendadas: no especificadas; el quickstart usa `.to("cuda")`, por lo que cualquier GPU CUDA con VRAM suficiente es válida.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos 2-4 GB de VRAM, aunque la VRAM total depende del tamaño de la red que se codifique o decodifique.
- Opciones de despliegue: librería `wsl-theta` (PyTorch) mediante `WeightSpacePipeline.from_pretrained("weightspacelabs/theta-200M").to("cuda")`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Reconstrucción top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Theta-200M | 200M | no aplica | 37,9% (44,6% refinado) | MIT | Hugging Face |
| Theta-1B | 1B | no aplica | 47,7% (55,1% refinado) | MIT | Hugging Face |
| Theta-3B | 3B | no aplica | 55,0% (65,3% refinado) | MIT | Hugging Face |

Otros trabajos de referencia en weight space learning (SANE, GeoSANE, HuggingSANE, WeightCLIP, NiNo, GHN-3) no son modelos fundacionales comparables en tamaño y disponibilidad de checkpoints; se citan como trabajo relacionado en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades conversacionales.
- La reconstrucción de redes grandes es limitada en el checkpoint de 200M: ResNet-50 sobre ImageNet cae de 76,3% a 16,2% top-1 tras reconstrucción, y ViT-S sobre ImageNet prácticamente no se recupera (0,1%).
- El rendimiento depende fuertemente de la arquitectura objetivo y del tamaño del checkpoint; los modelos mayores (1B, 3B) reconstruyen mejor.
- Los latentes pueden no capturar bien redes fuera de la distribución de entrenamiento (la model card distingue redes "unseen" de las del zoo de entrenamiento).
- No hay información sobre sesgos, idiomas ni comportamiento en dominios distintos a los de los modelos de visión y MLP evaluados.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero la model card no ofrece garantías ni soporte.
- En producción, la dependencia de la librería `wsl-theta` y la ausencia de soporte en servidores de inferencia estándar (vLLM, TGI) limitan el despliegue a entornos PyTorch personalizados.

## Enlaces

- Hugging Face: https://huggingface.co/weightspacelabs/theta-200M
- Blog: https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release
- Paper (arXiv): https://arxiv.org/abs/2612.25075
- Código: https://github.com/weightspacelabs/theta
- Quickstart (notebook): https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Licencia: https://github.com/weightspacelabs/theta/blob/main/LICENSE
- Theta-1B: https://huggingface.co/weightspacelabs/theta-1B
- Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- Awesome Weight Space Learning: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning
- SANE: https://arxiv.org/abs/2406.09997
- GeoSANE: https://arxiv.org/abs/2603.23408
- HuggingSANE: https://arxiv.org/abs/2510.02096
- WeightCLIP: https://arxiv.org/abs/2607.03551
- NiNo: https://arxiv.org/abs/2409.04434
- GHN-3: https://arxiv.org/abs/2303.04143
- Survey of Weight Space Learning: https://arxiv.org/abs/2603.10090
- Benchmarking weight space learning (OpenReview): https://openreview.net/forum?id=r2QmG8OjJ9
