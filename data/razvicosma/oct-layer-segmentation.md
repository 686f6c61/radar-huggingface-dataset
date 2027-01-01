# razvicosma/OCT-Layer-Segmentation

## Resumen
`razvicosma/OCT-Layer-Segmentation` es un modelo de segmentación semántica de imágenes de tomografía de coherencia óptica (OCT) retiniana desarrollado por Răzvan Claudiu Cosma y colaboradores, descrito en su trabajo presentado en IEEE ICASC 2026. El modelo etiqueta cada corte OCT en seis clases: ILM/RNFL, GCL+IPL, INL/OPL, ONL/IS-OS, RPE y coroides/fondo. Resuelve el problema de delimitar automáticamente las capas retinianas, tarea crítica para la detección y seguimiento de drusas y patologías maculares.

Técnicamente, utiliza el backbone `facebook/dinov3-vits16-pretrain-lvd1689m` (ViT-S/16 de DINOv3) combinado con un decodificador convolucional, entrenado sobre el conjunto OCT5k. En el conjunto de test, alcanza un Dice medio de 0,944 y un error medio de frontera de 1,27 píxeles, frente a 0,935 y 6,75 píxeles respectivamente de una U-Net de referencia. La capa RPE, la más fina, obtiene un Dice de 0,838.

Es relevante por su combinación de precisión en fronteras y disponibilidad como modelo abierto (bajo licencia DINOv3) integrado en un pipeline de reconstrucción 3D y seguimiento de evolución de drusas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 (DINOv3) como backbone + decodificador convolucional |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de segmentación de imagen) |
| Licencia | DINOv3 License (pesos); código Apache-2.0 |
| Formato de pesos | archivo `.pth` (PyTorch) |

## Arquitectura y entrenamiento
El modelo se construye sobre el ViT-S/16 de DINOv3 (`facebook/dinov3-vits16-pretrain-lvd1689m`), un transformer de visión preentrenado con auto-supervisión por DINOv3, al que se le añade un decodificador convolucional para la predicción densa de seis clases de capas retinianas. No se trata de un MoE ni de una arquitectura híbrida SSM; es un ViT con cabeza de segmentación.

Los detalles de entrenamiento (número de épocas, tokens de imagen, aumentos de datos, composición exacta del dataset OCT5k y si hubo ajuste fino con RLHF/DPO, algo improbable en segmentación) no se especifican en la model card. El trabajo evalúa el modelo frente a una U-Net de referencia en el conjunto de test de OCT5k.

## Capacidades
- Segmentación semántica densa de cortes OCT retinianos en seis clases (ILM/RNFL, GCL+IPL, INL/OPL, ONL/IS-OS, RPE y coroides/fondo).
- Localización precisa de fronteras entre capas (error medio de frontera de 1,27 píxeles).
- Manejo de capas finas complejas, como la RPE (Dice de 0,838).
- Integración en un pipeline de reconstrucción volumétrica 3D y seguimiento de evolución de drusas (modelo complementario `OCT-Volume-Reconstruction`).
- Procesamiento de imágenes médicas en formato de corte 2D (inferencia por slice).
- No dispone de tool calling, agentes, capacidades multilingües ni modos de razonamiento; su función es exclusivamente de visión por computador.

## Casos de uso
- **Segmentación automática de capas retinianas en flujos clínicos de investigación**: dada una pila de cortes OCT, el modelo etiqueta las seis capas por slice para cuantificar espesores de cada capa, reduciendo la revisión manual en estudios de retina.
- **Cuantificación del grosor de la RPE y detección de drusas**: al segmentar la RPE (Dice 0,838) y las capas adyacentes, se pueden medir elevaciones de la RPE y detectar drusas de forma sistemática.
- **Reconstrucción 3D de volúmenes OCT**: enlazado con el modelo `OCT-Volume-Reconstruction`, las máscaras generadas sirven para reconstruir volúmenes 3D a partir de cortes escasos, tal como describe el paper "Sparse Is All You Need".
- **Seguimiento longitudinal de evolución de drusas**: usando el repositorio `OCT-3D-Drusen-Evolution-Tracking`, se pueden comparar volúmenes segmentados de distintos momentos temporales para medir cambios en el área o volumen de drusas.
- **Generación de datasets etiquetados para entrenamiento de otros modelos**: las máscaras predichas pueden servir como pseudoetiquetas para aumentar datos de entrenamiento en proyectos de segmentación retiniana.
- **Evaluación comparativa de arquitecturas**: reproducible como baseline frente a U-Net u otros modelos, ya que la model card publica métricas Dice, IoU y error de frontera en OCT5k.
- **Prototipado en investigación oftalmológica**: para pruebas de concepto en entornos académicos donde se necesita una segmentación precisa sin anotación manual.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el conjunto de test de OCT5k:

