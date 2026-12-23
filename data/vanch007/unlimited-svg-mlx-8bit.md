# vanch007/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo baidu/Unlimited-SVG, un sistema multimodal de tipo image-to-SVG especializado en reconstruir imágenes raster como código SVG vectorial. Lo publica el desarrollador vanch007 como checkpoint pre-cuantizado pensado para ejecutarse en Apple Silicon sin dependencias de PyTorch, CUDA ni transformers.

El modelo base emplea una arquitectura DeepSeek-VL v2 con un codificador visual DeepEncoder que procesa imágenes de hasta 2048×2048 y un decodificador MoE de 12 capas con 64 expertos (aproximadamente 3,34 mil millones de parámetros totales y unos 0,5 mil millones activos). La versión MLX 8-bit pesa 3,7 GB y mantiene una similitud de coseno de logits de 0,9967 frente al modelo original en bfloat16, lo que la convierte en una alternativa práctica para generar SVG de calidad desde un Mac.

Su relevancia radica en que demuestra que la conversión image-to-SVG de alta fidelidad es viable en hardware de consumo Apple con velocidades de decodificación de 202,5 tokens por segundo, muy por encima de las alternativas en CPU PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-VL v2 (DeepEncoder 2048×2048 + MoE de 12 capas y 64 expertos) |
| Parametros totales | 3,34 mil millones (modelo base) |
| Parametros activos | ~0,5 mil millones (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (group_size=64, quantize_vision=False, quantize_embeddings=True) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG sigue la arquitectura DeepSeek-VL v2, que combina un codificador visual DeepEncoder capaz de procesar imágenes de 2048×2048 con un transformer de mezcla de expertos (MoE) de 12 capas y 64 expertos. El checkpoint MLX conserva esta estructura con cuantización de 8 bits en los pesos del transformer y de los embeddings, dejando el codificador visual sin cuantizar para preservar la fidelidad de la codificación de imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización 8-bit se eligió como punto de equilibrio: mantiene una similitud de coseno de 0,9967 en el primer paso de decodificación frente al modelo bfloat16 original y acelera la decodificación unas 1,6 veces (202,5 frente a 126,9 tokens por segundo) con unos 2,56 GB menos de memoria pico en MLX.

## Capacidades

- Generación de código SVG a partir de imágenes raster (image-to-SVG).
- Reconstrucción de logotipos geométricos, diagramas de arquitectura, insignias, gráficos densos y paneles de sistema.
- Salida en XML válido (5 de 5 imágenes de prueba validadas).
- Procesamiento de imágenes de alta resolución (hasta 2048×2048) mediante el codificador visual DeepEncoder.
- Decodificación en streaming de tokens SVG.
- Inferencia pura en MLX sin necesidad de PyTorch, CUDA ni la librería transformers.
- Soporte de cuantización de embeddings y visión configurable.

## Casos de uso

- Vectorización automática de logotipos: el modelo convierte un logotipo raster en un SVG editable mediante el pipeline `generate_svg`, adecuado para equipos de diseño que necesitan recuperar activos vectoriales de archivos de baja resolución.
- Generación de diagramas de arquitectura desde capturas: con su codificador de 2048×2048 puede reconstruir diagramas técnicos complejos como SVG limpio, útil para documentación técnica y wikis internas.
- Digitalización de gráficos y charts: la suite de benchmarks incluye un gráfico denso (`04_dense_chart`), lo que lo hace apto para convertir visualizaciones de informes en SVG modificables.
- Reconstrucción de insignias y badges para interfaces: el caso `03_scenic_badge` demuestra la capacidad de generar SVG decorativos para web y aplicaciones.
- Prototipado en Mac local sin GPU dedicada: al ejecutarse en Apple Silicon con MLX (202,5 tok/s en M3 Max), permite iterar en herramientas de diseño sin depender de servicios en la nube.
- Conversión de paneles de sistema y dashboards: el caso `05_system_dashboard` lo orienta a la vectorización de interfaces de usuario para documentación o rediseño.
- Integración en pipelines de CI/CD de activos gráficos: mediante la API Python (`load_model`, `generate_svg`) se puede automatizar la vectorización por lotes de imágenes en un repositorio.

## Benchmarks y rendimiento

Resultados publicados por el autor en un M3 Max de 128 GB sobre una suite de 5 imágenes:

| Metrica | Valor | Notas |
|---|---|---|
| Velocidad de decodificacion | 202,5 tok/s (172,3 – 237,3) | 56,1× frente a PyTorch CPU (3,61 tok/s) |
| Velocidad de prefill | 2.477 tok/s (2.226 – 2.695) | 57,9× frente a PyTorch CPU (42,8 tok/s) |
| Codificacion de vision (2048×2048) | 1,64 s (1,56 – 1,70) | SAMViTEncoder + CLIPVisionModel en MLX |
| TTFT | 2,09 s (1,98 – 2,18) | 144× frente a PyTorch CPU (300,21 s) |
| Similitud de coseno de logits (paso 0) | 0,9967 | Coincide con el token `` en gráficos densos; para 4-bit se recomienda el checkpoint con `quantize_embeddings=False`.
- El modelo está optimizado exclusivamente para Apple Silicon con MLX; no se documenta soporte para CUDA ni para otros backends.
- PyTorch MPS falla en la operación `aten::_upsample_bicubic2d_aa.out`, por lo que no es una vía de ejecución viable.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- No se dispone de datos sobre la longitud de contexto máxima.
- Riesgo de alucinación en la reconstrucción de detalles finos: no se documenta evaluación de fidelidad semántica más allá de la validez XML y la similitud de logits.
- La licencia MIT permite uso comercial, pero se debe preservar la atribución al modelo upstream baidu/Unlimited-SVG.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Checkpoint 4-bit: https://huggingface.co/vanch007/Unlimited-SVG-MLX-4bit
- Repositorio GitHub del runtime: https://github.com/vanch007/mlx-unlimited-svg
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
