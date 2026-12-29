# ZedHez/Nemotron-3.5-Super-VL-120B-A12B-Text-Basalt

## Resumen

Nemotron-3.5-Super-VL-120B-A12B-Text-Basalt es un paquete de pesos cuantizados en NVFP4 derivado de `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4`, publicado por el usuario ZedHez bajo el formato y el motor de inferencia Basalt. Se trata de una variante "Text" del modelo original: excluye la torre de visión RADIO, de modo que solo conserva la parte de lenguaje del modelo multimodal de NVIDIA. El nombre indica una arquitectura de tipo mezcla de expertos (MoE) con aproximadamente 120.000 millones de parámetros totales y unos 12.000 millones activos por token.

El interés de esta ficha es limitado pero específico: es una cuantización NVFP4 orientada a GPUs Blackwell (sm_120/sm_121, como la RTX 5090) que requiere el motor Basalt con la rama `nemotronh`. En el momento de la consulta el repositorio tiene 0 descargas y 0 likes, y la propia model card advierte de que los pesos se están subiendo y de que no deben descargarse hasta que se publique la tarjeta final y el fichero `SHA256SUMS`. No hay información sobre idiomas soportados, datos de entrenamiento ni benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), inferida del sufijo A12B; detalles internos no disponibles |
| Parámetros totales | ~120B (según el nombre del modelo; no confirmado en la model card) |
| Parámetros activos | ~12B (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits, formato de NVIDIA para Blackwell) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en metadatos) |
| Formato de pesos | no disponible explícitamente; motor Basalt (`nemotronh`), pesos en proceso de subida |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 |
| Relación con el base | quantized (cuantización del modelo base) |
| Hardware requerido | GPU Blackwell (sm_120 / sm_121, p. ej. RTX 5090) |
| Motor de inferencia | Basalt (rama `nemotronh`) |
| SHA256 esperado | `12d6015b1807d7c28419113b22ee3f104ac92f375d0a8424f6df6ec7e3428839` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de lo que sugiere el nombre: un transformer de tipo MoE con ~120B parámetros totales y ~12B activos. El modelo base es multimodal (VL) e incluye una torre de visión RADIO, pero esta variante `-Text-` la omite explícitamente, por lo que solo procesa texto. La cuantización aplicada es NVFP4, un formato de 4 bits diseñado para las unidades tensor de las GPUs Blackwell.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización NVFP4 y el soporte del motor Basalt. La model card indica que el paquete está en estado de publicación parcial y que la documentación completa llegará con la suite de benchmarks.

## Capacidades

- Generación de texto en modo texto únicamente: la torre de visión RADIO no está incluida en este paquete.
- Razonamiento y generación de código: capacidades esperables de un modelo de lenguaje de 120B/12B activos, aunque no documentadas en la información disponible.
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión: ausentes por diseño en esta variante `-Text-`.

## Casos de uso

- Inferencia local en RTX 5090: el paquete está pensado para ejecutarse en GPUs Blackwell con el motor Basalt; un usuario con una RTX 5090 podría desplegar el modelo cuantizado en NVFP4 para generación de texto sin depender de la nube.
- Evaluación de cuantizaciones NVFP4: útil para investigadores que comparan la pérdida de calidad de una cuantización de 4 bits frente al modelo base en FP8/FP16.
- Prototipado de pipelines de texto con modelos MoE grandes: permite experimentar con un modelo de ~120B totales y ~12B activos en hardware de consumo de gama alta, siempre que se cumplan los requisitos de Blackwell.
- Benchmarking de motores de inferencia: sirve como caso de prueba para validar la rama `nemotronh` de Basalt y medir throughput y latencia en sm_120/sm_121.
- Integración en aplicaciones de generación de texto en entornos con restricciones de memoria: la cuantización NVFP4 reduce la huella frente a pesos de mayor precisión, facilitando el despliegue en una sola GPU.
- Base para fine-tuning ligero o adaptadores: al ser una variante de texto del modelo VL, puede emplearse como punto de partida para tareas de NLP sin necesidad de cargar la torre de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la suite de benchmarks, gráficas y parches reproducibles del motor se publicarán próximamente.

## Requisitos de hardware

- GPU Blackwell obligatoria (sm_120 / sm_121), por ejemplo RTX 5090; no funciona en arquitecturas anteriores según la model card.
- VRAM estimada: no disponible con precisión; un modelo de ~120B en NVFP4 (4 bits) requiere del orden de 60-70 GB solo para pesos, más overhead de activaciones y KV cache, lo que excede la VRAM de una RTX 5090 (32 GB) salvo que se use offloading o sharding; esta estimación es orientativa y no está confirmada por el autor.
- Motor de inferencia: Basalt, rama `nemotronh`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles; el paquete está ligado a Basalt y a Blackwell.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-Text-Basalt (este) | ~120B totales / ~12B activos | no disponible | openmdw-1.1 | Repositorio con 0 descargas, pesos en subida |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 (base) | ~120B / ~12B | no disponible | openmdw-1.1 | Modelo base de NVIDIA, multimodal con visión |
| Otras variantes de cuantización del mismo base | ~120B / ~12B | no disponible | openmdw-1.1 | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Paquete en estado de publicación parcial: la model card advierte explícitamente de que no debe descargarse hasta que se publique la tarjeta final y el `SHA256SUMS`.
- Sin visión: la torre RADIO no está incluida; no sirve para tareas multimodales.
- Requiere hardware Blackwell y el motor Basalt; no es portable a vLLM, llama.cpp u otros motores sin trabajo adicional.
- Licencia openmdw-1.1: es una licencia "other" con términos específicos; conviene revisar el enlace antes de uso comercial.
- Sin benchmarks ni datos de idiomas: no hay evidencia publicada de calidad, sesgos ni cobertura lingüística.
- Riesgo de alucinación: no evaluado en la información disponible.
- Repositorio sin tracción (0 descargas, 0 likes) y creado por un usuario individual, no por NVIDIA; la fiabilidad del empaquetado no está verificada.
- El SHA256 esperado se proporciona en la model card, pero no hay fichero `SHA256SUMS` publicado todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZedHez/Nemotron-3.5-Super-VL-120B-A12B-Text-Basalt
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
