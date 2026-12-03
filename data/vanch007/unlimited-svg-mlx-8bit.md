# vanch007/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG-MLX-8bit es una cuantización de 8 bits del modelo baidu/Unlimited-SVG, un sistema multimodal de tipo image-to-SVG desarrollado originalmente por Baidu. Esta versión, publicada por el usuario vanch007, está optimizada específicamente para Apple Silicon mediante el framework MLX, eliminando la dependencia de PyTorch, CUDA o transformers en el momento de la inferencia. El modelo convierte imágenes raster (PNG, JPG) en gráficos vectoriales SVG válidos, una tarea relevante para automatización de diseño, generación de iconos y pipelines de documentación técnica.

La arquitectura combina un codificador visual DeepEncoder con resolución de 2048×2048, basado en SAMViTEncoder y CLIPVisionModel, junto con un transformer MoE de 12 capas y 64 expertos con aproximadamente 0,5B parámetros activos sobre 3,34B totales. Esta configuración permite procesar imágenes de alta resolución manteniendo un coste computacional de decodificación contenido, lo que lo hace viable en hardware de consumo Apple.

La relevancia actual de esta ficha radica en que demuestra que es posible ejecutar un modelo multimodal especializado en generación de SVG íntegramente en un Mac con chip M-series, con velocidades de decodificación de 202,5 tok/s y una fidelidad de logits de 0,9967 respecto al modelo original en bfloat16. Es, por tanto, una opción práctica para desarrolladores que trabajan en entornos Apple y necesitan vectorización de imágenes sin infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-VL2 (DeepEncoder + MoE transformer, 12 capas, 64 expertos) |
| Parametros totales | 3.336.106.240 (~3,34B) |
| Parametros activos | ~0,5B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (group_size=64, quantize_vision=False, quantize_embeddings=True); existe variante 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG emplea una arquitectura DeepSeek-VL2 adaptada a la generación de SVG. El componente visual, denominado DeepEncoder, procesa imágenes a resolución 2048×2048 mediante SAMViTEncoder y CLIPVisionModel, lo que permite capturar detalles finos en diagramas densos, logotipos y gráficos. La parte lingüística es un transformer MoE de 12 capas con 64 expertos y aproximadamente 0,5B parámetros activos, lo que reduce el coste de decodificación frente a un modelo denso equivalente.

La cuantización de 8 bits aplicada por vanch007 utiliza group_size=64, mantiene la visión sin cuantizar (quantize_vision=False) y cuantiza embeddings (quantize_embeddings=True). Según la model card, esta configuración preserva una similitud coseno de logits en el paso 0 de 0,9967 respecto al modelo bfloat16 original, con una velocidad de decodificación un 60% superior (202,5 tok/s frente a 126,9 tok/s en bf16 MLX) y un pico de memoria 2,56 GB inferior. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de SVG a partir de imágenes raster: convierte diagramas, logotipos, gráficos y dashboards en XML SVG válido.
- Procesamiento de imágenes de alta resolución: el DeepEncoder trabaja a 2048×2048, adecuado para planos arquitectónicos y gráficos densos.
- Salida estructurada XML: validada en 5 de 5 imágenes de prueba según la model card.
- Inferencia en Apple Silicon sin PyTorch, CUDA ni transformers.
- Decodificación en streaming (flag `--stream` en la CLI).
- Control de temperatura de muestreo (por ejemplo, temperature=0.0 para salida determinista).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Vectorización automática de logotipos: el modelo convierte un PNG de logotipo en SVG editable, útil para equipos de diseño que necesitan escalar marcas sin pérdida de calidad. La resolución de 2048×2048 del encoder preserva detalles finos de trazos y curvas.
- Generación de diagramas de arquitectura: a partir de capturas de diagramas técnicos, el modelo produce SVG estructurado que puede integrarse en documentación generada automáticamente, manteniendo la fidelidad de las etiquetas y conexiones.
- Conversión de gráficos densos a SVG: dashboards y gráficos con muchos elementos se transforman en vectores editables, lo que facilita su inclusión en informes y presentaciones sin depender de imágenes raster.
- Automatización de badges e iconos: la suite de pruebas incluye un badge escénico; el modelo es adecuado para generar iconos vectoriales a partir de bocetos o capturas, integrándose en pipelines de CI/CD para assets de producto.
- Prototipado rápido en Mac: desarrolladores con Apple Silicon pueden ejecutar el modelo localmente con 9,9 GB de pico de memoria MLX, sin necesidad de GPU dedicada, para iterar sobre diseños vectoriales.
- Extracción de diagramas de documentación técnica: convertir capturas de pantalla de herramientas de diagramación en SVG limpios que puedan versionarse en Git junto al código.
- Preprocesamiento para impresión: generar SVG escalables a partir de imágenes de baja resolución para catálogos o material impreso, aprovechando la ventana de contexto visual del encoder.

