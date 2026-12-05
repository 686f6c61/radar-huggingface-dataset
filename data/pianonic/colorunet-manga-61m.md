# PianoNic/ColorUNet-Manga-61M

## Resumen

ColorUNet-Manga-61M es un modelo de colorización de páginas de manga en blanco y negro desarrollado por PianoNic. Se trata de una U-Net con encoder ConvNeXt-Tiny inicializado desde `timm/convnext_tiny.fb_in1k`, con 60,99 millones de parámetros totales (33,0 M para el colorizador y 28,0 M para el encoder de portadas). El modelo resuelve un problema concreto: añadir color a páginas de cómic manteniendo el trazo, las tramas (screentones) y el texto pixel-exactos, ya que la red predice únicamente los canales a/b del espacio de color Lab y conserva el canal L original de la página.

Su relevancia radica en el tamaño reducido y la orientación a despliegue ligero: existen exportaciones ONNX en fp16 y fp32 pensadas para ejecutarse en el navegador mediante WebGPU, además de pesos en safetensors para PyTorch. El modelo admite pistas de color opcionales y una portada de la serie como referencia para mantener la consistencia cromática de los personajes entre páginas.

La arquitectura es una U-Net convolucional (no transformer) con encoder ConvNeXt-Tiny, entrenada en tres etapas con fine-tuning escalonado sobre cómics de dominio público, clipart CC0, páginas a color de MangaDex y colorizaciones generadas por un modelo profesor (FLUX.2 [klein] 4B). El checkpoint publicado corresponde a la etapa 3c, paso 10.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ConvNeXt-Tiny (inicializado desde timm/convnext_tiny.fb_in1k) |
| Parametros totales | 60.989.541 (33,0 M colorizador + 28,0 M encoder de portada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (exportaciones ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | no disponible (modelo de imagen; no procesa texto) |
| Licencia | MIT (encoder base Apache-2.0) |
| Formato de pesos | safetensors (PyTorch), ONNX (fp16 y fp32) |

## Arquitectura y entrenamiento

El modelo es una U-Net convolucional cuyo encoder es un ConvNeXt-Tiny preentrenado en ImageNet-1k (`timm/convnext_tiny.fb_in1k`). La red opera sobre la página redimensionada a 768 px de lado largo (con padding a múltiplo de 32) y predice los canales a/b de Lab; la salida se reescala de forma edge-aware a la resolución completa y se recombina con el canal L original de la página, de modo que la luminosidad y el trazo se preservan intactos. Un segundo componente, el encoder de portada (28,0 M), procesa la cubierta de la serie una sola vez y genera tokens de referencia que el colorizador consume para mantener la paleta de personajes entre páginas.

El entrenamiento fue un fine-tuning escalonado en tres fases: (1) cómics de dominio público de Wikimedia Commons y clipart CC0 de Openclipart; (2) 13.926 páginas a color de MangaDex (1.614 series) con aumento de papel blanco; (3) 6.663 pares de páginas en blanco y negro coloreadas por el modelo profesor FLUX.2 [klein] 4B (63 series), usando la portada como referencia, fase en la que se añade el encoder de portada. El checkpoint publicado es el paso 10.000 de la etapa 3c. El error L1 en canales a/b sobre páginas retenidas de la etapa 3 es de 3,67 sin pistas de color.

## Capacidades

- Colorización de imagen a imagen de páginas de manga en blanco y negro en una sola pasada.
- Preservación pixel-exacta de trazo, screentones y texto (solo se predice color, no luminancia).
- Uso opcional de una portada de serie como referencia para consistencia de color entre páginas.
- Soporte de pistas de color opcionales para guiar la paleta.
- Exportación ONNX para inferencia en navegador vía WebGPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- Capacidades multilingües: no aplica (modelo de imagen).

## Casos de uso

- Colorización automática de páginas de manga para escaneos de aficionados: el modelo procesa una página en una sola pasada y mantiene el trazo y el texto intactos, lo que permite colorear capítulos completos sin retoques manuales de línea.
- Digitalización de archivos de cómic en blanco y negro: útil para editoriales o archivos que quieran ofrecer una versión coloreada de material antiguo, usando la portada de la serie como referencia para coherencia cromática.
- Herramienta web interactiva: las exportaciones ONNX fp16 permiten ejecutar la colorización directamente en el navegador con WebGPU, sin servidor, para aplicaciones de edición o demostración.
- Previsualización rápida en flujos de trabajo de ilustración: un colorista puede generar una propuesta de color base y luego refinarla manualmente, acelerando el proceso de coloreado.
- Procesamiento por lotes en pipelines de publicación: con 61 M de parámetros y pesos ligeros, se puede desplegar en CPU/GPU modestas para colorear grandes volúmenes de páginas de una serie manteniendo consistencia mediante el encoder de portada.
- Investigación en colorización de imágenes: modelo pequeño y reproducible (código y datos documentados en el repositorio de GitHub) útil como línea base o para experimentos de transferencia de color con referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible, ya que no es un modelo de lenguaje. El único dato de rendimiento reportado es el error L1 en canales a/b sobre páginas retenidas de la etapa 3: 3,67 (sin pistas de color).

| Metrica | Valor |
|---|---|
| Lab a/b L1 (held-out, etapa 3, sin pistas) | 3,67 |
| Parametros totales | 60.989.541 |
| Resolucion de entrada | 768 px lado largo (padding a múltiplo de 32) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 61 M de parámetros, los pesos en fp32 ocupan aproximadamente 244 MB y en fp16 unos 122 MB, más activaciones para una entrada de 768 px.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe en GTX 1060, RTX 2060, RTX 3060, RTX 4090, así como en Apple Silicon y GPUs integradas compatibles con WebGPU.
- Cabe en GPU consumer: sí, ampliamente; también puede ejecutarse en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch (script `infer.py` del repositorio), ONNX Runtime, navegador con WebGPU (ONNX fp16).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de colorización de manga comparables en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Piel y cabello claro que en el original son papel en blanco salen más pálidos que en las ediciones oficiales a color.
- Los fondos suelen recibir color débil o irregular; sin portada ni pistas, los colores pueden derivar entre páginas.
- Las zonas de screentone reciben color atenuado.
- El entrenamiento (etapas 2 y 3) usó páginas de manga con derechos de autor que no se redistribuyen; la legalidad de entrenar con ellas depende de la jurisdicción y debe verificarse antes de un uso comercial.
- Licencia MIT para los pesos, pero el encoder base es Apache-2.0; conviene revisar la procedencia de los datos de entrenamiento antes de producción.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de alucinación cromática: puede asignar colores plausibles pero incorrectos a personajes si no se aporta referencia o pistas.

## Enlaces

- Hugging Face: https://huggingface.co/PianoNic/ColorUNet-Manga-61M
- Repositorio GitHub (código, entrenamiento y exportación): https://github.com/PianoNic/ColorUNet-Manga
- Documentación de datasets y licencias: https://github.com/PianoNic/ColorUNet-Manga/blob/main/training/DATASETS.md
- Modelo base del encoder: https://huggingface.co/timm/convnext_tiny.fb_in1k
- Modelo profesor FLUX.2 [klein] 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
