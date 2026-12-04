# RemapAcessoria/birefnet-lite-onnx

## Resumen

BiRefNet lite (fp16) en formato ONNX es una conversión del modelo de segmentación dicotómica de imágenes BiRefNet_lite, desarrollado originalmente por Peng Zheng y colaboradores (Universidad de Nanjing, Universidad de Tecnología de Dalian, Universidad de Helsinki y Universidad de Trento). El modelo resuelve la tarea de segmentación binaria de alta resolución, con la eliminación de fondo como caso de uso principal: dada una imagen RGB, produce una máscara de un solo canal que separa el sujeto del fondo.

Este repositorio concreto, publicado por RemapAcessoria, no aporta pesos nuevos: es una copia sin modificación del archivo `model_fp16.onnx` del repositorio `onnx-community/BiRefNet_lite-ONNX`, empleado internamente por esa agencia para eliminación de fondo en el navegador mediante WebGPU. El archivo ocupa 114.538.221 bytes (aproximadamente 0,1 GB) y su SHA-256 está documentado en la model card.

Su relevancia es práctica: ofrece un artefacto ONNX listo para ejecutarse en el cliente (navegador) y en pipelines de servidor sin necesidad de PyTorch, con entrada fija de 1024x1024 y salida de logits que requieren una sigmoide. La licencia MIT del modelo base se mantiene. No hay información sobre contextos de texto, idiomas ni parámetros de lenguaje: es un modelo puramente de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (red de segmentación con referencias bilaterales); conversión a ONNX del modelo lite |
| Parametros totales | no disponible (el archivo ONNX en fp16 pesa 114.538.221 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1x3x1024x1024) |
| Tipos de cuantizacion | fp16 (único artefacto incluido: `model_fp16.onnx`) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp16) |
| Entrada | `input_image`, float32, [1, 3, 1024, 1024], RGB normalizado con media 0,485/0,456/0,406 y desviación 0,229/0,224/0,225 |
| Salida | `output_image`, float32, [1, 1, 1024, 1024], logits (aplicar sigmoide) |
| Requisitos de ejecución | WebGPU con `shader-f16` y al menos 17 storage buffers por shader |
| Modelo base | ZhengPeng7/BiRefNet_lite |
| Origen de la conversión | onnx-community/BiRefNet_lite-ONNX (commit `de15b22ba131738a16dff04aab8bdf8dc32e3ac1`) |

## Arquitectura y entrenamiento

BiRefNet (Bilateral Reference for High-Resolution Dichotomous Image Segmentation) es una red de segmentación diseñada específicamente para segmentación dicotómica de alta resolución, es decir, separar un objeto de interés del fondo en imágenes de gran tamaño. La innovación central del artículo original es el uso de referencias bilaterales: señales derivadas de la imagen de entrada que guían tanto la localización gruesa del objeto como el refinamiento de sus bordes, lo que mejora la precisión en contornos finos, pelo, vegetación y estructuras delgadas.

La variante lite reduce la capacidad del modelo respecto a las versiones completas para permitir inferencia en entornos con recursos limitados, en este caso el navegador. La conversión a ONNX en fp16 la realizó el proyecto onnx-community, y este repositorio la redistribuye sin cambios. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo de segmentación). Tampoco se documentan en la información disponible detalles sobre decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Segmentación binaria de imágenes: genera una máscara de un canal a resolución 1024x1024 que separa el sujeto del fondo.
- Eliminación de fondo de alta calidad, con especial atención a bordes finos y estructuras complejas (pelo, ramas, tejidos).
- Procesamiento de imágenes RGB con normalización ImageNet estándar (media 0,485/0,456/0,406; desviación 0,229/0,224/0,225).
- Ejecución en navegador mediante WebGPU, siempre que el dispositivo soporte `shader-f16` y el límite de storage buffers requerido.
- Ejecución en servidor mediante runtimes ONNX (ONNX Runtime, entre otros).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking: es exclusivamente un modelo de visión.
- No tiene capacidades multilingües porque no procesa lenguaje.

## Casos de uso

