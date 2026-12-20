# Xylolabs/theta-3b-Tenstorrent-Tensix

## Resumen

Theta-3B-Tenstorrent-Tensix es una exportación cuantizada del modelo base weightspacelabs/theta-3b, un transformer autoencoder de 3.000 millones de parámetros que opera en el espacio de pesos: codifica los pesos de una red neuronal en un espacio latente compacto y diferenciable, y los decodifica de vuelta a redes funcionales. El modelo original fue entrenado por Weight Space Labs sobre 50.000 modelos open-weight curados de un conjunto de más de 3,2 millones de modelos de Hugging Face.

Esta variante, publicada por Xylolabs, no entrena el modelo: empaqueta en tiles los 112 matrices lineales del transformer (encoder y decoder) en formatos bfloat8_b y bfloat4_b nativos de los aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). Las capas AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE de preprocessing quedan sin cuantizar. El repositorio ocupa 7,7 GB e incluye dos carpetas: bfp8-packed (3,75 GB) y bfp4-packed (2,17 GB).

Su relevancia radica en dos frentes: por un lado, demuestra una ruta de despliegue de modelos de espacio de pesos en hardware Tenstorrent con precisión de pesos muy alta (PCC mínimo de 0,999933 en bfp8); por otro, el modelo base Theta-3B es una referencia abierta para tareas de reconstrucción, comparación y optimización de pesos de redes neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoencoder de espacio de pesos (encoder y decoder con 112 matrices lineales) |
| Parametros totales | 3B (modelo base); parametros activos no aplica (no es MoE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8-packed, 3,75 GB) y bfloat4_b (bfp4-packed, 2,17 GB), empaquetado en tiles Tensix |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetado en tiles Tensix (requiere tensix-bfp-gptq para verificar y desempaquetar) |
| Modelo base | weightspacelabs/theta-3b (revision 9b4d99992ce2) |
| Tamano del repositorio | 7,7 GB |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El modelo base Theta-3B es un transformer de 3.000 millones de parámetros entrenado como autoencoder sobre pesos de redes neuronales: recibe los tensores de pesos de un modelo y los comprime en un latente de baja dimensión, que después se decodifica para reconstruir una red funcional. El entrenamiento se realizó sobre 50.000 modelos open-weight seleccionados de más de 3,2 millones de modelos de Hugging Face. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO, dado que la tarea es de reconstrucción de pesos y no de generación de texto.

La innovación técnica de esta exportación concreta es la cuantización en formato bfloat8_b y bfloat4_b con empaquetado en tiles Tensix, aplicada a las 112 matrices lineales del encoder y del decoder. El proceso se llama "weight-space learning" en las etiquetas del repositorio y se apoya en la herramienta tensix-bfp-gptq. La paridad de pesos medida en CPU (PyTorch 2.15.0) frente al checkpoint original es: en bfp8-packed, PCC mínimo de 0,999933, PCC medio de 0,999970 y error relativo L2 medio de 0,00763; en bfp4-packed, PCC mínimo de 0,988268, PCC medio de 0,993310 y error relativo L2 medio de 0,11491. Las capas AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE (preprocessing/lape.safetensors) permanecen sin cuantizar.

## Capacidades

- Codificación y decodificación de pesos de redes neuronales en un espacio latente diferenciable.
- Reconstrucción de redes neuronales funcionales a partir de latentes (top-1 medio de 55,0% en 6 redes; 65,3% tras 10 pasos de refinamiento).
- Optimización de pesos en el espacio latente: 1,46× menos pasos que Adam para alcanzar la misma precisión de test en una CNN de CIFAR-10, un ViT pequeño y un MLP de Higgs.
- Comparación y agrupación de modelos relacionados en el espacio latente.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni agentes, ni capacidades multilingües en el sentido habitual.
- Exportación cuantizada a formatos nativos de Tenstorrent Tensix (bfloat8_b y bfloat4_b) para despliegue en Wormhole y Blackhole.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reconstrucción de modelos en hardware Tenstorrent: cargar bfp8-packed en un acelerador Wormhole o Blackhole para decodificar latentes de pesos y obtener redes funcionales con pérdida mínima de precisión (PCC de pesos de 0,999933), útil en pipelines de compresión de modelos dentro de infraestructura Tenstorrent.
- Optimización de pesos en el espacio latente: usar el encoder para proyectar los pesos de una CNN o ViT a latente, aplicar pasos de refinamiento y decodificar, consiguiendo convergencia en 1,46× menos pasos que Adam, lo que acelera experimentos de ajuste fino de bajo presupuesto.
- Búsqueda y agrupación de modelos: codificar los pesos de un conjunto de checkpoints para comparar su similitud en el espacio latente y detectar familias de modelos derivados o duplicados en catálogos grandes.
- Compresión de checkpoints para despliegue en edge: exportar un modelo a bfp4-packed (2,17 GB) para reducir la huella de memoria en un 42% respecto a bfp8 y un 71% respecto a los pesos originales, con un PCC medio de 0,993310, aceptable en entornos con restricciones de memoria.
- Investigación en meta-learning de pesos: emplear el autoencoder como componente de un pipeline que aprende a generar o reparar pesos de redes pequeñas, evaluando la calidad de las redes decodificadas con benchmarks como CIFAR-10 o ImageNet.
- Integración en flujos de verificación de cuantización: usar tensix_bfp.packed verify y unpack para auditar la fidelidad de la exportación frente al checkpoint original antes de desplegar en producción, con informes por subsistema en BENCHMARKS.md y quant_report.json.

