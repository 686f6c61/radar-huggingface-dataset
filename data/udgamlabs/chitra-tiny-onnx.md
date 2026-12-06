# udgamlabs/Chitra-Tiny-ONNX

## Resumen
Chitra-Tiny-ONNX es la exportación a formato ONNX del modelo de generación de imágenes Chitra Tiny, desarrollado por Udgam Labs. Se trata de un modelo text-to-image de 212 millones de parámetros entrenado desde cero, capaz de generar imágenes de 256×256 píxeles, y que en esta versión se ha empaquetado para ejecutarse íntegramente en el navegador mediante WebGPU y ONNX Runtime Web. El repositorio incluye el transformer de difusión, el codificador de texto (flan-t5-base), el decodificador VAE (sd-vae-ft-mse) y un clasificador de seguridad NSFW, todos en ONNX.

La relevancia de esta ficha radica en su enfoque de despliegue: no requiere servidor ni GPU dedicada, ya que todo el pipeline corre en el dispositivo del usuario a través de WebGPU. Esto lo convierte en un caso de estudio interesante para inferencia de difusión en el edge, con un tamaño total de repositorio de 0,8 GB y pesos almacenados en 16 bits pero computados en 32 bits.

La arquitectura subyacente es un diffusion transformer con rectified flow, entrenado desde cero (no es un fine-tune de Stable Diffusion), con un contexto de texto de 77 tokens y un espacio latente de 4×32×32. La licencia Apache-2.0 facilita su uso comercial, aunque las limitaciones de resolución y el estado temprano del proyecto deben tenerse en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con rectified flow |
| Parametros totales | 212M (transformer principal); pipeline completo ~ varios cientos de M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto |
| Tipos de cuantizacion | Pesos en FP16 (computo en FP32); safety.onnx cuantizado a 8 bits (dynamic quantization) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18) |

## Arquitectura y entrenamiento
El modelo principal es un diffusion transformer de 212M de parámetros entrenado desde cero con rectified flow, según indica la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El pipeline completo combina este transformer con un codificador de texto flan-t5-base (220 MB en ONNX), un decodificador VAE sd-vae-ft-mse (99 MB) y un clasificador NSFW Falconsai/nsfw_image_detection cuantizado a 8 bits (87 MB).

La innovación técnica destacable es la exportación a ONNX con opset 18, donde la RMSNorm del transformer se reescribe como operaciones planas para el exportador, manteniendo la misma matemática. Los pesos se almacenan en 16 bits y se convierten a 32 bits al cargar, porque el cómputo en 16 bits desborda en el transformer. El sampler utiliza pasos Euler desde ruido (t=1) hasta imagen (t=0) con guidance negativo, y el VAE espera el latente ya dividido por 0,18215.

## Capacidades
- Generación de imágenes text-to-image a 256×256 píxeles.
- Inferencia en navegador mediante WebGPU y ONNX Runtime Web (Chrome/Edge recientes en escritorio, Safari 26).
- Ejecución en Python con ONNX Runtime (CPU) para integración en pipelines.
- Guidance negativo mediante prompt negativo (clasifier-free guidance).
- Verificación de seguridad integrada mediante clasificador NSFW (normal/nsfw).
- Tokenizador flan-t5-base con padding y truncado a 77 tokens.
- No soporta tool calling, agentes, visión ni audio (es un modelo de generación de imágenes).
- Capacidades multilingües limitadas al inglés.

## Casos de uso
- Generación de imágenes en el navegador sin servidor: ideal para demos interactivas donde el usuario escribe un prompt y ve el resultado en su dispositivo, aprovechando WebGPU para evitar costes de infraestructura.
- Prototipado rápido de ideas visuales: con 50 pasos y guidance 7, se pueden generar bocetos de 256×256 para validar conceptos antes de usar modelos de mayor resolución.
- Aplicaciones educativas de difusión: el código público (`chitra.js`) y el pipeline ONNX permiten estudiar el funcionamiento de un diffusion transformer desde cero en un entorno controlado.
- Integración en herramientas de escritorio con Python: usando ONNX Runtime y el sampler incluido, se puede incorporar generación de imágenes en aplicaciones locales sin dependencia de la nube.
- Filtrado de contenido en demos públicas: el clasificador safety.onnx permite bloquear imágenes NSFW antes de mostrarlas, junto con la lista de palabras bloqueadas de udgamlabs.com.
- Investigación en eficiencia de inferencia: el modelo sirve como banco de pruebas para comparar latencia y precisión entre WebGPU, CPU y diferentes backends de ONNX Runtime.
- Generación de assets de baja resolución para juegos o UI: imágenes de 256×256 útiles como placeholders o texturas simples en prototipos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible, ya que es un modelo de generación de imágenes. Sin embargo, la model card reporta métricas de fidelidad de la exportación:

