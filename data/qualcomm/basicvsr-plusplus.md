# qualcomm/BasicVSR-PlusPlus

## Resumen

BasicVSR-PlusPlus es un modelo de superresolución de vídeo que escala fotogramas de baja resolución 4x, publicado por Qualcomm en su catálogo Qualcomm AI Hub Models. Se basa en la implementación de referencia del paper CVPR 2022 (arXiv:2104.13371) y emplea propagación temporal bidireccional, alineación deformable de segundo orden y estimación de flujo óptico mediante SPyNet. La versión distribuida en este repositorio contiene artefactos ya exportados y optimizados para dispositivos con chipset Qualcomm (Snapdragon y Dragonwing).

El modelo está orientado a inferencia sobre NPU en dispositivos móviles y de borde, con un pipeline de imagen a imagen (image-to-image) que toma pares de fotogramas de 64x64 como entrada y produce la versión superresuelta. La exportación se realiza mediante Qualcomm AI Hub Workbench y ofrece variantes en float y en cuantización w8a8 para runtime ONNX y QNN_DLC.

Es relevante para desarrolladores que necesitan integrar mejora de vídeo en tiempo real en Android u otros entornos embebidos con NPU Qualcomm, ya que la librería de la que procede permite reexportar el modelo con pesos personalizados, formas de entrada propias y configuraciones de dispositivo. La licencia Apache 2.0 facilita su uso comercial y su modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión por computador: superresolución de vídeo con propagación temporal bidireccional, alineación deformable de segundo orden y SPI yNet para flujo óptico |
| Parametros totales | Aproximadamente 9,8 M (suma de submódulos: 371K + 1,52M + 1,71M + 1,78M + 1,74M + 1,82M + 888K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; ventana temporal de 2 fotogramas de entrada) |
| Tipos de cuantizacion | float y w8a8 (cuantización de 8 bits en pesos y activaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (basicvsr_plusplus_reds4.pth) y artefactos exportados: ONNX (float y w8a8) y QNN_DLC (float y w8a8) |

## Arquitectura y entrenamiento

BasicVSR++ es una red de superresolución de vídeo que combina modulos de extracción de características (feat_extract, 371K parámetros), estimación de flujo óptico con SPyNet (flownet, 1,52M parámetros), bloques de propagación bidireccional hacia delante y hacia atrás con dos etapas cada uno (prop_forward_1, prop_forward_2, prop_backward_1, prop_backward_2, que suman entre 1,71M y 1,82M parámetros cada uno) y un módulo de reconstrucción (reconstruction, 888K parámetros). La entrada son 2 fotogramas de 64x64 y la salida es la versión ampliada 4x. La técnica clave es la alineación deformable de segundo orden, que refina el flujo óptico antes de la agregación temporal.

El checkpoint de referencia es basicvsr_plusplus_reds4.pth, entrenado en el conjunto de datos REDS4 según el paper original publicado en CVPR 2022. No se detalla en la información disponible la composición completa del dataset, el número de tokens (no aplica) ni si hubo etapas de RLHF o DPO (no es un modelo de lenguaje). La innovación destacable es la combinación de propagación temporal bidireccional con dos etapas por dirección y la alineación deformable de segundo orden, lo que permite aprovechar información de fotogramas vecinos para mejorar la resolución espacial.

Los artefactos preexportados sufren una compilación con Qualcomm AI Hub Workbench hacia runtimes ONNX y QNN_DLC, con cuantización w8a8 disponible para reducir el tamaño a aproximadamente un tercio del float (por ejemplo, flownet pasa de 5,85 MB a 1,66 MB; reconstruction de 3,40 MB a 991 KB).

## Capacidades

- Superresolución de vídeo 4x sobre pares de fotogramas de 64x64.
- Propagación temporal bidireccional para conservar coherencia entre fotogramas consecutivos.
- Estimación de flujo óptico mediante SPyNet integrada en el pipeline.
- Alineación deformable de segundo orden para refinar la correspondencia temporal.
- Ejecución acelerada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing) mediante ONNX y QNN_DLC.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión semántica ni audio.
- No es multilingüe ni procesa lenguaje natural; trabaja exclusivamente sobre imágenes.

## Casos de uso

- Mejora de vídeo en directo en dispositivos Android: el modelo procesa pares de fotogramas de 64x64 en la NPU con latencias de submilisegundo para el extractor de características (0,102 ms en w8a8 sobre Snapdragon X2 Elite) y mejora la calidad de la señal en cámaras o videollamadas.
- Restauración de vídeo archivado en el borde: al reexportar con el SDK de AI Hub Models, se pueden aplicar pesos personalizados para restaurar grabaciones de baja resolución en dispositivos embebidos sin depender de la nube.
- Integración en pipelines de cámara en tiempo real: la ventana de 2 fotogramas y la propagación bidireccional permiten mejorar cada fotograma con información del anterior y del siguiente en un búfer corto, adecuado para aplicaciones de videovigilancia local.
- Superresolución de vídeo en drones y dispositivos Dragonwing: las versiones QNN_DLC float y w8a8 se ejecutan en chipsets Dragonwing IQ-9075 e IQ-8275, donde el modelo cabe en pocos megas de memoria pico (0 a 4 MB en feat_extract).
- Optimización de transmisión de vídeo en redes con ancho de banda limitado: el emisor envía 64x64 y el receptor reconstruye hasta 256x256 en la NPU local, reduciendo el consumo de red.
- Prototipado e investigación en superresolución: la librería PyTorch y el checkpoint .pth permiten reentrenar o ajustar el modelo con datasets propios y luego exportarlo mediante la librería de AI Hub Models.
- Evaluación comparativa de cuantización: las variantes float y w8a8 permiten medir la pérdida de calidad frente a la ganancia de memoria y latencia en distintos chipsets Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se incluyen métricas de inferencia del submódulo feat_extract sobre distintos chipsets:

