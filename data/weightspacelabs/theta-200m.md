# weightspacelabs/theta-200M

## Resumen

Theta-200M es el checkpoint de 200 millones de parametros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no procesa texto ni imagenes: aprende de las propias redes neuronales, codificando y decodificando pesos de modelos directamente en un espacio latente compacto y diferenciable. El modelo esta disponible en Hugging Face bajo licencia MIT, con pesos en formato safetensors y soporte para PyTorch mediante la libreria `wsl-theta`.

Theta se presenta como una herramienta para el campo del weight-space learning: permite comprimir modelos en un espacio latente donde pueden compararse, reconstruirse y optimizarse. El checkpoint mas grande de la familia (Theta-3B) se entreno sobre 50.000 modelos open-weight curados de mas de 3,2 millones disponibles en Hugging Face. La relevancia actual reside en que abre una via alternativa para tareas como la optimizacion de pesos en espacio latente, la reconstruccion de redes y la comparacion estructural de modelos sin necesidad de ejecutarlos.

Theta-200M es el checkpoint mas pequeno de la familia y sirve como punto de entrada ligero para experimentar con las capacidades de codificacion y decodificacion de pesos, con un rendimiento inferior a Theta-1B y Theta-3B pero con menores requisitos de recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fundacional de redes neuronales, autoencoder de pesos) |
| Parametros totales | 200M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Theta-200M es un transformer de 200 millones de parametros disenado como autoencoder de pesos: un encoder comprime los pesos de una red neuronal en un latente compacto y un decoder los reconstruye en redes funcionales. El modelo pertenece a la familia Theta de Weight Space Labs, cuyo checkpoint mayor (3B) se entreno sobre 50.000 modelos open-weight curados a partir de mas de 3,2 millones de modelos en Hugging Face. El entrenamiento se basa exclusivamente en la reconstruccion de pesos, sin objetivos de generacion de texto ni de vision.

La innovacion tecnica principal es operar directamente en el espacio de pesos (weight space) en lugar del espacio de activaciones o de datos. Esto permite que redes relacionadas se agrupen en el espacio latente, que los latentes puedan refinarse iterativamente para mejorar la precision de la red reconstruida y que la optimizacion en espacio latente acelere el entrenamiento frente a Adam sobre los pesos. El modelo se distribuye mediante la libreria `wsl-theta` con la clase `WeightSpacePipeline`, que expone operaciones de encoding, decoding, conditioning y guardado de pipelines. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO, dado que el paradigma de entrenamiento no es el de un modelo de lenguaje.

## Capacidades

- Codificacion de pesos de redes neuronales en un espacio latente compacto y diferenciable.
- Decodificacion de latentes de vuelta a redes neuronales funcionales.
- Reconstruccion de redes con precision variable segun el checkpoint: Theta-200M alcanza un 37,9% de top-1 medio en reconstruccion directa y un 44,6% tras 10 pasos de refinamiento en latente.
- Refinamiento iterativo en espacio latente para mejorar la precision de la red reconstruida.
- Optimizacion en espacio latente con aceleracion sobre Adam: 1,33x de media geometrica en las tareas evaluadas (CNN CIFAR-10, tiny ViT, MLP de Higgs).
- Comparacion estructural de modelos: redes relacionadas se agrupan en el espacio latente.
- No soporta generacion de texto, codigo, matematicas, vision ni tool calling: no es un modelo de lenguaje.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Reconstruccion y compresion de checkpoints: codificar los pesos de una red entrenada en un latente compacto y decodificarlos para obtener una version funcional con menor huella de almacenamiento, util para archivar o distribuir modelos.
- Optimizacion de pesos en espacio latente: usar los latentes de Theta-200M como representacion sobre la que aplicar descenso de gradiente en lugar de optimizar directamente los pesos, logrando hasta 2,25x menos pasos que Adam en una CNN de CIFAR-10 en las pruebas publicadas.
- Comparacion y agrupamiento de modelos: proyectar los pesos de varios checkpoints en el espacio latente para medir similitud estructural y detectar familias de modelos relacionados, util en auditoria de modelos o en la organizacion de zoos de modelos.
- Inicializacion y ajuste fino acelerado: partir de latentes reconstruidos por Theta-200M como punto de partida para reentrenar una red en una tarea concreta, reduciendo el numero de pasos necesarios frente a una inicializacion aleatoria o a Adam sobre los pesos.
- Investigacion en weight-space learning: servir como baseline ligero para experimentos de codificacion de pesos, dado su menor coste computacional frente a Theta-1B y Theta-3B.
- Prototipado de pipelines de manipulacion de pesos: integrar `WeightSpacePipeline` en flujos que necesiten codificar, condicionar y decodificar redes de forma programatica, por ejemplo para generar variantes de un modelo a partir de interpolaciones en el latente.
- Educacion y demostraciones: ilustrar conceptos de espacios latentes de pesos y autoencoders de redes con un checkpoint de 200M que cabe en una GPU de consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card para Theta-200M frente a Theta-1B y Theta-3B. La reconstruccion mide la precision top-1 media de 6 redes decodificadas desde los latentes de Theta (originales: 77,7% de media). La optimizacion en latente mide el numero de pasos para alcanzar la misma precision de test que Adam sobre los pesos (media geometrica sobre CNN CIFAR-10, tiny ViT y MLP de Higgs).

| Modelo | Reconstruccion, top-1 | Tras 10 pasos de refinamiento, top-1 | Aceleracion en optimizacion latente sobre Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33x |
| Theta-1B | 47,7% | 55,1% | 1,23x |
| Theta-3B | 55,0% | 65,3% | 1,46x |

