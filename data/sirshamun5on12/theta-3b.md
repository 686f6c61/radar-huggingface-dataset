# SirSHAmun5on12/theta-3B

## Resumen

Theta-3B es el checkpoint de 3B parámetros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no procesa texto ni imágenes, sino los pesos de otras redes neuronales: codifica los parámetros de un modelo en un espacio latente compacto y diferenciable, y los decodifica de vuelta a redes funcionales. El problema que resuelve es el aprendizaje en el espacio de pesos (weight space learning), una línea de investigación que busca tratar los pesos de las redes como datos estructurados y manipulables.

El modelo se entrena con 50.000 modelos de pesos abiertos, curados a partir de más de 3,2 millones de modelos de Hugging Face. El checkpoint de 3B es el mayor de la familia, que también incluye variantes de 200M y 1B. Su relevancia actual radica en que demuestra capacidades emergentes pese a estar entrenado únicamente para reconstruir pesos: los modelos relacionados se agrupan en el espacio latente, la reconstrucción conserva parte de la precisión de la red original y la optimización en el espacio latente puede acelerar el entrenamiento frente a Adam.

La arquitectura es un transformer de 3B parámetros con un encoder y un decoder que operan sobre tensores de pesos. El repositorio ocupa 14,8 GB y los pesos se distribuyen en formato safetensors con licencia MIT, lo que facilita su uso comercial e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (autoencoder sobre espacio de pesos) |
| Parametros totales | 3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

Theta-3B es un autoencoder transformer que mapea los pesos de una red neuronal a un latente compacto y diferenciable, y los reconstruye de vuelta a una red funcional. El entrenamiento se realizó sobre 50.000 modelos de pesos abiertos, seleccionados de un corpus de más de 3,2 millones de modelos de Hugging Face. El objetivo de entrenamiento es la reconstrucción de pesos, sin RLHF ni DPO, ya que no se trata de un modelo generativo de texto.

La innovación principal es el propio paradigma de weight space learning: el latente permite comparar modelos, reconstruirlos y optimizarlos directamente en el espacio de pesos. La model card reporta que la optimización en el espacio latente reduce el número de pasos necesarios para alcanzar la misma precisión de test frente a Adam sobre los pesos, con un factor geométrico de 1,46× en el checkpoint de 3B. También se menciona una restricción de tipo "shell" que mejora la eficiencia en algunos casos, aunque los detalles completos están en el blog y el repositorio.

## Capacidades

- Codificación de pesos de redes neuronales en un latente compacto y diferenciable.
- Decodificación del latente de vuelta a redes funcionales con precisión parcial conservada.
- Comparación y agrupación de modelos relacionados en el espacio latente.
- Optimización en el espacio latente con aceleración frente a Adam sobre los pesos.
- Reconstrucción de arquitecturas diversas: ResNet-18, ResNet-50, ViT-S, CNN de CIFAR-10 y MLP de Higgs.
- Refinamiento iterativo del latente para mejorar la precisión de la red reconstruida.
- No soporta tool calling, agentes, visión ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Compresión y almacenamiento de modelos: codificar los pesos de una red en un latente compacto permite almacenar y transmitir checkpoints con menor huella, y decodificarlos cuando se necesiten.
- Búsqueda y recuperación de modelos: agrupar modelos relacionados en el espacio latente facilita encontrar arquitecturas o entrenamientos similares dentro de un zoo de modelos.
- Inicialización de entrenamiento: usar el latente como punto de partida y optimizar en él reduce pasos frente a Adam en tareas como una CNN de CIFAR-10 (2,11× de aceleración reportada con Theta-3B).
- Refinamiento de checkpoints degradados: decodificar un modelo y aplicar pasos de refinamiento en el latente recupera precisión, por ejemplo ResNet-50 en ImageNet pasa de 60,4% a 67,4% tras 10 pasos.
- Investigación en weight space learning: servir de base para experimentos de SANE, GeoSANE, HuggingSANE o WeightCLIP, comparando representaciones de pesos.
- Detección de modelos relacionados o duplicados: la estructura del latente permite medir similitud entre pesos de forma más directa que comparar tensores completos.
- Análisis de entrenamientos: estudiar cómo se organizan las soluciones de distintos modelos en el espacio latente para entender regularidades del entrenamiento.

## Benchmarks y rendimiento

Resultados reportados en la model card para reconstrucción y refinamiento (top-1 medio sobre 6 redes; originales: 77,7%):

| Modelo | Reconstruccion top-1 | Tras 10 pasos de refinamiento | Aceleracion sobre Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33× |
| Theta-1B | 47,7% | 55,1% | 1,23× |
| Theta-3B | 55,0% | 65,3% | 1,46× |

Resultados por red con Theta-3B:

