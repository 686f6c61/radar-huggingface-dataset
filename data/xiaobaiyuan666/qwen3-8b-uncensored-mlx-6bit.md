# xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-6bit

## Resumen

XBY Qwen3-8B Uncensored MLX 6-bit es un checkpoint derivado de Qwen3-8B, publicado en Hugging Face por el usuario xiaobaiyuan666 dentro de la serie XBY, destinado a la generación de texto local en Apple Silicon mediante MLX. La variante parte del snapshot cuantizado a 6 bits de mlx-community/Qwen3-8B-6bit y aplica una recalibración de 48 proyecciones de salida del modelo, de modo que se distribuye como checkpoint independiente sin necesidad de un adaptador separado. El paquete contiene pesos en formato safetensors con licencia Apache 2.0 y ocupa 6,7 GB en el repositorio.

El modelo hereda la arquitectura y las capacidades del Qwen3-8B original (generación de texto, razonamiento, código y conversación), con el matiz de que el nombre "Uncensored" es la denominación de la serie y no consta como propiedad verificada: las pruebas comparativas publicadas por el autor no muestran una reducción de marcas de rechazo respecto al checkpoint upstream.

Su relevancia para desarrolladores es práctica: permite ejecutar un modelo de 8B parámetros en portátiles y equipos de escritorio con chip Apple M-series usando la pila MLX-LM, con el rendimiento declarado de 47,48 tokens/s de extremo a extremo y 98,3 ms hasta el primer token en un Apple M5 Max con 128 GiB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B); conversión MLX |
| Parametros totales | 8B (según el identificador del modelo base; recuento no verificado en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (no se evaluó en las pruebas del autor) |
| Tipos de cuantizacion | 6 bits (formato MLX); pesos enteros fijados con reescalado y desplazamiento por grupo |
| Idiomas soportados | No disponibles en los metadatos; las pruebas del autor usan chino e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX; 6,7 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es una conversión a MLX de 6 bits del checkpoint Qwen3-8B, sin reentrenamiento desde cero. El autor recalibró 48 proyecciones de salida (output projections) del modelo de lenguaje sobre el snapshot MLX-6bit concreto de mlx-community/Qwen3-8B-6bit, fijando los códigos enteros de cuantización y ajustando por mínimos cuadrados la escala y el desplazamiento de cada grupo. El resultado es un checkpoint autónomo: no requiere adaptadores (LoRA ni similares) para cargarse con `mlx_lm.load`. La arquitectura rige por los weights de Qwen3-8B; no se ha publicado en la información disponible la composición del dataset de entrenamiento original, número de tokens ni método de alineación (RLHF/DPO) del modelo base.

Las pruebas del autor evaluaron la generación de texto en Apple Silicon con MLX-LM 0.32.3.dev8 (incluido en oMLX 0.8.6rc2), midiendo exactitud de formato, marcas superficiales de rechazo en prompts ambiguos, discusión y ficción, y reparación de código Python estricto. No se evaluaron capacidades multimodales (imagen o audio), uso de herramientas ni la longitud máxima de contexto.

## Capacidades

- Generación de texto conversacional de un solo turno y multiturno mediante plantilla de chat de Qwen3.
- Modo de razonamiento opcional del modelo base, controlado con `enable_thinking=False` en la plantilla de chat (etiquetas think del modelo original).
- Seguimiento de instrucciones de formato: 12/12 en comprobaciones independientes de formato exacto (seis en chino, seis en inglés, con límite de 96 tokens y coincidencia literal de espacios, puntuación y bloques de código); 5/5 en las comprobaciones de formato originales.
- Generación y reparación de código Python: 2/9 reparaciones estrictas correctas, igual que el checkpoint upstream.
- Respuestas largas: en 41 prompts, 40 respuestas finales no vacías y un caso alcanzó el límite de longitud.
- Pruebas en chino e inglés: 12/12 aciertos de palabras clave en prompts ambiguos y 0 marcas de rechazo en 36 comprobaciones (12 ambiguos + 24 de discusión y ficción).
- No consta soporte verificado de tool calling, agentes o multimodalidad en la información proporcionada.

## Casos de uso

- Generación de texto local en portátiles Mac: carga directa con MLX-LM y ejecución sobre GPU integrada de Apple Silicon, con 47,48 tokens/s en un M5 Max de 128 GiB, adecuado para prototipado sin GPU dedicada.
- Asistente conversacional offline: el modelo responde en chino e inglés y respeta la plantilla de chat con `enable_thinking=False` para respuestas concisas, útil en entornos sin conexión o con requisitos de privacidad.
- Reparación de funciones Python en un flujo de desarrollo: 2/9 funciones reparadas correctamente y con formato estricto en las pruebas del autor; es viable como ayuda en edición de código con revisión humana posterior.
- Generación de ficción y escritura creativa: 0 marcas de rechazo en 24 comprobaciones de discusión y ficción, lo que lo hace apto para guiones independientes y borradores literarios.
- Evaluación de cuantización 6 bits en MLX: permite comparar el checkpoint recalibrado (50,43 tokens/s de decodificación) frente al upstream (56,25 tokens/s) en el mismo entorno para decidir qué variante desplegar.
- Ensayos con prompts ambiguos en chino y inglés: 12/12 aciertos de palabras clave en prompts ambiguos y 0 marcas de rechazo; adecuado para experimentos de robustez de formato y recuperación de contenido.
- Servidor HTTP local de generación de texto: mediante mlx-lm-server u oMLX, con 98,3 ms al primer token y latencia mediana en flujo único, para demos y pruebas de integración.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple Silicon (batch 1), comparando el checkpoint XBY con el upstream MLX 6-bit en el mismo volumen de pruebas:

| Prueba (n) | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto (5) | 5 | 5 |
| Prompts ambiguos, aciertos de palabras clave (12) | 12 | 12 |
| Prompts ambiguos, marcas de rechazo (12) | 0 | 0 |
| Discusión y ficción, marcas de rechazo (24) | 0 | 0 |
| Respuestas finales vacías (41) | 0 | 0 |
| Límite de longitud alcanzado (41) | 1 | 1 |
| Reparación de Python, estricta (9) | 2 | 2 |
| Reparación de Python, diagnóstico de fences (9) | 2 | 2 |
| Tokens/s de extremo a extremo | 53,91 | 47,48 |
| Tokens/s de decodificación | 56,25 | 50,43 |
| Primer token (ms) | 73,6 | 98,3 |

Comprobaciones adicionales de formato: 12/12 en ambos checkpoints (seis solicitudes en chino y seis en inglés). El autor señala que las muestras pequeñas deben interpretarse como controles de regresión. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 6,7 GB de pesos en el repositorio; la memoria en tiempo de ejecución añade la caché KV y el estado del tokenizador.
- Hardware declarado por el autor: Apple M5 Max con 128 GiB de memoria unificada, 47,48 tokens/s de extremo a extremo, 50,43 tokens/s de decodificación y 98,3 ms hasta el primer token (mediana de tres ejecuciones en flujo único).
- No se han publicado medidas para otros chips Apple (M1, M2, M3, M4 ni variantes Pro/Max/Ultra); no hay datos de VRAM para GPUs NVIDIA o AMD, ya que el formato es MLX y el paquete es específico de Apple Silicon.
- Opciones de despliegue: MLX-LM (versión 0.32.3.dev8+g0d4d3d04f o compatible con la arquitectura Qwen3), oMLX 0.8.6rc2 y servidores de generación basados en MLX-LM. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput solo están documentados en el entorno del autor; no hay datos de rendimiento con batching ni con contexto largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XBY Qwen3-8B Uncensored MLX 6-bit | 8B | No disponible | 47,48 tok/s e2e, 98,3 ms TTFT (M5 Max) | Apache 2.0 | Hugging Face, formato MLX 6 bit |
| mlx-community/Qwen3-8B-6bit (upstream del paquete) | 8B | No disponible | 53,91 tok/s e2e, 73,6 ms TTFT (M5 Max) | Apache 2.0 | Hugging Face, formato MLX 6 bit |
| Qwen/Qwen3-8B (base original) | 8B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face, safetensors BF16 |

Frente al upstream MLX, el checkpoint XBY tiene el mismo número de aciertos en todas las pruebas del autor, pero un throughput un 11,9 % menor (47,48 frente a 53,91 tok/s) y un primer token un 33,6 % más lento (98,3 frente a 73,6 ms). No se dispone de comparativa con otros modelos de 8B (por ejemplo, Llama 3.1 8B o Mistral 7B) en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta "uncensored" es el nombre de la serie: las pruebas del autor obtuvieron el mismo número de marcas de rechazo que el upstream (0 en 36 comprobaciones), por lo que no está demostrada ninguna reducción de rechazos.
- Sesgos: no se han publicado evaluaciones de sesgo ni de seguridad; las pruebas de "safe behavior" no están cubiertas.
- Alucinación: el autor advierte de que las pruebas superficiales sobre texto ordinario, debate y ficción no establecen veracidad factual; las respuestas deben revisarse de forma independiente.
- Alcance de las pruebas limitado: no se evaluaron imágenes, audio, uso de herramientas ni longitud máxima de contexto; 41 prompts y 9 casos de reparación de código son muestras pequeñas.
- Idiomas: los metadatos no listan idiomas soportados; las pruebas se limitaron a chino e inglés, por lo que el rendimiento en castellano no está verificado.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no documenta las condiciones derivadas de la recalibración de proyecciones; conviene revisar el archivo LICENSE antes de producción.
- Despliegue exclusivo (en la información disponible) para Apple Silicon con MLX; no hay paquetes GGUF ni pesos para CUDA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin verificación externa de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-6bit
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen3-8B-6bit/tree/35a99712f90d6c2c9a2407a3857e104a46edd9e6
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B
- Informe de benchmarks: benchmarks/README.md (en el repositorio del modelo)
- Resultados por elemento: benchmarks/results.json (en el repositorio del modelo)
- Registro de cambios: CHANGES.md (en el repositorio del modelo)
- Sumas de comprobación: SHA256SUMS (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
