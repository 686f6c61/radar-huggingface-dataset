# suleymanaslan/imir

## Resumen

ImIR (Image-Instruction Tuning for All-in-One Image Restoration) es un adaptador de restauración de imagen desarrollado por Codeway AI Research que se publica bajo el identificador `suleymanaslan/imir`. No es un modelo generativo autónomo, sino un conjunto de pesos (un mapper de instrucciones de imagen y un adaptador LoRA) que se monta sobre el backbone de edición de imagen Qwen/Qwen-Image-Edit-2511 para realizar restauración de imagen todo-en-uno sin prompt de texto ni etiqueta de degradación.

El problema que resuelve es la restauración de imágenes degradadas de forma agnóstica a la tarea: un único adaptador cubre mejora de baja luminosidad, eliminación de lluvia, eliminación de niebla, deblurring, denoising y eliminación de artefactos JPEG. La salida se genera únicamente a partir de la imagen de entrada, lo que simplifica el despliegue frente a pipelines que requieren clasificar previamente la degradación o condicionar con texto.

El modelo se presenta en ACCV 2026 y se distribuye con licencia MIT para los pesos del mapper y del LoRA, mientras que el backbone se descarga por separado y conserva su propia licencia. El repositorio ocupa 1,2 GB y la inferencia se ejecuta con 30 pasos de muestreo sobre un lienzo de restauración de 1.048.576 píxeles (1 MP), preservando la relación de aspecto y devolviendo por defecto la resolución original de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre backbone de difusión para edición de imagen (Qwen-Image-Edit-2511); mapper de instrucciones de imagen + LoRA |
| Parametros totales | no disponible (repo de 1,2 GB; incluye `mapper.safetensors` y `pytorch_lora_weights.safetensors`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors; el backbone admite las cuantizaciones de Diffusers, no especificadas) |
| Idiomas soportados | no disponible (no requiere prompt de texto) |
| Licencia | MIT (mapper y LoRA); el backbone y las dependencias mantienen sus propias licencias |
| Formato de pesos | safetensors (`imir_config.json`, `mapper.safetensors`, `pytorch_lora_weights.safetensors`) |

## Arquitectura y entrenamiento

ImIR se compone de tres artefactos que deben cargarse conjuntamente: un fichero de configuración (`imir_config.json`) que define la arquitectura del mapper, la revisión fijada del backbone y los valores por defecto de inferencia; un mapper de instrucciones de imagen (`mapper.safetensors`); y un adaptador LoRA de restauración (`pytorch_lora_weights.safetensors`). El backbone es Qwen/Qwen-Image-Edit-2511, fijado en la revisión `6f3ccc0b56e431dc6a0c2b2039706d7d26f22cb9`, y se descarga y cachea automáticamente por separado.

El pipeline de inferencia redimensiona la entrada hacia un área objetivo de 1.048.576 píxeles con política `target_area`, permitiendo tanto ampliación como reducción, y preserva la relación de aspecto alineando las dimensiones del lienzo a múltiplos de 16 (el lienzo no tiene por qué ser cuadrado). La generación usa 30 pasos de muestreo con escala de instrucción 1.0 y devuelve la imagen restaurada a la resolución original de entrada por defecto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información corresponde al paper arXiv:2609.25267, no incluido en la información disponible.

## Capacidades

- Restauración de imagen todo-en-uno con un único adaptador: mejora de baja luminosidad, deraining, dehazing, deblurring, denoising y eliminación de artefactos JPEG.
- Inferencia agnóstica a la tarea: no requiere prompt de texto ni etiqueta de degradación; la salida se produce solo a partir de la imagen de entrada.
- Procesamiento image-to-image con preservación de relación de aspecto y alineación del lienzo a múltiplos de 16.
- Control de resolución mediante `target_area` (1 MP) y retorno opcional a la resolución original o al tamaño del lienzo de generación (`--keep-generation-size`).
- Reproducibilidad mediante semilla (`--seed`) y fijación de revisión del checkpoint (`--revision`).
- Ejecución con CPU offloading para reducir el uso de VRAM a costa de RAM del sistema.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de restauración de imagen, no un LLM.

## Casos de uso

