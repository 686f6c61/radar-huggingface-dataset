# Visecall/aio-frame-models

## Resumen

`Visecall/aio-frame-models` es un repositorio de paquetes de ejecución cifrados que agrupa tres modelos de restauración de imagen de código abierto, empaquetados en formato ONNX con tensores externos fusionados. No se trata de un modelo de lenguaje, sino de una colección de pesos para tareas de procesado de imagen: eliminación de ruido gaussiano, eliminación de desenfoque de movimiento y restauración ciega de imagen. El autor del repositorio es Visecall y el tamaño total del repositorio es de 0,2 GB.

Los tres modelos incluidos son SCUNet Color 15 (denoising gaussiano), NAFNet GoPro width 32 (motion deblurring) y SCUNet Color Real PSNR (restauración ciega de imagen). Las arquitecturas originales provienen de SCUNet, desarrollado por Kai Zhang et al., y NAFNet, desarrollado por Liangyu Chen et al. Los pesos ONNX de SCUNet provienen de una exportación de Heliosoph y los de NAFNet de `nyanko7/nafnet-models`, ambos convertidos y empaquetados por el autor.

La relevancia de este repositorio es práctica: ofrece pesos de restauración de imagen listos para ejecución en ONNX, con los grafos y tensores externos ya fusionados, lo que simplifica el despliegue en pipelines de procesado de vídeo o imagen sin necesidad de reconstruir el grafo original. El repositorio no incluye vídeo fuente ni datos de cuentas, y se distribuye como paquetes cifrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCUNet (CNN con bloques de atención y Swin, según el proyecto original) y NAFNet (red sin normalización con bloques NAFBlock); no disponible el detalle exacto de la variante empaquetada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelos de imagen) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en ONNX con tensores externos fusionados |
| Idiomas soportados | no disponible (no aplica; modelos de imagen) |
| Licencia | no disponible en los metadatos del repositorio; la model card referencia SCUNet-LICENSE.txt, Apache-2.0.txt y NAFNet-LICENSE.txt |
| Formato de pesos | ONNX (grafos y tensores externos fusionados); NAFNet convertido a tiles fijos de 256x256 |

## Arquitectura y entrenamiento

SCUNet es una red convolucional para restauración de imagen que combina bloques de atención con mecanismos tipo Swin, orientada a denoising y restauración ciega. Las variantes incluidas son SCUNet Color 15 (denoising gaussiano con nivel de ruido 15) y SCUNet Color Real PSNR (restauración ciega de imagen). Los pesos ONNX proceden de la exportación de Heliosoph y han sido empaquetados por Visecall fusionando el grafo y los tensores externos.

NAFNet es una arquitectura de restauración de imagen sin capas de normalización (Nonlinear Activation Free Network), con bloques NAFBlock que simplifican la red manteniendo el rendimiento. La variante incluida es NAFNet GoPro width 32, orientada a eliminación de desenfoque de movimiento (motion deblurring) y entrenada sobre el conjunto GoPro. Los pesos provienen de `nyanko7/nafnet-models` y se han convertido a tiles fijos de 256x256 en ONNX.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre procesos de RLHF o DPO, ya que no aplica a modelos de restauración de imagen y la model card no lo detalla.

## Capacidades

- Eliminación de ruido gaussiano en imágenes en color mediante SCUNet Color 15.
- Eliminación de desenfoque de movimiento mediante NAFNet GoPro width 32.
- Restauración ciega de imagen (blind image restoration) mediante SCUNet Color Real PSNR.
- Ejecución en formato ONNX con grafos y tensores externos fusionados, lo que facilita la integración en runtimes ONNX (ONNX Runtime, TensorRT, OpenVINO).
- Procesado por tiles de 256x256 en el caso de NAFNet, lo que permite aplicar el modelo a imágenes de mayor resolución mediante mosaico.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, ya que no son modelos de lenguaje.

## Casos de uso

