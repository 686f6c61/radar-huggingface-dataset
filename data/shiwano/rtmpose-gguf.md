# shiwano/rtmpose-gguf

## Resumen

RTMPose-m WholeBody 256×192 es un modelo de estimación de pose (detección de puntos clave del cuerpo humano) desarrollado originalmente por OpenMMLab dentro del proyecto MMPose, y convertido al formato GGUF por el autor shiwano para su uso con el motor de inferencia imaging.cpp. El modelo estima 133 puntos clave por persona siguiendo el protocolo COCO-WholeBody, cubriendo cuerpo, manos, cara y pies, lo que lo hace apto para aplicaciones de análisis de movimiento y generación de mapas de pose para ControlNet.

Se trata de una red convolucional de aproximadamente 17,9 millones de parámetros con entrada fija de 256×192 píxeles. La conversión a GGUF permite ejecutar el modelo con imaging.cpp, un runtime ligero orientado a tareas de imagen, y se ofrece en dos variantes de precisión: F32 (71,7 MB) y F16 (35,9 MB). Por su tamaño reducido es viable en CPU y en GPUs de gama baja o integradas.

Es relevante ahora porque la conversión a GGUF de modelos de visión no generativos facilita su despliegue en entornos sin PyTorch, algo útil para pipelines de procesamiento de imagen en producción, y permite generar mapas de pose OpenPose directamente en el mismo formato consumido por flujos de ControlNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (RTMPose-m, basada en ResNet con cabezal SimCC) |
| Parametros totales | 17.941.423 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión sin contexto de texto) |
| Tipos de cuantizacion | F32 y F16 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (GGML), con parámetros F32 y F16 |
| Resolucion de entrada | 256×192 píxeles, sin flip test |
| Puntos clave | 133 (COCO-WholeBody) |

## Arquitectura y entrenamiento

RTMPose-m es una red convolucional de estimación de pose de la familia RTMPose de OpenMMLab, con backbone ResNet y cabezal SimCC (Simulated Coordinate Classification) que predice las coordenadas de los puntos clave. El checkpoint de origen es el `rtmpose-m_simcc-ucoco_dw-ucoco_270e-256x192`, entrenado durante 270 épocas sobre el conjunto UCoco (que integra datos de COCO-WholeBody), con entrada de 256×192 píxeles.

La conversión a GGUF realizada por shiwano pliega las capas de normalización por lotes (batch norm) dentro de las convoluciones y elimina el estado de entrenamiento. La variante F16 utiliza media precisión para los pesos de convolución y capas lineales, manteniendo el resto de parámetros en F32. El modelo realiza una única inferencia por caja de detección, sin pruebas de flip (flip testing).

## Capacidades

- Estimación de pose humana con 133 puntos clave por persona según COCO-WholeBody (cuerpo, manos, cara y pies).
- Detección sobre una o varias personas mediante cajas delimitadoras opcionales (`--box X0,Y0,X1,Y1`); sin cajas, el cuadro completo se trata como una persona.
- Generación de un mapa de pose en formato OpenPose (`openpose.png`) compatible con ControlNet.
- Exportación de coordenadas a `poses.json`.
- Ejecución mediante imaging.cpp (`imaging-cli`) con modelos GGUF.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades conversacionales.

## Casos de uso

- Generación de condicionamiento para ControlNet: el modelo produce `openpose.png` con el mapa de pose consumible directamente por un pipeline de ControlNet para controlar la postura en generación de imágenes de difusión, sin depender de Python.
- Análisis biomecánico y deportivo: la salida `poses.json` con 133 puntos clave permite medir ángulos articulares, simetrías y trayectorias de manos y pies a partir de imágenes.
- Clasificación y filtrado de imágenes en producción: extraer pose como característica en pipelines de imagen para filtrar por presencia humana, postura o actividad.
- Seguimiento de personas en vídeo cuando se dispone de un detector de cajas: la integración de `--box` con coordenadas externas permite estimar la pose de varias personas por fotograma.
- Aplicaciones de salud y rehabilitación: estimación de postura para valorar ergonomía o ejercicio en entornos donde no se puede instalar PyTorch.
- Despliegue en dispositivos de borde: gracias a su tamaño de 36-72 MB y a su ejecución con imaging.cpp, puede correr en CPU o GPUs integradas para tareas de retención de vídeo sin nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño de pesos de 71,7 MB (F32) y 35,9 MB (F16); el consumo de memoria es muy reducido.
- No requiere GPU: puede ejecutarse en CPU.
- Compatible con GPUs de gama baja e integradas; se recomienda GPU solo para streams de vídeo en tiempo real, sin modelos concretos confirmados en la información disponible.
- Motor de despliegue: imaging.cpp (compilación con soporte `rtmpose-m-256`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles. El autor recomienda la variante F32 y enlaza a mediciones de backend en la documentación de imaging.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Puntos clave | Licencia | Formato |
|---|---|---|---|---|---|
| RTMPose-m WholeBody (este modelo) | 17,9 M | 256×192 | 133 (COCO-WholeBody) | Apache 2.0 | GGUF |
| RTMPose-m original (MMPose) | 17,9 M | 256×192 | 17 (COCO) / 133 (WholeBody) según checkpoint | Apache 2.0 | PyTorch (.pth) |
| DWPose / MMPose conjunto | no disponible | no disponible | no disponible | Apache 2.0 (MMPose) | PyTorch |

La comparativa detallada con otros modelos de estimación de pose en formato GGUF no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: carece de capacidades textuales, conversacionales y multilingües.
- Requiere una compilación específica de imaging.cpp con soporte `rtmpose-m-256`; no funciona con otras herramientas GGUF generalistas como llama.cpp.
- El modelo utiliza una sola inferencia por caja, sin flip testing, lo que puede reducir la precisión frente a la implementación original con pruebas de espejo.
- La estimación de pose de varias personas depende de cajas delimitadoras externas; sin detector previo solo procesa una persona por cuadro completo.
- El checkpoint de origen es de UCoco/COCO-WholeBody, por lo que el sesgo heredado de esos conjuntos (composición demográfica, condiciones de iluminación y posturas típicas) se traslada a la salida.
- La licencia Apache 2.0 se hereda de MMPose; la tabla upstream no lista una licencia específica del checkpoint, por lo que conviene verificar la procedencia antes de uso comercial crítico.
- Los pesos F16 usan media precisión en convoluciones y capas lineales, con el resto en F32; puede haber pequeñas diferencias numéricas frente a F32.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shiwano/rtmpose-gguf
- Paper RTMPose: https://arxiv.org/abs/2303.07399
- Implementación MMPose (RTMPose): https://github.com/open-mmlab/mmpose/tree/759b39c13fea6ba094afc1fa932f51dc1b11cbf9/projects/rtmpose
- Proyecto imaging.cpp: https://github.com/shiwano/imaging.cpp
- Mediciones de backend: https://github.com/shiwano/imaging.cpp/blob/main/docs/backends.md#rtmpose-m
- Checkpoint original en OpenMMLab: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-ucoco_dw-ucoco_270e-256x192-c8b76419_20230728.pth