| Prueba | Resultado |
|---|---|
| Error relativo por archivo vs PyTorch float32 (CPU) | ≤ 0,09% |
| Latentes finales en Chrome/WebGPU vs PyTorch (4 prompts, 50 pasos, guidance 7) | dentro de 0,15% |
| PSNR de imágenes generadas | 59,1–61,5 dB |
| Diferencia máxima de píxel | 2–11 de 255 (sin diferencia visible) |
| Probabilidades del clasificador de seguridad vs PyTorch | dentro de 0,00002 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el transformer ONNX ocupa 425 MB, el text encoder 220 MB y el VAE 99 MB, por lo que en FP32 se requiere aproximadamente 1–1,5 GB de memoria para el pipeline completo.
- GPU recomendadas: cualquier GPU compatible con WebGPU (integrada o dedicada) para navegador; para Python, CPU es suficiente pero lento.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos 2 GB de VRAM; también en GPUs integradas vía WebGPU.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime Python (CPU/GPU), sin soporte nativo para vLLM, llama.cpp, Ollama o TGI (no aplicables a difusión).
- Latencia y throughput: no disponibles en la información proporcionada; la model card indica que sin WebGPU (CPU backend en navegador) los archivos funcionan pero son mucho más lentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto texto | Resolución | Licencia | Despliegue |
|---|---|---|---|---|---|
| Chitra-Tiny-ONNX | 212M | 77 tokens | 256×256 | Apache-2.0 | ONNX, WebGPU, navegador |
| Stable Diffusion 1.5 | ~860M UNet | 77 tokens | 512×512 | CreativeML OpenRAIL-M | PyTorch, Diffusers, ONNX |
| SD-Turbo / SDXL-Turbo | ~860M–2.6B | 77 tokens | 512×512 | OpenRAIL++ | PyTorch, Diffusers |

Chitra-Tiny-ONNX es sustancialmente más pequeño que Stable Diffusion 1.5 y genera menor resolución, pero su ventaja es la ejecución en navegador sin servidor y su licencia Apache-2.0 permisiva. No se dispone de comparativas de calidad visual en la información proporcionada.

## Limitaciones y advertencias
- Resolución limitada a 256×256 píxeles, insuficiente para producción de alta calidad.
- Entrenado desde cero y de tamaño reducido (212M), por lo que la calidad y coherencia semántica probablemente sean inferiores a modelos más grandes; no se aportan métricas de calidad subjetiva.
- Solo soporta inglés; prompts en otros idiomas pueden degradar el resultado.
- El clasificador de seguridad solo se validó numéricamente con imágenes normales, no se verificó su capacidad real de detectar contenido inseguro.
- La semilla no produce la misma imagen que el código PyTorch original, ya que los números aleatorios difieren.
- Sin WebGPU, la inferencia en navegador es mucho más lenta.
- Riesgo de alucinación visual y sesgos del dataset de entrenamiento no documentados.
- Licencia Apache-2.0 permite uso comercial, pero los modelos de terceros incluidos (flan-t5-base Apache-2.0, sd-vae-ft-mse MIT, Falconsai Apache-2.0) deben respetarse por separado.
- El repositorio tiene pocas descargas (73) y 0 likes, lo que sugiere un proyecto emergente con poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/udgamlabs/Chitra-Tiny-ONNX
- Modelo base: https://huggingface.co/udgamlabs/Chitra-Tiny
- Código del sampler: https://huggingface.co/udgamlabs/Chitra-Tiny/blob/main/chitra_tiny.py
- Demo en navegador: https://udgamlabs.com/models/chitra-tiny#try
- Codigo JS de la demo: /models/chitra-tiny/chitra.js
- Text encoder: https://huggingface.co/google/flan-t5-base
- VAE decoder: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Clasificador de seguridad: https://huggingface.co/Falconsai/nsfw_image_detection
- Port comunitario previo: https://huggingface.co/mrfakename/Chitra-Tiny-ONNX
