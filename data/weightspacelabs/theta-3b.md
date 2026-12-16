# weightspacelabs/theta-3B

## Resumen

Theta-3B es el checkpoint de 3.000 millones de parametros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no aprende de texto, imagenes o codigo, sino de las propias redes neuronales: codifica los pesos de un modelo en un espacio latente compacto y diferenciable, y los decodifica de vuelta en redes funcionales. El modelo esta pensado para comparar, reconstruir y optimizar pesos directamente en el espacio de pesos.

El checkpoint de 3B es el mayor de la familia (junto con Theta-200M y Theta-1B) y fue entrenado sobre 50.000 modelos de pesos abiertos, curados a partir de mas de 3,2 millones de modelos de Hugging Face. Aunque su objetivo de entrenamiento es unicamente la reconstruccion de pesos, muestra capacidades emergentes utiles: modelos relacionados se agrupan en el espacio latente, la reconstruccion de una ResNet-50 de ImageNet alcanza un 60,4% de precision top-1 (67,4% tras 10 pasos de refinamiento, frente al 76,3% original) y la optimizacion latente sobre una CNN de CIFAR-10 llega a la misma precision de test en 2,8 veces menos pasos que Adam.

Es relevante ahora porque propone un cambio de paradigma: tratar los pesos como una modalidad de primera clase, con aplicaciones potenciales en analisis de modelos, compresion, inicializacion y optimizacion de redes. Su licencia MIT y su publicacion en Hugging Face (4.538 descargas y 542 likes en el momento de la consulta) facilitan la experimentacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fundacional de espacio de pesos, con encoder y decoder de pesos) |
| Parametros totales | 3B (checkpoint Theta-3B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch; tamano del repo 14,8 GB) |

## Arquitectura y entrenamiento

Theta es un transformer de 3.000 millones de parametros entrenado como autoencoder de pesos: codifica los parametros de una red neuronal en un latente compacto y diferenciable, y los decodifica de vuelta a una red funcional. El entrenamiento se realizo sobre 50.000 modelos de pesos abiertos curados a partir de mas de 3,2 millones de modelos en Hugging Face, lo que proporciona una coleccion diversa de arquitecturas (CNN, ViT, MLP, transformers pequenos como GPT-2) y tareas (vision, lenguaje, datos tabulares).

La innovacion principal es el propio objetivo de aprendizaje: en lugar de predecir tokens, el modelo aprende a reconstruir pesos. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles. El modelo se distribuye con la libreria `wsl-theta` y una `WeightSpacePipeline` que permite codificar, decodificar, condicionar y guardar pipelines de espacio de pesos.

## Capacidades

- Codificacion de pesos de redes neuronales en un espacio latente compacto y diferenciable.
- Decodificacion de latentes de vuelta a redes funcionales (reconstruccion de pesos).
- Refinamiento latente: 10 pasos de refinamiento mejoran la precision top-1 de las redes reconstruidas (por ejemplo, ResNet-50 de ImageNet pasa de 60,4% a 67,4%).
- Optimizacion latente: entrenamiento de redes en el espacio latente con aceleracion frente a Adam (hasta 2,25x en una CNN de CIFAR-10 y 1,46x de media geometrica en el checkpoint 3B).
- Agrupacion semantica: modelos relacionados caen juntos en el espacio latente, lo que habilita comparacion y analisis de modelos.
- Soporte para distintas arquitecturas: CNN (ResNet-18, ResNet-50), ViT (ViT-S), MLP (Higgs MLP) y transformers de lenguaje (GPT-2 de 6 capas x 128).
- No es un modelo de generacion de texto ni de vision: no dispone de tool calling, agentes ni capacidades multilingues en el sentido habitual.
- Capacidades especiales: pipeline de espacio de pesos con soporte de condicionamiento y restriccion de shell (shell constraint) para entrenamiento.

## Casos de uso

- Analisis y comparacion de modelos: codificar los pesos de varios checkpoints en el espacio latente de Theta permite medir similitud entre modelos y agrupar arquitecturas relacionadas, util para auditoria de modelos y deteccion de derivaciones.
- Reconstruccion y compresion de redes: usar el autoencoder para almacenar redes en un latente compacto y reconstruirlas posteriormente, con la opcion de aplicar pasos de refinamiento para recuperar precision.
- Optimizacion de redes en el espacio latente: entrenar una CNN o un ViT pequeno optimizando el latente en lugar de los pesos, reduciendo el numero de pasos necesarios frente a Adam (hasta 2,25x en CIFAR-10 CNN).
- Inicializacion de modelos: decodificar un latente cercano a la arquitectura objetivo para obtener una inicializacion informada en lugar de una inicializacion aleatoria.
- Investigacion en weight space learning: servir como baseline y modelo fundacional para experimentos de representacion de pesos, comparacion con SANE, GeoSANE, HuggingSANE, WeightCLIP, NiNo o GHN-3.
- Exploracion de espacio latente para modelos de lenguaje: el checkpoint incluye resultados sobre GPT-2 (6 capas x 128) en LM1B, por lo que puede usarse para estudiar la reconstruccion de transformers pequenos de lenguaje.
- Prototipado de pipelines de pesos: la `WeightSpacePipeline` de `wsl-theta` permite integrar codificacion, decodificacion y guardado en flujos de experimentacion reproducibles.

## Benchmarks y rendimiento

Reconstruccion y refinamiento (precision top-1 media de 6 redes decodificadas; originales: 77,7%):

