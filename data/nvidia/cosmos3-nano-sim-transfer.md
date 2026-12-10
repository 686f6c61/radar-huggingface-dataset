# nvidia/Cosmos3-Nano-Sim-Transfer

## Resumen

Cosmos3-Nano-Sim-Transfer es un modelo generativo de vídeo desarrollado por NVIDIA dentro de la familia Cosmos3, orientada a la llamada "IA física" (physical AI). Se trata de una variante post-entrenada y destilada causalmente del modelo base Cosmos3-Nano, diseñada específicamente para generar observaciones visuales fotorrealistas a partir de secuencias de control renderizadas por un simulador (mapas de profundidad, máscaras de segmentación, mapas de bordes o imágenes desenfocadas) junto con un prompt de texto. El objetivo es cerrar la brecha sim-to-real en el entrenamiento de políticas de robótica.

El modelo resuelve un problema concreto: los simuladores clásicos como NVIDIA Isaac Lab mantienen la física, el estado de la escena y las anotaciones ground-truth, pero producen imágenes sintéticas poco realistas. Cosmos3-Nano-Sim-Transfer sustituye esa apariencia visual por vídeo fotorrealista condicionado a los controles del simulador, preservando la geometría y la dinámica especificadas, de modo que las políticas entrenadas en simulación se transfieran mejor al mundo real sin alterar la simulación subyacente.

Con aproximadamente 15.156 millones de parámetros (16B según la model card) y una arquitectura Mixture-of-Transformers, el modelo está pensado para inferencia en bucle cerrado y en tiempo real, con soporte de hasta ocho entornos paralelos en una única GPU GB200. Genera hasta 600 fotogramas a 480p y 30 fps, y se distribuye bajo licencia OpenMDW 1.1, apta para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Transformers (MoT) |
| Parametros totales | 15.156.222.144 (~15,2B; la model card indica 16B entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (genera en fragmentos de latentes condicionados a historial cacheado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de texto; idiomas no especificados) |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors |
| Biblioteca | cosmos |
| Tamano del repositorio | 31,9 GB |
| Entrada | Vídeo de control (profundidad, segmentación, bordes, desenfoque) + texto |
| Salida | Vídeo MP4 o fotogramas en streaming, hasta 600 frames a 480p y 30 fps |
| Entornos paralelos | Hasta 8 en una GPU GB200 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Transformers (MoT), una variante de transformer que combina módulos especializados para distintos tipos de entrada. Deriva de Cosmos3-Nano mediante un proceso de post-entrenamiento para generación de vídeo controlada y destilación causal, lo que permite generar vídeo en pequeños fragmentos de fotogramas latentes condicionados a un historial cacheado, a los controles entrantes del simulador y a un prompt de texto. Este diseño de generación por trozos es lo que habilita la inferencia en bucle cerrado junto a simuladores como Isaac Lab.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí especifica que el modelo fue desarrollado con el Cosmos Framework, que acepta controles de profundidad, segmentación, bordes y desenfoque, y que está optimizado para ejecutarse en sistemas acelerados por GPU NVIDIA mediante PyTorch, vLLM-Omni y SGLang. La destilación causal es la innovación técnica destacada: reduce los pasos de generación necesarios para operar en tiempo real dentro de un bucle de simulación.

## Capacidades

- Generación de vídeo fotorrealista condicionada a mapas de profundidad, máscaras de segmentación, mapas de bordes e imágenes desenfocadas.
- Generación de vídeo condicionada por prompt de texto, combinable con los controles del simulador.
- Generación autorregresiva por fragmentos de latentes con historial cacheado, apta para bucle cerrado.
- Salida de hasta 600 fotogramas a resolución 480p y 30 fps.
- Inferencia por lotes en tiempo real sobre hasta ocho entornos paralelos en una GPU GB200.
- Integración con simuladores de robótica (NVIDIA Isaac Lab) manteniendo física y estado ground-truth en el simulador.
- Soporte de ejecución en PyTorch, vLLM-Omni y SGLang.
- No se documentan capacidades de tool calling, agentes, audio ni razonamiento multi-paso.

## Casos de uso

- Entrenamiento de políticas de robótica por refuerzo: el modelo genera observaciones fotorrealistas a partir de los controles de Isaac Lab, de modo que la política aprende sobre imágenes realistas mientras la física y el estado siguen siendo los del simulador, mejorando la transferencia sim-to-real.
- Evaluación de políticas en simulación: permite evaluar políticas ya entrenadas con observaciones visuales realistas sin modificar la simulación ni las anotaciones ground-truth, reduciendo el sesgo de evaluar solo con render sintético.
- Aumento de datos visuales para visión por computador: a partir de mapas de profundidad o segmentación de escenas sintéticas se generan vídeos fotorrealistas que amplían datasets de entrenamiento con geometría controlada.
- Validación de percepción en condiciones controladas: usando controles de desenfoque o bordes se pueden generar variaciones visuales sistemáticas para probar la robustez de modelos de percepción.
- Prototipado rápido de entornos simulados: los desarrolladores pueden previsualizar cómo se vería un entorno simulado con apariencia fotorrealista antes de invertir en renderizado de alta fidelidad.
- Investigación en world models y generación de vídeo controlada: sirve como banco de pruebas para estudiar generación de vídeo condicionada a controles geométricos y destilación causal en modelos de difusión/transformer.
- Integración en pipelines de simulación a gran escala: con hasta ocho entornos paralelos por GB200, permite escalar la generación de observaciones dentro de bucles de entrenamiento distribuidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~15,2B parámetros en safetensors, los pesos en precisión completa ocuparían del orden de 30 GB, y el repositorio completo pesa 31,9 GB.
- GPU recomendadas: NVIDIA GB200 para el caso de uso documentado de ocho entornos paralelos en tiempo real; la model card indica que el modelo está optimizado para sistemas acelerados por NVIDIA con CUDA.
- Cabe en GPU consumer: no confirmado; por tamaño de pesos podría intentarse en GPUs con 24-48 GB de VRAM, pero no hay datos oficiales de cuantización ni de rendimiento en consumer.
- Opciones de despliegue: PyTorch, vLLM-Omni, SGLang y el ecosistema Cosmos Framework.
- Latencia y throughput: no se publican cifras concretas; la model card indica que el throughput depende del hardware y de la configuración de generación, y que la tasa de 30 fps describe la reproducción, no la velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Nano-Sim-Transfer | ~15,2B | Vídeo hasta 600 frames a 480p, 30 fps | OpenMDW 1.1 | Hugging Face, GitHub |
| Cosmos3-Nano (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Cosmos3 (familia) | no disponible | no disponible | no disponible | Hugging Face (colección) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- La alineación entre las anotaciones del simulador y las imágenes generadas debe validarse para cada caso de uso; la model card lo señala explícitamente.
- El modelo genera apariencia visual, no física: cualquier discrepancia entre la geometría del simulador y el vídeo generado puede afectar al entrenamiento de políticas.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de vídeo puede producir artefactos o inconsistencias visuales en escenas complejas.
- Riesgo de alucinación visual: la apariencia generada puede no corresponder exactamente a la escena simulada, especialmente con controles ambiguos o prompts contradictorios.
- Idiomas soportados no especificados; el rendimiento multilingüe del prompt de texto no está documentado.
- La licencia OpenMDW 1.1 permite uso comercial según la model card, pero conviene revisar sus términos completos antes de producción.
- El rendimiento en tiempo real está ligado a hardware NVIDIA de gama alta (GB200); no hay datos de latencia en GPUs consumer.
- La información sobre cuantización, contexto y benchmarks es escasa, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Cosmos3-Nano-Sim-Transfer
- Colección Cosmos3: https://huggingface.co/collections/nvidia/cosmos3
- Ejemplos Cosmos3: https://huggingface.co/collections/nvidia/cosmos3-examples
- Modelo base Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Código en GitHub: https://github.com/nvidia/cosmos
- Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- Informe técnico: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/technical-report.pdf
- Sitio web del proyecto: https://research.nvidia.com/labs/cosmos-lab/cosmos-simulation/
- Guía de inferencia (skill): https://github.com/NVIDIA/cosmos/blob/main/skills/cosmos3-inference-simulation-transfer/SKILL.md
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- SGLang: https://github.com/sgl-project/sglang
- PyTorch: https://pytorch.org/
