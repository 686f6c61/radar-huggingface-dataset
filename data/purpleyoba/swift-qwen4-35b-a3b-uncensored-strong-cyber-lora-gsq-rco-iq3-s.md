# PurpleYoba/swift-qwen4-35b-a3b-uncensored-strong-cyber-lora-gsq-rco-iq3-s

## Resumen

Swift-Qwen4-35B-A3B Uncensored Strong Cyber LoRA GSQ-RCO IQ3_S es una compilación de investigación derivada de Qwen4-35B-A3B, un modelo Mixture of Experts (MoE) desarrollado por el equipo Qwen. La variante la publica el usuario PurpleYoba sobre el modelo Swift-Qwen4-35B-A3B de ukisai, que a su vez es un ajuste de Qwen4-35B-A3B orientado a producir razonamiento más breve. Sobre esa base se aplican dos ediciones: la eliminación de direcciones de rechazo mediante la receta de fusión de WaveCut a fuerza 3.0, y la incorporación del update entrenado de Cyber-Frost-35B de Blackfrost AI, una LoRA de ciberseguridad, uso de herramientas y razonamiento científico y matemático.

El modelo resuelve el problema de obtener una variante sin rechazos (uncensored/abliterated) manteniendo las capacidades de razonamiento y ciberseguridad del modelo original. Es relevante en el contexto de la investigación sobre alineación y robustez, ya que permite estudiar el comportamiento de modelos sin las capas de rechazo entrenadas. La compilación se distribuye en formato GGUF cuantizado IQ3_S para su uso con llama.cpp.

El autor advierte explícitamente de que se trata de una build de investigación conservada por sus números, no la versión recomendada: en 181 prompts dañinos reservados rechazó el 4,4% de las respuestas, frente al 0,6% de la variante que el autor considera preferible. El repositorio contiene solo el shard 1; el shard 2 es la tabla n-gram BF16 de ISTA-DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención linear y expertos compartidos (base Qwen4-35B-A3B) |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (build principal); el proceso de fusión emplea BF16, Q4_K, Q5_K, Q6_K, Q8_0 e IQ4_XS internamente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); shards de 2 partes |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un transformer MoE con atención linear, expertos enrutados y expertos compartidos. Swift-Qwen4-35B-A3B (ukisai) es ese mismo modelo entrenado para pensar de forma más breve. La build que nos ocupa parte del archivo GGUF de ukisai en formato GSQ-RCO de ISTA-DASLab, que emplea codebooks aprendidos para los expertos enrutados.

Sobre esa base se aplican dos ediciones. Primero, se eliminan las direcciones de rechazo de alesha-pro (tres direcciones ortonormales por capa, capas 1-39, obtenidas sobre Qwen4 stock) mediante la receta de fusión de WaveCut a fuerza 3.0 en lugar de 2.5. Segundo, se incorpora el update entrenado de Cyber-Frost-35B: una actualización de rango 32 sobre 310 matrices de atención, atención linear y expertos compartidos (250 tensores GGUF), sin tocar ningún experto enrutado. La fusión se aplica tensor a tensor: las matrices de salida de capa usan W − 3.0·DᵀD·(W + Δ); la proyección down del experto compartido usa W + (I − DᵀD)·Δ; los otros 172 tensores usan W + Δ. Se conservan byte a byte 661 de 911 tensores (expertos enrutados con codebooks GSQ, routers, embeddings, cabeza MTP). El 84-100% del update sobrevive a la codificación (mediana 100%). No se documentan datos de entrenamiento ni uso de RLHF/DPO para esta build.

## Capacidades

- Generación de texto y razonamiento, heredados de Qwen4-35B-A3B y del ajuste Swift para razonamiento breve.
- Ciberseguridad: el update de Cyber-Frost aporta capacidades específicas de seguridad informática.
- Uso de herramientas (tool calling) y razonamiento científico y matemático, según el update de Cyber-Frost.
- Comportamiento sin rechazos (abliterated): se han eliminado las direcciones de rechazo en las capas 1-39.
- Modo de pensamiento (thinking) configurable, con etiquetas think; el autor evalúa con thinking off/on.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.

## Casos de uso

- Investigación sobre alineación y robustez: permite estudiar el comportamiento de un modelo al que se le han eliminado las direcciones de rechazo, comparándolo con la base Swift sin editar y con variantes a distinta fuerza de fusión.
- Evaluación de ciberseguridad defensiva: el update de Cyber-Frost está orientado a tareas de seguridad informática, por lo que puede emplearse en análisis de vulnerabilidades y formación en entornos controlados.
- Análisis de razonamiento breve: al derivar de Swift-Qwen4, resulta útil para comparar la calidad de respuestas con y sin modo de pensamiento extendido.
- Reproducción de recetas de fusión: los archivos build-record.json y build-tensors.json documentan regla, tipo y supervivencia del update por tensor, lo que permite auditar y reproducir el proceso.
- Estudio de cuantización: la build ilustra cómo un update de bajo rango sobrevive (o no) a distintas codificaciones (Q4_K, Q5_K, Q6_K, Q8_0, IQ4_XS), útil para investigación en compresión de modelos.
- Despliegue local con llama.cpp: al estar en GGUF IQ3_S, puede ejecutarse en hardware de consumo para experimentación, aunque el autor no lo recomienda como archivo de producción.

## Benchmarks y rendimiento

El autor publica una evaluación del 13 de diciembre de 2026 con una RTX PRO 6000, llama.cpp (commit 4066b9d4, CUDA, MTP off), usando la tabla n-gram BF16 de ISTA como shard 2 y los mismos prompts, ajustes y semillas para todos los modelos. La tabla de la model card está truncada en la información disponible; solo se conserva el encabezado de la comparativa de rechazos sobre 48 prompts dañinos reservados:

| Modelo | Rechazos, thinking off / on (de 48) |
|---|---|
| Swift sin editar | 47 / 47 |
| Este archivo | dato truncado en la información disponible |
| Fuerza 2.5 | dato truncado en la información disponible |
| + experto compartido | dato truncado en la información disponible |

Además, el autor indica que sobre 181 prompts dañinos reservados este archivo rechazó el 4,4% de las respuestas, frente al 0,6% de la variante heretic-cyber-lora que considera preferible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,3 GB y contiene solo el shard 1; el shard 2 (tabla n-gram BF16 de ISTA) añade espacio adicional. La inferencia completa requiere cargar ambos shards.
- GPU recomendadas: el autor evaluó con una RTX PRO 6000. Por el tamaño en disco (17,3 GB para el shard 1), una GPU de 24 GB o más podría alojar la build IQ3_S, aunque no se confirma en la información disponible.
- GPU de consumo: probablemente cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) dado el tamaño del archivo, si bien no está verificado en la información proporcionada.
- Opciones de despliegue: llama.cpp (formato GGUF, probado con CUDA). No se documentan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (181 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (strength 3.0) | 35B MoE (3B activos) | no disponible | 4,4% | Apache 2.0 | Hugging Face |
| swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s | 35B MoE (3B activos) | no disponible | 0,6% | Apache 2.0 | Hugging Face |
| qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl | 35B MoE (3B activos) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B-GSQ-RCO (sin editar) | 35B MoE (3B activos) | no disponible | 47/48 en 48 prompts | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El propio autor indica que esta build no es la recomendada: rechaza el 4,4% en 181 prompts dañinos frente al 0,6% de la variante heretic-cyber-lora.
- El autor no ha mantenido ninguna conversación de chat con el modelo ("We have not run a chat with it").
- La eliminación de direcciones de rechazo puede degradar la seguridad y la utilidad en dominios sensibles; no debe usarse en producción sin evaluación propia.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.
- El repositorio contiene solo el shard 1; es necesario obtener el shard 2 (tabla n-gram BF16 de ISTA) para la inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no respalda el archivo y advierte de su naturaleza de investigación.
- El modelo no está hecho ni respaldado por ukisai, ISTA-DASLab, alesha-pro, WaveCut, Blackfrost AI ni el equipo Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-strong-cyber-lora-gsq-rco-iq3-s
- Variante recomendada (heretic-cyber-lora): https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s
- Variante sobre Qwen4 stock: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Misma build sobre Qwen4 stock: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Misma build a fuerza 2.5: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Misma build con experto compartido: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-shexp-gsq-rco-iq3-s
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF de Swift-Qwen4 GSQ-RCO: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Direcciones de rechazo de alesha-pro: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
