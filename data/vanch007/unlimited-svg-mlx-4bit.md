# vanch007/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-to-SVG desarrollado originalmente por Baidu. Lo publica el usuario vanch007 y su objetivo es permitir la conversión de imágenes raster a gráficos vectoriales SVG sobre Apple Silicon sin depender de PyTorch, CUDA ni la librería transformers en tiempo de inferencia.

El modelo base emplea una arquitectura MoE derivada de DeepSeek-V2, con un total de 3.336.106.240 parámetros y aproximadamente 0,5B activos por token. Incorpora un codificador visual DeepEncoder que procesa imágenes de hasta 2048×2048 (SAMViTEncoder más CLIPVisionModel) y una torre MoE de 12 capas con 64 expertos que genera el marcado SVG token a token.

La relevancia de esta ficha reside en que es una de las pocas alternativas prácticas para ejecutar generación de SVG de alta fidelidad en un Mac con chip de la familia M, con un checkpoint de solo 2,73 GiB de pesos y velocidades de decodificación del orden de 181 tok/s en un M3 Max de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_vl_v2 / DeepSeek-V2) con DeepEncoder visual |
| Parametros totales | 3.336.106.240 (3,34B) |
| Parametros activos | ~0,5B (MoE con 64 expertos, 12 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (group_size=64); vision y embeddings sin cuantizar (bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 2,73 GiB |
| Codificador visual | DeepEncoder 2048×2048 (SAMViTEncoder + CLIPVisionModel) |
| Libreria | mlx |
| Modelo base | baidu/Unlimited-SVG |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG combina un codificador visual de alta resolución (DeepEncoder, capaz de procesar imágenes de 2048×2048 píxeles) con un decodificador de lenguaje de tipo Mixture-of-Experts heredado de la familia DeepSeek-V2: 12 capas y 64 expertos, con unos 0,5B parámetros activos sobre un total de 3,34B. El pipeline declarado es image-text-to-text y la tarea principal es la reconstrucción de imágenes como SVG válido.

Esta versión concreta es una cuantización de 4 bits realizada con MLX, con group_size=64. Una decisión técnica destacable del autor es mantener `embed_tokens` y `lm_head` en bf16 (`quantize_embeddings=False`): cuantizar los embeddings a 4 bits reduce la similitud de coseno de logits en el paso 0 a 0,787 y provoca bucles de repetición de 14.606 tokens en gráficos densos. Conservándolos en bf16 se recupera la validez XML en 5 de 5 imágenes de prueba. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de SVG a partir de imágenes raster (image-to-SVG), incluyendo logotipos geométricos, diagramas de arquitectura, insignias escénicas, gráficos densos y paneles de sistema.
- Salida en XML SVG válido: el checkpoint reporta 5/5 imágenes de prueba con XML válido.
- Procesamiento de imágenes de alta resolución (hasta 2048×2048) mediante el codificador visual DeepEncoder.
- Generación de texto condicionada por imagen (pipeline image-text-to-text).
- Decodificación en streaming (opción `--stream` en el runtime).
- Inferencia sin PyTorch, sin CUDA y sin transformers, exclusivamente con MLX sobre Apple Silicon.
- Soporte de tool calling, function calling, agentes, visión general, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vectorización de logotipos y marcas: a partir de un PNG o JPG de un logotipo geométrico, el modelo genera un SVG editable que puede incorporarse directamente a un manual de marca o a un sistema de diseño, evitando el trazado manual en Illustrator.
- Conversión de diagramas técnicos a SVG: diagramas de arquitectura o de flujo exportados como imagen pueden transformarse en SVG escalable para documentación, wikis internas o presentaciones, manteniendo la fidelidad del codificador visual de 2048×2048.
- Generación de gráficos vectoriales para informes: los gráficos densos (por ejemplo, paneles de datos) se pueden reconstruir como SVG, lo que permite reutilizarlos en publicaciones web sin pérdida de resolución.
- Automatización de activos gráficos en pipelines de diseño: integrado en un flujo de CI/CD o en un script de Python mediante la API `generate_svg`, permite procesar lotes de imágenes y producir SVG de forma desatendida en un Mac.
- Prototipado rápido en equipos de diseño sobre Apple Silicon: al no requerir GPU NVIDIA ni CUDA, diseñadores y desarrolladores pueden ejecutar el modelo localmente en un MacBook o Mac Studio con MLX, con tiempos de carga en frío de 0,653 s.
- Investigación en modelos multimodales image-to-SVG: sirve como referencia práctica para estudiar el efecto de la cuantización en embeddings y cabezas de lenguaje, comparando el checkpoint de 4 bits con el de 8 bits del mismo autor.
- Generación de iconografía y badges vectoriales: insignias escénicas y elementos gráficos simples pueden convertirse a SVG para su uso en interfaces, apps móviles o material promocional.

## Benchmarks y rendimiento

Resultados publicados por el autor en un M3 Max de 128 GB sobre un conjunto de 5 imágenes de reconstrucción SVG:

| Metrica | Valor | Notas |
|---|---|---|
| Tamano en disco / carga en frio | 2,7 GB (2,73 GiB de pesos) / 0,653 s | Frente a 6,67 GB en BF16 |
| Velocidad de decodificacion | 181,2 tok/s de media (175,3–191,2) | 50,2× más rápido que PyTorch en CPU (3,61 tok/s) |
| Velocidad de prefill | 2.318 tok/s de media (2.232–2.395) | 54,2× PyTorch en CPU (42,8 tok/s) |
| Codificacion visual (2048×2048) | 1,74 s de media (1,70–1,83) | SAMViTEncoder + CLIPVisionModel en MLX puro |
| TTFT | 2,22 s de media (2,16–2,31) | 135× más rápido que PyTorch en CPU (300,21 s) |
| Similitud de coseno de logits en paso 0 vs PyTorch | 0,8541 | Coincide con el token top-1 `` válido |
| Memoria | 8,982 GB pico MLX / 3,606 GB RSS | −81,3% RSS frente a PyTorch en CPU (19,304 GB) |
| PyTorch MPS | Falla (`NotImplementedError`) | Operación `aten::_upsample_bicubic2d_aa.out` no implementada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: pico de 8,982 GB en MLX durante la inferencia; RSS de 3,606 GB. Los pesos ocupan 2,73 GiB.
- Hardware objetivo: Apple Silicon (familia M). El autor reporta resultados en un M3 Max con 128 GB de memoria unificada.
- GPU NVIDIA: no aplicable; el modelo es MLX y no requiere CUDA. PyTorch MPS falla con `NotImplementedError` en la operación de upsample bicúbico.
- ¿Cabe en hardware de consumo? Sí, en Macs con Apple Silicon; se recomienda al menos 16 GB de memoria unificada para margen sobre el pico de 8,982 GB.
- Despliegue: runtime propio `mlx-unlimited-svg` (GitHub: vanch007/mlx-unlimited-svg), instalable con `uv` y Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: TTFT de 2,22 s, decodificación de 181,2 tok/s y prefill de 2.318 tok/s en M3 Max; la codificación visual añade 1,74 s por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| vanch007/Unlimited-SVG-MLX-4bit | 3,34B (~0,5B activos) | no disponible | MLX 4-bit (2,73 GiB) | MIT | Coseno de logits 0,8541; 181,2 tok/s en M3 Max |
| vanch007/Unlimited-SVG-MLX-8bit | 3,34B (~0,5B activos) | no disponible | MLX 8-bit (3,7 GB) | MIT | Coseno de logits 0,9967; 202,5 tok/s en M3 Max |
| baidu/Unlimited-SVG | 3,34B (~0,5B activos) | no disponible | BF16 (6,67 GB) | MIT | Modelo base original; requiere PyTorch/transformers |

No se dispone de información sobre otros modelos image-to-SVG comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits reduce la fidelidad: el coseno de logits en el paso 0 es 0,8541 frente a BF16, muy por debajo del 0,9967 del checkpoint de 8 bits. Para producción con alta exigencia de fidelidad se recomienda el checkpoint de 8 bits.
- Riesgo de bucles de repetición: si se cuantizan los embeddings, se producen bucles de hasta 14.606 tokens en gráficos densos; esta versión lo evita manteniéndolos en bf16, pero el riesgo persiste en imágenes muy complejas.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA, CUDA ni en el stack estándar de transformers.
- PyTorch MPS no es una alternativa viable: falla con `NotImplementedError` en la operación de upsample bicúbico.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar comportamiento multilingüe ni conversaciones de contexto largo.
- No se han publicado benchmarks estándar de razonamiento, código o matemáticas; el modelo está especializado en image-to-SVG y no debe usarse como modelo de propósito general.
- El modelo tiene solo 45 descargas y 0 likes en el momento de la ficha; es un checkpoint comunitario sin validación amplia por terceros.
- Licencia MIT, que permite uso comercial, pero se debe preservar la atribución al modelo upstream baidu/Unlimited-SVG.
- Riesgo de alucinación en la estructura SVG: aunque la validez XML sea alta, el contenido vectorial puede no corresponder fielmente a la imagen de entrada en casos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Unlimited-SVG-MLX-4bit
- Checkpoint de 8 bits: https://huggingface.co/vanch007/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio del runtime y benchmarks: https://github.com/vanch007/mlx-unlimited-svg
