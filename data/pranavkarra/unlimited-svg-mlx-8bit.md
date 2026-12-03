# pranavkarra/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG es un modelo multimodal de Baidu (equipo ERNIE Multimodal) que convierte imágenes en código SVG estructurado y editable. La versión aquí descrita es una conversión no oficial a MLX con cuantización de 8 bits, publicada por el usuario pranavkarra para ejecución en Apple Silicon. El modelo base es un MoE de 3.300 millones de parámetros construido sobre DeepSeek-OCR, con aproximadamente 500 millones de parámetros activos por token.

La relevancia de esta conversión radica en que permite ejecutar localmente en un Mac con chip de la serie M una tarea de vectorización de imágenes que normalmente requiere GPU dedicada. El autor reporta que la variante de 8 bits mantiene una calidad prácticamente idéntica al modelo bf16 original (acuerdo de siguiente token del 97,1 % frente al 97,6 % del propio bf16) y ofrece una velocidad de decodificación de 225 tokens por segundo en un M5 Pro, frente a 136 del bf16.

Esta ficha documenta exclusivamente la conversión MLX de 8 bits. La arquitectura, los datos de entrenamiento y las capacidades heredan del modelo original de Baidu, aunque la información disponible sobre el entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre DeepSeek-OCR (encoder de visión SAM + CLIP, LLM DeepSeek-V2 MoE) |
| Parametros totales | 3.336.106.240 (~3,3 B) |
| Parametros activos | ~0,5 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, group size 64 (LLM); encoders de visión y router MoE en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 3,9 GB |

## Arquitectura y entrenamiento

El modelo combina dos encoders de visión (SAM y CLIP) con un transformer MoE de tipo DeepSeek-V2 como decodificador de lenguaje. La ruta de visión se ejecuta una vez por imagen y proyecta las características al espacio del LLM. La variante original de Baidu procesa una vista global de 2048×2048 sin tiling, a diferencia de DeepSeek-OCR estándar, y genera SVG con `viewBox="0 0 1024 1024"` que cubre el cuadrado rellenado.

Esta conversión MLX cuantiza a 8 bits afín (group size 64) el modelo de lenguaje: atención, expertos compartidos y enrutados (`SwitchGLU`), embeddings de tokens y `lm_head`. Los encoders de visión, el proyector visión-lenguaje y el router MoE se mantienen en bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Conversión de imagen a SVG: genera código vectorial estructurado y editable a partir de fotografías, ilustraciones, diagramas, gráficos y mapas.
- Reproducción de geometría y texto: adecuado para dibujos CAD, diagramas técnicos y gráficos donde importa la exactitud de las formas y las etiquetas.
- Salida de hasta 30.000 tokens por imagen, necesaria para escenas complejas (una fotografía de paisaje puede requerir 16.000-20.000 tokens).
- Preprocesado oficial integrado: corrección EXIF, aplanado de alfa sobre blanco y relleno a 2048×2048 con gris.
- Decodificación determinista con temperatura 0 para contenido técnico; temperatura 0,5-0,8 para escenas naturales y evitar bucles repetitivos.
- No se documentan tool calling, capacidades de agente, modo thinking ni soporte multilingüe explícito.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo convierte un PNG o JPG en SVG editable, lo que permite a diseñadores modificar trazados y colores sin redibujar a mano. La temperatura 0 garantiza geometría reproducible.
- Digitalización de diagramas técnicos y CAD: para planos, esquemas de circuitos o diagramas de flujo, la decodificación greedy preserva la exactitud de líneas y etiquetas, y el SVG resultante se integra en herramientas de edición vectorial.
- Reconstrucción de gráficos y charts: a partir de una captura de un gráfico de líneas (unos 3.000 tokens de salida), se obtiene un SVG con ejes y series que puede reutilizarse en informes o publicaciones.
- Conversión de mapas de transporte: mapas ilustrados de metro o autobús (6.000-8.000 tokens) se transforman en SVG escalable para señalética o aplicaciones web.
- Ilustración isométrica a vector: ilustraciones (5.000-7.000 tokens) se vectorizan para impresión a gran formato o animación web, donde el raster pierde calidad.
- Procesado por lotes en estación de trabajo Mac: con 225 tok/s de decodificación y 3,9 GB en disco, un M5 Pro puede vectorizar colecciones de imágenes en local sin depender de servicios en la nube, útil para equipos con requisitos de privacidad.
- Prototipado rápido en investigación: al ser una conversión MLX ligera, sirve para experimentar con pipelines imagen-a-SVG y comparar variantes de cuantización sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados del autor en Apple M5 Pro (48 GB), mlx 0.32.5, mlx-vlm 0.8.1, decodificación greedy, `max_tokens=30000`, sobre cuatro imágenes de prueba (foto de paisaje, ilustración isométrica, gráfico de líneas y mapa de transporte):

| Variante | Tamano | SVG valido | tok/s decodificacion | Memoria pico | SSIM vs entrada | Acuerdo de token vs bf16 |
|---|---|---|---|---|---|---|
| bf16 | 6,7 GB | 4/4 | 136 | 14,1 GB | 0,757 | 0,976 (ruido de base) |
| 8 bits (este repo) | 3,9 GB | 4/4 | 225 | 11,4 GB | 0,741 | 0,971 |
| Mixta 4/8 (expertos 4 bits) | 2,7 GB | 4/4 | 228 | 10,2 GB | 0,742 | 0,944 |
| 6 bits | 3,2 GB | 2/4 (2 bucles) | 189 | 10,6 GB | 0,738 | 0,955 |
| 4 bits | 2,5 GB | 2/4 (1 bucle) | 250 | 9,9 GB | 0,699 | 0,892 |
| NVFP4 | 2,5 GB | 1/4 (2 bucles) | 218 | 9,9 GB | 0,719 | 0,898 |
| bf16 en NVIDIA L4 (vLLM) | – | 3/4 | 146 | – | 0,738 | – |

Por imagen, la velocidad de decodificación de 8 bits frente a bf16 es: foto 180 vs 115 tok/s, ilustración 237 vs 151, gráfico 253 vs 138, mapa 231 vs 138. El prefill tarda aproximadamente 1 segundo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el pico está dominado por el encoder de visión a 2048², por lo que incluso las variantes de 4 bits necesitan unos 10 GB. Se recomienda 16 GB o más.
- En un Mac de 16 GB puede ser necesario elevar el límite de memoria GPU: `sudo sysctl iogpu.wired_limit_mb=12288`.
- GPU recomendadas: Apple Silicon de la serie M (probado en M5 Pro de 48 GB). No se documenta soporte para GPU NVIDIA o AMD en esta conversión.
- Cabe en GPU de consumo Apple; no aplica a RTX 4090 u otras GPU discretas por ser formato MLX.
- Despliegue: MLX con la librería mlx-vlm 0.8.1 (probado con mlx 0.32.5). El modelo base bf16 puede servirse con vLLM en NVIDIA L4.
- Latencia y throughput: 225 tok/s de decodificación en M5 Pro, con prefill de ~1 s. Una foto de paisaje (16.000-20.000 tokens) tarda del orden de 70-90 s de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG MLX 8 bits (este) | 3,3 B (0,5 B activos) | no disponible | Imagen a SVG | MIT | Hugging Face, MLX |
| baidu/Unlimited-SVG (bf16) | 3,3 B (0,5 B activos) | no disponible | Imagen a SVG | MIT | Hugging Face |
| DeepSeek-OCR | no disponible | no disponible | OCR y comprensión de documentos | no disponible | Hugging Face |

La comparación con otras alternativas de vectorización (por ejemplo, modelos dedicados de imagen a SVG) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Bucles degenerativos: las variantes de 6 bits, 4 bits y NVFP4 producen repeticiones degeneradas bajo decodificación greedy; solo 8 bits y la mixta 4/8 mantienen 4/4 SVG válidos.
- Sensibilidad al prompt: la API CLI de mlx-vlm 0.8.1 añade un prefijo `<image>\n` que duplica el token de imagen y desvía la salida; debe usarse la API de Python con el prompt exacto `<image> SVG:`.
- Temperatura: con temperatura 0 en escenas naturales pueden aparecer bucles; se recomienda 0,5-0,8 para fotos.
- Formato de salida: el SVG usa `viewBox="0 0 1024 1024"` sobre el cuadrado rellenado a 2048²; hay que recortar las bandas grises para recuperar la relación de aspecto original.
- Idiomas: no se documenta soporte multilingüe; el texto dentro de las imágenes puede no reproducirse correctamente en idiomas distintos del inglés.
- Sesgos y alucinación: no hay información publicada sobre sesgos; como modelo generativo, puede inventar elementos ausentes en la imagen de entrada.
- Licencia MIT: permite uso comercial, pero al ser una conversión no oficial, la responsabilidad sobre el modelo base recae en Baidu.
- Solo Apple Silicon: el formato MLX no es portable a GPU NVIDIA o entornos de servidor x86 sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranavkarra/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- DeepSeek-OCR (arquitectura de referencia): no disponible enlace directo en la información proporcionada.