| Modelo | Reconstruccion top-1 | Tras 10 pasos de refinamiento | Aceleracion en optimizacion latente vs Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33x |
| Theta-1B | 47,7% | 55,1% | 1,23x |
| Theta-3B | 55,0% | 65,3% | 1,46x |

Resultados por red (top-1; "unseen" indica redes de zoos propios no incluidas en el entrenamiento):

| Red | Original | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (unseen) | 86,3% | 79,0 -> 80,6% | 82,0 -> 82,7% | 83,0 -> 84,4% |
| ResNet-18, CIFAR-100 (unseen) | 69,6% | 59,1 -> 63,2% | 58,2 -> 65,9% | 60,3 -> 65,4% |
| ViT-S, CIFAR-10 (unseen) | 85,1% | 39,2 -> 60,9% | 64,1 -> 74,7% | 73,3 -> 81,8% |
| ResNet-18, ImageNet | 69,7% | 34,0 -> 42,6% | 45,8 -> 54,1% | 52,3 -> 62,4% |
| ResNet-50, ImageNet | 76,3% | 16,2 -> 19,9% | 35,8 -> 52,7% | 60,4 -> 67,4% |
| ViT-S, ImageNet | 79,4% | 0,1 -> 0,1% | 0,3 -> 0,6% | 0,8 -> 30,6% |
| GPT-2 (6x128), LM1B: perdida next-token | 4,75 | 7,69 -> 6,28 | 7,55 -> 6,21 | 6,49 -> 5,75 |

Optimizacion latente por tarea (pasos hasta la misma precision de test, mediana de 10 semillas):

| Tarea | Adam | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| CNN CIFAR-10 (66% test) | 7.934 | 3.534 (2,25x) | 5.037 (1,58x) | 3.766 (2,11x) |
| Tiny ViT, CIFAR-10 | 3.060 | 2.860 (1,07x) | 3.150 (0,97x) | 2.540 (1,20x) |
| Higgs MLP | 1.730 | 1.780 (0,97x) | 1.430 (1,21x) | 1.400 (1,24x) |
| Media geometrica | - | 1,33x | 1,23x | 1,46x |

Con la restriccion de shell, Theta-200M entrena la CNN en 2.822 pasos (2,81x).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 14,8 GB, lo que sugiere pesos en precision completa o alta; en bf16/fp16 el checkpoint de 3B rondaria los 6 GB, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible. Por tamano (3B), cabria esperar ejecucion en GPUs consumer de gama alta (RTX 4090, 24 GB) y en A100/H100, pero no hay datos oficiales.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: `wsl-theta` (libreria oficial, con `WeightSpacePipeline`), PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y por el tipo de modelo (autoencoder de pesos) no son aplicables los runners de LLM habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion disponible compara principalmente con otros checkpoints de la propia familia Theta y con metodos de weight space learning (SANE, GeoSANE, HuggingSANE, WeightCLIP, NiNo, GHN-3). No se proporcionan tablas comparativas frente a modelos fundacionales de lenguaje o vision de tamano similar.

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Theta-3B | 3B | no disponible | 55,0% reconstruccion / 65,3% refinado; 1,46x vs Adam | MIT | Hugging Face (weightspacelabs/theta-3B) |
| Theta-1B | 1B | no disponible | 47,7% / 55,1%; 1,23x vs Adam | MIT | Hugging Face (weightspacelabs/theta-1B) |
| Theta-200M | 200M | no disponible | 37,9% / 44,6%; 1,33x vs Adam | MIT | Hugging Face (weightspacelabs/theta-200M) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no hace tool calling ni agentes; su pipeline es `other` y su uso es especifico de espacio de pesos.
- La reconstruccion de pesos es imperfecta: en ViT-S de ImageNet el checkpoint 3B solo alcanza 0,8% top-1 antes de refinamiento y 30,6% tras 10 pasos, frente al 79,4% original.
- La perdida de next-token en GPT-2 (LM1B) empeora tras la reconstruccion (6,49 frente a 4,75 original; 5,75 tras refinamiento), lo que limita su uso directo para reconstruir modelos de lenguaje.
- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento sobre 50.000 modelos de Hugging Face puede heredar sesgos de la coleccion de origen.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo analogo es la reconstruccion de redes que no reproduzcan fielmente el comportamiento original.
- Limitaciones de contexto e idioma: no aplican de forma convencional; no hay datos de contexto ni de idiomas.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo es de investigacion y sus resultados son sobre redes pequenas y medianas; no hay datos de latencia, throughput ni requisitos de hardware oficiales, por lo que cualquier despliegue en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/weightspacelabs/theta-3B
- Blog: https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release
- Paper (arXiv): https://arxiv.org/abs/2612.25075
- Codigo: https://github.com/weightspacelabs/theta
- Quickstart (notebook): https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Licencia: https://github.com/weightspacelabs/theta/blob/main/LICENSE
- Theta-200M: https://huggingface.co/weightspacelabs/theta-200M
- Theta-1B: https://huggingface.co/weightspacelabs/theta-1B
- SANE: https://arxiv.org/abs/2406.09997
- GeoSANE: https://arxiv.org/abs/2603.23408
- HuggingSANE: https://arxiv.org/abs/2510.02096
- WeightCLIP: https://arxiv.org/abs/2607.03551
- NiNo: https://arxiv.org/abs/2409.04434
- GHN-3: https://arxiv.org/abs/2303.04143
- Survey of Weight Space Learning: https://arxiv.org/abs/2603.10090
- Benchmarking weight space learning (OpenReview): https://openreview.net/forum?id=r2QmG8OjJ9
- Awesome Weight Space Learning: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning
