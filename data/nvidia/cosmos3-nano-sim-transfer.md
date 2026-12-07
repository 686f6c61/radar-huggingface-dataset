# nvidia/Cosmos3-Nano-Sim-Transfer

## Resumen

Cosmos3-Nano-Sim-Transfer es un modelo generativo de vídeo desarrollado por NVIDIA dentro de la familia Cosmos3, orientado a la simulación interactiva para IA física. Se trata de una variante post-entrenada y destilada de forma causal (few-step) del modelo base Cosmos3-Nano, especializada en generar observaciones RGB fotorrealistas a partir de secuencias de control renderizadas por un simulador (mapas de profundidad, máscaras de segmentación, mapas de bordes o imágenes desenfocadas) junto con un prompt de texto. El simulador conserva la física, el estado de la escena y las anotaciones de verdad fundamental, mientras que el modelo se encarga únicamente de la apariencia visual.

El modelo resuelve el problema del gap entre simulación y realidad (sim-to-real) en robótica: permite entrenar y evaluar políticas de refuerzo en simuladores clásicos como NVIDIA Isaac Lab utilizando observaciones visuales fotorrealistas, sin alterar la dinámica subyacente. Con 15.156.222.144 parámetros reales en safetensors (la model card declara 16B entrenables) y una arquitectura Mixture-of-Transformers (MoT), está diseñado para inferencia en bucle cerrado y en tiempo real sobre hardware NVIDIA de gama alta.

Su relevancia actual radica en que combina generación de vídeo controlada, destilación causal para pocos pasos de inferencia y soporte para hasta ocho entornos paralelos en una sola GPU GB200, lo que lo convierte en una pieza práctica para pipelines de aprendizaje por refuerzo en robótica. Se publica bajo licencia OpenMDW1.1 y está disponible en Hugging Face con 5.185 descargas y 22 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT) |
| Parametros totales | 15.156.222.144 (según safetensors); 16B entrenables según model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (tamaño del repo: 31,9 GB) |

## Arquitectura y entrenamiento

Cosmos3-Nano-Sim-Transfer emplea una arquitectura Mixture-of-Transformers (MoT), un diseño que combina módulos transformadores especializados para distintas modalidades de entrada (vídeo de control y texto). El modelo genera vídeo en pequeños fragmentos de fotogramas latentes condicionados por un historial cacheado, los controles del simulador entrantes y un prompt de texto. Esta generación por fragmentos con caché de historial es lo que permite el funcionamiento en bucle cerrado junto a un simulador, manteniendo la coherencia temporal mientras el simulador actualiza el estado físico.

El modelo deriva de Cosmos3-Nano mediante post-entrenamiento para generación de vídeo controlada y destilación causal, lo que reduce el número de pasos de inferencia necesarios (variante few-step). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El desarrollo se realizó con el Cosmos Framework de NVIDIA, y la model card remite a un informe técnico para más detalles.

## Capacidades

- Generación de vídeo RGB fotorrealista condicionada por controles del simulador: mapas de profundidad, máscaras de segmentación, mapas de bordes e imágenes desenfocadas.
- Condicionamiento multimodal: combina vídeo de control tridimensional (tiempo, altura, anchura) con prompts de texto unidimensionales.
- Generación de hasta 600 fotogramas a 480p con una tasa de reproducción de 30 fps.
- Generación causal por fragmentos de fotogramas latentes con historial cacheado, apta para bucles cerrados de simulación.
- Integración con simuladores como NVIDIA Isaac Lab para entrenamiento y evaluación de políticas de refuerzo.
- Inferencia por lotes en tiempo real sobre hasta ocho entornos paralelos en una sola GPU GB200.
- Salida en MP4 o como flujo de fotogramas de vídeo.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas ni audio.

## Casos de uso

- Entrenamiento de políticas de refuerzo en robótica: el modelo genera observaciones fotorrealistas a partir de los controles de Isaac Lab, de modo que las políticas se entrenan con imágenes realistas mientras la física y el estado ground-truth permanecen en el simulador. Es adecuado porque preserva la geometría y la dinámica especificadas por el simulador.
- Evaluación de políticas en simulación: permite evaluar políticas entrenadas en simulación con observaciones visuales más cercanas al mundo real, reduciendo el gap sim-to-real sin modificar el motor físico.
- Aumento de datos sintéticos para visión robótica: a partir de mapas de profundidad o segmentación se generan vídeos RGB variados que amplían la diversidad visual de los datasets de entrenamiento.
- Prototipado rápido de entornos simulados: los desarrolladores pueden convertir renderizados de baja fidelidad (bordes, imágenes desenfocadas) en vídeo fotorrealista para validar escenas antes de invertir en renderizado de alta calidad.
- Investigación en generación de vídeo controlada: sirve como referencia para estudiar condicionamiento por depth, segmentation, edge y blur en modelos de vídeo causales con destilación few-step.
- Docencia y demostraciones de IA física: permite mostrar en tiempo real cómo un simulador y un modelo generativo colaboran en un bucle cerrado sobre hardware NVIDIA, con hasta ocho entornos paralelos por GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de pesos ocupa 31,9 GB en safetensors, lo que da una referencia del orden de magnitud en precisión completa.
- GPU recomendadas: NVIDIA GB200 para inferencia por lotes en tiempo real con hasta ocho entornos paralelos, según la model card.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para GPUs consumer como RTX 4090.
- Opciones de despliegue: PyTorch, vLLM-Omni y SGLang (runtime engines citados en la model card); el framework de desarrollo es Cosmos Framework.
- Latencia y throughput: no se proporcionan cifras concretas; la model card indica que el throughput depende del hardware y de la configuración de generación, y que la tasa de 30 fps describe la reproducción, no la velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Sim-Transfer | 15,16B (16B entrenables) | no disponible | Generación de vídeo controlada para sim-to-real | OpenMDW1.1 | Hugging Face |
| Cosmos3-Nano | no disponible | no disponible | Modelo base del que deriva esta variante | no disponible | Hugging Face |
| Otros modelos de la familia Cosmos3 | no disponible | no disponible | Variantes de la colección Cosmos3 | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo está diseñado específicamente para integración en bucles de simuladores; su uso fuera de ese contexto (generación de vídeo general) no está documentado.
- La alineación entre las anotaciones del simulador y las imágenes generadas debe validarse para cada caso de uso, ya que el modelo genera apariencia visual y no estado físico.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de vídeo existe riesgo de artefactos y de inconsistencias visuales no especificadas.
- La información sobre idiomas soportados no está disponible; el condicionamiento textual podría estar limitado a los idiomas presentes en el entrenamiento, dato no publicado.
- La licencia OpenMDW1.1 permite uso comercial según la model card ("ready for commercial or non-commercial use"), pero conviene revisar los términos completos del enlace de licencia.
- El rendimiento en tiempo real depende de hardware NVIDIA de gama alta (GB200) y de la configuración de generación; no se garantizan latencias concretas en otras GPUs.
- No se especifican requisitos de cuantización ni soporte para GPUs de consumo, lo que limita el despliegue en entornos sin hardware de centro de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Cosmos3-Nano-Sim-Transfer
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Código: https://github.com/nvidia/cosmos
- Informe técnico: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/technical-report.pdf
- Sitio web: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/
- Skill de inferencia: https://github.com/NVIDIA/cosmos-framework/blob/main/.agents/skills/cosmos3-inference-simulation-transfer/SKILL.md
- Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- Modelo base Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Licencia OpenMDW1.1: https://openmdw.ai/license/1-1/
- PyTorch: https://pytorch.org/
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- SGLang: https://github.com/sgl-project (referencia citada en la model card)
