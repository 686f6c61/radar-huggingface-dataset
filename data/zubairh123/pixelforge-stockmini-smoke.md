# zubairH123/PixelForge-StockMini-Smoke

## Resumen
PixelForge-StockMini-Smoke es un modelo de difusión condicional (DDPM en espacio de píxeles) desarrollado por Syed Zubair Hussain Shah (usuario zubairH123) como línea base de investigación reproducible para tareas de restauración de imagen y superresolución. Se trata de un modelo extremadamente pequeño (415.395 parámetros, 1,67 MB en safetensors) escrito desde cero en PyTorch, sin VAE ni backbone preentrenado, con un pipeline completo de entrenamiento, muestreo y evaluación publicado junto a los pesos.

El modelo opera a resolución 64×64 RGB con 200 pasos de difusión en entrenamiento y muestreo DDIM de 25 pasos en evaluación. La condicionamiento textual se realiza mediante hashing BLAKE2b de palabras sobre un vocabulario de 2.048 tokens, sin tokenizador externo. Fue entrenado durante solo 36 pasos de optimización en CPU sobre el dataset PixelForge Stock-15, por lo que su propósito es servir como punto de partida didáctico y no como generador de imágenes en producción.

Su relevancia actual radica en que ofrece un pipeline de difusión completo en aproximadamente 115 líneas de Python, con datos, scripts y logs de entrenamiento publicados, lo que facilita la reproducción y la comparación de experimentos en entornos gratuitos como Kaggle o Colab.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PixelDDPM: DDPM condicional en espacio de píxeles (sin VAE ni backbone preentrenado) |
| Parámetros totales | 415.395 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionamiento textual por hashing de palabras, vocabulario de 2.048 tokens) |
| Tipos de cuantización | no disponible (pesos en safetensors de 1,67 MB; ejecutable en CPU o CUDA) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | safetensors (model.safetensors) y checkpoints .pt de train.py |

## Arquitectura y entrenamiento
PixelDDPM es un modelo de difusión denoising probabilístico (DDPM) que opera directamente en espacio de píxeles, sin codificador VAE ni backbone preentrenado. Trabaja a resolución 64×64 RGB con 200 pasos de difusión durante el entrenamiento y emplea muestreo DDIM de 25 pasos en la evaluación. La condición textual se introduce mediante hashing BLAKE2b de palabras a un vocabulario de 2.048 tokens, sin tokenizador externo, lo que permite generar o refinar imágenes a partir de una instrucción en texto.

El entrenamiento se realizó sobre el dataset PixelForge Stock-15 (split de test con 2 fotos) durante solo 36 pasos de optimización en CPU, como ejecución de tipo smoke. La model card indica explícitamente que el checkpoint no ha aprendido a eliminar ruido y que sus muestras permanecen cercanas al ruido, por lo que no supera la línea base bicúbica. El pipeline completo (datos, entrenamiento, muestreo, evaluación y exportación) está publicado en aproximadamente 115 líneas de Python, con scripts train.py, infer.py y evaluate.py, y logs como training_history.json y metrics.json.

## Capacidades
- Generación de imagen a partir de texto (caption-to-image), marcada como experimental en la model card.
- Refinamiento de imagen a partir de una entrada degradada (8× downsampled).
- Superresolución 2×.
- Inpainting opcional mediante máscara (blanco = regenerar).
- Condicionamiento textual por hashing de palabras (vocabulario de 2.048 tokens, sin tokenizador externo).
- Ejecución automática en CPU o CUDA.
- Exportación a safetensors y checkpoints .pt.
- Evaluación reproducible con métricas PSNR y MSE de predicción de ruido.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio más allá del pipeline de imagen descrito.