| Metrica | U-Net | Este modelo |
|---|---|---|
| Mean Dice | 0,935 | **0,944** |
| Mean IoU | 0,883 | **0,898** |
| Error medio de frontera (menor es mejor) | 6,75 px | **1,27 px** |

La model card indica además que la capa RPE es la más difícil, con un Dice de 0,838. No se han publicado resultados adicionales de benchmarks (por ejemplo, por clase detallada o en otros conjuntos) en la información disponible.

## Requisitos de hardware
- **VRAM estimada para inferencia**: no disponible de forma explícita. El repositorio ocupa 0,1 GB, lo que sugiere pesos ligeros; por el backbone ViT-S/16 y un decodificador convolucional, la inferencia por slice es viable en GPUs de consumo (orientativamente, menos de 4 GB en FP32; dato estimado, no publicado).
- **GPU recomendadas**: no especificadas. Cualquier GPU con soporte PyTorch (RTX 3060 o superior, A100, H100) debería ejecutar la inferencia sin problemas, aunque no hay confirmación oficial.
- **Compatibilidad con GPU de consumo**: previsiblemente sí, dada la naturaleza ViT-S/16; no confirmado por el autor.
- **Opciones de despliegue**: inferencia en Python/PyTorch cargando `oct_layer_segmentation.pth` en la carpeta `weights/` del repositorio de código. No se mencionan exportaciones a ONNX, TensorRT, vLLM o llama.cpp (no aplicables a este tipo de modelo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Metrica en OCT5k (Dice) | Error de frontera | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `razvicosma/OCT-Layer-Segmentation` | ViT-S/16 + decodificador conv | 0,944 | 1,27 px | DINOv3 License (pesos), Apache-2.0 (código) | Hugging Face + GitHub |
| U-Net de referencia | CNN U-Net | 0,935 | 6,75 px | no disponible | no disponible en la información |
| Otros modelos de segmentación OCT | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de la comparación frente a la U-Net incluida en la model card; no hay datos de otros modelos de segmentación retiniana en la información proporcionada.

## Limitaciones y advertencias
- **No es un dispositivo médico**: la model card indica explícitamente "Research code, not a medical device"; no debe usarse en decisiones clínicas sin validación regulatoria.
- **Licencia restrictiva en pesos**: los pesos están bajo la DINOv3 License, no Apache-2.0; el uso comercial puede estar sujeto a condiciones específicas que deben revisarse en `LICENSE.md`.
- **Rendimiento inferior en la capa RPE**: con Dice 0,838, es la clase más problemática y puede requerir atención adicional en aplicaciones donde la RPE sea crítica.
- **Riesgo de alucinación o predicciones erróneas**: como todo modelo de segmentación, puede generar fronteras incorrectas en imágenes con artefactos, baja calidad o patologías no representadas en OCT5k.
- **Datos de entrenamiento limitados a OCT5k**: no se documenta la composición demográfica ni la variabilidad de dispositivos del dataset, por lo que la generalización a otros escáneres o poblaciones no está garantizada.
- **Sin información de sesgos**: no se publican análisis de sesgo por etnia, edad o sexo.
- **Resolución y preprocesado**: no se especifica la resolución de entrada ni el preprocesado necesario; el usuario debe consultar el repositorio de código para reproducir resultados.
- **Idiomas y contexto**: no aplica como modelo de texto; no soporta prompts ni contexto lingüístico.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/razvicosma/OCT-Layer-Segmentation
- Código: https://github.com/razvicosma/OCT-3D-Drusen-Evolution-Tracking
- Demo: https://huggingface.co/spaces/razvicosma/OCT-3D
- Modelo de reconstrucción: https://huggingface.co/razvicosma/OCT-Volume-Reconstruction
- Sitio web del autor: https://razvicosma.github.io/
- Todos los proyectos del autor: https://huggingface.co/spaces/razvicosma/about
- Paper: https://doi.org/10.1109/ICASC71360.2026.11815716
- Resumen del paper: https://razvicosma.github.io/research/sparse-is-all-you-need/