Detalle por red para Theta-200M (precision top-1 tras reconstruccion y tras 10 pasos de refinamiento):

| Red | Original | Theta-200M |
|---|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3% | 79,0% -> 80,6% |
| ResNet-18, CIFAR-100 (no vista) | 69,6% | 59,1% -> 63,2% |
| ViT-S, CIFAR-10 (no vista) | 85,1% | 39,2% -> 60,9% |
| ResNet-18, ImageNet | 69,7% | 34,0% -> 42,6% |
| ResNet-50, ImageNet | 76,3% | 16,2% -> 19,9% |
| ViT-S, ImageNet | 79,4% | 0,1% -> 0,1% |
| GPT-2 (6 capas x 128), LM1B: perdida next-token | 4,75 | 7,69 -> 6,28 |

Detalle por tarea de optimizacion en latente para Theta-200M (pasos para alcanzar la misma precision de test que Adam, mediana de 10 semillas):

| Tarea | Adam | Theta-200M |
|---|---:|---:|
| CNN CIFAR-10 (66% test) | 7.934 | 3.534 (2,25x) |
| Tiny ViT, CIFAR-10 | 3.060 | 2.860 (1,07x) |
| MLP de Higgs | 1.730 | 1.780 (0,97x) |

Con la restriccion de shell, Theta-200M entrena la CNN en 2.822 pasos (2,81x sobre Adam).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 200M de parametros; en precision completa (fp32) ocupa aproximadamente 0,8 GB, y en fp16/bf16 alrededor de 0,4 GB, mas el overhead de activaciones y del pipeline de codificacion/decodificacion, que depende del tamano de la red objetivo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el modelo en si; para codificar redes grandes (por ejemplo ResNet-50 o ViT-S de ImageNet) se necesita VRAM adicional proporcional a los pesos de la red objetivo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; el checkpoint en si es muy ligero.
- Opciones de despliegue: la model card documenta el uso mediante la libreria `wsl-theta` con `WeightSpacePipeline.from_pretrained("weightspacelabs/theta-200M").to("cuda")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

La comparativa natural es con los otros checkpoints de la misma familia Theta, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada.

| Modelo | Parametros | Reconstruccion top-1 | Tras 10 pasos refinamiento | Aceleracion latente | Licencia |
|---|---:|---:|---:|---:|---|
| Theta-200M | 200M | 37,9% | 44,6% | 1,33x | MIT |
| Theta-1B | 1B | 47,7% | 55,1% | 1,23x | MIT |
| Theta-3B | 3B | 55,0% | 65,3% | 1,46x | MIT |

Theta-200M es el checkpoint mas ligero de la familia, con menor calidad de reconstruccion que Theta-1B y Theta-3B pero con requisitos de hardware mucho menores. Para tareas donde la precision de reconstruccion sea critica, los checkpoints mayores son preferibles; para prototipado, experimentacion y despliegue en hardware limitado, Theta-200M es la opcion adecuada dentro de la familia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde instrucciones; su pipeline es `other` y no debe evaluarse con benchmarks de LLM.
- La precision de reconstruccion de Theta-200M es limitada (37,9% de top-1 medio, 44,6% tras refinamiento), muy por debajo de las redes originales (77,7% de media); en redes grandes como ViT-S de ImageNet la reconstruccion es practicamente nula (0,1%).
- La optimizacion en espacio latente no siempre supera a Adam: en el MLP de Higgs el speedup es 0,97x y en el tiny ViT es 1,07x, por lo que la aceleracion depende fuertemente de la tarea.
- El modelo se entreno sobre modelos open-weight de Hugging Face; su comportamiento en arquitecturas o dominios no representados en ese conjunto puede degradarse.
- No se dispone de informacion sobre sesgos, ya que el modelo no procesa datos textuales ni multimodales en inferencia.
- La licencia MIT permite uso comercial, pero al operar sobre pesos de terceros, el usuario debe verificar las licencias de los modelos cuyos pesos codifica o decodifica.
- El pipeline de codificacion/decodificacion requiere cargar tanto Theta como la red objetivo, lo que incrementa los requisitos de memoria respecto al checkpoint en si.
- No se documentan garantias de estabilidad numerica ni de fidelidad funcional de las redes reconstruidas en produccion; se recomienda validar la precision de la red decodificada antes de usarla.

## Enlaces

- Hugging Face: https://huggingface.co/weightspacelabs/theta-200M
- Blog de Theta: https://weightspacelabs.ai/theta/
- Paper Theta (arXiv:2612.25075): https://arxiv.org/abs/2612.25075
- Codigo en GitHub: https://github.com/weightspacelabs/theta
- Quickstart notebook: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Licencia MIT: https://github.com/weightspacelabs/theta/blob/main/LICENSE
- Theta-1B: https://huggingface.co/weightspacelabs/theta-1B
- Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- SANE (arXiv:2406.09997): https://arxiv.org/abs/2406.09997
- GeoSANE (arXiv:2603.23408): https://arxiv.org/abs/2603.23408
- HuggingSANE (arXiv:2510.02096): https://arxiv.org/abs/2510.02096
- WeightCLIP (arXiv:2607.03551): https://arxiv.org/abs/2607.03551
- NiNo (arXiv:2409.04434): https://arxiv.org/abs/2409.04434
- GHN-3 (arXiv:2303.04143): https://arxiv.org/abs/2303.04143
- Survey of Weight Space Learning (arXiv:2603.10090): https://arxiv.org/abs/2603.10090
- Awesome Weight Space Learning: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning
- Benchmarking en weight space learning (OpenReview): https://openreview.net/forum?id=r2QmG8OjJ9