- Restauración por lotes de fotografía de consumo: aplicar el pipeline a carpetas de imágenes con degradaciones mixtas (ruido, desenfoque, artefactos JPEG) sin clasificar previamente cada imagen, gracias a que el adaptador es agnóstico a la tarea.
- Limpieza de imágenes de vigilancia o tráfico: mejorar tomas con baja luminosidad y lluvia antes de pasarlas a un sistema de detección, reduciendo el preprocesado específico por condición meteorológica.
- Preprocesado en pipelines de visión por computador: normalizar la calidad de las imágenes de entrada (denoising, deblurring) antes de tareas posteriores de OCR, segmentación o detección, con una única etapa de restauración.
- Recuperación de archivos fotográficos antiguos o comprimidos: eliminación de artefactos JPEG y denoising sobre imágenes con compresión agresiva, devolviendo la resolución original de entrada.
- Restauración de imágenes aéreas o de satélite: eliminación de niebla y neblina en capturas remotas antes de análisis geoespacial, aprovechando el lienzo de 1 MP y la preservación de aspecto.
- Prototipado e investigación en restauración de imagen: al ser un adaptador LoRA sobre un backbone público con licencia MIT en los pesos, sirve como base reproducible para experimentos académicos y comparativas con otras técnicas de restauración.
- Integración en herramientas de edición: uso del pipeline Python (`ImIRPipeline`) dentro de aplicaciones de retoque para ofrecer restauración automática sin que el usuario tenga que seleccionar la degradación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper arXiv:2609.25267 y a la página del proyecto para los resultados experimentales, pero no incluye tablas de métricas (PSNR, SSIM, LPIPS, etc.) ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del backbone Qwen-Image-Edit-2511 y de si se usa CPU offloading.
- GPU recomendadas: no especificadas en la información disponible; el pipeline requiere una GPU con soporte CUDA y una build de PyTorch con CUDA.
- CPU offloading: el flag `--cpu-offload` / `cpu_offload=True` mueve componentes entre CPU y GPU, reduciendo la VRAM necesaria a cambio de requerir suficiente RAM del sistema.
- Cabe en GPU de consumo: no confirmado en la información disponible; la viabilidad depende del backbone y de la política de offloading.
- Opciones de despliegue: paquete de inferencia ImIR (repositorio GitHub `suleymanaslan/imir`), instalable con `pip install -e .`; CLI `imir` y API Python `ImIRPipeline`. Se apoya en Hugging Face Diffusers.
- Latencia y throughput: no disponibles; la configuración fija 30 pasos de muestreo por imagen, lo que condiciona el coste por inferencia.
- Requisitos de entorno: Python 3.10 o superior y PyTorch con CUDA.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de restauración de imagen, por lo que no es posible establecer una comparativa rigurosa con parámetros, contexto y métricas verificables.

## Limitaciones y advertencias

- No es un modelo autónomo: cargar solo el LoRA en un pipeline estándar de Diffusers no reproduce la inferencia de ImIR; es obligatorio usar el paquete de inferencia con mapper, LoRA y configuración.
- Dependencia del backbone: el rendimiento y los requisitos de hardware están condicionados por Qwen-Image-Edit-2511, que se descarga aparte y mantiene su propia licencia, distinta de la MIT de los pesos ImIR.
- Resolución de trabajo fija: el lienzo de restauración es de 1.048.576 píxeles; imágenes de muy alta resolución se reducen y luego se reescalan, lo que puede perder detalle fino.
- Sin control por texto: al no aceptar prompt ni etiqueta de degradación, no se puede dirigir la restauración a una degradación concreta ni corregir el comportamiento mediante instrucciones.
- Riesgo de artefactos o alucinación visual: como modelo generativo de difusión, puede introducir detalles no presentes en la imagen original, especialmente en zonas muy degradadas.
- Sesgos: no documentados en la información disponible; al depender de un backbone entrenado con datos no especificados, pueden heredarse sesgos de ese corpus.
- Idiomas: no aplica prompt de texto, pero la información no documenta el comportamiento con contenido textual dentro de las imágenes.
- Licencia: los pesos ImIR son MIT, pero el uso comercial requiere revisar por separado la licencia del backbone y de las dependencias de inferencia.
- Madurez: repositorio con 0 descargas y 3 likes en el momento de la consulta; conviene fijar la revisión del checkpoint para reproducibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suleymanaslan/imir
- Página del proyecto: https://suleymanaslan.github.io/imir/
- Paper (arXiv): https://arxiv.org/abs/2609.25267
- Código fuente (GitHub): https://github.com/suleymanaslan/imir
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Repositorio Qwen-Image: https://github.com/QwenLM/Qwen-Image
- Hugging Face Diffusers: https://github.com/huggingface/diffusers
