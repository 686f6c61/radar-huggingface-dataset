# zxAi/GAPromptPlus

## Resumen

GAPrompt++ es un método de prompting geométrico multi-granular para modelos de visión 3D basados en nubes de puntos, publicado en IEEE TPAMI en 2026 por autores del PKU-OV3-LAB (Zixiang Ai, Zhenyu Cui, Yufei Guo, Wenwen Qiang, Lei Chen, Jiwen Lu y Jiahuan Zhou). El repositorio de Hugging Face `zxAi/GAPromptPlus` documenta la implementación y el estado de publicación, pero **no aloja ningún binario de modelo**.

El problema que resuelve es que un prompt de nube de puntos compartido no puede seleccionar una región saliente distinta para cada objeto. La extensión introduce un Keypoint Prompter, desplazamientos multi-granulares y propagación, evaluados sobre objetos reconstruidos con Gaussian splatting (GSModel60) y multi-view stereo (uCO3D80). Es relevante ahora porque el prompting visual en 3D está ganando tracción como alternativa al ajuste fino completo de backbones como PointGPT-L, ReCon y Point-FEMAE.

Se trata de un método de investigación, no de un modelo generativo de texto: las etiquetas de la model card son `point-cloud`, `point-cloud-classification`, `point-cloud-segmentation` y `gaussian-splatting`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (método de prompting sobre backbones de nube de puntos; backbones upstream PointGPT-L, ReCon y Point-FEMAE) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en |
| Licencia | No disponible |
| Formato de pesos | No disponible (no se aloja ningún binario en el repositorio) |

## Arquitectura y entrenamiento

GAPrompt++ es una extensión de revista de GAPrompt. Su innovación principal es el Keypoint Prompter, que selecciona regiones salientes específicas por objeto en lugar de aplicar un prompt compartido, combinado con desplazamientos multi-granulares y propagación de representaciones. El método se evalúa sobre dos conjuntos de datos públicos: GSModel60, con objetos reconstruidos mediante Gaussian splatting, y uCO3D80, con reconstrucción multi-view stereo.

La model card indica explícitamente que los pesos downstream de GAPrompt++ no están enlazados en el inventario oficial de pesos del repositorio de GitHub; los pesos upstream de PointGPT-L, ReCon y Point-FEMAE se listan por separado. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Clasificación de nubes de puntos (point-cloud classification).
- Segmentación de nubes de puntos (point-cloud segmentation).
- Prompting geométrico multi-granular con selección de región saliente por objeto mediante Keypoint Prompter.
- Evaluación sobre objetos reconstruidos con Gaussian splatting (GSModel60) y multi-view stereo (uCO3D80).
- Integración con backbones 3D como PointGPT-L, ReCon y Point-FEMAE.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni visión en el sentido de VLM.

## Casos de uso

- Clasificación de objetos 3D reconstruidos: aplicar el prompt multi-granular sobre backbones como PointGPT-L para clasificar objetos de GSModel60 y uCO3D80, aprovechando la selección por objeto del Keypoint Prompter.
- Segmentación de nubes de puntos en pipelines de percepción 3D: usar las representaciones propagadas para separar partes de objetos reconstruidos con Gaussian splatting.
- Investigación en prompting visual 3D: reproducir los experimentos de las Tablas II, III y IX del paper para comparar protocolos de votación y backbones.
- Reconstrucción y análisis de escenas con multi-view stereo: emplear uCO3D80 como banco de evaluación para validar representaciones sobre objetos reconstruidos por MVS.
- Benchmarking de backbones 3D: usar el método como capa de prompting para comparar PointGPT-L, ReCon y Point-FEMAE bajo un protocolo controlado.
- Desarrollo de sistemas de reconocimiento de objetos en entornos reales reconstruidos: integrar el prompt en un pipeline de captura 3D (Gaussian splatting) para clasificación y segmentación downstream.

## Benchmarks y rendimiento

Resultados de precisión global (%) bajo el protocolo de resumen reportado (Tabla II del paper):

| Metodo | Voting | PB_T50_RS | GSModel60 | uCO3D80 |
|---|---|---|---|---|
| GAPrompt | no | 94.31 | 91.2 | 75.3 |
| GAPrompt++ | no | 95.07 | 91.61 | 76.47 |
| GAPrompt++ | yes | 95.14 | 92.55 | 78.06 |

La model card advierte que la precisión por objeto, el mIoU de segmentación y las métricas de detección no son intercambiables, y que la fuente de datos, el backbone y el voting afectan materialmente a las comparaciones. La Tabla III desglosa por backbones y la Tabla IX es una comparación de arquitectura controlada separada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni tamaño del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el repositorio usa PyTorch y el código está en GitHub (PKU-OV3-LAB/GAPromptPlus).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PB_T50_RS | GSModel60 | uCO3D80 | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|---|
| GAPrompt | No disponible | No disponible | 94.31 | 91.2 | 75.3 | No disponible | No disponible |
| GAPrompt++ (sin voting) | No disponible | No disponible | 95.07 | 91.61 | 76.47 | No disponible | No disponible |
| GAPrompt++ (con voting) | No disponible | No disponible | 95.14 | 92.55 | 78.06 | No disponible | No disponible |

No se dispone de comparativas con otros métodos de prompting 3D en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no aloja ningún binario de modelo; los pesos downstream de GAPrompt++ no están enlazados en el inventario oficial.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- No se publican datos de sesgos, alucinación ni limitaciones de contexto porque no es un modelo de lenguaje.
- Los resultados dependen del backbone (PointGPT-L, ReCon, Point-FEMAE), de la fuente de datos y del protocolo de voting; las métricas no son directamente comparables entre tareas.
- Es un método de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- El idioma declarado es únicamente inglés.

## Enlaces

- Hugging Face: https://huggingface.co/zxAi/GAPromptPlus
- Paper IEEE TPAMI: https://doi.org/10.1109/TPAMI.2026.3729984
- arXiv: https://arxiv.org/abs/2609.19716
- Proyecto: https://pku-ov3-lab.github.io/GAPromptPlus/
- Código: https://github.com/PKU-OV3-LAB/GAPromptPlus
- Inventario de pesos: https://github.com/PKU-OV3-LAB/GAPromptPlus/blob/main/docs/PRETRAINED_MODELS.md
- Quick start: https://github.com/PKU-OV3-LAB/GAPromptPlus#quick-start
- Resultados: https://github.com/PKU-OV3-LAB/GAPromptPlus/blob/main/docs/data/results.json
- Dataset GSModel60: https://huggingface.co/datasets/zxAi/GSModel60
- Dataset uCO3D80: https://huggingface.co/datasets/zxAi/uCO3D80