| Chipset | Runtime | Precision | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,212 | 0 - 24 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,212 | 0 - 24 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,241 | 0 - 26 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,255 | 3 - 3 | NPU |
| Snapdragon X Elite | ONNX | float | 0,415 | 2 - 2 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 0,688 | 1 - 45 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 0,109 | 0 - 26 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a8 | 0,128 | 0 - 25 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,102 | 1 - 1 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 0,166 | 1 - 1 | NPU |

Solo se muestran las filas completas de la información disponible; el resto de combinaciones no está íntegro en los datos proporcionados. No hay benchmarks de calidad de imagen (PSNR/SSIM) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU de escritorio. En NPU Qualcomm los submódulos ocupan entre 441 KB y 2,96 MB en w8a8 y entre 1,42 MB y 7,11 MB en float, por lo que el modelo completo cabe en decenas de MB.
- GPU recomendadas: no disponible. El repositorio está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450, Q-8750).
- Cabe en GPU de consumo: no hay datos para RTX 4090 ni similares; el formato PyTorch .pth es ejecutable en cualquier GPU con CUDA, pero no se proporcionan métricas de latencia para ese escenario.
- Opciones de despliegue: ONNX Runtime 1.30.0 y QAIRT 2.51 (QNN_DLC) sobre dispositivos Qualcomm; también es posible ejecutar el checkpoint PyTorch original con el código de referencia de BasicVSR_PlusPlus.
- Latencia y throughput: la latencia medida para feat_extract oscila entre 0,102 ms (w8a8, Snapdragon X2 Elite) y 0,871 ms (float, Dragonwing IQ-8275). No se publican cifras para los demás submódulos ni el throughput global del pipeline.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de superresolución de vídeo en la información disponible. Como referencia estructural, BasicVSR++ se compara habitualmente en el paper original con otros métodos de superresolución de vídeo (por ejemplo, BasicVSR, EDVR o RealBasicVSR), pero los datos no están presentes en la información proporcionada; por tanto, la comparativa con alternativas queda como "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BasicVSR-PlusPlus (Qualcomm) | Aprox. 9,8 M | No aplica (2 fotogramas, 64x64) | Latencia feat_extract 0,102-0,871 ms en NPU Qualcomm | Apache 2.0 | Hugging Face y Qualcomm AI Hub |
| BasicVSR (referencia) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros métodos de superresolución de vídeo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo visual, puede amplificar artefactos o patrones presentes en los datos de entrenamiento.
- Riesgo de alucinación: el modelo puede generar detalle plausible pero incorrecto en la superresolución, especialmente en texturas de alta frecuencia.
- Restricciones de entrada: la entrada está fijada en 64x64 y 2 fotogramas; para otras resoluciones o ventanas temporales hay que reexportar el modelo con la librería de AI Hub Models.
- Limitaciones de contexto o idioma: no aplica a idiomas; la ventana temporal bidireccional requiere acceso a fotogramas futuros, lo que limita su uso en streaming estrictamente causal.
- Licencia: Apache 2.0 permite uso comercial y modificación; no obstante, conviene revisar que los chipsets y SDK de Qualcomm (QAIRT, AI Hub Workbench) tengan sus propios términos.
- Caveats de producción: las métricas publicadas cubren principalmente feat_extract; no hay datos de latencia extremo a extremo del pipeline completo ni de calidad objetiva (PSNR/SSIM) en la información disponible. La cuantización w8a8 reduce el tamaño a aproximadamente un tercio, pero puede degradar la calidad frente a float.
- Número de descargas 0 y 1 like en el repositorio; el modelo fue creado en noviembre de 2026 y actualizado en diciembre de 2026, por lo que es reciente y con poca validación pública.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/BasicVSR-PlusPlus
- Paper (arXiv): https://arxiv.org/abs/2104.13371
- Implementación de referencia: https://github.com/ckkelvinchan/BasicVSR_PlusPlus
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/basicvsr_pp
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/basicvsr_pp
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/basicvsr_pp/releases/v0.70.0/basicvsr_pp-onnx-float.zip
- Descarga ONNX w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/basicvsr_pp/releases/v0.70.0/basicvsr_pp-onnx-w8a8.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/basicvsr_pp/releases/v0.70.0/basicvsr_pp-qnn_dlc-float.zip
- Descarga QNN_DLC w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/basicvsr_pp/releases/v0.70.0/basicvsr_pp-qnn_dlc-w8a8.zip
