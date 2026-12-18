# XeditMaster/VideoDereflection_S2R

## Resumen

VideoDereflection_S2R es un conjunto de pesos publicados por XeditMaster para la eliminación y generación de reflejos en vídeo mediante difusión. Forma parte del framework S2R ("From Synthesis to Removal"), que combina simulación física de reflejos, eliminación de reflejos basada en difusión y un benchmark específico (S2R-Bench). El modelo está construido sobre alibaba-pai/Wan2.1-Fun-1.3B-InP, un modelo de difusión vídeo a vídeo de 1,3 mil millones de parámetros, y se distribuye como pesos completos de un DiT (S2R-Synthesis) y dos adaptadores LoRA secuenciales (S2R-Removal, etapas I y II).

La relevancia del modelo radica en que aborda un problema poco tratado: los reflejos en vídeos grabados a través de cristales degradan la calidad visual y perjudican tareas posteriores de visión por computador. S2R-Removal se presenta como el primer modelo de eliminación de reflejos en vídeo basado en difusión, capaz de recuperar la capa de transmisión limpia en un único paso de denoising. El repositorio ocupa 3,9 GB y se distribuye con licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre Wan2.1-Fun-1.3B-InP; LoRA para la tarea de eliminación |
| Parametros totales | 1,3 mil millones (modelo base); parametros LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión vídeo a vídeo; longitud de vídeo configurable, por defecto 17 frames en el ejemplo de síntesis) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (pesos DiT completos y LoRA) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura DiT de Wan2.1-Fun-1.3B-InP, un modelo de difusión para generación y edición de vídeo. Para la tarea de síntesis de reflejos (S2R-Synthesis) se cargan pesos completos del transformer con `extra_in_channels=16`, incorporando condicionamiento de estructura mediante lineart y una aumentación física (PGA) que modela desenfoque por rugosidad del cristal, efecto fantasma por grosor, variación de reflectancia y cobertura parcial. Para la eliminación de reflejos (S2R-Removal) se emplea una estrategia de LoRA en dos etapas: la etapa I realiza adaptación latente consciente del reflejo con supervisión de intensidad derivada del residual, y la etapa II aplica un refinamiento geométrico de píxel en un solo paso. Ambas LoRA se fusionan secuencialmente con escala 1,0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que se trata de un modelo de difusión y no de un modelo de lenguaje.

## Capacidades

- Generación de reflejos realistas en vídeo a partir de condiciones de lineart y aumentación física (S2R-Synthesis).
- Eliminación de reflejos en vídeo (S2R-Removal), recuperando la capa de transmisión limpia en un único paso de denoising.
- Procesamiento vídeo a vídeo con condicionamiento estructural.
- Evaluación mediante el benchmark S2R-Bench, con conjuntos S2R-Ref (60 vídeos emparejados) y S2R-Real (50 vídeos en condiciones reales).
- Generalización a benchmarks de eliminación de reflejos en imagen única (Real, SIR² y Nature), según la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Restauración de vídeo grabado a través de cristales: el modelo elimina reflejos en escenas captadas tras ventanas, escaparates o parabrisas, recuperando la capa de transmisión limpia en un solo paso de denoising, lo que lo hace adecuado para pipelines de postproducción.
- Mejora previa a tareas de visión por computador: al eliminar reflejos que interfieren en detección de objetos, segmentación o seguimiento, el modelo sirve como preprocesado en sistemas de vigilancia o conducción autónoma.
- Generación de datos sintéticos de entrenamiento: S2R-Synthesis permite crear vídeos con reflejos realistas y controlados (desenfoque, ghosting, variación de reflectancia) para aumentar datasets de entrenamiento de modelos de restauración.
- Evaluación comparativa de métodos de eliminación de reflejos: S2R-Bench proporciona métricas cuantitativas (PSNR, SSIM, TC) y perceptuales para comparar algoritmos en vídeo.
- Restauración de vídeo en dispositivos con recursos limitados: con 1,3B parámetros y una inferencia de 87,09 ms por frame a 832×480, el modelo es viable en GPUs de gama media-alta para procesamiento casi en tiempo real.
- Aplicaciones de edición y mejora de contenido para plataformas de vídeo: eliminación automática de reflejos en material subido por usuarios antes de su publicación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre S2R-Bench (resolución 832×480, vídeo de 81 frames):