## Benchmarks y rendimiento

Resultados del modelo base Theta-3B publicados por Weight Space Labs (reconstrucción y refinamiento en latente):

| Red | Original | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | 86,3% | 79,0 → 80,6% | 82,0 → 82,7% | 83,0 → 84,4% |
| ResNet-18, CIFAR-100 (no vista) | 69,6% | 59,1 → 63,2% | 58,2 → 65,9% | 60,3 → 65,4% |
| ViT-S, CIFAR-10 (no vista) | 85,1% | 39,2 → 60,9% | 64,1 → 74,7% | 73,3 → 81,8% |
| ResNet-18, ImageNet | 69,7% | 34,0 → 42,6% | 45,8 → 54,1% | 52,3 → 62,4% |
| ResNet-50, ImageNet | 76,3% | 16,2 → 19,9% | 35,8 → 52,7% | 60,4 → 67,4% |
| ViT-S, ImageNet | 79,4% | 0,1 → 0,1% | 0,3 → 0,6% | 0,8 → 30,6% |
| Media | 77,7% | 37,9 → 44,6% | 47,7 → 55,1% | 55,0 → 65,3% |
| GPT-2 (6 capas × 128), LM1B: pérdida next-token ↓ | 4,75 | 7,69 → 6,28 | 7,55 → 6,21 | 6,49 → 5,75 |

Aceleración en optimización latente frente a Adam (media geométrica sobre CNN de CIFAR-10, ViT pequeño y MLP de Higgs): Theta-200M 1,33×, Theta-1B 1,23×, Theta-3B 1,46×.

Paridad de la cuantización de esta exportación frente al checkpoint original (medida en CPU, PyTorch 2.15.0, sobre las 112 matrices):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 3,75 GB | 112 | 0,999933 | 0,999970 | 0,00763 |
| bfp4-packed | 2,17 GB | 112 | 0,988268 | 0,993310 | 0,11491 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el empaquetado está pensado para memoria on-chip de Tensix, no para GPU convencional.
- GPU recomendadas: no aplica; el formato de pesos está empaquetado en tiles Tensix y requiere desempaquetado previo con tensix-bfp-gptq para su uso en PyTorch/GPU.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole (tensores Tensix).
- Cabe en GPU consumer: no directamente en el formato empaquetado; tras desempaquetar, el modelo base de 3B en bfp8 (3,75 GB) podría caber en GPUs con al menos 8 GB de VRAM, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: Tenstorrent Tensix (nativo), tensix-bfp-gptq para verificar y desempaquetar, y PyTorch tras el desempaquetado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Theta-3B (weightspacelabs) | 3B | no disponible | Autoencoder de pesos | MIT | Hugging Face |
| Theta-1B (weightspacelabs) | 1B | no disponible | Autoencoder de pesos | MIT | Hugging Face |
| Theta-200M (weightspacelabs) | 200M | no disponible | Autoencoder de pesos | MIT | Hugging Face |
| theta-3b-Tenstorrent-Tensix (esta ficha) | 3B | no disponible | Autoencoder de pesos cuantizado para Tensix | MIT | Hugging Face |

Theta-3B supera a Theta-1B y Theta-200M en reconstrucción (55,0% frente a 47,7% y 37,9%) y en aceleración de optimización latente (1,46× frente a 1,23× y 1,33×). No se conocen otros modelos comparables de espacio de pesos en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales; su uso está restringido a tareas sobre pesos de redes neuronales.
- El formato empaquetado en tiles Tensix no es directamente cargable en PyTorch ni en GPUs convencionales; requiere desempaquetado previo con tensix-bfp-gptq.
- La cuantización bfp4 introduce un error relativo L2 medio de 0,11491 y un PCC mínimo de 0,988268, mayor que en bfp8 (0,00763 y 0,999933); en aplicaciones sensibles a la fidelidad de pesos conviene usar bfp8.
- La reconstrucción de redes tiene pérdida notable frente al original: la media de top-1 tras reconstrucción es 55,0% frente a 77,7% del original, y en ViT-S sobre ImageNet la reconstrucción directa es solo del 0,8% (30,6% tras 10 pasos de refinamiento).
- Las capas AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE no están cuantizadas, por lo que el despliegue debe incluir preprocessing/lape.safetensors junto con los pesos empaquetados.
- Licencia MIT, que permite uso comercial, pero el proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación, al no ser un modelo generativo de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/theta-3b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-3b
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Theta: https://weightspacelabs.ai/theta/
- Paper de Theta (arXiv): https://arxiv.org/abs/2612.25075
- Código de Theta: https://github.com/weightspacelabs/theta
- Quickstart (notebook): https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Otros arXiv referenciados en las etiquetas: https://arxiv.org/abs/2406.09997, https://arxiv.org/abs/2603.23408, https://arxiv.org/abs/2510.02096, https://arxiv.org/abs/2607.03551, https://arxiv.org/abs/2409.04434, https://arxiv.org/abs/2303.04143, https://arxiv.org/abs/2603.10090
