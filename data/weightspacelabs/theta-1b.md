# weightspacelabs/theta-1B

## Resumen

Theta-1B es el checkpoint de 1.000 millones de parametros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no procesa texto, imagenes ni codigo: aprende de las propias redes neuronales, codificando y decodificando pesos de modelos directamente mediante un transformer que opera en el espacio de pesos (*weight space*).

El modelo comprime arquitecturas completas en un espacio latente compacto y diferenciable, donde pueden compararse, reconstruirse y optimizarse. Segun la model card, el checkpoint mayor de la familia (Theta-3B) fue entrenado sobre 50.000 modelos abiertos curados a partir de mas de 3,2 millones de modelos de Hugging Face. Theta-1B es la version intermedia de la familia, junto a Theta-200M y Theta-3B.

Su relevancia radica en que abre una via distinta a la del escalado clasico: en lugar de entrenar redes desde cero, permite inicializar, reconstruir o refinar pesos de otras redes en el espacio latente. La model card reporta mejoras de velocidad de hasta 1,23x frente a Adam en optimizacion latente y una precision top-1 media del 47,7% tras reconstruccion (55,1% tras 10 pasos de refinamiento), sobre redes cuyas originales alcanzan el 77,7%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en espacio de pesos (autoencoder codificador-decodificador) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo no opera sobre texto) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Theta es un autoencoder de pesos: un transformer que recibe los tensores de pesos de una red neuronal, los proyecta a un espacio latente compacto y diferenciable, y los decodifica de vuelta en pesos funcionales. La model card no detalla la profundidad, el numero de cabezas ni la dimension del latente del checkpoint de 1B; solo indica que el mayor de la familia es un transformer de 3B parametros entrenado sobre 50.000 modelos abiertos curados de mas de 3,2 millones disponibles en Hugging Face.

El entrenamiento se basa unicamente en reconstruccion de pesos, sin RLHF ni DPO. La model card destaca que, pese a esa unica senal de entrenamiento, emergen propiedades utiles: los modelos relacionados se agrupan en el espacio latente, es posible refinar los latentes para mejorar la precision de la red decodificada y la optimizacion directamente en el espacio latente acelera el entrenamiento frente a Adam sobre los pesos. No se especifica el numero total de tokens ni la composicion detallada del dataset de entrenamiento.

## Capacidades

- Codificacion de pesos de redes neuronales en un espacio latente compacto y diferenciable.
- Decodificacion de latentes de vuelta a pesos funcionales de una red.
- Reconstruccion de redes con precision top-1 media del 47,7% (redes originales al 77,7%).
- Refinamiento en espacio latente: 10 pasos elevan la top-1 media al 55,1%.
- Optimizacion latente de pesos: 1,23x de aceleracion geometrica frente a Adam en tres tareas (CNN de CIFAR-10, ViT diminuto y MLP de Higgs).
- Agrupacion semantica: modelos relacionados caen juntos en el espacio latente.
- Soporte de pipelines de codificacion, decodificacion, condicionamiento y guardado mediante la libreria `wsl-theta`.
- No es un modelo de lenguaje: no genera texto, no hace tool calling, no soporta agentes ni capacidades multilingues.

## Casos de uso

- **Reconstruccion y compresion de checkpoints**: codificar los pesos de una red entrenada en un latente compacto para almacenarla o transmitirla y decodificarla despues, aceptando una perdida de precision controlada (por ejemplo, 82,0% frente a 86,3% en ResNet-18 sobre CIFAR-10 con Theta-1B).
- **Inicializacion y refinamiento de redes**: partir de los latentes de un modelo relacionado y aplicar unos pocos pasos de refinamiento en espacio latente para recuperar precision (en ResNet-18 CIFAR-100, de 58,2% a 65,9% tras 10 pasos).
- **Optimizacion acelerada de pesos**: usar la optimizacion latente como alternativa o complemento de Adam; en el MLP de Higgs, Theta-1B alcanza la misma precision en 1.430 pasos frente a 1.730 de Adam (1,21x).
- **Busqueda y comparacion de modelos**: indexar una coleccion de checkpoints en el espacio latente para recuperar redes similares por proximidad, util en catalogos internos de modelos.
- **Transferencia entre arquitecturas afines**: aprovechar que modelos relacionados se agrupan en el latente para inicializar una red nueva a partir de los latentes de otra de la misma familia.
- **Investigacion en weight space learning**: servir como linea base reproducible (licencia MIT, pesos safetensors, libreria `wsl-theta`) para experimentos de codificacion, reconstruccion y optimizacion de pesos.

## Benchmarks y rendimiento

Resultados de reconstruccion y refinamiento (top-1, redes originales al 77,7% de media):

