# vaquero-labs/quant-mini-8bit

## Resumen

quant-mini-8bit es una compilación cuantizada en formato MLX del modelo vaquero-labs/quant-mini, un ajuste fino mediante DoRA y rsLoRA sobre Qwen/Qwen3-4B-Instruct-2507. El modelo está especializado en flujos de trabajo de futuros perpetuos cuantitativos, con foco en el exchange Hyperliquid y en la mecánica de trading de derivados. Lo publica vaquero-labs bajo licencia Apache-2.0 y está pensado para ejecutarse en hardware Apple Silicon a través del framework MLX.

La relevancia de esta ficha es doble: por un lado, documenta un caso de especialización vertical de un modelo generalista de 4.022 millones de parámetros hacia un dominio financiero concreto; por otro, ilustra el flujo de cuantización afín de 8 bits con group_size=64 sobre un adaptador DoRA/rsLoRA. El resultado ocupa 4,3 GB en el repositorio y mantiene la arquitectura transformer densa del modelo base Qwen3.

El modelo no ha recibido descargas ni interacciones en el momento de la consulta, y su model card es breve. La información disponible sobre datos de entrenamiento, benchmarks y rendimiento es limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con DoRA + rsLoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 8 bits, group_size=64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (commit cdbee75f17c01a7cc42f958dc650907174af0554), un transformer denso de 4.022 millones de parámetros. Sobre esa base se aplicó un adaptador vaquero-labs/quant-mini (commit fe03be5ec12da00c44db8f4e586910577486a3ab) entrenado con DoRA (Weight-Decomposed Low-Rank Adaptation) y rsLoRA (rank-stabilized LoRA). El adaptador se fusionó con la base y el resultado se cuantizó posteriormente en formato MLX affine de 8 bits con group_size=64.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO adicionales. La especialización declarada se orienta a futuros perpetuos, la API de Hyperliquid, el dimensionamiento de posiciones y la validación de parámetros de trading. No se documentan innovaciones arquitectónicas propias más allá del pipeline de adaptación y cuantización.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Cálculo de dimensionamiento de posiciones basado en riesgo, con manejo decimal explícito.
- Comprensión de la estructura de peticiones y respuestas de la API de Hyperliquid.
- Conocimiento de mecánica de futuros perpetuos: modos de margen, tipos de orden y liquidación.
- Validación de parámetros de operación frente a las restricciones del exchange.
- Manejo de casos límite y escenarios de trading poco habituales.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Dimensionamiento de posiciones en perpetuos: el modelo traduce un presupuesto de riesgo y un precio de liquidación en un tamaño de posición con precisión decimal, útil para integrarlo en un motor de ejecución que consulte la API de Hyperliquid.
- Validación previa de órdenes: antes de enviar una orden, el modelo puede comprobar que el tick size, el apalancamiento y el modo de margen cumplen las restricciones del exchange, reduciendo rechazos en producción.
- Asistente de operaciones para mesas de trading: responde preguntas sobre tipos de orden y modos de margen en conversaciones multi-turno, como apoyo a operadores menos familiarizados con los perpetuos.
- Generación de payloads de API: a partir de una descripción en lenguaje natural, produce la estructura de petición esperada por Hyperliquid, lo que acelera la integración de nuevos endpoints.
- Documentación y formación interna: explica la mecánica de los futuros perpetuos y los casos límite (por ejemplo, cruces de margen) en un formato conversacional para material de onboarding.
- Simulación de escenarios límite: genera y razona sobre situaciones de borde en operaciones (precios extremos, tamaños mínimos) para construir tests de integración del sistema de trading.
- Automatización local en Mac: al estar en formato MLX, permite desplegar el asistente en un portátil con Apple Silicon sin depender de servicios en la nube, útil para prototipos y entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4,3 GB, coherente con pesos de 8 bits de un modelo de 4.022 millones de parámetros.
- La inferencia requiere el framework MLX, por lo que el hardware objetivo son chips de Apple (series M1, M2, M3, M4 y posteriores).
- VRAM/unified memory estimada: en torno a 5-6 GB considerando pesos, caché KV y overhead del runtime; no confirmado por el autor.
- Cabe en equipos consumer con Apple Silicon de 16 GB o más; no está pensado para GPU NVIDIA con CUDA.
- Opciones de despliegue: MLX y mlx-lm; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es específico de MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| quant-mini-8bit | 4.022 M | No disponible | Trading de perpetuos / Hyperliquid | Apache-2.0 | MLX safetensors 8 bits |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | No disponible | Generalista | Apache-2.0 | Safetensors |
| vaquero-labs/quant-mini | 4.022 M | No disponible | Trading de perpetuos (adaptador sin cuantizar) | Apache-2.0 | Safetensors (adaptador) |

La comparación con alternativas de la misma categoría (modelos financieros especializados de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano no está verificado.
- Es un ajuste fino de dominio muy estrecho: fuera de trading de perpetuos su calidad puede degradarse frente al Qwen3 base.
- Riesgo de alucinación en cifras, precios y parámetros de API; cualquier salida debe validarse contra la documentación oficial de Hyperliquid antes de usarse en producción.
- No se documentan evaluaciones de sesgo ni de seguridad; no hay garantías sobre el comportamiento en temas financieros sensibles.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El formato MLX limita el despliegue a ecosistema Apple; no es portable directamente a CUDA sin reconversión.
- No se especifica la longitud de contexto efectiva tras el ajuste fino; asumir la del modelo base sin confirmación es arriesgado.
- No debe usarse como asesor financiero ni para tomar decisiones de inversión automáticas sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/vaquero-labs/quant-mini-8bit
- Modelo base del adaptador: https://huggingface.co/vaquero-labs/quant-mini
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo intermedio citado en la model card: https://huggingface.co/UVLabs/HyperLLM-4b