| Red | Original | Reconstruccion | Tras 10 pasos |
|---|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3% | 83,0% | 84,4% |
| ResNet-18, CIFAR-100 (no vista) | 69,6% | 60,3% | 65,4% |
| ViT-S, CIFAR-10 (no vista) | 85,1% | 73,3% | 81,8% |
| ResNet-18, ImageNet | 69,7% | 52,3% | 62,4% |
| ResNet-50, ImageNet | 76,3% | 60,4% | 67,4% |
| ViT-S, ImageNet | 79,4% | 0,8% | 30,6% |
| GPT-2 (6 capas × 128), LM1B: perdida ↓ | 4,75 | 6,49 | 5,75 |

Optimización en espacio latente (pasos hasta la misma precisión de test, mediana de 10 semillas):

| Tarea | Adam | Theta-3B | Aceleracion |
|---|---:|---:|---:|
| CNN CIFAR-10 (66%) | 7.934 | 3.766 | 2,11× |
| Tiny ViT, CIFAR-10 | 3.060 | 2.540 | 1,20× |
| MLP Higgs | 1.730 | 1.400 | 1,24× |
| Media geometrica | | | 1,46× |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 14,8 GB en el repositorio; en precisión completa (fp32) se necesitan aproximadamente 12 GB solo para los pesos, más memoria para activaciones y el pipeline de codificación/decodificación.
- GPU recomendadas: A100 (40/80 GB) o H100 para cargar el modelo completo en fp32 o fp16 sin fragmentar; RTX 4090 (24 GB) puede alojar los pesos en fp16 con margen limitado para activaciones.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) en fp16; en GPUs de 16 GB probablemente requiera cuantización o descarga parcial a CPU, aunque no se documentan tipos de cuantización.
- Opciones de despliegue: el paquete oficial `wsl-theta` con `WeightSpacePipeline.from_pretrained(...).to("cuda")`; el repositorio de GitHub documenta codificación, decodificación, condicionamiento y guardado. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Theta-3B | 3B | no disponible | Autoencoder de pesos | MIT | Hugging Face |
| Theta-1B | 1B | no disponible | Autoencoder de pesos | MIT | Hugging Face |
| Theta-200M | 200M | no disponible | Autoencoder de pesos | MIT | Hugging Face |
| SANE / GeoSANE / HuggingSANE | no disponible | no disponible | Weight space learning (referencias académicas) | no disponible | Papers |

Las alternativas directas de la misma familia son Theta-200M y Theta-1B, con menor precisión de reconstrucción (37,9% y 47,7% frente a 55,0% de Theta-3B) pero menor coste computacional. Los trabajos SANE, GeoSANE y HuggingSANE son referencias académicas del mismo campo, no checkpoints comparables directamente en esta información.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling ni agentes.
- La reconstrucción de pesos es imperfecta: la media top-1 cae de 77,7% a 55,0% antes de refinamiento, y arquitecturas como ViT-S en ImageNet se degradan severamente (0,8% de reconstrucción).
- El refinamiento en el latente no garantiza recuperar la precisión original; en ViT-S ImageNet solo alcanza 30,6% tras 10 pasos frente al 79,4% original.
- El rendimiento depende de que la arquitectura esté representada en el corpus de entrenamiento; las redes "no vistas" muestran peor reconstrucción.
- No se documentan sesgos, pero el corpus de 50.000 modelos de Hugging Face puede heredar sesgos de esos modelos.
- Riesgo de alucinación no aplica en el sentido habitual, pero la decodificación puede producir redes con comportamiento distinto al original.
- Licencia MIT permite uso comercial, pero conviene revisar las licencias de los modelos cuyos pesos se usaron para entrenar.
- No se documentan idiomas, contexto ni cuantizaciones; la información sobre despliegue en producción es limitada.
- El proyecto es reciente (creado en diciembre de 2026) y con 0 descargas, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/SirSHAmun5on12/theta-3B
- Checkpoint oficial Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- Theta-1B: https://huggingface.co/weightspacelabs/theta-1B
- Theta-200M: https://huggingface.co/weightspacelabs/theta-200M
- Blog: https://weightspacelabs.ai/theta/
- Codigo: https://github.com/weightspacelabs/theta
- Quickstart: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Licencia: https://github.com/weightspacelabs/theta/blob/main/LICENSE
- SANE: https://arxiv.org/abs/2406.09997
- GeoSANE: https://arxiv.org/abs/2603.23408
- HuggingSANE: https://arxiv.org/abs/2510.02096
- WeightCLIP: https://arxiv.org/abs/2607.03551
- NiNo: https://arxiv.org/abs/2409.04434
- GHN-3: https://arxiv.org/abs/2303.04143
- Survey weight space learning: https://arxiv.org/abs/2603.10090
- Benchmarking weight space learning: https://openreview.net/forum?id=r2QmG8OjJ9
- Awesome Weight Space Learning: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning
