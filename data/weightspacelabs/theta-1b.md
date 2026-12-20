# weightspacelabs/theta-1B

## Resumen

Theta-1B es el checkpoint de 1.000 millones de parametros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los LLM convencionales, Theta no procesa texto ni imagenes: codifica los pesos de otras redes neuronales en un espacio latente compacto y diferenciable, y los decodifica de vuelta a redes funcionales. El modelo resuelve el problema de operar directamente sobre el espacio de pesos, permitiendo comparar, reconstruir y optimizar arquitecturas sin necesidad de reentrenarlas desde cero.

La relevancia de Theta-1B radica en que es el checkpoint intermedio de una familia (200M, 1B y 3B) entrenada sobre 50.000 modelos de pesos abiertos, curados a partir de mas de 3,2 millones de modelos de Hugging Face. El modelo demuestra capacidades emergentes utiles pese a haber sido entrenado solo para reconstruir pesos: los modelos relacionados se agrupan en el espacio latente y la optimizacion latente acelera el entrenamiento frente a Adam en varias tareas. Se distribuye bajo licencia MIT y en formato PyTorch/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de espacio de pesos; codificador-decodificador sobre pesos de redes) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (tamano del repo: 5,5 GB) |

## Arquitectura y entrenamiento

Theta es un transformer de 1.000 millones de parametros que actua como autoencoder sobre el espacio de pesos: un codificador transforma los tensores de pesos de una red en un latente compacto y diferenciable, y un decodificador reconstruye pesos funcionales a partir de ese latente. El entrenamiento se realizo sobre 50.000 modelos de pesos abiertos seleccionados de un corpus de mas de 3,2 millones de modelos de Hugging Face, con el objetivo unico de reconstruir pesos.

El modelo pertenece a la linea de investigacion de weight space learning, con referencias a trabajos previos como SANE, GeoSANE, HuggingSANE, WeightCLIP, NiNo y GHN-3. Aunque el entrenamiento es solo de reconstruccion, emergen propiedades utiles: agrupacion de modelos relacionados en el espacio latente, reconstruccion funcional de redes tras decodificar y aceleracion del entrenamiento mediante optimizacion latente (1,23x de media geometrica frente a Adam en el checkpoint de 1B). No se dispone de detalles sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Codificacion de pesos de redes neuronales en un espacio latente compacto y diferenciable.
- Decodificacion de latentes de vuelta a redes neuronales funcionales.
- Reconstruccion de pesos con precision variable: 47,7% de top-1 medio en reconstruccion directa y 55,1% tras 10 pasos de refinamiento latente.
- Refinamiento latente: mejora de la precision de redes decodificadas mediante pasos adicionales de optimizacion en el espacio latente.
- Optimizacion latente de pesos: entrenamiento de redes en el espacio latente con aceleracion de 1,23x (media geometrica) frente a Adam en el checkpoint de 1B.
- Agrupacion semantica de modelos relacionados en el espacio latente (propiedad emergente).
- No es un modelo de lenguaje: no genera texto, codigo ni matematicas, y no soporta tool calling ni agentes conversacionales.
- No dispone de modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Reconstruccion y compresion de checkpoints: codificar los pesos de una red entrenada en un latente compacto y decodificarlos cuando se necesite la red funcional, reduciendo el almacenamiento de modelos en zoos o registros.
- Refinamiento rapido de modelos preentrenados: partir de los latentes de una red y aplicar 10 pasos de refinamiento latente para recuperar precision (por ejemplo, ResNet-50 en ImageNet pasa de 35,8% a 52,7% en Theta-1B) sin reentrenar desde cero.
- Optimizacion de pesos en el espacio latente: entrenar una CNN de CIFAR-10, un ViT pequeno o un MLP de Higgs ML mediante optimizacion latente, logrando la misma precision en menos pasos que Adam (1,58x en la CNN, 1,21x en el MLP de Higgs para Theta-1B).
- Busqueda y comparacion de arquitecturas: usar el espacio latente para agrupar modelos relacionados y detectar similitudes estructurales entre checkpoints de un mismo zoo, facilitando la seleccion de modelos base.
- Inicializacion de redes en pipelines de investigacion: decodificar latentes de modelos relacionados como punto de partida para fine-tuning, aprovechando la agrupacion semantica del espacio latente.
- Analisis de zoos de modelos: procesar lotes de checkpoints abiertos para estudiar su estructura en el espacio de pesos, como parte de estudios de weight space learning o benchmarking unificado.
- Experimentos de destilacion o transferencia en espacio de pesos: combinar o interpolar latentes de redes relacionadas para explorar trayectorias de optimizacion alternativas.

## Benchmarks y rendimiento

Resultados publicados en la model card (reconstruccion y refinamiento, top-1 medio sobre 6 redes; originales: 77,7%):

