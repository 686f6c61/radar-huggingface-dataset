# weightspacelabs/theta-3B

## Resumen

Theta-3B es el checkpoint de 3.000 millones de parámetros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no aprende de texto, imágenes o código, sino de las propias redes neuronales: codifica los pesos de un modelo en un espacio latente compacto y diferenciable, y los decodifica de vuelta en redes funcionales. El checkpoint más grande de esta familia es un transformer de 3B parámetros entrenado sobre 50.000 modelos de pesos abiertos, curados a partir de más de 3,2 millones de modelos en Hugging Face.

La relevancia de Theta radica en que aborda el weight space learning (aprendizaje en el espacio de pesos) como una tarea fundacional: permite comparar, reconstruir y optimizar modelos directamente en el espacio de sus parámetros. Aunque solo fue entrenado para reconstruir pesos, ya muestra capacidades útiles: modelos relacionados se agrupan en el espacio latente, un ResNet-50 de ImageNet alcanza un 60,4 % de top-1 tras la reconstrucción y un 67,4 % tras 10 pasos de refinamiento (frente al 76,3 % del original), y una pequeña CNN de CIFAR-10 alcanza el 66 % de precisión en 2,8 veces menos pasos que Adam sobre los pesos.

El modelo se distribuye bajo licencia MIT, con pesos en formato safetensors y una librería propia (`wsl-theta`) para su uso. No es un modelo de generación de texto ni un asistente conversacional: es una herramienta de investigación y desarrollo para manipular redes neuronales en el espacio de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fundacional de redes neuronales, autoencoder de pesos) |
| Parametros totales | 3B (3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Theta-3B es un transformer de 3B parámetros que actúa como autoencoder de pesos: un codificador proyecta los pesos de una red neuronal de entrada en un espacio latente compacto y diferenciable, y un decodificador los reconstruye en una red funcional. El modelo se entrenó sobre 50.000 modelos de pesos abiertos curados de los más de 3,2 millones disponibles en Hugging Face, con el objetivo de reconstruir los pesos originales. El repositorio ocupa 14,8 GB, coherente con un checkpoint de 3B parámetros en precisión completa o media.

La innovación técnica principal es el propio planteamiento del weight space learning como tarea fundacional: el espacio latente resultante permite comparar modelos (los relacionados se agrupan), reconstruirlos y optimizarlos. El modelo se acompaña de una librería (`wsl-theta`) con una `WeightSpacePipeline` que expone operaciones de codificación, decodificación, condicionamiento y guardado. No se detalla en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Codificación de los pesos de una red neuronal en un espacio latente compacto y diferenciable.
- Decodificación de latentes de vuelta en redes neuronales funcionales.
- Reconstrucción de pesos con precisión variable según el tamaño del modelo (Theta-3B es el checkpoint con mejor reconstrucción de la familia).
- Refinamiento en el espacio latente: 10 pasos de refinamiento mejoran la precisión top-1 de las redes reconstruidas.
- Optimización en el espacio latente con aceleración frente a Adam sobre los pesos (1,46× de media geométrica en las tareas evaluadas).
- Agrupación de modelos relacionados en el espacio latente (comparación y organización de redes).
- Condicionamiento y guardado de pipelines mediante la librería `wsl-theta`.
- No soporta tool calling, agentes, generación de texto, visión ni audio: no es un modelo de lenguaje ni multimodal.

## Casos de uso

- Reconstrucción y compresión de modelos: codificar los pesos de una red en un latente compacto y decodificarlos para obtener una versión funcional, útil para almacenar o transmitir modelos de forma más eficiente.
- Optimización de redes en el espacio latente: entrenar una CNN pequeña o un MLP en el espacio latente de Theta en lugar de sobre los pesos, reduciendo el número de pasos necesarios (hasta 2,11× en una CNN de CIFAR-10 frente a Adam).
- Búsqueda y organización de zoos de modelos: usar el espacio latente para agrupar modelos relacionados y compararlos, facilitando la curación de colecciones de pesos.
- Refinamiento de modelos reconstruidos: partir de un modelo decodificado y aplicar pasos de refinamiento en el latente para recuperar precisión (por ejemplo, ResNet-50 de ImageNet del 60,4 % al 67,4 %).
- Investigación en weight space learning: servir como checkpoint de referencia para experimentos de codificación, decodificación y optimización de pesos, con comparativas frente a Theta-200M y Theta-1B.
- Inicialización y transferencia entre arquitecturas: explorar la reconstrucción de arquitecturas no vistas (ResNet-18, ViT-S) para estudiar la generalización del espacio latente.
- Análisis de similitud entre modelos: comparar redes en el espacio latente para detectar linajes, duplicados o relaciones entre checkpoints.

## Benchmarks y rendimiento

Resultados publicados en la model card. La reconstrucción es la precisión top-1 media de 6 redes decodificadas desde los latentes de Theta (originales: 77,7 %), antes y después de 10 pasos de refinamiento. La optimización latente mide los pasos hasta la misma precisión de test que Adam sobre los pesos (media geométrica sobre una CNN de CIFAR-10, un ViT pequeño y un MLP de Higgs).

| Modelo | Reconstrucción, top-1 | Tras 10 pasos de refinamiento, top-1 | Aceleración de optimización latente frente a Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9 % | 44,6 % | 1,33× |
| Theta-1B | 47,7 % | 55,1 % | 1,23× |
| Theta-3B | 55,0 % | 65,3 % | 1,46× |

Resultados por red (top-1 desde los latentes del codificador, antes → después de 10 pasos de refinamiento):

| Red | Original | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3 % | 79,0 → 80,6 % | 82,0 → 82,7 % | 83,0 → 84,4 % |
| ResNet-18, CIFAR-100 (no vista) | 69,6 % | 59,1 → 63,2 % | 58,2 → 65,9 % | 60,3 → 65,4 % |
| ViT-S, CIFAR-10 (no vista) | 85,1 % | 39,2 → 60,9 % | 64,1 → 74,7 % | 73,3 → 81,8 % |
| ResNet-18, ImageNet | 69,7 % | 34,0 → 42,6 % | 45,8 → 54,1 % | 52,3 → 62,4 % |
| ResNet-50, ImageNet | 76,3 % | 16,2 → 19,9 % | 35,8 → 52,7 % | 60,4 → 67,4 % |
| ViT-S, ImageNet | 79,4 % | 0,1 → 0,1 % | 0,3 → 0,6 % | 0,8 → 30,6 % |
| Media | 77,7 % | 37,9 → 44,6 % | 47,7 → 55,1 % | 55,0 → 65,3 % |
| GPT-2 (6 capas × 128), LM1B: pérdida de siguiente token ↓ | 4,75 | 7,69 → 6,28 | 7,55 → 6,21 | 6,49 → 5,75 |

Optimización latente por tarea (pasos hasta la misma precisión de test, mediana de 10 semillas):

| Tarea | Adam | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| CNN de CIFAR-10 (66 % de precisión) | 7.934 | 3.534 (2,25×) | 5.037 (1,58×) | 3.766 (2,11×) |
| ViT pequeño, CIFAR-10 | 3.060 | 2.860 (1,07×) | 3.150 (0,97×) | 2.540 (1,20×) |
| MLP de Higgs | 1.730 | 1.780 (0,97×) | 1.430 (1,21×) | 1.400 (1,24×) |
| Media geométrica | — | 1,33× | 1,23× | 1,46× |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un checkpoint de 3B parámetros en safetensors requiere del orden de 12 GB en precisión de 32 bits o 6 GB en 16 bits solo para los pesos, más el coste de codificar y decodificar las redes de entrada.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría esperar GPUs de 16-24 GB o superiores (RTX 4090, A100, H100), pero no hay datos oficiales.
- Cabe en GPU de consumo: no confirmado; el tamaño del checkpoint es compatible con GPUs de 16 GB o más en precisión reducida, pero no se ha publicado una guía de requisitos.
- Opciones de despliegue: la vía oficial es la librería `wsl-theta` con `WeightSpacePipeline.from_pretrained(...).to("cuda")`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparación con los otros checkpoints de la misma familia Theta, que son las alternativas directamente comparables en weight space learning.

| Modelo | Parámetros | Reconstrucción top-1 | Tras refinamiento | Aceleración latente | Licencia |
|---|---:|---:|---:|---:|---|
| Theta-3B | 3B | 55,0 % | 65,3 % | 1,46× | MIT |
| Theta-1B | 1B | 47,7 % | 55,1 % | 1,23× | MIT |
| Theta-200M | 200M | 37,9 % | 44,6 % | 1,33× | MIT |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a instrucciones ni soporta tool calling, agentes o razonamiento multi-step.
- La reconstrucción de pesos es imperfecta: la media de top-1 reconstruido es del 55,0 % frente al 77,7 % de los originales, y en algunas arquitecturas (ViT-S en ImageNet) la reconstrucción es prácticamente nula (0,8 %).
- El refinamiento en el latente mejora los resultados pero no alcanza a los originales en la mayoría de redes.
- Riesgo de generalización limitada a arquitecturas y dominios no vistos; el propio autor distingue entre redes vistas y no vistas en sus resultados.
- No hay información sobre sesgos, alucinación o comportamiento en producción, dado que no es un modelo generativo.
- La licencia MIT permite uso comercial, pero la información disponible no detalla restricciones adicionales sobre los modelos reconstruidos.
- El ecosistema de despliegue es limitado: depende de la librería propia `wsl-theta` y no hay soporte documentado para servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/weightspacelabs/theta-3B
- Blog: https://weightspacelabs.ai/theta/
- Código: https://github.com/weightspacelabs/theta
- Quickstart (notebook): https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Licencia: https://github.com/weightspacelabs/theta/blob/main/LICENSE
- Theta-200M: https://huggingface.co/weightspacelabs/theta-200M
- Theta-1B: https://huggingface.co/weightspacelabs/theta-1B
- SANE — Schürholt et al.: https://arxiv.org/abs/2406.09997
- GeoSANE — Hanna et al.: https://arxiv.org/abs/2603.23408
- HuggingSANE — Falk et al.: https://arxiv.org/abs/2510.02096
- WeightCLIP — Asefaw et al.: https://arxiv.org/abs/2607.03551
- NiNo — Knyazev et al.: https://arxiv.org/abs/2409.04434
- GHN-3 — Knyazev et al.: https://arxiv.org/abs/2303.04143
- A Survey of Weight Space Learning — Han et al.: https://arxiv.org/abs/2603.10090
- Benchmarking en weight space learning: https://openreview.net/forum?id=r2QmG8OjJ9
- Awesome Weight Space Learning: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning
