# Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix

## Resumen

GR00T-N1-2B-Tenstorrent-Tensix es una versión cuantizada y pre-calibrada del modelo fundacional de robótica `nvidia/GR00T-N1-2B` (Isaac GR00T N1), publicada por Xylolabs. No es un modelo nuevo: es un artefacto de pesos pensado para ejecutarse en hardware Tenstorrent (arquitectura Tensix), con los pesos ya "encajados" sobre las rejillas de coma flotante en bloque (BFP) nativas del acelerador. El modelo base es un modelo visión-lenguaje-acción (VLA) de 2B parámetros que recibe instrucciones en lenguaje natural e imágenes y produce secuencias de acciones motoras para robots humanoides.

La relevancia de esta ficha es doble. Por un lado, GR00T N1 es una de las primeras bases abiertas para razonamiento y habilidades en robótica humanoide generalista, con un cabezal de acción basado en flow matching. Por otro, esta variante demuestra un flujo de despliegue en aceleradores Tenstorrent con cuantización BFP de 8 y 4 bits, lo que abre la puerta a inferencia de un VLA de 2B en hardware no-GPU con pérdida de precisión controlada.

El repositorio ocupa 8,8 GB e incluye dos conjuntos de pesos (`bfp8/` y `bfp4/`), un informe de calibración (`quant_report.json`) y un manifiesto con checksums. La licencia es la NVIDIA OneWay Noncommercial, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Eagle-2 VLM: encoder de visión + backbone de lenguaje) + Flow-Matching DiT action head de 16 capas |
| Parámetros totales | 2B (modelo base GR00T-N1-2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat8_b (BFP8, mantisa de 7 bits) y bfloat4_b (BFP4, mantisa de 3 bits) sobre rejillas BFP de bloque 16; tensores de control, embeddings e I/O en BF16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA OneWay Noncommercial (nvidia-license) |
| Formato de pesos | safetensors (BF16 pre-snap a rejillas BFP de Tensix) |

## Arquitectura y entrenamiento

El modelo base combina dos bloques. El primero es un VLM Eagle-2 que procesa observaciones visuales (múltiples vistas por embodiment) e instrucciones de texto; el segundo es un cabezal de acción Flow-Matching DiT de 16 capas que modela un chunk de acciones condicionado por visión, lenguaje y propriocepción. La generación de acciones sigue el paradigma de flow matching (rectified flow), popularizado en políticas VLA como π0. El modelo es cross-embodiment: admite un número variable de vistas según el robot.

Sobre el entrenamiento del modelo base no se aportan detalles en la información disponible (número de tokens, composición del dataset, si hubo RLHF o DPO). Lo que sí está documentado es el proceso de cuantización de esta variante: 345 matrices lineales 2D (encoder de visión, backbone de lenguaje, self-attention VL y cabezal DiT) se optimizan directamente sobre la rejilla BFP de bloque 16 mediante búsqueda del exponente compartido (shift en {-2,-1,0,1}) y descenso por coordenadas espectral-Gram con 4 barridos, con guarda de aceptación monótona por fila frente a round-to-nearest (RTN). El resto de tensores (embeddings, layer norms, biases, convoluciones de patch, `action_encoder`, `action_decoder`, `state_encoder`, `time_embed`, `proj_out_*`, `position_embedding`, `future_tokens`) se preservan en BF16.

## Capacidades

- Percepción visual multimodal: procesa imágenes de una o varias cámaras para interpretar el entorno del robot.
- Comprensión de instrucciones en lenguaje natural para condicionar la tarea.
- Generación de acciones motoras en chunks mediante flow matching, condicionadas por visión, lenguaje y propriocepción.
- Razonamiento de tareas de manipulación en entornos diversos.
- Modelo cross-embodiment: soporta configuraciones variables de vistas y distintos robots humanoides.
- Post-entrenamiento posible con datos reales o sintéticos para adaptar a un robot o tarea concreta.
- Ejecución en hardware Tenstorrent con `ttnn.bfloat8_b` y `ttnn.bfloat4_b` sin deriva de re-redondeo.
- No se documenta soporte de tool calling, agentes multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Investigación en robótica humanoide: servir como base para experimentos de manipulación generalista, aprovechando que es un modelo fundacional abierto y post-entrenable.
- Prototipado en aceleradores Tenstorrent: desplegar el VLA en hardware Tensix usando los pesos `bfp8/` para validar pipelines de inferencia sin GPU.
- Evaluación de cuantización BFP: comparar `bfp8/` y `bfp4/` en tareas de manipulación reales para medir el impacto de 8 vs 4 bits en la política de acción.
- Adaptación por post-entrenamiento: afinar el modelo con datos propios de un brazo o humanoide concreto para una tarea de pick-and-place.
- Benchmarking de VLA en entornos simulados: usar el modelo como referencia de 2B parámetros frente a otras políticas VLA en simuladores de manipulación.
- Docencia y divulgación: estudiar la arquitectura VLM + flow-matching DiT en un modelo de tamaño manejable (2B) y con pesos cuantizados de bajo coste.
- Integración en cadenas de robótica de laboratorio: conectar el modelo a un stack de control que traduzca los chunks de acción en comandos articulares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (tipo MMLU, HumanEval o éxito en manipulación) en la información disponible. Los únicos datos numéricos son métricas de fidelidad de la cuantización respecto a los pesos originales:

| Variante | Métrica global | RTN | Calibrado |
|---|---|---|---|
| `bfp8` | PCC medio de salida | 0,999970 | 0,999971 |
| `bfp8` | L2 relativo medio | 0,00768 | 0,00765 |
| `bfp4` | PCC medio de salida | 0,993086 | 0,993328 |
| `bfp4` | L2 relativo medio | 0,11748 | 0,11513 |

En ambos casos, las 345 matrices mejoraron o igualaron a RTN. El subsistema más sensible en `bfp4` es el cabezal DiT (PCC mínimo 0,988922), y el de mayor caída de pérdida ponderada es `backbone_other` (+18,4 %).

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el destino es hardware Tenstorrent Tensix. El repo pesa 8,8 GB e incluye ambas variantes (`bfp8/` y `bfp4/`); una sola de ellas ocupa aproximadamente la mitad.
- GPU recomendadas: no disponibles para esta variante; el modelo base NVIDIA puede ejecutarse en GPU, pero esta build está pensada para Tensix.
- ¿Cabe en GPU de consumo? No es el objetivo de esta variante; para GPU habría que usar los pesos originales de `nvidia/GR00T-N1-2B`.
- Opciones de despliegue: runtime `ttnn` de Tenstorrent cargando `ttnn.bfloat8_b` o `ttnn.bfloat4_b`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1-2B-Tenstorrent-Tensix | 2B | no disponible | VLA cuantizado BFP para Tensix | NVIDIA OneWay Noncommercial | Hugging Face (Xylolabs) |
| nvidia/GR00T-N1-2B | 2B | no disponible | VLA original en BF16 | NVIDIA OneWay Noncommercial | Hugging Face (NVIDIA) |
| nvidia/GR00T-N1-1B | ~1B | no disponible | VLA ligero (Eagle-2 + flow matching) | NVIDIA OneWay Noncommercial | Hugging Face (NVIDIA) |
| π0 (referencia) | no disponible | no disponible | VLA con flow matching | no disponible | paper arXiv:2410.24164 |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia NVIDIA OneWay Noncommercial: no permite uso comercial sin licencia adicional de NVIDIA.
- Es un artefacto de cuantización, no un modelo nuevo: hereda todas las limitaciones del modelo base GR00T-N1-2B.
- La variante `bfp4` introduce un error L2 relativo medio de ~0,115 y un PCC mínimo de ~0,989 en el cabezal DiT; puede degradar la precisión de las acciones en tareas sensibles.
- Dependencia de hardware Tenstorrent: los pesos están pre-snap a rejillas BFP de Tensix y no son directamente utilizables en GPU sin reconversión.
- Riesgo de alucinación y sesgos del VLM subyacente: no se documentan análisis específicos en la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no disponible; no se puede garantizar el manejo de instrucciones o historiales largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.
- Fecha de creación del repo (2026-12-04) posterior a la del modelo base; conviene verificar la revisión `fc879581ca32` referenciada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1-2B
- Repositorio GitHub Isaac GR00T: https://github.com/NVIDIA/Isaac-GR00T/
- Whitepaper GR00T N1: https://arxiv.org/abs/2503.14734
- Eagle 2 (VLM backbone): https://arxiv.org/abs/2501.14818
- π0 Flow Matching Policy: https://arxiv.org/abs/2410.24164
- Licencia NVIDIA OneWay Noncommercial: https://developer.download.nvidia.com/licenses/NVIDIA-OneWay-Noncommercial-License-22Mar2022.pdf