| Red | Original | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3% | 79,0 → 80,6% | 82,0 → 82,7% | 83,0 → 84,4% |
| ResNet-18, CIFAR-100 (no vista) | 69,6% | 59,1 → 63,2% | 58,2 → 65,9% | 60,3 → 65,4% |
| ViT-S, CIFAR-10 (no vista) | 85,1% | 39,2 → 60,9% | 64,1 → 74,7% | 73,3 → 81,8% |
| ResNet-18, ImageNet | 69,7% | 34,0 → 42,6% | 45,8 → 54,1% | 52,3 → 62,4% |
| ResNet-50, ImageNet | 76,3% | 16,2 → 19,9% | 35,8 → 52,7% | 60,4 → 67,4% |
| ViT-S, ImageNet | 79,4% | 0,1 → 0,1% | 0,3 → 0,6% | 0,8 → 30,6% |
| **Media** | **77,7%** | **37,9 → 44,6%** | **47,7 → 55,1%** | **55,0 → 65,3%** |
| GPT-2 (6 capas x 128), LM1B: perdida next-token ↓ | 4,75 | 7,69 → 6,28 | 7,55 → 6,21 | 6,49 → 5,75 |

Optimizacion latente (pasos hasta la misma precision de test, mediana de 10 semillas):

| Tarea | Adam | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| CNN de CIFAR-10 (66%) | 7.934 | 3.534 (2,25x) | 5.037 (1,58x) | 3.766 (2,11x) |
| ViT diminuto, CIFAR-10 | 3.060 | 2.860 (1,07x) | 3.150 (0,97x) | 2.540 (1,20x) |
| MLP de Higgs | 1.730 | 1.780 (0,97x) | 1.430 (1,21x) | 1.400 (1,24x) |
| **Media geometrica** | | **1,33x** | **1,23x** | **1,46x** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 5,5 GB, lo que sugiere pesos en precision de 16 bits o superior para 1B parametros.
- GPU recomendadas: no disponibles. El quickstart usa `.to("cuda")` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; con 1B parametros y 5,5 GB de repo, un checkpoint en fp16 rondaria 2 GB, pero no hay datos oficiales de cuantizacion ni de VRAM pico.
- Opciones de despliegue: libreria propia `wsl-theta` (`WeightSpacePipeline.from_pretrained(...)`), con soporte de PyTorch y CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (reconstruccion media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Theta-200M | 200M | No disponible | 37,9% → 44,6% | MIT | Hugging Face |
| Theta-1B | 1B | No disponible | 47,7% → 55,1% | MIT | Hugging Face |
| Theta-3B | 3B | No disponible | 55,0% → 65,3% | MIT | Hugging Face |

Alternativas academicas citadas en la model card (SANE, GeoSANE, HuggingSANE, WeightCLIP, NiNo, GHN-3) pertenecen a la misma linea de weight space learning, pero no se aportan cifras comparativas directas con Theta-1B.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; no admite tool calling ni uso como asistente.
- La reconstruccion de pesos es imperfecta: en Theta-1B la media cae del 77,7% al 47,7%, y en ViT-S sobre ImageNet la precision es practicamente nula (0,3%).
- La optimizacion latente no siempre supera a Adam: en el ViT diminuto de CIFAR-10, Theta-1B es 0,97x (mas lento que Adam).
- El rendimiento depende de la arquitectura: redes muy distintas a las del entrenamiento (por ejemplo, ViT-S en ImageNet) se degradan drasticamente.
- No se detallan sesgos ni composicion del dataset de entrenamiento; los 50.000 modelos provienen de Hugging Face, con los sesgos y sesgos de seleccion que ello implica.
- La longitud de contexto y los tipos de cuantizacion no estan documentados, lo que dificulta planificar despliegues en produccion.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los modelos cuyos pesos se codifiquen o reconstruyan.
- La informacion publicada corresponde a la model card y al blog del autor; no hay evaluacion independiente disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weightspacelabs/theta-1B
- Blog: https://weightspacelabs.ai/theta/
- Articulo: https://arxiv.org/abs/2612.25075
- Codigo: https://github.com/weightspacelabs/theta
- Quickstart: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Theta-200M: https://huggingface.co/weightspacelabs/theta-200M
- Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- Trabajos relacionados: https://arxiv.org/abs/2406.09997, https://arxiv.org/abs/2603.23408, https://arxiv.org/abs/2510.02096, https://arxiv.org/abs/2607.03551, https://arxiv.org/abs/2409.04434, https://arxiv.org/abs/2303.04143, https://arxiv.org/abs/2603.10090
- Benchmarking: https://openreview.net/forum?id=r2QmG8OjJ9
- Awesome Weight Space Learning: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning
