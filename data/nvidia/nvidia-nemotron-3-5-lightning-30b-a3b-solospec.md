# nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-SoloSpec

## Resumen

NVIDIA Nemotron 3.5 Lightning 30B-A3B SoloSpec es un adaptador LoRA (PEFT) publicado por NVIDIA para su modelo objetivo NVFP4 Nemotron 3.5 Lightning 30B-A3B. No es un modelo independiente: implementa la técnica SoloSpec de decodificación especulativa, en la que el mismo modelo congelado actúa como drafter y como verificador en dos pasadas. En la pasada de borrador, el adaptador LoRA modifica las proyecciones de atención y Mamba para proponer varios tokens en paralelo; en la pasada de verificación, el objetivo desactiva LoRA y valida causalmente los tokens propuestos.

El modelo objetivo combina capas de espacio de estados Mamba-2, atención y bloques de mezcla de expertos (MoE), con aproximadamente 30.000 millones de parámetros totales y 3.000 millones activos por token. El adaptador tiene 292.651.008 parámetros y el scorer LiteTree asociado, 4.505.176. La relevancia de esta publicación radica en que NVIDIA libera conjuntamente el adaptador, el scorer y la configuración de servicio, permitiendo acelerar la inferencia del modelo objetivo sin cambiar su distribución de muestreo autorregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo híbrido Mamba-2 + atención + MoE (modelo objetivo) |
| Parametros totales | 292.651.008 (adaptador); scorer LiteTree: 4.505.176; modelo objetivo: ~30B |
| Parametros activos | ~3B por token (modelo objetivo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (modelo objetivo); adaptador en safetensors |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador SoloSpec se aplica sobre las proyecciones de atención y Mamba del modelo objetivo para habilitar una pasada de borrador que predice tokens enmascarados de forma paralela, compartiendo los expertos enrutados. Un head aprendido selecciona los candidatos y un scorer LiteTree, que utiliza los estados ocultos del borrador y los embeddings de tokens del objetivo, ordena las continuaciones candidatas. En la pasada de verificación, el modelo objetivo ejecuta sin LoRA y comprueba causalmente los tokens seleccionados, corrigiendo el primer token rechazado. La regla de aceptación preserva la distribución de muestreo autorregresiva del objetivo con los mismos ajustes de decodificación.

El modelo objetivo subyacente combina capas Mamba-2, atención y MoE. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales más allá de la propia decodificación especulativa con dos pasadas y el scorer LiteTree.

## Capacidades

- Generación de texto en el modelo objetivo: instrucciones, razonamiento, generación de código, resumen y respuesta a preguntas.
- Decodificación especulativa de dos pasadas con el mismo modelo como drafter y verificador.
- Preservación de la distribución de muestreo autorregresiva del objetivo.
- Verificación causal con corrección del primer token rechazado.
- Scorer LiteTree para ordenar continuaciones candidatas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Aceleración de inferencia en producción: servir el modelo objetivo NVFP4 con el adaptador SoloSpec en vLLM para reducir la latencia de generación en lotes pequeños, manteniendo la distribución de muestreo original.
- Asistentes de código en IDE: el modelo objetivo genera código y el adaptador acelera la decodificación en entornos con GPU Blackwell (GB200) donde se despliega la configuración de servicio publicada.
- Resumen de documentos: aprovechar la decodificación especulativa para reducir el tiempo de generación en tareas de resumen con el modelo objetivo.
- Respuesta a preguntas en lote pequeño: servir el par adaptador y objetivo en configuraciones de baja concurrencia donde la decodificación especulativa aporta ganancias de throughput.
- Investigación en decodificación especulativa: usar el adaptador y el scorer LiteTree como referencia reproducible para estudiar técnicas de drafting y verificación.
- Evaluación comparativa de serving: desplegar el par en vLLM sobre GB200 y comparar latencia y throughput frente a la decodificación autorregresiva estándar del objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 2,4 GB en el repositorio y el modelo objetivo NVFP4 de ~30B requiere memoria adicional según su cuantización.
- GPU recomendadas: la guía de vLLM sirve el objetivo NVFP4 y el par LiteTree en una GB200 Linux arm64.
- La guía de PyTorch expande el objetivo público a BF16, lo que implica requisitos de memoria superiores a los de la versión NVFP4.
- Opciones de despliegue: vLLM (configuración publicada) y referencia en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores de decodificación especulativa sobre modelos híbridos MoE).

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar por separado el modelo objetivo NVFP4 y su tokenizador.
- La configuración de servicio publicada está orientada a una GB200 Linux arm64; el despliegue en otras GPU puede requerir adaptaciones.
- La guía de PyTorch expande el objetivo a BF16, con mayor consumo de memoria.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- La licencia OpenMDW 1.1 permite uso comercial y no comercial según la model card, pero conviene revisar el texto completo de la licencia.
- La fecha de publicación indicada (diciembre de 2026) y la versión 1.0 deben verificarse en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-SoloSpec
- Modelo objetivo: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Paper SoloSpec: https://nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf
- Repositorio GitHub: https://github.com/NVlabs/SoloSpec
- Página del proyecto: https://nvlabs.github.io/SoloSpec/
- Colección de modelos: https://huggingface.co/collections/nvidia/solospec
- Guía de serving vLLM: https://github.com/NVlabs/SoloSpec/blob/main/serving/vllm/nemotron-lightning/README.md#download-and-prepare
- Guía PyTorch: https://github.com/NVlabs/SoloSpec/blob/main/serving/nemotron_lightning/README.md#run-the-released-pair
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
