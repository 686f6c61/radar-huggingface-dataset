# weightspacelabs/theta-3B

## Resumen

Theta-3B es el checkpoint de 3.000 millones de parámetros de Theta, un modelo fundacional de redes neuronales desarrollado por Weight Space Labs. A diferencia de los modelos de lenguaje convencionales, Theta no aprende de texto, imágenes o código, sino de las propias redes neuronales: codifica los pesos de un modelo en un espacio latente compacto y diferenciable, y los decodifica de vuelta a redes funcionales.

El modelo es un transformer de 3B de parámetros entrenado sobre 50.000 modelos de pesos abiertos, curados a partir de más de 3,2 millones de modelos de Hugging Face. Su relevancia radica en que habilita una nueva modalidad de trabajo: comparar, reconstruir y optimizar modelos directamente en el espacio de pesos, sin necesidad de datos de entrenamiento. En tareas de reconstrucción alcanza un 55,0 % de top-1 medio (originales: 77,7 %) y, tras 10 pasos de refinamiento en el espacio latente, un 65,3 %; además, acelera la optimización de pesos 1,46× de media frente a Adam.

Se publica bajo licencia MIT, con pesos en formato PyTorch/safetensors y una librería propia (`wsl-theta`) para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fundacional de espacio de pesos, encoder-decoder de pesos) |
| Parametros totales | 3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors |
| Tamano del repositorio | 14,8 GB |
| Pipeline | other |
| Libreria | pytorch (`wsl-theta`) |

## Arquitectura y entrenamiento

Theta es un transformer de 3B de parámetros que actúa como autoencoder de pesos: un encoder comprime los pesos de una red neuronal en un latente compacto y diferenciable, y un decoder los reconstruye en una red funcional. El entrenamiento se realizó sobre 50.000 modelos de pesos abiertos, seleccionados de un conjunto de más de 3,2 millones de modelos de Hugging Face. El objetivo de entrenamiento es únicamente la reconstrucción de pesos.

A pesar de esa tarea de reconstrucción, el espacio latente resultante muestra propiedades útiles: los modelos relacionados se agrupan en el espacio latente, la reconstrucción preserva parcialmente la funcionalidad (un ResNet-50 de ImageNet alcanza 60,4 % de top-1 tras reconstrucción y 67,4 % tras 10 pasos de refinamiento, frente al 76,3 % original), y la optimización directa en el espacio latente acelera el entrenamiento (una CNN de CIFAR-10 alcanza 66 % de precisión en 2,8× menos pasos que Adam sobre los pesos con la restricción de shell). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, al no ser aplicables a esta modalidad.

## Capacidades

- Codificación de pesos de redes neuronales en un espacio latente compacto y diferenciable.
- Decodificación de latentes de vuelta a redes neuronales funcionales.
- Reconstrucción de modelos con precisión funcional parcial (55,0 % de top-1 medio en Theta-3B; 65,3 % tras 10 pasos de refinamiento).
- Refinamiento en el espacio latente para mejorar la precisión de la red reconstruida.
- Optimización directa de pesos en el espacio latente, con aceleración de 1,46× de media frente a Adam.
- Agrupación semántica de modelos relacionados en el espacio latente (comparación de modelos).
- Condicionamiento del pipeline (según la documentación del repositorio).
- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones; no soporta tool calling ni agentes en el sentido habitual.
- No dispone de capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Compresión y almacenamiento de checkpoints: codificar los pesos de una red en un latente compacto para reducir el espacio de almacenamiento y facilitar la distribución de modelos, aprovechando que el encoder produce representaciones de menor dimensión que los pesos originales.
- Búsqueda y recuperación de modelos en el espacio de pesos: indexar latentes de un catálogo de modelos y recuperar los más similares a una consulta, ya que los modelos relacionados se agrupan en el espacio latente.
- Reconstrucción de checkpoints dañados o incompletos: decodificar un latente para recuperar una red funcional cuando los pesos originales no están disponibles o están corruptos, aceptando la pérdida de precisión documentada (55,0 % de top-1 medio antes de refinamiento).
- Refinamiento rápido de modelos preentrenados: partir de la reconstrucción de un modelo y aplicar 10 pasos de refinamiento en el espacio latente para recuperar precisión funcional (de 55,0 % a 65,3 % de media), útil en escenarios con presupuesto de cómputo limitado.
- Optimización de pesos sin datos de entrenamiento: usar la optimización en el espacio latente como alternativa a Adam para ajustar una red (CNN de CIFAR-10, ViT pequeño, MLP de Higgs), con aceleraciones de hasta 2,25× en el caso de la CNN.
- Análisis y comparación de modelos: proyectar checkpoints en el espacio latente para estudiar similitudes entre arquitecturas y familias de modelos, como apoyo a tareas de investigación en aprendizaje en espacio de pesos.
- Inicialización de entrenamientos: decodificar un latente como punto de partida para un entrenamiento posterior con optimizadores clásicos, reduciendo el número de pasos necesarios para alcanzar una precisión objetivo.

## Benchmarks y rendimiento

Reconstrucción y refinamiento (top-1, media de 6 redes; originales: 77,7 %):

