# qkackukac/ddcolor

## Resumen

DDColor-tiny es un modelo de colorización automática de imágenes en blanco y negro o escala de grises, desarrollado originalmente por Xiaoyang Kang y colaboradores (publicado en ICCV 2023) y exportado a ONNX por el usuario qkackukac. Esta ficha concreta es un artefacto ONNX de pesos en float16 con entrada y salida en float32, pensado para inferencia en navegador mediante onnxruntime-web. El modelo subyacente es la variante "tiny" de DDColor, con encoder ConvNeXt-T y un decodificador de color multicapa.

El modelo resuelve el problema de la colorización fotorrealista: recibe una imagen en escala de grises y predice únicamente los canales de croma (ab) en espacio de color CIE Lab, preservando la luminancia original de la imagen. Esta separación croma/luminancia es una decisión de diseño clave que permite mantener la resolución completa de la luminancia mientras el croma se procesa a 512×512.

Su relevancia actual radica en que es un artefacto listo para producción web: pesos fp16 con I/O fp32, entrada fija de 512×512, opset 17 y licencia Apache-2.0 heredada del proyecto original. El tamaño del repositorio (0,1 GB) y el archivo ONNX (~130 MB) lo hacen viable para ejecución completamente en el cliente, sin subir imágenes a ningún servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DDColor (encoder ConvNeXt-T + decodificador MultiScaleColorDecoder), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 512×512) |
| Tipos de cuantización | pesos float16 (I/O float32); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), archivo `ddcolor-tiny-fp16.onnx` (~130 MB) |

## Arquitectura y entrenamiento

DDColor emplea una arquitectura de doble decodificador para colorización fotorrealista. En esta exportación concreta, el encoder es ConvNeXt-T (`encoder_name="convnext-t"`) y el decodificador es `MultiScaleColorDecoder` con `num_output_channels=2`, `last_norm="Spectral"`, `num_queries=100`, `num_scales=3` y `dec_layers=9`. El modelo predice solo los canales de croma ab en espacio Lab; la luminancia L proviene de la imagen de entrada. La exportación se realizó con `torch.onnx.export` en opset 17, con entrada fija de 512×512, y los pesos se convirtieron a float16 mediante `onnxconverter_common.float16.convert_float_to_float16(..., keep_io_types=True)`, manteniendo el límite de I/O en float32 para maximizar la compatibilidad de operadores en el execution provider wasm de ONNX Runtime.

Los pesos proceden del checkpoint `piddnad/ddcolor_paper_tiny` (`pytorch_model.bin`, SHA-256 verificado: `8a1277bc90a1bfbb6d2d83933a9a6bc821931879ca93e26e4fcec12165d41fce`), exportado desde el código de arquitectura de `piddnad/DDColor` fijado en el commit `2adb63f2656ac41cbdf7b894cddd94121a3faf13`. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, dado que es un modelo de visión y no de lenguaje. Cada build publicado se valida con una prueba automática de colorización que comprueba que una entrada en grises devuelve croma real preservando la luminancia de origen.

## Capacidades

