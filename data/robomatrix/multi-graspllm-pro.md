# RoboMatrix/Multi-GraspLLM-Pro

## Resumen

Multi-GraspLLM-Pro es una familia de modelos de visión-lenguaje-acción (VLA) orientada a la generación de agarres diestros para robótica, desarrollada por RoboMatrix. El modelo unifica cinco morfologías de mano robótica distintas (Shadow de 31 DoF, Allegro de 25 DoF, Barrett de 17 DoF, Jaco de 12 DoF y Franka Panda de 9 DoF) en un único checkpoint capaz de generar agarres continuos a partir de nubes de puntos y una instrucción semántica de objeto y parte.

La familia cubre cuatro escalas de parámetros (0.8B, 2B, 4B y 9B), cada una combinando un codificador Point Transformer v3 (Utonia), un LLM Qwen3.5 como backbone de razonamiento y una cabeza DiT de 12 capas con flow-matching para generar traslación, rotación y articulaciones de la mano. Se entrenó de extremo a extremo sobre Multi-GraspSet-16M-pro (59.532 objetos y 16,03 millones de agarres verificados en NVIDIA Isaac Sim 6.2).

Es relevante porque ofrece un modelo base de agarre multi-embodiment bajo licencia Apache 2.0, con inferencia puramente sobre nube de puntos (sin malla del objeto en test) y checkpoints autocontenidos. Nota: se trata de una versión posterior al paper original (arXiv:2412.08468), con arquitectura y escala de datos diferentes a las del artículo publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Utonia (Point Transformer v3) + LLM Qwen3.5 + cabeza DiT de 12 capas con flow-matching |
| Parametros totales | 0,8B / 2B / 4B / 9B (cuatro escalas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Multi-GraspLLM-Pro combina tres componentes: un codificador de nube de puntos Utonia basado en Point Transformer v3, un backbone de lenguaje Qwen3.5 (en las variantes 0.8B, 2B, 4B y 9B) y una cabeza de difusión DiT de 12 capas entrenada con flow-matching. Cada checkpoint incluye además los cinco codificadores y decodificadores de mano, junto con el normalizador de pose, de modo que el modelo genera traslación, rotación (matriz 3x3) y articulaciones para cualquiera de las cinco manos en una sola pasada.

El entrenamiento se realizó de extremo a extremo sobre el dataset Multi-GraspSet-16M-pro, compuesto por 59.532 objetos y 16,03 millones de agarres verificados en NVIDIA Isaac Sim 6.2, cubriendo cinco embodiments robóticos. En evaluación se emplean splits descontaminados de 500 agarres con inferencia 100% sobre nube de puntos (sin malla del objeto) y una estrategia de Best-of-12 Consensus-Medoid con guiado SDF de la envolvente de la mano. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de agarres continuos (traslación, rotación y articulaciones) para cinco manos robóticas: Shadow (31 DoF), Allegro (25 DoF), Barrett (17 DoF), Jaco (12 DoF) y Franka Panda (9 DoF).
- Inferencia puramente sobre nube de puntos (por ejemplo 8.192 puntos en metros), sin necesidad de malla del objeto en tiempo de test.
- Condicionamiento semántico por objeto y por parte del objeto (por ejemplo, objeto "mug" y parte "handle").
- Guiado vectorial opcional (flag `vector_guidance`) para refinar la generación.
- Robustez a ruido de sensor de 2 mm en la nube de puntos, con rendimiento destacado en la variante 0.8B (54,8% en el split Unseen Noisy-2mm).
- Generalización a categorías de objetos no vistas, especialmente en la variante 2B (63,2% Unseen SR).
- Soporte multi-embodiment en un único modelo unificado.
- No se documentan capacidades de tool calling, agentes, visión RGB ni audio en la información disponible.

## Casos de uso

- Planificación de agarre en manipulación robótica de laboratorio: dado un objeto escaneado con un sensor de profundidad y convertido a nube de puntos, el modelo genera una pose de agarre completa para la mano disponible en el robot, evitando la reconstrucción de malla.
- Despliegue en robots con recursos limitados: la variante 0.8B (checkpoint de 2,5 GB) permite inferencia de baja latencia en hardware de borde y muestra la mejor robustez ante ruido de sensor de 2 mm, adecuada para sensores de bajo coste.
- Manipulación con manos de distinto grado de libertad: un mismo checkpoint genera agarres para Shadow, Allegro, Barrett, Jaco o Franka Panda, lo que simplifica el soporte de flotas heterogéneas de robots sin mantener un modelo por mano.
- Generalización a objetos no vistos en almacenes o líneas de montaje: la variante 2B obtiene el mejor rendimiento en categorías no vistas (63,2% Unseen SR), útil cuando el catálogo de piezas cambia con frecuencia.
- Agarres guiados por parte del objeto: la condición de parte (por ejemplo, asir un mango o una asa) permite generar agarres funcionales orientados a la tarea, no solo agarres estables.
- Simulación y generación de datos sintéticos de agarre: el modelo puede generar poses candidatas en Isaac Sim para aumentar datasets de entrenamiento de políticas de manipulación.
- Evaluación comparativa de manos robóticas: al compartir arquitectura y datos, las cuatro escalas permiten estudiar el compromiso entre tamaño del modelo, precisión y robustez al ruido.

## Benchmarks y rendimiento

Evaluación en Isaac Sim 6.2 (`paper_3dir`), splits descontaminados de 500 agarres, inferencia 100% sobre nube de puntos con Best-of-12 Consensus-Medoid y guiado SDF de la envolvente de la mano.

| Modelo | Seen SOTA SR (Joint) | Unseen SOTA SR (Joint) | Avg SR | Unseen Noisy-2mm | Seen Func (Strict / Soft30) | Unseen Func (Strict / Soft30) |
|---|---|---|---|---|---|---|
| Point-BERT + Vicuna-7B | 56,2% (48,0%) | 54,0% (38,5%) | 55,1% | 37,6% | 54,8% / 68,3% | 47,9% / 58,5% |
| Multi-GraspLLM-Pro 0.8B | 58,2% (50,5%) | 59,2% (41,8%) | 58,7% | 54,8% | 55,6% / 69,0% | 47,7% / 57,7% |
| Multi-GraspLLM-Pro 2B | 54,6% (45,6%) | 63,2% (47,8%) | 58,9% | 52,4% | 56,4% / 67,9% | 50,6% / 58,0% |
| Multi-GraspLLM-Pro 4B | 57,2% (47,8%) | 59,6% (47,0%) | 58,4% | 46,0% | 55,5% / 66,6% | 50,8% / 58,4% |
| Multi-GraspLLM-Pro 9B | 60,0% (47,8%) | 59,6% (45,6%) | 59,8% | 51,2% | 56,6% / 70,3% | 46,6% / 57,5% |

## Requisitos de hardware

- Tamaño de checkpoint por escala: 0.8B = 2,5 GB; 2B = 5,1 GB; 4B = 9,6 GB; 9B = 18,0 GB. El repositorio completo ocupa 36,9 GB, pero la descarga puede limitarse a una sola escala con `allow_patterns`.
- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, los pesos en precisión nativa requieren al menos el tamaño del checkpoint, más memoria para el codificador de nube de puntos y las activaciones.
- GPU recomendadas: no disponible en la información proporcionada. El ejemplo de la model card usa `device="cuda"` sin especificar modelo de GPU.
- Encaje en GPU de consumo: no confirmado; las variantes 0.8B y 2B son las candidatas razonables por tamaño de checkpoint.
- Opciones de despliegue: paquete propio `graspllm` (instalación con `pip install -e .` desde el repositorio de GitHub), con API Python (`load_model_and_tokenizer`, `generate_for_pointcloud`) y script `graspllm/eval/grasp_inference.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Avg SR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Point-BERT + Vicuna-7B | 7B (Vicuna) | no disponible | 55,1% | no disponible | baseline de la comparativa del autor |
| Multi-GraspLLM-Pro 0.8B | 0,8B | no disponible | 58,7% | Apache 2.0 | Hugging Face |
| Multi-GraspLLM-Pro 2B | 2B | no disponible | 58,9% | Apache 2.0 | Hugging Face |
| Multi-GraspLLM-Pro 4B | 4B | no disponible | 58,4% | Apache 2.0 | Hugging Face |
| Multi-GraspLLM-Pro 9B | 9B | no disponible | 59,8% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de agarre robótico multi-embodiment en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: está especializado en generación de agarres robóticos; no es un LLM de propósito general ni se documentan capacidades de conversación, código o matemáticas.
- Los resultados de benchmarks proceden de evaluación en simulación (Isaac Sim 6.2); no se documenta validación en robot físico, por lo que la transferencia sim-a-real no está verificada.
- La evaluación asume nubes de puntos de 8.192 puntos en metros; el rendimiento con otras densidades o escalas no está documentado.
- La variante 4B muestra peor robustez al ruido de 2 mm (46,0%) que la 0.8B (54,8%), por lo que el tamaño mayor no implica mejor comportamiento en todas las condiciones.
- No se documentan sesgos, idiomas soportados ni longitud de contexto; el condicionamiento textual se limita a nombre de objeto y parte.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de Qwen3.5 y Utonia, cuyas licencias y condiciones deben verificarse por separado.
- Es una versión posterior al paper arXiv:2412.08468 con arquitectura y datos distintos; los resultados del artículo no son directamente aplicables.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta, y los ejemplos de la model card referencian el repo `lhslhslhs/Multi-GraspLLM-Pro`, distinto del ID `RoboMatrix/Multi-GraspLLM-Pro`; conviene verificar la ruta correcta de descarga.

## Enlaces

- Hugging Face: https://huggingface.co/RoboMatrix/Multi-GraspLLM-Pro
- Dataset: https://huggingface.co/datasets/RoboMatrix/Multi-GraspSet-16M-pro
- Código: https://github.com/Robo-Matrix/Multi-GraspLLM-Pro
- Página del proyecto: https://multi-graspllm.github.io/
- Paper: https://arxiv.org/abs/2412.08468
