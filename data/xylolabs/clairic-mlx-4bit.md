# Xylolabs/clairic-MLX-4bit

## Resumen

Clairic MLX 4-bit es una cuantización en 4 bits del modelo multimodal Cloudflare/clairic (27B parámetros, base Qwen3.8-27B), publicada por Xylolabs y optimizada para ejecutarse con la librería MLX de Apple en chips Apple Silicon mediante `mlx-lm`. El modelo original transforma un estado textual o JSON, opcionalmente acompañado de imágenes o documentos, y un esquema de campos tipados en respuestas estructuradas con valores tipados, confianzas de extracción, probabilidades de nulo y, en el caso de estimaciones y pronósticos, cuantiles.

Esta versión 4-bit concreta el modelo a un repositorio de 17,9 GB (frente a los 28,58 GB de la variante 8-bit del mismo autor) y elimina la torre de visión y la cabeza de scoring del modelo original, por lo que es un modelo solo de texto. Según la model card, la cuantización mixta en 4 bits mantiene una divergencia KL media de 0,0121 en WikiText-2 y una concordancia top-1 del 94,8 % frente al modelo BF16 de texto, lo que la hace relevante para desplegar extracción estructurada y pronóstico en equipos Apple sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B), cuantizado a 4 bits; en esta variante solo texto, sin torre de visión ni cabeza de scoring |
| Parámetros totales | 27B (según la model card del modelo base Cloudflare/clairic) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los benchmarks de cuantización se midieron a 512 tokens de contexto) |
| Tipos de cuantización | 4-bit mixta (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic es un modelo multimodal de 27B parámetros construido sobre Qwen3.8-27B, con torre de visión y una cabeza de scoring que produce confianzas de extracción, probabilidades de nulo y cuantiles opcionales para estimaciones y pronósticos. El modelo original se ejecuta con PyTorch y Transformers, y usa `xgrammar` como procesador de logits para imponer restricciones de esquema en la generación. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La versión Xylolabs MLX 4-bit es una conversión a MLX para `mlx-lm` (versión 0.32.2) que conserva únicamente el modelo de texto: elimina la torre de visión y la cabeza de scoring. La cuantización es mixta en 4 bits y fue revisada el 2 de diciembre de 2026, sustituyendo los pesos 4-bit anteriores y reduciendo la divergencia KL en WikiText-2 de 0,0306 a 0,0121. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y extracción de campos tipados (texto, números, fechas, listas, nulos) a partir de un estado y un esquema de campos.
- Estimación numérica con rangos declarados y pronóstico de series con horizonte e intervalo, con cuantiles opcionales.
- En el modelo base: entrada de imágenes (PIL o base64) y documentos PDF embebidos. En esta variante MLX 4-bit, solo texto, al haberse eliminado la torre de visión.
- Salida estructurada con información de confianza de extracción y probabilidades de nulo en el modelo base; en esta variante, al eliminarse la cabeza de scoring, no se garantiza esa información.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Extracción estructurada de facturas y recibos: a partir de texto OCR o transcripciones, el modelo devuelve campos tipados como proveedor, fecha, total e ítems según un esquema declarado, útil en pipelines de contabilidad automatizada.
- Procesamiento de formularios y documentos administrativos: con un esquema de campos por tipo de documento, se obtienen valores normalizados (fechas ISO, números con decimales) listos para insertar en bases de datos.
- Pronóstico de demanda a corta distancia: declarando un campo de tipo `forecast` con horizonte e intervalo, el modelo genera trayectorias de pronóstico a partir de series históricas cortas, adecuado para planificación de inventario en PYMEs.
- Estimación de magnitudes con rango: para valores inciertos (precios, cantidades), el campo `estimate` con mínimo y máximo acota la respuesta y, en el modelo base, devuelve cuantiles.
- Ejecución local en Mac con Apple Silicon: al estar en formato MLX 4-bit y pesar 17,9 GB, permite inferencia en equipos con memoria unificada de 32 GB o superior sin GPU dedicada, útil para prototipado y entornos con requisitos de privacidad.
- Enrutamiento y normalización de datos en pipelines ETL: el modelo convierte texto libre en JSON tipado conforme a un esquema, lo que facilita la validación posterior con herramientas estándar.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo BF16 de texto a 512 tokens de contexto (divergencia KL media y concordancia top-1):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit mixta | 17,83 GB | 0,012139 | 94,765 % | 0,079188 | 91,510 % | 0,028625 | 94,412 % |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001003 | 98,230 % | 0,009460 | 97,858 % | 0,001054 | 98,451 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 17,9 GB en pesos 4-bit; se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon para cargar el modelo y dejar margen para el contexto y la caché KV.
- GPU recomendadas: chips Apple Silicon (series M con memoria unificada); el formato MLX no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple con 32 GB o más de memoria unificada; no aplica a RTX 4090 u otras GPU NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2) mediante `mlx_lm.generate`; el modelo base Cloudflare/clairic se ejecuta con PyTorch y Transformers en CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-MLX-4bit | 27B | No disponible | KL WikiText-2 0,0121; top-1 94,8 % | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/clairic-MLX-8bit | 27B | No disponible | KL WikiText-2 0,0010; top-1 98,2 % | Apache-2.0 | Hugging Face, MLX |
| Cloudflare/clairic | 27B | No disponible | Modelo BF16 de referencia; multimodal completo | Apache-2.0 | Hugging Face, PyTorch/Transformers |
| Cloudflare/clairic-flash | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Esta variante elimina la torre de visión y la cabeza de scoring: no procesa imágenes ni devuelve confianzas, probabilidades de nulo ni cuantiles, a diferencia del modelo base.
- La cuantización 4-bit introduce degradación medible: la divergencia KL en el conjunto Chat (0,0792) es notablemente mayor que en WikiText-2 (0,0121), con top-1 del 91,5 %; para tareas sensibles a la precisión, la variante 8-bit es más fiable.
- Los benchmarks de cuantización se midieron a 512 tokens de contexto; el comportamiento a contextos más largos no está documentado.
- Riesgo de alucinación en extracción de campos cuando el estado de entrada es ambiguo o incompleto; sin la cabeza de scoring no hay señal de confianza para filtrar extracciones dudosas.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está verificado.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los archivos LICENSE y NOTICE del repositorio.
- El formato MLX limita el despliegue a ecosistema Apple; para servidores con GPU NVIDIA debe usarse el modelo base en PyTorch/Transformers.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 27B procede de la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Variante 8-bit: https://huggingface.co/Xylolabs/clairic-MLX-8bit
- Modelo Clairic Flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/clairic-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
