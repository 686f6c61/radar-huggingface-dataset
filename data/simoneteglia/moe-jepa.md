# simoneteglia/MoE-JEPA

## Resumen

MoE-JEPA es un detector de forensia de imagen desarrollado por Simone Teglia e Irene Amerini en el ALCOR Lab de la Sapienza University of Rome. El modelo resuelve la clasificación de imágenes en tres categorías: reales, totalmente sintéticas (generadas por modelos de difusión o GAN) y manipuladas localmente (tampered). Combina una rama semántica basada en el backbone congelado V-JEPA 2 ViT-L de Meta con una rama de ruido de alta frecuencia mediante una convolución Bayar restringida, fusionando ambas representaciones con una puerta adaptativa aprendida por imagen.

La innovación principal es la sustitución de los tres últimos bloques transformer del encoder V-JEPA 2 por capas MoE residuales: un experto compartido congelado que preserva el conocimiento preentrenado y seis expertos enrutados entrenables de los que se activan los dos mejores (top-2). El modelo se presenta en el workshop AI4MFDD de ECCV 2026 y se distribuye con licencia MIT.

El checkpoint ocupa 1,9 GB y se publica como pesos PyTorch (`model_weights.pt`) junto con el código fuente (`model.py`) necesario para reconstruir la arquitectura. El modelo base es `facebook/vjepa2-vitl-fpc64-256` y el dataset de entrenamiento es `saberzl/SID_Set`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-branch: V-JEPA 2 ViT-L (congelado, últimos 3 bloques sustituidos por MoE) + BayarConv CNN para trazas de alta frecuencia, fusión gated y cabeza MLP de clasificación |
| Parametros totales | no disponible |
| Parametros activos | 1 experto compartido congelado + top-2 de 6 expertos enrutados por capa MoE (número total de parámetros no disponible) |
| Longitud de contexto | no disponible (el procesador V-JEPA 2 espera clips de 2 frames a 256x256) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (etiqueta declarada; la tarea es de clasificación visual, no lingüística) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_weights.pt`, state_dict con claves `state_dict`, `epoch`, `global_step`) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos ramas. La rama semántica parte del encoder V-JEPA 2 ViT-L congelado, cuyos tres últimos bloques transformer se reemplazan por capas MoE residuales con un experto compartido congelado y seis expertos enrutados entrenables, activando top-2 por token con temperatura de router 0,5 y una pérdida auxiliar de balanceo de 0,1. Los tokens de parche se agregan mediante pooling MIL con atención con puerta para producir el vector semántico. La rama de ruido aplica una BayarConv (predictor de píxeles con kernel restringido) seguida de una CNN ligera, capturando trazas de alta frecuencia típicas de generadores sintéticos.

La fusión es adaptativa y por imagen: un coeficiente α = sigmoid(Linear([H_semantic, H_noise])) modula la contribución de la rama de ruido sobre la semántica, y una cabeza MLP produce la clasificación de tres vías. El entrenamiento usa learning rate 1e-5, weight decay 0,05, `train_last_n_layers=3`, `unfreeze_last_n_blocks=0` y `lambda_energy=0.0`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (no procede en una tarea de clasificación).

## Capacidades

- Clasificación de imágenes en tres clases: real, totalmente sintética y manipulada localmente.
- Detección de deepfakes y de imágenes generadas por IA (image forensics).
- Detección de manipulaciones locales (tampering) sobre imágenes por lo demás reales.
- Extracción de representaciones semánticas mediante un backbone V-JEPA 2 preentrenado en vídeo.
- Análisis de trazas de alta frecuencia mediante la rama BayarConv.
- Fusión adaptativa por imagen de ambas señales mediante puerta aprendida.
- Procesamiento de imágenes individuales replicadas como clips de 2 frames para adaptarse al procesador de vídeo de V-JEPA 2.
- No soporta tool calling, function calling, agentes, generación de texto ni razonamiento multi-paso: es un clasificador de imagen.
- Capacidades multilingües no aplicables (salida de etiquetas fijas en inglés).

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes generadas por IA o manipuladas antes de su publicación, usando la salida de tres clases para distinguir entre contenido sintético íntegro y contenido real alterado.
- Verificación periodística: comprobar la autenticidad de imágenes recibidas en redacciones, aprovechando la separación entre "fully-synthetic" y "tampered" para orientar la investigación.
- Peritaje forense digital: primera pasada de triaje sobre evidencias gráficas en investigaciones, con la rama de ruido detectando rastros de generadores que la semántica sola no captura.
- Detección de fraude documental: identificar manipulaciones locales en capturas, justificantes o documentos escaneados donde solo una región ha sido alterada.
- Investigación académica en forensia multimedia: servir como baseline reproducible (código y pesos abiertos, licencia MIT) para comparar técnicas de detección de imágenes sintéticas.
- Sistemas de confianza en marketplaces: validar fotos de producto y detectar imágenes generadas que simulan artículos reales.
- Pipelines de curación de datasets: limpiar colecciones de imágenes eliminando muestras sintéticas o manipuladas antes de reutilizarlas en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 1,9 GB y el backbone V-JEPA 2 ViT-L es el componente dominante, por lo que se requiere una GPU con memoria suficiente para un ViT-L en fp32/fp16 (orientativamente 8-16 GB, sin dato confirmado por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del backbone, GPUs de clase A100, H100 o RTX 4090 son adecuadas.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 12-16 GB o más, aunque el autor no lo documenta.
- Opciones de despliegue: PyTorch nativo con `transformers` (AutoVideoProcessor) y `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador visual de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se apoya en `facebook/vjepa2-vitl-fpc64-256` (backbone V-JEPA 2 ViT-L, licencia de Meta) y en el dataset `saberzl/SID_Set`; no se han encontrado en la información disponible alternativas de detección de imágenes sintéticas con las que comparar parámetros, contexto o licencia de forma verificable.

## Limitaciones y advertencias

- No se han publicado métricas de rendimiento ni benchmarks; no es posible evaluar su precisión frente a alternativas.
- El modelo solo clasifica imágenes en tres clases; no genera texto ni explicaciones, por lo que no ofrece justificación de la predicción.
- Entrenado sobre `saberzl/SID_Set`; el rendimiento fuera de la distribución de ese dataset (nuevos generadores, compresiones agresivas, imágenes de baja resolución) no está documentado.
- Riesgo de falsos positivos y negativos inherente a la detección forense; no debe usarse como única evidencia en decisiones de moderación o peritaje.
- La rama de ruido puede degradarse con recompresión JPEG, redimensionado o postprocesado que elimine las trazas de alta frecuencia.
- La etiqueta de idioma "en" es la única declarada; no hay soporte multilingüe porque la salida es una etiqueta fija.
- Licencia MIT: permite uso comercial y modificación, pero el backbone V-JEPA 2 subyacente conserva su propia licencia de Meta, que conviene revisar antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; modelo de investigación sin validación comunitaria.
- Requiere descargar y ejecutar `model.py` del repositorio, lo que implica ejecutar código de terceros; conviene auditar el archivo antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simoneteglia/MoE-JEPA
- Código: https://github.com/ALCOR-Lab-DIAG/MoE-JEPA
- Modelo base: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- Dataset: https://huggingface.co/datasets/saberzl/SID_Set
- Laboratorio: https://alcorlab.diag.uniroma1.it/
- Contacto: teglia@diag.uniroma1.it
- Venue: Workshop AI4MFDD en ECCV 2026 (paper citado en la model card; sin URL directa disponible)