- Eliminación de fondo en el navegador: el modelo se ejecuta vía WebGPU en la propia página, de modo que la imagen del usuario no sale del dispositivo; adecuado para herramientas de edición fotográfica con requisitos de privacidad.
- Generación de avatares y fotos de perfil: se aplica la máscara sobre retratos para recortar al sujeto y componerlo sobre fondos corporativos o neutros en flujos de RR. HH. y marketing.
- Catalogación de producto en e-commerce: procesamiento por lotes de fotos de catálogo para obtener imágenes con fondo blanco o transparente de forma homogénea, con bordes limpios en textiles y calzado.
- Composición y diseño gráfico: extracción de sujetos para montajes, collages y maquetas publicitarias, aprovechando la resolución de 1024x1024 para impresión a tamaño moderado.
- Preprocesado en pipelines de visión por computador: generación de máscaras que alimentan etapas posteriores (detección, clasificación, reidentificación) al eliminar el fondo y reducir ruido visual.
- Edición de vídeo fotograma a fotograma: al ser un modelo pequeño y en ONNX, puede invocarse por fotograma en un servidor para generar máscaras temporales de recorte, combinándolo con técnicas de suavizado temporal.
- Herramientas de accesibilidad y documentación: separación de figuras en capturas y documentos escaneados para mejorar la legibilidad o preparar material didáctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de IoU, F-measure ni comparaciones cuantitativas con otros modelos de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo fp16 ocupa unos 114,5 MB; con activaciones a 1024x1024 el consumo es moderado, aunque no se documenta una cifra exacta (no disponible).
- GPU recomendadas: cualquier GPU con soporte de fp16; en servidor, tarjetas tipo A100, H100, L4 o T4 con ONNX Runtime o TensorRT.
- GPU de consumo: cabe en GPU de consumo modernas (RTX 30xx/40xx y equivalentes) por el reducido tamaño del modelo; en navegador requiere WebGPU con `shader-f16` y al menos 17 storage buffers por shader, lo que excluye algunos dispositivos.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), WebGPU en navegador, TensorRT, y cualquier runtime compatible con ONNX; no aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet lite ONNX (este repo) | no disponible (114,5 MB fp16) | 1024x1024 | ONNX fp16 | MIT | Hugging Face |
| ZhengPeng7/BiRefNet_lite | no disponible | 1024x1024 | PyTorch | MIT | Hugging Face |
| onnx-community/BiRefNet_lite-ONNX | no disponible | 1024x1024 | ONNX | MIT | Hugging Face |
| REMBG / U2-Net | no disponible | variable | ONNX/PyTorch | MIT/Apache-2.0 (según variante) | Hugging Face / GitHub |

La comparación cuantitativa de calidad (IoU, F-measure) entre estos modelos no está disponible en la información proporcionada. La diferencia principal entre las tres primeras filas es el formato y el empaquetado, no el modelo subyacente.

## Limitaciones y advertencias

- Es una copia sin modificación de un artefacto de terceros; el repositorio no aporta mejoras ni garantías propias más allá de la licencia MIT heredada.
- La entrada está fijada a 1024x1024: imágenes de otra resolución deben redimensionarse, lo que puede degradar la precisión en objetos muy pequeños o muy alargados.
- La salida son logits en [1, 1, 1024, 1024]; es obligatorio aplicar una sigmoide y un umbral para obtener la máscara binaria.
- Requiere WebGPU con `shader-f16` y al menos 17 storage buffers por shader en el navegador; en dispositivos sin estos requisitos la inferencia fallará o deberá recurrirse a otro runtime.
- Riesgo de segmentación incorrecta en escenas con sujetos poco contrastados, fondos complejos, transparencias o múltiples objetos solapados; no se documentan sesgos específicos, pero al ser un modelo de segmentación puede fallar de forma sistemática en categorías poco representadas en su entrenamiento.
- No apta para decisiones críticas sin revisión humana (por ejemplo, recortes médicos o forenses).
- Licencia MIT: permite uso comercial y modificación, pero se debe conservar el aviso de copyright y la atribución a los autores originales y a onnx-community.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto; conviene verificar el SHA-256 documentado antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RemapAcessoria/birefnet-lite-onnx
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Conversión ONNX original: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- Archivo fp16 de origen: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX/resolve/de15b22ba131738a16dff04aab8bdf8dc32e3ac1/onnx/model_fp16.onnx
- Repositorio GitHub de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Artículo: Zheng, P., Gao, D., Fan, D.-P., Liu, L., Laaksonen, J., Ouyang, W., & Sebe, N. (2024). Bilateral Reference for High-Resolution Dichotomous Image Segmentation. CAAI Artificial Intelligence Research, 3, 9150038.