- Restauración de fotografía antigua o degradada: SCUNet Color Real PSNR puede aplicarse a imágenes con ruido y artefactos de compresión para recuperar detalle, al estar diseñado para restauración ciega sin conocer la degradación.
- Limpieza de fotogramas de vídeo con ruido de sensor: SCUNet Color 15, entrenado para ruido gaussiano de nivel 15, es adecuado para reducir ruido en grabaciones con ISO alto antes de la codificación final.
- Estabilización visual de vídeo con desenfoque de movimiento: NAFNet GoPro width 32 puede aplicarse fotograma a fotograma para reducir el desenfoque producido por movimiento de cámara o de sujeto.
- Preprocesado en pipelines de visión por computador: los tres modelos pueden insertarse como etapa de limpieza previa a tareas de detección, segmentación o reconocimiento, mejorando la calidad de entrada.
- Procesado por lotes en servidor con ONNX Runtime: al distribuirse como ONNX con tensores fusionados, el repositorio permite desplegar la restauración en entornos de producción sin reconstruir el grafo ni gestionar archivos de pesos externos.
- Mejora de imágenes para impresión o publicación: la combinación de denoising y deblurring permite preparar material fotográfico de baja calidad para su uso en medios impresos o web.
- Integración en aplicaciones de edición de imagen: los modelos pueden embeberse en herramientas de escritorio o web que ejecuten ONNX localmente, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño total del repositorio es de 0,2 GB, por lo que los pesos de los tres modelos ocupan una fracción de esa cifra; la VRAM necesaria depende de la resolución de entrada y del tamaño de los tiles (256x256 en NAFNet).
- GPU recomendadas: no disponible. Al tratarse de modelos convolucionales pequeños en ONNX, son compatibles con GPU consumer y con ejecución en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte ONNX Runtime (RTX 3060 o superior), aunque no hay datos publicados de consumo exacto.
- Opciones de despliegue: ONNX Runtime, TensorRT, OpenVINO y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Visecall/aio-frame-models | Paquete ONNX de SCUNet y NAFNet | no disponible | no aplica | no disponible (referencias a SCUNet-LICENSE, Apache-2.0 y NAFNet-LICENSE) | Hugging Face, 0 descargas |
| cszn/SCUNet (original) | Restauración de imagen (PyTorch) | no disponible en la información | no aplica | según SCUNet-LICENSE | GitHub |
| megvii-research/NAFNet (original) | Restauración de imagen (PyTorch) | no disponible en la información | no aplica | según NAFNet-LICENSE | GitHub |
| Heliosoph/scunet-onnx | Exportación ONNX de SCUNet | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los paquetes se distribuyen cifrados y la model card no detalla el mecanismo de descifrado ni el formato exacto de carga, lo que puede dificultar su uso directo.
- La licencia del repositorio no está declarada en los metadatos; las licencias aplicables dependen de los archivos SCUNet-LICENSE.txt, Apache-2.0.txt y NAFNet-LICENSE.txt incluidos, que deben revisarse antes de uso comercial.
- NAFNet está convertido a tiles fijos de 256x256, por lo que imágenes de mayor resolución requieren mosaico y pueden aparecer artefactos en las uniones si no se aplica solapamiento.
- SCUNet Color 15 está especializado en ruido gaussiano de nivel 15; su rendimiento fuera de ese rango de ruido no está documentado.
- No hay información sobre sesgos, alucinaciones ni limitaciones de idioma, ya que no son modelos de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni idiomas, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación (2026-12-22) y actualización (2026-12-22) aparecen en los metadatos; no hay historial de versiones documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Visecall/aio-frame-models
- SCUNet (original): https://github.com/cszn/SCUNet
- Exportación ONNX de SCUNet por Heliosoph: https://huggingface.co/Heliosoph/scunet-onnx/tree/6d11417ee2fbcc73783c502a238ac115097754fe
- NAFNet (original): https://github.com/megvii-research/NAFNet
- Pesos NAFNet de nyanko7: https://huggingface.co/nyanko7/nafnet-models/tree/08e8c701eb662688cccda3bf3074e90e902bcd3b
