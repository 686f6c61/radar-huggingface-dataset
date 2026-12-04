# SceneWorks/qwen-image-2-1-candle

## Resumen

qwen-image-2-1-candle es una conversión de los pesos del modelo de generación de imágenes Qwen-Image-2.1 de Alibaba Qwen al formato nativo de Candle (el framework de tensores en Rust de Hugging Face), empaquetados como bloques GGML. El autor de la conversión es SceneWorks, que parte de su propia versión en MLX (SceneWorks/qwen-image-2-1-mlx) para producir dos niveles de cuantización: q4 y q8. No se trata de un modelo nuevo, sino de una redistribución de pesos con fines de despliegue en Windows y Linux mediante el runtime Candle.

El repositorio contiene el transformer y el text_encoder cuantizados, mientras que el VAE se mantiene en precisión densa. La conversión q4 se realizó sin pérdida desde el nivel q4 de MLX, y la q8 se cuantizó desde los pesos bf16 originales de Qwen/Qwen-Image-2.1. La relevancia actual es de nicho: permite ejecutar un modelo de difusión de gran tamaño en entornos Rust/Candle sin depender de PyTorch, algo útil para integraciones nativas en aplicaciones de escritorio o pipelines ligeros.

El tamaño del repositorio es de 32,4 GB, lo que refleja la magnitud del modelo subyacente. La licencia es "other" y remite al acuerdo de licencia de Qwen Research incluido en cada carpeta de tier, lo que condiciona su uso comercial. No hay información publicada sobre parámetros, contexto ni idiomas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de imágenes (transformer + text_encoder + VAE); detalles arquitectónicos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (Q4_1, convertido sin pérdida desde MLX q4), q8 (Q8_0, cuantizado desde bf16); VAE en precisión densa |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen Research License Agreement, según el fichero LICENSE de cada tier) |
| Formato de pesos | safetensors y bloques GGML (gguf-blocks), cada lineal cuantizado como U8 `{base}.weight` con forma [out, in/32, block_bytes] |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original Qwen-Image-2.1 ni su proceso de entrenamiento. Lo que sí se documenta es el proceso de conversión: el transformer y el text_encoder se tomaron del repositorio Qwen/Qwen-Image-2.1 (subdirectorios transformer/ y text_encoder/) en bf16, y se cuantizaron a Q8_0; el nivel q4 se obtuvo por conversión sin pérdida desde el tier q4 de MLX. Cada lineal cuantizado se almacena como un tensor U8 con forma [out, in/32, block_bytes], y el config.json declara `quantization: {bits, storage: ggml}`.

La innovación técnica destacable es el propio formato: pesos GGML empaquetados para el runtime Candle, con ficheros CHANGES.md y SHA256SUMS por tier que registran exactamente qué ficheros cambiaron, en cumplimiento de la sección 3 del Qwen Research License Agreement. No hay información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), heredada del modelo base Qwen-Image-2.1.
- Codificación de texto mediante el text_encoder incluido en el repositorio.
- Decodificación de latentes a imagen mediante un VAE en precisión densa.
- Ejecución nativa en Candle sobre Windows y Linux; en macOS el autor recomienda usar los tiers MLX.
- Dos niveles de cuantización (q4 y q8) para ajustar el equilibrio entre calidad y uso de memoria.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Integración de generación de imágenes en aplicaciones de escritorio nativas en Rust: al usar Candle, el modelo puede enlazarse directamente en un binario sin depender de un servidor Python, lo que simplifica la distribución en Windows y Linux.
- Pipelines de generación de imágenes en producción con requisitos de memoria ajustados: el tier q4 reduce el peso del transformer y del text_encoder, permitiendo desplegar en máquinas con menos VRAM que la versión bf16.
- Prototipado rápido de funcionalidades visuales en herramientas internas: el tier q8 ofrece mayor fidelidad que q4 manteniendo un formato compatible con el mismo runtime.
- Sustitución de dependencias de PyTorch en entornos embebidos o con restricciones de instalación: al ser pesos GGML y safetensors, se evita arrastrar el stack de Python.
- Evaluación comparativa de cuantizaciones: disponer de q4 y q8 del mismo modelo permite medir la degradación de calidad frente al coste de memoria en un mismo framework.
- Investigación sobre runtimes alternativos: sirve como caso de estudio de conversión MLX a GGML y de ejecución de modelos de difusión grandes fuera de los ecosistemas habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 32,4 GB; el tier q4 será sustancialmente menor que el q8, pero no se publican cifras por tier.
- GPU recomendadas: no disponibles en la model card.
- Compatibilidad con GPU de consumo: no confirmada; dado el tamaño del repositorio, es probable que el tier q8 requiera GPUs de gama alta o profesional, pero no hay datos que lo verifiquen.
- Opciones de despliegue: runtime Candle (librería candle y candle_gen::ggml_tier); en macOS el autor indica usar los tiers MLX en lugar de estos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/qwen-image-2-1-candle | no disponible | no disponible | safetensors + GGML (Candle) | other (Qwen Research License) | Hugging Face, 0 descargas |
| SceneWorks/qwen-image-2-1-mlx | no disponible | no disponible | MLX (q4 y otros tiers) | other (misma licencia) | Hugging Face |
| Qwen/Qwen-Image-2.1 | no disponible | no disponible | safetensors bf16 | Qwen Research License | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no permite contrastar con otros modelos de generación de imágenes de forma rigurosa.

## Limitaciones y advertencias

- La licencia es "other" y remite al Qwen Research License Agreement; es imprescindible revisar el fichero LICENSE de cada tier antes de cualquier uso comercial.
- El modelo está pensado para Windows y Linux con Candle; en macOS el autor recomienda los tiers MLX, por lo que no es la opción adecuada para ese sistema.
- No hay información publicada sobre sesgos, tasas de alucinación visual ni limitaciones idiomáticas del modelo base en esta ficha.
- Al ser una conversión de pesos, cualquier limitación del modelo Qwen-Image-2.1 original se hereda aquí.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni validación externa.
- La cuantización q4 y q8 puede degradar la calidad de las imágenes generadas respecto a bf16; no se publican métricas que cuantifiquen esa pérdida.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SceneWorks/qwen-image-2-1-candle
- Repositorio MLX de origen: https://huggingface.co/SceneWorks/qwen-image-2-1-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Framework Candle: https://github.com/huggingface/candle