| Metodo | S2R-Ref PSNR ↑ | S2R-Ref SSIM ↑ | S2R-Ref TC ↑ | S2R-Real Removal ↑ | S2R-Real Preserv. ↑ | S2R-Real TC ↑ | Eficiencia (ms/frame ↓) |
|---|---|---|---|---|---|---|---|
| DSRNet (ICCV'23) | 23,78 | 0,857 | 0,9546 | 0,163 | 0,785 | 0,9790 | 329,23 |
| DSIT (NeurIPS'24) | 24,06 | 0,870 | 0,9585 | 0,297 | 0,853 | 0,9781 | 241,05 |
| RDNet (CVPR'25) | 24,71 | 0,870 | 0,9564 | 0,175 | 0,867 | 0,9797 | 145,13 |
| DAI (AAAI'26)* | — | — | — | 0,332 | 0,871 | 0,9777 | 217,27 |
| GenSIRR (CVPR'26) | 27,04 | 0,846 | 0,9648 | 0,654 | 0,831 | 0,9747 | 7214,94 |
| S2R-Removal (Ours) | 28,84 | 0,859 | 0,9740 | 0,787 | 0,980 | 0,9827 | 87,09 |

*DAI se excluye de S2R-Ref para evitar fuga de datos de DRR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 1,3B parámetros y el repositorio pesa 3,9 GB, lo que sugiere que la inferencia en precisión completa requiere al menos varios GB de VRAM, pero no se especifica una cifra concreta.
- GPU recomendadas: no disponible. Por el tamaño del modelo (1,3B) y la resolución de vídeo (832×480), es probable que funcione en GPUs consumer de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100), pero no se confirma en la documentación.
- Cabe en GPU consumer: no disponible de forma explícita.
- Opciones de despliegue: el modelo se usa mediante la librería diffusers y scripts propios del repositorio de GitHub (`predict_genReflection.py` y `predict_deReflection.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 87,09 ms por frame a 832×480 en un vídeo de 81 frames, según la tabla de benchmarks (medido en hardware no especificado). El modelo de un paso es aproximadamente 1,67 veces más rápido que el siguiente mejor método.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (S2R-Ref PSNR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S2R-Removal (este modelo) | 1,3B (base) + LoRA | Vídeo a vídeo, 832×480 | 28,84 | CC BY 4.0 | Hugging Face (XeditMaster) |
| GenSIRR (CVPR'26) | No disponible | Vídeo | 27,04 | No disponible | No disponible |
| RDNet (CVPR'25) | No disponible | Vídeo | 24,71 | No disponible | No disponible |
| DSIT (NeurIPS'24) | No disponible | Vídeo | 24,06 | No disponible | No disponible |
| DSRNet (ICCV'23) | No disponible | Vídeo | 23,78 | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo de restauración de vídeo, su comportamiento puede degradarse en escenas con reflejos extremos o condiciones de iluminación no representadas en el entrenamiento.
- Riesgo de alucinación: como modelo generativo de difusión, puede introducir artefactos o contenido no presente en la escena original al reconstruir la capa de transmisión.
- Limitaciones de contexto o idioma: no aplica el concepto de contexto lingüístico; la longitud de vídeo está limitada por la configuración (por defecto 17 frames en el ejemplo de síntesis) y la resolución de entrenamiento (832×480).
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el modelo base Wan2.1-Fun-1.3B-InP tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo recién publicado y sin validación comunitaria extensa. La inferencia requiere clonar el repositorio de GitHub y seguir un setup específico; no se ofrece integración directa con pipelines estándar de diffusers más allá de la carga de pesos. Los tiempos de inferencia publicados no especifican el hardware utilizado.

## Enlaces

- Hugging Face: https://huggingface.co/XeditMaster/VideoDereflection_S2R
- Repositorio GitHub: https://github.com/XeditMaster/VideoDereflection_S2R
- Paper (arXiv): https://arxiv.org/abs/2608.11562
- Project page: https://codingwzp.github.io/VideoDereflection_S2R/
- Dataset S2R-Bench: https://huggingface.co/datasets/XeditMaster/S2R-Bench
- Modelo base: https://huggingface.co/alibaba-pai/Wan2.1-Fun-1.3B-InP
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
