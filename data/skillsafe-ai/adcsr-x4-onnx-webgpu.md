# skillsafe-ai/adcsr-x4-onnx-webgpu

## Resumen

AdcSR x4 ONNX WebGPU es una exportación a formato ONNX del modelo AdcSR (Adversarial Diffusion Compression for Real-World Image Super-Resolution, CVPR 2025), desarrollado originalmente por Bin Chen et al. (Guaishou74851) y empaquetado por skillsafe-ai para su ejecución en navegador mediante onnxruntime-web con aceleración WebGPU. El modelo realiza superresolución de imágenes reales con un factor de escala x4, tomando parches de 128x128 píxeles y produciendo salidas de 512x512.

La relevancia de esta versión concreta reside en su empaquetado: un único archivo ONNX de 914 MB en precisión mixta (fp16 con fp32 selectivo en el decodificador VAE) que permite inferencia on-device en el navegador sin backend servidor. Está pensado como upscaler de fondo opcional en la aplicación face-restore.skillsafe.ai.

El modelo base AdcSR es una destilación de Stable Diffusion 2.1 / OSEDiff orientada a restauración de imágenes del mundo real, con licencia Apache-2.0 para código y pesos, aunque hereda las restricciones de uso de la licencia CreativeML Open RAIL++-M de Stable Diffusion 2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión destilado (basado en Stable Diffusion 2.1 / OSEDiff) exportado a ONNX, opset 17 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | Precisión mixta: fp16 general con fp32 en el último up block del decodificador VAE y en la cabeza de salida |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 (código y pesos AdcSR); restricciones adicionales de CreativeML Open RAIL++-M por herencia de Stable Diffusion 2 |
| Formato de pesos | ONNX (archivo único `adcsr_x4_mixed.onnx`, 914 MB) |

## Arquitectura y entrenamiento

El modelo original AdcSR emplea una estrategia de compresión adversarial de difusión para superresolución de imágenes reales, destilando el pipeline de Stable Diffusion 2.1 (vía OSEDiff) en una red más eficiente. La exportación a ONNX mantiene la estructura del modelo pero reorganiza ciertas operaciones para compatibilidad con onnxruntime-web: el GroupNorm se exporta como un cálculo explícito de media/varianza en dos pasadas, y la convolución del upsampler de 512 px se escala por 1/8 mientras la convolución shortcut siguiente se escala por 8 (transformación exacta) para evitar desbordamientos en fp16.

No se dispone de información sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada. El modelo base fue entrenado por sus autores originales; este repositorio únicamente convierte los pesos publicados sin reentrenamiento. La innovación técnica destacable de esta versión es el empaquetado en precisión mixta selectiva: fp16 en la mayor parte de la red y fp32 donde las activaciones superan el rango representable en fp16.

## Capacidades

- Superresolución de imágenes reales con factor de escala x4 (entrada 128x128, salida 512x512).
- Restauración de imágenes degradadas del mundo real (ruido, compresión, desenfoque) gracias a la naturaleza del modelo AdcSR.
- Procesamiento por mosaicos (tiling) para imágenes grandes: parches de 128 px con solapamiento de 32 px, mezcla con feathering y coincidencia de color media/desviación típica por mosaico.
- Inferencia on-device en navegador mediante onnxruntime-web 1.27 con WebGPU.
- Ejecución también en CPU mediante onnxruntime (con mayor fidelidad numérica: ≥57 dB PSNR frente a ≥46 dB en WebGPU).
- No soporta tool calling, agentes, texto ni otras modalidades; es exclusivamente image-to-image.

## Casos de uso

- Restauración de retratos en aplicaciones web: el modelo puede integrarse como upscaler de fondo en herramientas de restauración facial, como hace face-restore.skillsafe.ai, mejorando la resolución de la imagen sin enviar datos a un servidor.
- Procesamiento de fotos de usuario en el navegador: al ejecutarse con WebGPU y ONNX, permite mejorar imágenes directamente en el cliente, preservando la privacidad y reduciendo costes de backend.
- Mejora de miniaturas y previsualizaciones: utilizable para generar versiones de alta resolución de imágenes pequeñas en aplicaciones de galería o edición web.
- Restauración de imágenes históricas o de baja calidad: el modelo está diseñado para degradaciones del mundo real, por lo que es adecuado para digitalización y mejora de fotografías antiguas.
- Upscaling en pipelines de publicación de contenido: integrable en flujos de subida de imágenes para garantizar una resolución mínima antes de almacenamiento o visualización.
- Prototipado e investigación en superresolución: al ser un archivo ONNX único y ligero (914 MB), facilita la experimentación y comparación con otros métodos sin necesidad de infraestructura GPU dedicada.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son métricas de fidelidad numérica frente al modelo PyTorch fp32 original:

| Plataforma | PSNR mínimo (20 mosaicos de referencia) |
|---|---|
| onnxruntime CPU | ≥ 57 dB |
| onnxruntime-web 1.27 WebGPU | ≥ 46 dB |

No se han publicado resultados de benchmarks estándar (como MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo) ni métricas de calidad perceptual (LPIPS, NIQE, MUSIQ) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo ONNX ocupa 914 MB y la inferencia por mosaicos de 128x128 mantiene el uso de memoria moderado, pero no se especifica la VRAM exacta necesaria.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador; para ejecución nativa con onnxruntime, se recomienda una GPU con al menos varios GB de VRAM, aunque no se detalla.
- Compatibilidad con GPU de consumo: probable en GPUs de consumo modernas con WebGPU (por ejemplo, series RTX 30/40, AMD RX 6000/7000, Apple Silicon), aunque no se confirma oficialmente.
- Opciones de despliegue: onnxruntime-web con WebGPU (navegador), onnxruntime nativo (CPU/GPU), y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Escala | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdcSR x4 (este) | no disponible | x4 | no aplica | Apache-2.0 + restricciones RAIL++-M | ONNX en HF |
| OSEDiff | no disponible | x4 | no aplica | no disponible en la información | Pesos originales |
| Stable Diffusion 2.1 (base) | no disponible | no aplica | no aplica | CreativeML Open RAIL++-M | HF |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para superresolución de imágenes; no procesa texto, audio ni otras modalidades.
- La licencia Apache-2.0 de AdcSR convive con las restricciones de uso de CreativeML Open RAIL++-M heredadas de Stable Diffusion 2, que deben respetarse en uso comercial.
- La precisión en WebGPU es inferior a la de CPU (≥46 dB frente a ≥57 dB PSNR), lo que puede producir artefactos numéricos en algunos casos.
- El procesamiento por mosaicos con solapamiento y mezcla puede introducir costuras o inconsistencias de color si no se aplica correctamente la coincidencia de color por mosaico.
- No se han publicado datos sobre sesgos, riesgo de alucinación (en el sentido de generación de detalles inexistentes) ni evaluación perceptual exhaustiva.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validación comunitaria.
- El tamaño del archivo (914 MB) puede ser elevado para carga en navegador en conexiones lentas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skillsafe-ai/adcsr-x4-onnx-webgpu
- Modelo base AdcSR: https://huggingface.co/Guaishou74851/AdcSR
- Código AdcSR: https://github.com/Guaishou74851/AdcSR
- Aplicación que lo utiliza: https://face-restore.skillsafe.ai