| Modelo | Reconstruccion top-1 | Tras 10 pasos de refinamiento | Aceleracion sobre Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9 % | 44,6 % | 1,33× |
| Theta-1B | 47,7 % | 55,1 % | 1,23× |
| Theta-3B | 55,0 % | 65,3 % | 1,46× |

Desglose por red (Theta-3B, reconstrucción → refinamiento):

| Red | Original | Theta-3B |
|---|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3 % | 83,0 % → 84,4 % |
| ResNet-18, CIFAR-100 (no vista) | 69,6 % | 60,3 % → 65,4 % |
| ViT-S, CIFAR-10 (no vista) | 85,1 % | 73,3 % → 81,8 % |
| ResNet-18, ImageNet | 69,7 % | 52,3 % → 62,4 % |
| ResNet-50, ImageNet | 76,3 % | 60,4 % → 67,4 % |
| ViT-S, ImageNet | 79,4 % | 0,8 % → 30,6 % |
| GPT-2 (6 capas × 128), LM1B (loss ↓) | 4,75 | 6,49 → 5,75 |

Optimización en el espacio latente (pasos hasta la misma precisión de test, mediana de 10 semillas):

| Tarea | Adam | Theta-3B |
|---|---:|---:|
| CNN de CIFAR-10 (66 %) | 7.934 | 3.766 (2,11×) |
| ViT pequeño, CIFAR-10 | 3.060 | 2.540 (1,20×) |
| MLP de Higgs | 1.730 | 1.400 (1,24×) |
| Media geométrica | — | 1,46× |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32, ~12 GB de pesos): aproximadamente 14-16 GB, incluyendo activaciones y overhead.
- En fp16/bf16 (~6 GB de pesos): aproximadamente 8-10 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16/bf16; para fp32 se recomienda A100 o superior.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16/bf16; en GPUs de 12 GB puede requerir cuantización o descarga parcial (no se documentan formatos de cuantización).
- Opciones de despliegue: la librería oficial `wsl-theta` con `WeightSpacePipeline.from_pretrained(...).to("cuda")`; al ser un modelo PyTorch con pipeline `other`, no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reconstruccion top-1 | Refinamiento (10 pasos) | Licencia |
|---|---:|---|---:|---:|---|
| Theta-3B | 3B | no disponible | 55,0 % | 65,3 % | MIT |
| Theta-1B | 1B | no disponible | 47,7 % | 55,1 % | MIT |
| Theta-200M | 200M | no disponible | 37,9 % | 44,6 % | MIT |

Alternativas de la misma categoría (aprendizaje en espacio de pesos): SANE, GeoSANE, HuggingSANE, WeightCLIP, NiNo y GHN-3, citadas como trabajo relacionado en la model card. No se dispone de datos comparativos de parámetros, contexto ni rendimiento de estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni conversación; no debe evaluarse con benchmarks de LLM (MMLU, HumanEval, GSM8K).
- La reconstrucción de pesos pierde precisión funcional de forma significativa: la media de top-1 pasa de 77,7 % a 55,0 % antes de refinamiento.
- El rendimiento varía mucho según la arquitectura: en ViT-S de ImageNet la reconstrucción cae a 0,8 % (30,6 % tras refinamiento), frente a 60,4 % en ResNet-50 de ImageNet.
- En modelos de lenguaje la reconstrucción degrada la pérdida de next-token de 4,75 a 6,49 (5,75 tras refinamiento).
- El espacio latente está entrenado sobre 50.000 modelos abiertos de Hugging Face; su comportamiento en arquitecturas o dominios fuera de esa distribución no está garantizado.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma, al no ser un modelo generativo de texto.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- La librería `wsl-theta` y el pipeline `other` implican que el soporte de herramientas de despliegue estándar (vLLM, TGI, llama.cpp) no está documentado; conviene validar el flujo de codificación/decodificación antes de llevarlo a producción.
- No se dispone de información sobre cuantización, latencia ni throughput, lo que limita la planificación de despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/weightspacelabs/theta-3B
- Blog: https://weightspacelabs.ai/theta/?utm_source=huggingface&utm_medium=readme&utm_campaign=theta-release
- Paper (arXiv): https://arxiv.org/abs/2612.25075
- Codigo: https://github.com/weightspacelabs/theta
- Quickstart (notebook): https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Licencia: https://github.com/weightspacelabs/theta/blob/main/LICENSE
- Checkpoints relacionados: https://huggingface.co/weightspacelabs/theta-1B y https://huggingface.co/weightspacelabs/theta-200M
- Trabajo relacionado: SANE (https://arxiv.org/abs/2406.09997), GeoSANE (https://arxiv.org/abs/2603.23408), HuggingSANE (https://arxiv.org/abs/2510.02096), WeightCLIP (https://arxiv.org/abs/2607.03551), NiNo (https://arxiv.org/abs/2409.04434), GHN-3 (https://arxiv.org/abs/2303.04143), encuesta (https://arxiv.org/abs/2603.10090), benchmark (https://openreview.net/forum?id=r2QmG8OjJ9), Awesome Weight Space Learning (https://github.com/Zehong-Wang/Awesome-Weight-Space-Learning)
