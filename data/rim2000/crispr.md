# Rim2000/CRISPR

## Resumen

CRISPR (Context-Refined Information Spatial Pooling with Region-awareness for Efficient Visual Token Compression in VLMs) es un conjunto de checkpoints de compresión de tokens visuales para modelos vision-language, publicado por Rim2000 y aceptado en ACM Multimedia 2026. No es un modelo base completo, sino un conjunto de módulos entrenables (compresores) que se acoplan a backbones congelados de Qwen para reducir drásticamente el número de tokens visuales procesados por imagen.

El repositorio incluye checkpoints para Qwen2.5-VL-3B-Instruct (compresión 9x y 16x), Qwen2.5-VL-7B-Instruct (16x) y varios presupuestos fijos de tokens visuales para Qwen3.5-4B y Qwen3.5-9B (16, 36 y 64 tokens por imagen). El objetivo es disminuir el coste computacional y de memoria de la inferencia multimodal sin degradar sustancialmente la calidad, algo crítico en despliegues con imágenes de alta resolución o flujos de vídeo.

El repo ocupa 15,3 GB e incluye pesos en safetensors (float32) para los compresores de Qwen3.5 y ficheros `checkpoint.pt` en formato PyTorch para los de Qwen2.5-VL. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compresor de tokens visuales (TokenMixer + LocalC3 + Global Token Fusion) sobre backbone VLM congelado Qwen2.5-VL / Qwen3.5 |
| Parametros totales | No disponible (solo se publican los módulos compresores entrenables; el backbone se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen2.5-VL / Qwen3.5) |
| Tipos de cuantizacion | No disponible (pesos del compresor en float32; el backbone admite las cuantizaciones de Qwen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (Qwen3.5) y `checkpoint.pt` en `torch.save` (Qwen2.5-VL) |

## Arquitectura y entrenamiento

CRISPR es un mecanismo de compresión de tokens visuales que se inserta entre el codificador visual y el decodificador del VLM. Consta de un módulo `TokenMixer` y un módulo `LocalC3` que incorpora un submódulo de Global Token Fusion. El diseño aplica spatial pooling refinado por contexto y conciencia de región, de modo que la información visual se condensa en un presupuesto reducido de tokens antes de pasar al LLM.

Los checkpoints de Qwen2.5-VL corresponden a la etapa 2 de entrenamiento y se seleccionaron por menor pérdida de validación. Los backbones Qwen2.5-VL y Qwen3.5 permanecen congelados; solo se entrenan los módulos CRISPR. Los checkpoints no incluyen estado de optimizador ni scheduler, únicamente los pesos necesarios para inferencia o fine-tuning posterior. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Compresión de tokens visuales con ratios configurables: 9x (bloque 3x3) y 16x (bloque 4x4) para Qwen2.5-VL; presupuestos fijos de 16, 36 o 64 tokens por imagen para Qwen3.5.
- Integración con backbones VLM de Qwen para tareas de comprensión visual, pregunta-respuesta sobre imágenes y razonamiento multimodal.
- Reducción del coste de atención y de memoria en el decodificador al disminuir la longitud de la secuencia visual.
- Compatibilidad con el pipeline de inferencia de Qwen2.5-VL (loader `create_model_v7`) y con la interfaz específica para Qwen3.5 documentada en el repositorio.
- Capacidades multilingües, tool calling, agentes y modos de razonamiento: no disponibles como características propias de CRISPR; dependen del backbone Qwen subyacente.

## Casos de uso

- Procesamiento de imágenes de alta resolución en producción: al comprimir los tokens visuales 9x o 16x, se reduce la longitud de secuencia enviada al LLM, lo que permite servir documentos escaneados o capturas de pantalla con menor VRAM y latencia.
- Análisis de vídeo o flujos de frames: el presupuesto fijo de 16-64 tokens por imagen de los checkpoints Qwen3.5 facilita procesar muchos frames por consulta sin exceder el contexto del backbone.
- Despliegue en GPUs de gama media: al aligerar la parte visual, modelos Qwen2.5-VL-3B o Qwen3.5-4B comprimidos pueden ejecutarse en tarjetas con menos memoria que la versión sin compresión.
- Sistemas de inspección visual industrial: el compresor mantiene información regional mediante el módulo de region-awareness, útil para detectar defectos en imágenes de gran tamaño donde los detalles locales importan.
- Asistentes multimodales con muchos turnos: la reducción de tokens visuales libera presupuesto de contexto para el historial conversacional en diálogos multi-turno con imágenes adjuntas.
- Investigación en eficiencia de VLMs: los checkpoints permiten reproducir los experimentos del paper y comparar ratios de compresión sobre backbones Qwen congelados sin reentrenar el modelo completo.
- Fine-tuning de compresores sobre nuevos dominios: al publicarse solo los módulos entrenables, es posible adaptar CRISPR a un dataset propio manteniendo el backbone Qwen congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Depende del backbone elegido (Qwen2.5-VL-3B, Qwen2.5-VL-7B, Qwen3.5-4B o Qwen3.5-9B) y de la cuantización aplicada al backbone; los compresores añaden una sobrecarga pequeña en float32.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de los backbones, Qwen2.5-VL-3B y Qwen3.5-4B son candidatos razonables para GPUs consumer de gama alta (por ejemplo, RTX 4090) en cuantización reducida; Qwen2.5-VL-7B y Qwen3.5-9B requerirían GPUs de datacenter como A100 o H100 para precisión completa.
- Cabe en consumer GPU: no confirmado en la información disponible; depende del backbone y la cuantización.
- Opciones de despliegue: el repositorio proporciona loaders propios (`create_model_v7` para Qwen2.5-VL y la guía `qwen35` para Qwen3.5). No se menciona compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros métodos de compresión de tokens visuales ni con VLMs de referencia.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar por separado el backbone Qwen2.5-VL o Qwen3.5 correspondiente; los checkpoints solo contienen los módulos CRISPR.
- El checkpoint 7B/9x no está disponible (se perdió antes de la publicación) y el autor no planea recuperarlo salvo reentrenamiento.
- Los checkpoints de Qwen2.5-VL están en `checkpoint.pt` (PyTorch), no en safetensors, y usan un loader específico (`create_model_v7`).
- Los pesos del compresor están en float32, lo que incrementa el tamaño en disco respecto a alternativas en menor precisión.
- La compresión de tokens visuales puede degradar tareas que dependen de detalles finos (OCR de texto pequeño, reconocimiento de objetos diminutos); no se han publicado métricas que cuantifiquen esta pérdida.
- No se especifican idiomas soportados ni sesgos conocidos; dependen del backbone Qwen subyacente.
- Licencia MIT: permite uso comercial, pero el backbone Qwen tiene su propia licencia que debe respetarse por separado.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; madurez de producción no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/Rim2000/CRISPR
- Repositorio de código: https://github.com/ZuyiZhou/CRISPR
- Guía Qwen3.5: https://github.com/ZuyiZhou/CRISPR/tree/main/qwen35
- Paper (DOI): https://doi.org/10.1145/3767308.3835007
- Qwen2.5-VL: https://github.com/QwenLM/Qwen2.5-VL
- Checkpoint Qwen3.5-4B, 16 tokens: https://huggingface.co/Rim2000/CRISPR/tree/main/qwen3.5-4b-16tokens
- Checkpoint Qwen3.5-4B, 36 tokens: https://huggingface.co/Rim2000/CRISPR/tree/main/qwen3.5-4b-36tokens
- Checkpoint Qwen3.5-4B, 64 tokens: https://huggingface.co/Rim2000/CRISPR/tree/main/qwen3.5-4b-64tokens
- Checkpoint Qwen3.5-9B, 36 tokens: https://huggingface.co/Rim2000/CRISPR/tree/main/qwen3.5-9b-36tokens
- Checkpoint Qwen3.5-9B, 64 tokens: https://huggingface.co/Rim2000/CRISPR/tree/main/qwen3.5-9b-64tokens