- Colorización de imágenes en blanco y negro o escala de grises a color, prediciendo únicamente el croma (ab) en espacio CIE Lab.
- Preservación de la luminancia original a resolución completa: solo el croma se procesa a 512×512 y luego se reescala.
- Inferencia en navegador mediante onnxruntime-web, con ejecución completamente en el cliente (las imágenes no se suben a ningún servidor).
- Entrada fija de 512×512 con tensor `(1, 3, 512, 512)` float32 y salida `(1, 2, 512, 512)` float32.
- Sin normalización ImageNet en el preprocesado (`do_normalize=False`); reconstrucción de un RGB en grises a partir de L con `a=b=0` antes de alimentar el modelo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de imagen puro).
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Colorización en el navegador sin servidor: integrar el ONNX en una web con onnxruntime-web para que el usuario coloree fotos antiguas localmente, sin subir imágenes a ningún backend, lo que es adecuado por el tamaño (~130 MB) y el contrato de tensores fijo.
- Restauración de archivos fotográficos: procesar lotes de fotografías históricas en blanco y negro preservando la luminancia original a resolución completa, útil en digitalización de patrimonio.
- Herramienta de previsualización en editores de imagen: ofrecer una vista coloreada rápida de una foto en grises antes de un retoque manual, aprovechando la salida de croma de baja resolución combinada con la L de alta resolución.
- Aplicación móvil o de escritorio offline: empaquetar el ONNX en una app que funcione sin conexión, ya que el modelo no requiere red ni servicios externos.
- Generación de variantes de color para ilustración: usar la predicción de croma como punto de partida para explorar paletas en flujos de diseño, dado que el modelo solo aporta el croma y deja la luminancia intacta.
- Pipeline de aumento de datos para visión por computador: colorear imágenes en grises de un dataset para tareas de aumento o para inspección visual, con la ventaja de que el modelo es ligero y de licencia permisiva.
- Demostración educativa de inferencia ONNX en web: ejemplo reproducible de exportación PyTorch→ONNX con fp16 y `keep_io_types=True` para quienes aprenden despliegue de modelos en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX pesa ~130 MB en fp16, por lo que la huella de pesos es reducida, pero no se documenta el pico de memoria de activaciones.
- GPU recomendadas: no disponible; el artefacto está orientado a onnxruntime-web (ejecución en navegador, potencialmente con aceleración WebGPU/WASM), no a GPUs de datacenter.
- ¿Cabe en GPU de consumo? El tamaño de pesos (~130 MB) sugiere que sí en cualquier GPU de consumo moderna, pero no se confirma en la información disponible.
- Opciones de despliegue: onnxruntime-web (navegador); al ser ONNX estándar, también podría ejecutarse con ONNX Runtime en servidor o con otros runtimes compatibles con opset 17, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DDColor-tiny fp16 ONNX (esta ficha) | ConvNeXt-T + MultiScaleColorDecoder | 512×512 fija | Apache-2.0 | ONNX (opset 17) | Hugging Face |
| DDColor original (piddnad/DDColor) | DDColor (varias variantes) | variable | Apache-2.0 | PyTorch | GitHub / Hugging Face |
| DDColor-tiny paper (piddnad/ddcolor_paper_tiny) | DDColor-tiny | variable | Apache-2.0 | PyTorch (`pytorch_model.bin`) | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks ni de otros modelos comparables de colorización con los que contrastar rendimiento.

## Limitaciones y advertencias

- Es un modelo de colorización, no de lenguaje: no procesa texto, no tiene capacidades de razonamiento ni de agentes.
- La entrada es fija a 512×512; no admite formas dinámicas en esta exportación.
- El croma se predice a baja resolución (512×512) y se reescala; la calidad en imágenes de muy alta resolución depende del reescalado del croma y de la preservación de la L original.
- Riesgo de colorizaciones poco realistas o inconsistentes en escenas ambiguas, ya que el modelo infiere el color sin información cromática de entrada; no se documentan métricas de fidelidad en esta ficha.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo entrenado con datos no descritos aquí, puede reflejar sesgos de su dataset de entrenamiento (no disponible).
- Licencia Apache-2.0 permisiva para uso comercial, heredada del proyecto DDColor; conviene verificar la licencia del proyecto original y de los pesos upstream.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-02): es un artefacto reciente y sin validación comunitaria.
- No se documentan requisitos de memoria de activaciones ni latencia, por lo que el rendimiento en producción debe medirse empíricamente.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/qkackukac/ddcolor
- Repositorio de arquitectura DDColor: https://github.com/piddnad/DDColor
- Pesos upstream DDColor-tiny: https://huggingface.co/piddnad/ddcolor_paper_tiny
- Licencia upstream: https://github.com/piddnad/DDColor/blob/master/LICENSE
- onnxruntime-web: https://onnxruntime.ai/
- Demo del autor (Edge Tools Image Colorizer): https://app.edgetools.io/colorize-image
- Paper DDColor (ICCV 2023): no disponible como enlace directo en la información proporcionada
