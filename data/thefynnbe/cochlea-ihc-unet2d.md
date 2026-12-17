# thefynnbe/cochlea-ihc-unet2d

## Resumen

Cochlea IHC U-Net2D es un modelo de segmentación de instancias 2D para imágenes de microscopía de dos fotones *in vivo* de la cóclea de ratón neonatal. Segmenta células ciliadas internas (inner hair cells, IHC) marcadas fluorescentemente con GCaMP6. El modelo subyacente es una U-Net 2D implementada con MONAI, desarrollada por Federico Ceriani sobre datos de De Faveri, Ceriani y Marcotti (Nature Communications, 2025), y empaquetada para el ecosistema bioimage.io por Fynn Beuttenmueller con asistencia de IA.

El repositorio `thefynnbe/cochlea-ihc-unet2d` no es un modelo nuevo: es un reempaquetado de `fedeceri/cochlea-hair-cell-binary-segmentation-unet2d` que añade exportaciones TorchScript y ONNX, así como el paso de watershed del script de inferencia original para convertir la máscara binaria de la U-Net en etiquetas de instancia. El paquete pesa 6,55 MB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero clara: ofrece un pipeline reproducible y estandarizado (bioimageio.spec) para un caso concreto de análisis de imagen biomédica, evitando que cada laboratorio tenga que reimplementar el preprocesado, la inferencia y el postprocesado de watershed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 2D (MONAI) con postprocesado watershed |
| Parametros totales | no disponible (tamano del modelo: 6,55 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportaciones TorchScript y ONNX) |
| Idiomas soportados | no aplica (etiqueta de idioma: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch State Dict, TorchScript, ONNX (paquete bioimageio) |

Especificaciones de entrada y salida:

| Parametro | Valor |
|---|---|
| Entrada | imagen 2D monocanal de dos fotones, ejes `batch, channel, y, x`, shape `None x 1 x min=256 step=16 x min=256 step=16`, `float32` |
| Salida | etiquetas de instancia de células ciliadas internas (0 = fondo), `uint32`, mismas dimensiones espaciales que la entrada |
| Libreria | bioimageio (bioimageio.spec >= 0.5.12.0, bioimageio.core >= 0.11.0) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 2D de MONAI que produce una máscara binaria de células ciliadas internas. Sobre esa máscara se aplica un paso de watershed (heredado del script de inferencia original) para separar instancias individuales, ya que la U-Net por sí sola no resuelve objetos que se tocan. El modelo se entrenó con PyTorch y se distribuye como State Dict; este repositorio añade exportaciones TorchScript y ONNX.

No se dispone de detalles sobre el número de tokens, composición del dataset, hiperparámetros de entrenamiento ni si hubo técnicas de ajuste fino adicionales: la model card marca la sección de datos de entrenamiento como "missing". Los datos proceden de imágenes de dos fotones *in vivo* de la cóclea de ratón neonatal con células marcadas con GCaMP6, publicadas en De Faveri, Ceriani y Marcotti (Nature Communications, 2025). El empaquetado bioimage.io fue generado por un asistente de IA (Claude, Anthropic) por encargo de Fynn Beuttenmueller y no ha sido revisado por los autores originales.

## Capacidades

- Segmentación binaria de células ciliadas internas en imágenes 2D de dos fotones.
- Segmentación de instancias mediante watershed sobre la máscara binaria.
- Entrada flexible en resolución: altura y anchura mínimas de 256 píxeles con paso de 16.
- Inferencia en Python vía `bioimageio.core` o mediante la CLI de `bioimageio`.
- Exportaciones TorchScript y ONNX para despliegue fuera de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión especializado, no un modelo de lenguaje.

## Casos de uso

- Análisis de registros de dos fotones *in vivo*: cuantificar el número y la posición de células ciliadas internas en la cóclea de ratón neonatal a partir de grabaciones promediadas en el tiempo, usando el pipeline estándar de bioimageio.
- Estudios de actividad espontánea de calcio: el modelo permite segmentar las células antes de extraer series temporales de fluorescencia GCaMP6, paso previo al análisis de actividad Ca2+ descrito en el artículo de Nature Communications.
- Reproducibilidad de publicaciones: al empaquetar pesos, exportaciones y postprocesado en un único recurso bioimage.io, facilita que otros grupos repliquen los resultados del artículo original.
- Integración en pipelines de análisis de imagen: la salida en `uint32` con etiquetas de instancia se puede cargar directamente en herramientas como napari, Fiji o scripts de scikit-image para medir áreas y distancias entre células.
- Procesado por lotes en servidores: las exportaciones ONNX permiten ejecutar la inferencia sin PyTorch, reduciendo dependencias en entornos de producción o clústeres de análisis.
- Comparación de protocolos de imagen: sirve como línea base para evaluar si variaciones en el protocolo de dos fotones afectan a la segmentación, siempre que se valide en los datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo pesa 6,55 MB y procesa imágenes 2D de al menos 256x256 píxeles, por lo que cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada son suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo, e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: `bioimageio.core` (Python), CLI de `bioimageio`, ONNX Runtime, TorchScript.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thefynnbe/cochlea-ihc-unet2d | U-Net 2D + watershed | no disponible (6,55 MB) | no aplica | Apache 2.0 | Hugging Face / bioimage.io |
| fedeceri/cochlea-hair-cell-binary-segmentation-unet2d | U-Net 2D (modelo original) | no disponible | no aplica | no disponible | Hugging Face |
| Cellpose | Segmentación celular generalista | no disponible | no aplica | no disponible | GitHub / pip |

El modelo original de `fedeceri` es la referencia directa: mismos pesos, pero sin exportaciones ONNX/TorchScript ni empaquetado bioimage.io. Cellpose es una alternativa generalista de segmentación celular, pero no está especializada en células ciliadas de cóclea de ratón ni incluye el postprocesado watershed específico de este pipeline.

## Limitaciones y advertencias

- Sesgos por protocolo de imagen: el modelo se entrenó con un protocolo concreto de microscopía de dos fotones y marcaje GCaMP6; puede degradarse con otras modalidades o condiciones experimentales.
- Sesgo de especie y tipo celular: entrenado solo con células ciliadas internas de ratón neonatal; no hay garantía de generalización a otras especies, edades o tipos celulares.
- Riesgo de sobreconfianza: como todo modelo de segmentación, puede producir máscaras plausibles pero incorrectas; se recomienda validación en los datos propios antes de uso en producción.
- No apto para diagnóstico clínico según la propia model card.
- Licencia Apache 2.0: permite uso comercial, pero el empaquetado no ha sido revisado por los autores originales, lo que conviene tener en cuenta en contextos regulados.
- Documentación incompleta: faltan datos de entrenamiento, hiperparámetros y benchmarks; la sección de datos de entrenamiento está marcada como "missing".
- El paquete fue generado por un asistente de IA, por lo que conviene verificar la integridad de las exportaciones antes de usarlas en pipelines críticos.

## Enlaces

- Hugging Face: https://huggingface.co/thefynnbe/cochlea-ihc-unet2d
- Modelo original: https://huggingface.co/fedeceri/cochlea-hair-cell-binary-segmentation-unet2d
- Repositorio GitHub: https://github.com/fedeceri85/cochlea-hair-cell-binary-segmentation-unet2d
- Perfil del autor original: https://github.com/fedeceri85
- Paper: https://www.doi.org/10.1038/s41467-024-55519-w
- MONAI: https://www.doi.org/10.5281/zenodo.4323058
- Documentación bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Licencia Apache 2.0: https://spdx.org/licenses/Apache-2.0.html