## Casos de uso
- Aprendizaje de pipelines de difusión: el modelo permite leer un pipeline DDPM completo (datos, entrenamiento, muestreo, evaluación y exportación) en unas 115 líneas de Python, útil para quienes quieren entender la mecánica de la difusión condicional sin depender de librerías de alto nivel.
- Reproducción de experimentos en GPU gratuita: los scripts train.py y evaluate.py permiten entrenar desde cero en Kaggle o Colab y comparar resultados contra una línea base publicada con split fijo y métricas registradas.
- Investigación en restauración de imagen: sirve para probar ideas de refinamiento y superresolución sobre un dataset pequeño con procedencia limpia (PixelForge Stock-15) y un split de test fijo de 2 fotos.
- Evaluación comparativa de baselines: al publicar metrics.json, per_task.jsonl y PNGs de entrada, predicción y objetivo, permite comparar directamente cualquier variante contra el checkpoint smoke.
- Docencia y formación técnica: adecuado para explicar el funcionamiento de DDPM, el muestreo DDIM y la condicionalidad textual por hashing en un entorno controlado y de bajo coste computacional.
- Prototipado de inpainting: el argumento --mask de infer.py permite experimentar con máscaras de regeneración en imágenes de 64×64 antes de escalar a modelos mayores.
- Validación de infraestructura de despliegue: al ejecutarse en CPU o CUDA sin dependencias de diffusers, sirve para probar pipelines de inferencia propios y flujos de exportación a safetensors.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (no verificados). Evaluación sobre el split de test de PixelForge Stock-15 (2 fotos retenidas, 6 filas de tarea, 4 pares de restauración), semilla 123, muestreo DDIM de 25 pasos.

| Métrica | Este checkpoint | Línea base bicúbica | Mejor |
|---|---:|---:|---|
| PSNR de restauración (dB) | 8,53 | 40,91 | mayor |
| MSE de predicción de ruido, todas las tareas | 0,439 | n/a | menor |
| · caption-to-image | 0,443 | n/a | menor |
| · refinement | 0,347 | n/a | menor |
| · super-resolution | 0,527 | n/a | menor |

Resultados por muestra:

| Foto de test | Tarea | PSNR modelo | PSNR bicúbico |
|---|---|---:|---:|
| Fotógrafo con cámara | refinement | 10,23 dB | 28,76 dB |
| Fotógrafo con cámara | super-resolution | 10,14 dB | 53,12 dB |
| Hubble deep field | refinement | 6,91 dB | 28,66 dB |
| Hubble deep field | super-resolution | 6,85 dB | 53,08 dB |

La model card aclara que tras 36 pasos en CPU el modelo no ha aprendido a eliminar ruido y que la línea base bicúbica gana por unos 32 dB. No se han medido FID, puntuaciones de preferencia humana ni comparaciones con generadores comerciales.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo pesa 1,67 MB en safetensors y 415.395 parámetros, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el autor indica ejecución automática en CPU o CUDA. Cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: infer.py incluido en el repositorio (PyTorch + safetensors + Pillow + NumPy + huggingface_hub). No carga mediante AutoPipeline de diffusers ni tiene widget de Inference API alojado, al ser una arquitectura personalizada.
- Latencia y throughput estimados: no disponibles. El entrenamiento smoke se realizó en 36 pasos de optimización en CPU; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye comparaciones con otros modelos de difusión de tamaño o tarea comparable. La única referencia cuantitativa es la línea base bicúbica incluida en los benchmarks del propio autor.

## Limitaciones y advertencias
- El checkpoint fue entrenado solo 36 pasos en CPU y no ha aprendido a eliminar ruido; sus muestras permanecen cercanas al ruido y no supera la línea base bicúbica (8,53 dB frente a 40,91 dB de PSNR).
- No es un modelo de producción: la model card lo describe explícitamente como línea base de aprendizaje e investigación.
- La evaluación se realizó sobre solo 2 fotos retenidas y 4 pares de restauración, por lo que las métricas tienen una validez estadística muy limitada.
- El condicionamiento textual por hashing de palabras a un vocabulario de 2.048 tokens limita la expresividad de las instrucciones; no hay tokenizador semántico.
- La generación caption-to-image está marcada como experimental.
- El idioma soportado es únicamente inglés.
- PSNR mide similitud de píxeles, no calidad percibida; no se han medido FID ni preferencia humana.
- Al ser una arquitectura personalizada, no es compatible con AutoPipeline de diffusers ni con el widget de Inference API de Hugging Face.
- Licencia MIT para código y pesos, sin restricciones conocidas para uso comercial, aunque el estado del checkpoint lo desaconseja en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zubairH123/PixelForge-StockMini-Smoke
- Perfil del autor en Hugging Face: https://huggingface.co/zubairH123
- Repositorio GitHub: https://github.com/Zubair-hussain/Pixel-Forge-Stock
- Perfil de Kaggle: https://www.kaggle.com/zubairhussain786
- Página del proyecto: https://zubair-hussain.github.io/Pixel-Forge-Stock/
- Dataset PixelForge Stock-15: https://huggingface.co/datasets/zubairH123/PixelForge-Stock15-Smoke
- Tarea de Kaggle Benchmarks (enlace truncado en la model card): https://ww