| Modelo | Reconstruccion, top-1 | Tras 10 pasos de refinamiento, top-1 | Aceleracion de optimizacion latente vs Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33x |
| Theta-1B | 47,7% | 55,1% | 1,23x |
| Theta-3B | 55,0% | 65,3% | 1,46x |

Detalle por red para Theta-1B (original -> reconstruccion -> refinamiento):

| Red | Original | Theta-1B |
|---|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3% | 82,0% -> 82,7% |
| ResNet-18, CIFAR-100 (no vista) | 69,6% | 58,2% -> 65,9% |
| ViT-S, CIFAR-10 (no vista) | 85,1% | 64,1% -> 74,7% |
| ResNet-18, ImageNet | 69,7% | 45,8% -> 54,1% |
| ResNet-50, ImageNet | 76,3% | 35,8% -> 52,7% |
| ViT-S, ImageNet | 79,4% | 0,3% -> 0,6% |
| GPT-2 (6 capas x 128), LM1B: perdida next-token | 4,75 | 7,55 -> 6,21 |

Optimizacion latente por tarea (pasos para la misma precision de test; mediana de 10 semillas):

| Tarea | Adam | Theta-1B |
|---|---:|---:|
| CNN CIFAR-10 (66% test) | 7.934 | 5.037 (1,58x) |
| ViT pequeno, CIFAR-10 | 3.060 | 3.150 (0,97x) |
| MLP Higgs | 1.730 | 1.430 (1,21x) |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 4 GB solo para pesos, mas activaciones y buffers del pipeline; el repo ocupa 5,5 GB en disco.
- En fp16/bf16: aproximadamente 2 GB para pesos, con margen adicional para latentes y tensores de pesos codificados/decodificados.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y redes de mayor tamano; RTX 4090 (24 GB) suficiente para inferencia en fp16/bf16.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 o similares con 16 GB o mas; en GPUs de 8-12 GB puede requerir fp16 y lotes pequenos.
- Opciones de despliegue: el paquete oficial `wsl-theta` (clase `WeightSpacePipeline`, con `.to("cuda")`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay modelos directamente comparables en la misma categoria de modelo fundacional de espacio de pesos con checkpoint publico de 1B. La model card referencia trabajos previos de weight space learning (SANE, GeoSANE, HuggingSANE, WeightCLIP, NiNo, GHN-3), pero no se dispone de sus especificaciones de parametros, contexto ni licencia en la informacion proporcionada. Dentro de la propia familia Theta, la comparativa disponible es:

| Modelo | Parametros | Reconstruccion top-1 | Refinamiento top-1 | Aceleracion vs Adam | Licencia |
|---|---:|---:|---:|---:|---|
| Theta-200M | 200M | 37,9% | 44,6% | 1,33x | MIT |
| Theta-1B | 1B | 47,7% | 55,1% | 1,23x | MIT |
| Theta-3B | 3B | 55,0% | 65,3% | 1,46x | MIT |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- La reconstruccion de pesos es imperfecta: la top-1 media tras reconstruccion es 47,7% frente al 77,7% de las redes originales, y en ViT-S sobre ImageNet la reconstruccion cae a 0,3%.
- El refinamiento latente mejora la precision pero no la iguala a la red original en la mayoria de casos (55,1% medio tras 10 pasos).
- El rendimiento en optimizacion latente es desigual: en el ViT pequeno de CIFAR-10 el checkpoint de 1B es ligeramente mas lento que Adam (0,97x).
- Sesgos conocidos: no disponibles; al entrenarse sobre modelos de Hugging Face, puede heredar sesgos de la distribucion de modelos del corpus.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la decodificacion de latentes puede producir redes funcionalmente distintas a las originales.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el pipeline depende del paquete `wsl-theta` y de PyTorch; no hay soporte documentado para servidores de inferencia estandar de LLM; el tamano del repo (5,5 GB) y la necesidad de gestionar tensores de pesos de otras redes requieren infraestructura especifica.
- Idiomas soportados: no aplica; el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/weightspacelabs/theta-1B
- Blog: https://weightspacelabs.ai/theta/
- Paper: https://arxiv.org/abs/2612.25075
- Codigo: https://github.com/weightspacelabs/theta
- Quickstart (notebook): https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Licencia: https://github.com/weightspacelabs/theta/blob/main/LICENSE
- Theta-200M: https://huggingface.co/weightspacelabs/theta-200M
- Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- SANE: https://arxiv.org/abs/2406.09997
- GeoSANE: https://arxiv.org/abs/2603.23408
- HuggingSANE: https://arxiv.org/abs/2510.02096
- WeightCLIP: https://arxiv.org/abs/2607.03551
- NiNo: https://arxiv.org/abs/2409.04434
- GHN-3: https://arxiv.org/abs/2303.04143
- Survey of Weight Space Learning: https://arxiv.org/abs/2603.10090
- Benchmarking unificado (OpenReview): https://openreview.net/forum?id=r2QmG8OjJ9
- Awesome Weight Space Learning: https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning
