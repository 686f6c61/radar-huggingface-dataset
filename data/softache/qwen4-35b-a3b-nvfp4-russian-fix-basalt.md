# softache/Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt es una compilación cuantizada en NVFP4 del modelo Qwen4-35B-A3B, preparada por el usuario softache para su uso con la librería Basalt. Sobre el modelo base se ha fusionado un adaptador LoRA denominado Russian Fix, cuyo propósito es mejorar la calidad de la generación en ruso y reducir la aparición de fragmentos en inglés o chino en las respuestas.

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado por Qwen. Esta compilación concreta aplica cuantización NVFP4 al conjunto de pesos, con la capa de salida (`lm_head`) fusionada con el LoRA en BF16, cuantizada posteriormente a INT8 y embebida en el fichero final, que ocupa 34,38 GB.

La relevancia de esta ficha radica en que documenta una variante de nicho orientada específicamente al idioma ruso, con una licencia Apache 2.0 permisiva y un formato de despliegue poco común (Basalt + NVFP4). Es un caso representativo de los ecosistemas de ajuste comunitario sobre modelos abiertos de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (cuerpo del modelo), INT8 (capa lm_head fusionada con LoRA) |
| Idiomas soportados | Ruso (ru); el modelo base Qwen4-35B-A3B soporta multilingüe, pero esta compilación está optimizada para ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (formato propietario de la librería Basalt); el modelo base emplea safetensors en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue una arquitectura de transformer con mezcla de expertos (MoE): de los 35.000 millones de parámetros totales, solo 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

Esta compilación concreta parte de la build Basalt NVFP4 publicada el 8 de diciembre por jesdga (`jesdga/Qwen4-35B-A3B-Basalt`). Sobre ella se ha aplicado el adaptador `0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA` con un factor de escala de 1,0 sobre los pesos BF16 originales de la capa de salida (`lm_head.weight`, procedente del shard `model-00032-of-00033` del modelo base). Tras la fusión, esa capa se cuantizó a INT8 y se embebió en el fichero final de 34,38 GB. El autor indica que se han verificado las sumas de control de todas las secciones. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en esta ficha.

## Capacidades

- Generación de texto en ruso con calidad mejorada respecto al modelo base, según el autor, con eliminación casi total de inserciones en inglés y chino.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (capacidades no verificadas específicamente en esta compilación).
- Soporte multilingüe del modelo base, aunque esta variante está orientada al ruso.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada para esta compilación.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Generación de contenido en ruso: el modelo está optimizado para producir texto coherente en ruso sin contaminación de inglés o chino, lo que lo hace adecuado para redacción de artículos, documentación o respuestas en aplicaciones dirigidas a usuarios rusoparlantes.
- Asistencia conversacional en ruso: puede emplearse en chatbots o asistentes virtuales para mercados de habla rusa, aprovechando la mejora del adaptador LoRA en la fluidez del idioma.
- Traducción y localización: como modelo multilingüe ajustado al ruso, puede apoyar tareas de traducción hacia ruso o de localización de contenido, aunque no se han publicado evaluaciones específicas de calidad de traducción.
- Despliegue en entornos con memoria limitada: la cuantización NVFP4 reduce el peso del modelo a 34,38 GB, lo que permite ejecutarlo en GPUs con 40-48 GB de VRAM en lugar de requerir el espacio de un modelo BF16 de 35B.
- Investigación sobre cuantización: esta compilación sirve como caso de estudio para evaluar el impacto de NVFP4 más una capa de salida en INT8 en la calidad de generación de un MoE de 35B.
- Experimentación con adaptadores LoRA fusionados: útil para desarrolladores que quieran comparar el efecto de fusionar un LoRA de corrección de idioma sobre un modelo cuantizado frente a aplicar el adaptador en tiempo de inferencia.
- Evaluación de la librería Basalt: como build oficial para Basalt, permite probar el rendimiento y la compatibilidad de este runtime con modelos MoE cuantizados en NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que el modelo "muestra el mejor resultado en pruebas en ruso frente a otras soluciones Multilingual Fix para Basalt", pero no se aportan métricas, datasets de evaluación ni cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 34,38 GB, por lo que se necesita al menos ~36-40 GB de VRAM para cargar el modelo completo en NVFP4, más el espacio para el contexto y los buffers de inferencia.
- GPUs recomendadas: NVIDIA H100 (80 GB), A100 (80 GB) o GPUs con al menos 48 GB de VRAM (por ejemplo, RTX 6000 Ada, L40S). No se especifican requisitos oficiales.
- Compatibilidad con GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en su configuración completa; sería necesario dividir el modelo entre varias GPUs o aplicar una cuantización adicional.
- Opciones de despliegue: la librería Basalt es el runtime indicado por el autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato NVFP4/Basalt.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | Basalt (NVFP4 + INT8 lm_head) | Hugging Face, 4 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt (NVFP4) | 35B totales / 3B activos | no disponible | Apache 2.0 | Basalt (NVFP4) | Hugging Face |
| 0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA | Adaptador LoRA | no disponible | no disponible | LoRA | Hugging Face |

La diferencia principal frente al modelo base y a la build Basalt original es la fusión del adaptador Russian Fix y la cuantización a INT8 de la capa de salida. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar ajustado para ruso, el modelo puede degradar su rendimiento en otros idiomas respecto al modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como cualquier modelo de lenguaje, existe riesgo de alucinación.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la información disponible. El modelo está orientado al ruso y puede mostrar un comportamiento inferior en inglés, chino u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del adaptador LoRA original, que no se indica en la información proporcionada.
- Caveats para producción: la compilación depende de la librería Basalt y del formato NVFP4, con soporte limitado en runtimes estándar. El número de descargas (4) y likes (1) sugiere una validación comunitaria muy escasa. El autor no aporta métricas objetivas de calidad. La capa `lm_head` está cuantizada a INT8, lo que puede introducir una ligera degradación respecto a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/softache/Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Basalt original (NVFP4): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Adaptador LoRA Russian Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