## Benchmarks y rendimiento

Datos publicados en la model card para M3 Max con 128 GB de RAM, sobre una suite de 5 imágenes:

| Metrica | Valor | Notas |
|---|---|---|
| Velocidad de decodificacion | 202,5 tok/s de media (172,3–237,3) | 56,1× mas rapido que PyTorch CPU (3,61 tok/s) |
| Velocidad de prefill | 2.477 tok/s de media (2.226–2.695) | 57,9× PyTorch CPU (42,8 tok/s) |
| Vision encode (2048×2048) | 1,64 s de media (1,56–1,70) | SAMViTEncoder + CLIPVisionModel en MLX puro |
| TTFT | 2,09 s de media (1,98–2,18) | 144× mas rapido que PyTorch CPU (300,21 s) |
| Similitud coseno de logits paso 0 vs PyTorch | 0,9967 | Coincide con top-1 `` en gráficos densos; por ello se recomienda la variante 4 bits con `quantize_embeddings=False`.

## Requisitos de hardware

- VRAM/RAM unificada estimada: pico de 9,905 GB en MLX durante la inferencia; RSS de 3,639 GB.
- GPU recomendadas: Apple Silicon M-series (probado en M3 Max con 128 GB). No se documenta soporte para NVIDIA CUDA ni AMD.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente (se recomienda al menos 16 GB para margen).
- Opciones de despliegue: runtime propio `mlx-unlimited-svg` (CLI y API Python), framework MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 2,09 s, decodificación de 202,5 tok/s, prefill de 2.477 tok/s y vision encode de 1,64 s en M3 Max.
- PyTorch MPS no es una alternativa viable: falla con `NotImplementedError` en `aten::_upsample_bicubic2d_aa.out`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-MLX-8bit (este) | 3,34B totales / ~0,5B activos | no disponible | Image-to-SVG en Apple Silicon | MIT | Hugging Face + GitHub |
| baidu/Unlimited-SVG | 3,34B totales / ~0,5B activos | no disponible | Image-to-SVG original (PyTorch) | MIT | Hugging Face |
| vanch007/Unlimited-SVG-MLX-4bit | 3,34B totales / ~0,5B activos | no disponible | Image-to-SVG cuantizado 4 bits | MIT | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de image-to-SVG en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento con otras familias.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni CPU convencional en esta variante.
- PyTorch MPS falla con `NotImplementedError`, por lo que no se puede usar como backend alternativo en Mac.
- La cuantización de 8 bits introduce una desviación mínima (coseno 0,9967) pero no nula respecto al modelo bfloat16 original.
- En 4 bits, cuantizar embeddings provoca bucles de repetición de `<g>` en gráficos densos; usar la variante con `quantize_embeddings=False`.
- Riesgo de alucinación en elementos visuales ambiguos o de bajo contraste; la validez XML no garantiza fidelidad semántica al original.
- Idiomas soportados no documentados; no se puede garantizar salida multilingüe en etiquetas de texto dentro del SVG.
- Longitud de contexto no disponible; imágenes muy grandes o con mucho texto podrían exceder la ventana efectiva.
- Licencia MIT permite uso comercial, pero se debe preservar la atribución a baidu/Unlimited-SVG.
- Modelo con 55 descargas y 0 likes en el momento de la ficha: ecosistema pequeño, menor soporte comunitario y menor validación externa.
- No se documentan sesgos específicos; al ser un modelo de conversión visual, los sesgos dependerían del dataset de entrenamiento original, no disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/vanch007/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante 4 bits: https://huggingface.co/vanch007/Unlimited-SVG-MLX-4bit
- Repositorio GitHub con runtime y benchmarks: https://github.com/vanch007/mlx-unlimited-svg
