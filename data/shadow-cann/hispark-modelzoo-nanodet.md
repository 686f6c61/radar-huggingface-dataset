# shadow-cann/hispark-modelzoo-nanodet

## Resumen

NanoDet es un modelo de detección de objetos de una sola etapa y sin anchors, de estilo FCOS, orientado al despliegue en NPU de HiSilicon para dispositivos HiSpark con OpenHarmony. El repositorio `shadow-cann/hispark-modelzoo-nanodet` es un espejo del model zoo de HiSilicon publicado por el usuario `shadow-cann`, con el modelo precompilado para el chip Hi3516CV610.

Se trata de un modelo muy ligero: 1,19 millones de parámetros y 1,602 GFLOPs con entrada de 416 x 416 píxeles. La variante incluida es NanoDet-Plus M, que introduce una estrategia de asignación de etiquetas con módulo de guía de asignación (AGM) y asignador dinámico de etiquetas suaves (DSLA) para mejorar el entrenamiento de detectores de baja capacidad de cómputo.

Su relevancia radica en ser una opción de detección en el borde (edge) para hardware NPU de HiSilicon, aunque la model card indica explícitamente que el modelo es solo para aprendizaje (学习), lo que limita su uso en producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el tamaño del repo es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa sin anchors, estilo FCOS; variante NanoDet-Plus |
| Parametros totales | 1,19 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen de 416 x 416) |
| Tipos de cuantizacion | A8W8 (cuantización de 8 bits para activaciones y pesos en el `.om` compilado) |
| Idiomas soportados | Chino (zh) según metadatos de la model card |
| Licencia | No disponible en el repositorio; referencia a la licencia upstream de NanoDet en GitHub |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon, A8W8) |

## Arquitectura y entrenamiento

NanoDet-Plus es un detector de objetos de una etapa derivado del enfoque FCOS, que funciona sin anchors (anchor-free). La pérdida de clasificación y regresión emplea Generalized Focal Loss (GFL). La variante Plus incorpora una estrategia de asignación de etiquetas con un módulo de guía de asignación (AGM) simple y un asignador dinámico de etiquetas suaves (DSLA), diseñados para resolver el problema de asignación óptima de etiquetas en el entrenamiento de modelos ligeros.

Los datos concretos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Tampoco se especifican detalles sobre innovaciones de decodificación o atención. El modelo se distribuye ya compilado para la NPU Hi3516CV610, con cuantización A8W8.

## Capacidades

- Detección de objetos en imagen en una sola etapa y sin anchors, sobre entradas de 416 x 416 píxeles.
- Inferencia en NPU de HiSilicon (chip Hi3516CV610) mediante el formato `.om` precompilado.
- Ejecución en sistemas Linux con OpenHarmony como plataforma objetivo del model zoo HiSpark.
- Etiquetado de detección orientado a dispositivos de borde con recursos de cómputo muy limitados (1,602 GFLOPs).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Detección de objetos en dispositivos embebidos con NPU Hi3516CV610: el modelo ya está compilado en formato `.om` con cuantización A8W8, por lo que puede desplegarse directamente en el hardware objetivo sin reconversión.
- Vigilancia y videovigilancia en el borde: con 1,602 GFLOPs y entrada de 416 x 416, es adecuado para procesar fotogramas en dispositivos de bajo consumo donde no cabe un detector de mayor tamaño.
- Sistemas de visión para OpenHarmony: encaja en el stack HiSpark con soporte de Linux y OpenHarmony, lo que permite integrarlo en dispositivos con ese sistema operativo.
- Prototipos de investigación sobre detección ligera: útil para estudios experimentales con nano-modelos de detección.
- Automatización industrial sencilla en dispositivos de borde: detección de presencia o conteo de objetos con entradas de baja resolución.
- Educación y aprendizaje: la propia model card indica que el modelo es solo para aprendizaje, por lo que sirve como referencia formativa sobre detectores FCOS y NanoDet-Plus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia sobre NPU HiSilicon Hi3516CV610 mediante el archivo `.om` compilado.
- Parámetros de cómputo: 1,19 M de parámetros y 1,602 GFLOPs, compatible con hardware de muy baja capacidad.
- VRAM estimada: no disponible.
- GPU recomendadas: el artefacto distribuido está orientado a NPU HiSilicon; no se especifican GPU de NVIDIA.
- Cabe en GPUs de consumo: no aplica directamente para el formato `.om`; no se dispone de pesos en formato PyTorch o GGUF en el repositorio.
- Opciones de despliegue: NPU Hi3516CV610 con OpenHarmony; no se indican soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de rendimiento ni de modelos comparables en la información disponible.

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo es solo para aprendizaje (仅供学习), por lo que su uso en producción no está autorizado de forma clara.
- Licencia no disponible en el repositorio; existe una referencia a la licencia upstream de NanoDet, que debe verificarse antes de cualquier uso comercial.
- El repositorio solo contiene el artefacto `.om` precompilado para Hi3516CV610; no se distribuyen pesos PyTorch en safetensors, GGUF ni formatos equivalentes.
- Repositorio con 0 descargas y 0 likes; hay que tratar el contenido como espejo no validado.
- Al ser un modelo de detección de objetos, no tiene las capacidades generativas que se asocian a los LLM.
- No se dispone de información sobre sesgos, alucinación ni errores de detección específicos.
- Los detalles de entrenamiento y del dataset son desconocidos.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-nanodet
- Portal card: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojsnevt2000
- Repositorio upstream: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/detection/NanoDet
- Licencia de referencia: https://github.com/RangiLyu/nanodet/blob/main/LICENSE
