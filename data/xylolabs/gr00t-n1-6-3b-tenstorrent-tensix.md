# Xylolabs/GR00T-N1.6-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.6-3B-Tenstorrent-Tensix es una distribución de pesos cuantizados del modelo nvidia/GR00T-N1.6-3B, un modelo visión-lenguaje-acción (VLA) de NVIDIA orientado a robótica humanoide generalizada. La publicación corre a cargo de Xylolabs y no modifica la arquitectura ni el entrenamiento del modelo original: lo que aporta son pesos pre-calibrados sobre las rejillas de coma flotante por bloques (BFP) de los aceleradores Tensix de Tenstorrent, en dos variantes (`bfp8/` y `bfp4/`), listas para cargarse con `ttnn.bfloat8_b` y `ttnn.bfloat4_b` sin deriva de re-redondeo.

El modelo base combina un backbone visión-lenguaje Eagle-Block2A-2B-v2 (codificador visual más torre de lenguaje) con una cabeza de acción basada en un Diffusion Transformer (DiT) de 32 capas con flow matching, que desruidifica acciones continuas. El resultado es un modelo de 3B parámetros que recibe instrucciones en lenguaje natural e imágenes y emite comandos motores para tareas de manipulación en distintas morfologías de robot (bimanual, semi-humanoide y humanoide).

La relevancia de esta ficha es doble: documenta el modelo VLA de referencia de NVIDIA para investigación robótica abierta y, sobre todo, la ruta de despliegue en hardware Tenstorrent, una alternativa no-GPU a la inferencia de modelos robóticos. La cuantización calibrada se aplica a 471 matrices lineales 2D, manteniendo en BF16 las capas de control, embeddings e I/O.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrida: backbone VLM Eagle-Block2A-2B-v2 (vision encoder + language backbone) + cabeza de acción Flow-Matching DiT de 32 capas |
| Parametros totales | 3B (según nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (`bfloat8_b`, mantisa de 7 bits), bfp4 (`bfloat4_b`, mantisa de 3 bits); tensores de control/embedding/I-O en BF16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA OneWay Noncommercial License (nvidia-license) |
| Formato de pesos | safetensors (BF16 pre-snap a rejillas Tensix BFP), más `quant_report.json` y `MANIFEST` |
| Tamano del repo | 13,1 GB |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.6-3B (revision `d0814e7ecb19`) |
| Matrices cuantizadas | 471 matrices lineales 2D (vision encoder, language backbone, VL self-attention, DiT action head) |

## Arquitectura y entrenamiento

El modelo base GR00T-N1.6-3B emplea una arquitectura de dos etapas. La primera es un backbone visión-lenguaje Eagle-Block2A-2B-v2 que procesa las entradas multimodales (imágenes e instrucciones en lenguaje). La segunda es una cabeza de acción de tipo Diffusion Transformer con 32 capas y formulación de flow matching, que desruidifica trayectorias continuas de acciones. Según la model card del modelo base, el entrenamiento se realizó sobre una mezcla diversa de datos de robot: conjuntos bimanuales, semi-humanoides y un amplio dataset humanoide, combinando capturas reales con datos sintéticos generados con los componentes del NVIDIA Isaac GR00T Blueprint. El modelo es adaptable mediante post-entrenamiento a morfologías, tareas y entornos específicos.

La aportación específica de esta distribución es la calibración de cuantización. Cada una de las 471 proyecciones lineales 2D se optimiza directamente sobre la rejilla BFP exacta de bloque 16 con exponente compartido, mediante dos técnicas: una búsqueda del exponente compartido (desplazamientos en -2, -1, 0, 1) por bloque de 16 elementos para equilibrar el recorte de valores atípicos frente a la resolución de mantisa, y un descenso por coordenadas espectral-Gram (4 barridos) que preserva el subespacio singular derecho dominante de cada proyección, con una guarda monotónica por fila frente al redondeo al más cercano (RTN). Se preservan en BF16 los embeddings, layer norms, biases, convoluciones de parches, `action_encoder`, `action_decoder`, `state_encoder`, `time_embed`, `proj_out_*`, `position_embedding` y `future_tokens`. No se documentan en la información disponible detalles adicionales sobre RLHF/DPO ni sobre el número exacto de tokens de entrenamiento.

## Capacidades

- Comprensión multimodal de imágenes e instrucciones en lenguaje natural para la ejecución de tareas de manipulación robótica.
- Generación de acciones continuas mediante la cabeza DiT de flow matching, adecuada para control motor de robots humanoides y bimanuales.
- Generalización entre morfologías (cross-embodiment): el modelo base está entrenado sobre datos bimanuales, semi-humanoides y humanoides.
- Adaptación por post-entrenamiento a nuevas morfologías, tareas y entornos.
- Despliegue cuantizado en hardware Tenstorrent Tensix con dos niveles de precisión (bfp8 y bfp4).
- Capacidades de tool calling, agentes, matemáticas o razonamiento general: no documentadas en la información disponible (el modelo está especializado en robótica, no en texto general).
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación en robótica humanoide: servir como modelo de referencia abierto para experimentar con políticas VLA en laboratorio, aprovechando que la licencia permite uso no comercial y que el modelo base es adaptable por post-entrenamiento.
- Despliegue en aceleradores Tenstorrent: cargar las variantes `bfp8/` o `bfp4/` con `ttnn.bfloat8_b`/`ttnn.bfloat4_b` para ejecutar inferencia en hardware Tensix sin re-redondeo, útil en entornos donde no se dispone de GPUs NVIDIA.
- Manipulación bimanual en entornos controlados: usar el modelo para generar trayectorias de acción a partir de instrucciones e imágenes de cámara en tareas de pick-and-place o ensamblaje.
- Evaluación de cuantización en robótica: comparar el impacto de bfp8 frente a bfp4 en la precisión de las políticas de acción, usando los informes de calibración (`quant_report.json`) como referencia de degradación.
- Post-entrenamiento específico de tarea: afinar el modelo sobre un dataset propio de una morfología concreta para reducir el coste de desarrollo frente a entrenar desde cero.
- Prototipado de pipelines VLA en investigación académica: integrar el modelo en simuladores o bancos de pruebas para estudiar generalización cross-embodiment.
- Benchmarking de hardware alternativo: medir latencia y throughput de un VLA de 3B en Tensix frente a GPU, como caso de estudio de portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni métricas de éxito en manipulación) en la información disponible. La model card sí aporta métricas de fidelidad de la cuantización frente a RTN:

