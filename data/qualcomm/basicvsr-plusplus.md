# qualcomm/BasicVSR-PlusPlus

## Resumen

BasicVSR-PlusPlus es un modelo de superresolución de vídeo que escala fotogramas de baja resolución en un factor 4x. Desarrollado originalmente en el artículo CVPR 2022 (arXiv:2104.13371) por Kelvin C.K. Chan y colaboradores, esta versión del repositorio `qualcomm/BasicVSR-PlusPlus` ha sido exportada y optimizada por Qualcomm para su despliegue en dispositivos con aceleración NPU (Snapdragon, Dragonwing y QCS).

El modelo emplea propagación temporal bidireccional, alineamiento deformable de segundo orden y estimación de flujo óptico mediante SPyNet. Qualcomm distribuye los pesos en varios formatos pre-exportados (ONNX float, ONNX w8a8, QNN_DLC float y QNN_DLC w8a8) con cuantización de 8 bits para reducir el tamaño y acelerar la inferencia en NPU. La entrada configurada por defecto es de 64x64 píxeles con 2 fotogramas, y el modelo completo está dividido en siete subgrafos (feat_extract, flownet, cuatro propagadores y reconstrucción) con un total aproximado de 9,8 millones de parámetros.

Su relevancia radica en que permite aplicar superresolución de vídeo en tiempo real en dispositivos móviles y de borde, un escenario donde los modelos de vídeo de gran tamaño resultan inviables por latencia y consumo energético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de superresolución de vídeo con propagación temporal bidireccional, alineamiento deformable de segundo orden y SPyNet para flujo óptico |
| Parametros totales | ~9,8 M (feat_extract 371K + flownet 1,52M + prop_backward_1 1,71M + prop_backward_2 1,78M + prop_forward_1 1,74M + prop_forward_2 1,82M + reconstruction 888K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo; entrada de 2 fotogramas a 64x64) |
| Tipos de cuantizacion | float y w8a8 (8 bits de peso y activación) |
| Idiomas soportados | No disponible (modelo de imagen/vídeo, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (float y w8a8), QNN_DLC (float y w8a8) |

## Arquitectura y entrenamiento

BasicVSR++ es una red de superresolución de vídeo basada en propagación bidireccional de características. Cada rama (forward y backward) aplica dos etapas de propagación con alineamiento deformable de segundo orden, lo que permite corregir el movimiento entre fotogramas antes de agregar la información temporal. La estimación de flujo óptico se realiza con SPyNet, una red ligera preentrenada. La reconstrucción final combina las características propagadas para generar el fotograma de salida a 4x de resolución.

El checkpoint incluido en el repositorio es `basicvsr_plusplus_reds4.pth`, entrenado sobre el conjunto de datos REDS4 (vídeo de alta resolución). No se detalla en la información disponible el número exacto de tokens o fotogramas de entrenamiento, la composición completa del dataset ni si se aplicó RLHF/DPO (no aplica a un modelo de visión). La innovación técnica destacable es el alineamiento deformable de segundo orden, que mejora la precisión del flujo óptico respecto a métodos de primer orden, y la exportación a NPU de Qualcomm con cuantización w8a8 para inferencia en tiempo real.

## Capacidades

- Superresolución de vídeo 4x: escala fotogramas de baja resolución (64x64 por defecto) a 256x256.
- Procesamiento temporal: utiliza 2 fotogramas de entrada con propagación bidireccional para aprovechar la coherencia temporal.
- Estimación de flujo óptico integrada mediante SPyNet.
- Inferencia en tiempo real en NPU de Qualcomm (latencias sub-milisegundo por subgrafo en chipsets Snapdragon y Dragonwing).
- Despliegue en dispositivos móviles y de borde mediante ONNX Runtime y QNN_DLC.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de pensamiento (thinking mode), visión de alto nivel ni audio.

## Casos de uso

- Mejora de vídeo en móvil: el modelo puede upscalear vídeo grabado a baja resolución en tiempo real en el dispositivo, aprovechando la NPU de Snapdragon para mantener la latencia por debajo de unos pocos milisegundos por subgrafo.
- Videollamadas y streaming en redes de baja capacidad: al recibir vídeo comprimido a baja resolución, el modelo reconstruye detalle 4x en el extremo receptor sin depender de la nube.
- Restauración de grabaciones de cámaras de vigilancia: vídeos de baja resolución pueden mejorarse fotograma a fotograma con coherencia temporal, útil para identificar matrículas o rostros en material archivado.
- Preprocesado para pipelines de visión por computador: aumentar la resolución de vídeo de entrada antes de pasarlo a detectores o modelos de reconocimiento que rinden mejor con mayor detalle.
- Aplicaciones de realidad aumentada y edición en dispositivo: superresolución de texturas o vídeo de fondo en tiempo real en gafas o móviles con NPU Qualcomm.
- Prototipado en borde con Qualcomm AI Hub: usar los assets ONNX/QNN_DLC pre-exportados para evaluar el modelo en chipsets concretos (Snapdragon 8 Elite, X Elite, Dragonwing IQ-8275) sin necesidad de reentrenar.

## Benchmarks y rendimiento

La información disponible incluye métricas de latencia y memoria por subgrafo en distintos chipsets, pero no resultados de benchmarks de calidad de imagen (PSNR, SSIM) ni comparativas con otros modelos. Se muestran algunos datos de inferencia del subgrafo `feat_extract`:

| Subgrafo | Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| feat_extract | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,241 | 0-26 | NPU |
| feat_extract | ONNX | float | Snapdragon X Elite | 0,415 | 2-2 | NPU |
| feat_extract | ONNX | float | Snapdragon 8 Gen 1 | 0,688 | 1-45 | NPU |
| feat_extract | ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,109 | 0-26 | NPU |
| feat_extract | ONNX | w8a8 | Snapdragon X Elite | 0,166 | 1-1 | NPU |

No se han publicado resultados de benchmarks de calidad (PSNR/SSIM) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en float ocupa aproximadamente 37,8 MB de pesos (suma de subgrafos); en w8a8 alrededor de 12,8 MB. La memoria de activaciones depende de la resolución de entrada y del número de fotogramas.
- GPU recomendadas: no aplica para el despliegue objetivo (NPU Qualcomm). Para ejecución en GPU convencional se puede usar el checkpoint PyTorch original en cualquier GPU con suficiente memoria (por ejemplo, RTX 3060 o superior), aunque no se proporcionan métricas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 1-2 GB de VRAM para la configuración 64x64 y 2 fotogramas.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm AI Hub Workbench / QAIRT 2.51, QNN_DLC en dispositivos Qualcomm; también es posible ejecutar el modelo PyTorch original.
- Latencia y throughput estimados: las latencias por subgrafo en NPU Qualcomm van de 0,1 a 0,9 ms para `feat_extract` según chipset y precisión; el resto de subgrafos no se detalla completamente en la información disponible. No se proporciona throughput global.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas con otros modelos de superresolución de vídeo en la información proporcionada. Como alternativas de la misma categoría podrían considerarse BasicVSR (versión sin "++"), EDVR o Real-ESRGAN para vídeo, pero no se han encontrado métricas comparativas en la búsqueda web realizada.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BasicVSR-PlusPlus (Qualcomm) | ~9,8 M | 2 fotogramas 64x64 | Apache-2.0 | Hugging Face, Qualcomm AI Hub |
| BasicVSR | No disponible | No disponible | No disponible | Repositorio original |
| EDVR | No disponible | No disponible | No disponible | Repositorio original |
| Real-ESRGAN (vídeo) | No disponible | No disponible | No disponible | Repositorio original |

## Limitaciones y advertencias

- Modelo de visión: no procesa texto ni lenguaje; no tiene capacidades de razonamiento, tool calling ni agentes.
- Entrada fija por defecto de 64x64 con 2 fotogramas; para otras resoluciones o número de fotogramas es necesario reexportar con configuraciones personalizadas.
- La cuantización w8a8 puede introducir pérdida de calidad de imagen respecto a float; no se proporcionan métricas de PSNR/SSIM para cuantificar el impacto.
- Entrenado sobre REDS4; el rendimiento puede degradarse en dominios de vídeo muy distintos (baja luz, movimiento rápido, contenido sintético).
- Riesgo de artefactos y alucinación visual en texturas finas o regiones ocluidas, típico de modelos de superresolución.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos de los assets pre-exportados y del modelo original.
- Dependencia de QAIRT 2.51 y ONNX Runtime 1.30.0 para los assets pre-exportados; versiones distintas pueden requerir reexportación.
- No se proporcionan datos sobre sesgos demográficos ni sobre el impacto de la cuantización en rostros o matrículas.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/BasicVSR-PlusPlus
- Qualcomm AI Hub: https://aihub.qualcomm.com/models/basicvsr_pp
- Repositorio GitHub de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/basicvsr_pp
- Implementación original de BasicVSR++: https://github.com/ckkelvinchan/BasicVSR_PlusPlus
- Artículo arXiv: https://arxiv.org/abs/2104.13371
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