| Variante | Subsistema | Matrices | PCC mínimo (RTN -> calibrado) | Rel-L2 medio (RTN -> calibrado) | Mejora de pérdida ponderada |
|---|---|---:|---|---|---:|
| bfp8 | dit_action_head | 192 | 0,999955 -> 0,999955 | 0,00768 -> 0,00765 | +1,2% |
| bfp8 | language_backbone | 112 | 0,999968 -> 0,999968 | 0,00760 -> 0,00757 | +1,2% |
| bfp8 | vision_encoder | 167 | 0,999950 -> 0,999950 | 0,00777 -> 0,00774 | +1,4% |
| bfp4 | dit_action_head | 192 | 0,989867 -> 0,989904 | 0,11790 -> 0,11540 | +7,7% |
| bfp4 | language_backbone | 112 | 0,992419 -> 0,993054 | 0,11656 -> 0,11352 | +10,8% |
| bfp4 | vision_encoder | 167 | 0,989018 -> 0,989254 | 0,11905 -> 0,11696 | +14,2% |

Agregado: bfp8 pasa de PCC medio 0,999970 a 0,999971 y Rel-L2 de 0,00769 a 0,00766; bfp4 pasa de PCC medio 0,993045 a 0,993300 y Rel-L2 de 0,11799 a 0,11551. En ambos casos, 471 de 471 matrices mejoran o igualan a RTN.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 13,1 GB, lo que sugiere que contiene ambas variantes (bfp8 y bfp4) más los tensores BF16 preservados. Para inferencia en GPU se necesitaría el modelo base en BF16 (aproximadamente 6 GB solo de pesos para 3B parámetros, más overhead de activaciones y del codificador visual).
- GPU recomendadas (modelo base): no especificadas en la información disponible; por tamaño, cabría en GPUs de consumo con 12-16 GB o más, aunque las necesidades de la cabeza DiT y del codificador visual pueden incrementarlas.
- Hardware objetivo de esta distribución: aceleradores Tenstorrent Tensix (no GPU), que es su razón de ser.
- Cabe en consumer GPU: no confirmado en la información disponible para esta variante; el modelo base de 3B es plausible en GPUs de consumo.
- Opciones de despliegue: `ttnn` (Tenstorrent) para bfp8/bfp4; para el modelo base, el stack de NVIDIA Isaac-GR00T. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un VLA con cabeza de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.6-3B-Tenstorrent-Tensix (este) | 3B | no disponible | VLA robótica, cuantizado para Tensix | NVIDIA OneWay Noncommercial | Hugging Face, Tenstorrent |
| nvidia/GR00T-N1.6-3B | 3B | no disponible | VLA robótica (modelo base) | NVIDIA OneWay Noncommercial | Hugging Face |
| Otros VLA de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de otros modelos VLA comparables (por ejemplo, variantes de OpenVLA u otros) que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia NVIDIA OneWay Noncommercial: restringe el uso comercial. Cualquier despliegue en producción comercial requeriría una licencia aparte de NVIDIA.
- Cuantización bfp4 con degradación notable: el Rel-L2 medio de 0,11551 frente a 0,00766 en bfp8 implica que bfp4 introduce un error relativo sustancialmente mayor; debe validarse en la tarea robótica concreta antes de usarse en producción.
- Especialización: es un modelo VLA para robótica, no un modelo de lenguaje general; no debe esperarse rendimiento en tareas de texto, código o matemáticas.
- Idiomas: no disponibles; el comportamiento multilingüe no está documentado.
- Riesgo de alucinación y fallos de política: no se documentan evaluaciones de robustez ni de seguridad en manipulación real; el despliegue en robots físicos exige protocolos de seguridad externos.
- Sesgos: no documentados en la información disponible.
- Dependencia de hardware Tenstorrent: las variantes bfp8/bfp4 están pensadas para `ttnn`; cargarlas en otro stack no aprovecha la calibración y puede requerir conversión.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario aún inexistentes.
- Fecha de creación futura (2026-12-04) en los metadatos: conviene verificar la vigencia y procedencia de la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.6-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
- Repositorio Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Web de NVIDIA Isaac GR00T: https://developer.nvidia.com/isaac/gr00t
- Paper Eagle 2.5 (arXiv:2504.15271): https://arxiv.org/abs/2504.15271
- Paper adicional citado (arXiv:2410.24164): https://arxiv.org/abs/2410.24164
- Licencia NVIDIA OneWay Noncommercial: https://developer.download.nvidia.com/licenses/NVIDIA-OneWay-Noncommercial-License-22Mar2022.pdf
