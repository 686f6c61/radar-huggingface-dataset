# TheWirelessPhoenix/Ornith-1.5-uncensored-9B-mxfp4

## Resumen

Ornith-1.5-uncensored-9B-mxfp4 es una conversión a formato MLX en cuantización de 4 bits (mxfp4) del modelo multimodal junafinity/Ornith-1.5-9B-uncensored, realizada por TheWirelessPhoenix y publicada en Hugging Face. La model card identifica el modelo de origen con arquitectura de la familia qwen3_5, orientada a tareas conversacionales de imagen y texto (pipeline image-text-to-text) y marcada como "abliterated" y "uncensored", es decir, con la capa de rechazo (abliteración) del modelo alineado original eliminada.

El interés de esta publicación es de nicho y inmediato: ofrece un artefacto listo para ejecutarse en Apple Silicon mediante la librería MLX (mlx-vlm) en un tamaño que cabe en memoria unificada de equipos Apple modernos (el repositorio ocupa 5,7 GB). Sirve a desarrolladores que quieren probar o desplegar un modelo de visión-lenguaje de ~9B sin censura en hardware local de Apple, sin depender de servidores GPU.

No es un modelo entrenado desde cero: es un artefacto derivado (cuantización MLX de un modelo ya tuneado), por lo que toda la evaluación técnica debe remitirse al modelo base y a su ascendencia qwen3_5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5; detalle exacto no disponible) |
| Parametros totales | ~9B segun nombre del modelo y base; recuento no verificado |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (mxfp4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo deriva de junafinity/Ornith-1.5-9B-uncensored, que a su vez se basa en la arquitectura qwen3_5 según los tags del repositorio. Se trata de un modelo multimodal de tipo image-text-to-text que acepta imágenes y texto y genera texto. El tag "abliterated" indica que el checkpoint original ha sido modificado para eliminar la capa de rechazo del alineamiento, lo que implica que no existe una fase de RLHF/DPO protectora en el modelo resultante: el comportamiento de rechazo se ha suprimido quirúrgicamente en lugar de reentrenarse.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.) en la información proporcionada. La model card indica únicamente que la conversión a MLX se realizó con mlx-vlm versión 0.8.6 y remite a la model card del modelo base para detalles adicionales.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Modo "uncensored"/"abliterated": el modelo no aplica rechazos estándar ante contenido sensible.
- Ejecución nativa en Apple Silicon mediante MLX (librería mlx-vlm).
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modos especiales (thinking, audio): no disponible.

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar un modelo visión-lenguaje de ~9B en un Mac con memoria unificada suficiente (el repo ocupa 5,7 GB) para describir imágenes, etiquetar contenido o responder preguntas sobre capturas, sin servidor GPU.
- Descripción y análisis de imágenes en flujos personales: el modelo genera descripciones de imágenes con el comando de mlx_vlm.generate documentado en la model card, útil para indexar álbumes personales o material de archivo.
- Assistente conversacional sin filtros para investigación de seguridad: evaluar el comportamiento de un modelo abliterado frente a prompts sensibles y estudiar los efectos de la abliteración en la calidad de las respuestas.
- Desarrollo de aplicaciones de visión en macOS: integrar el modelo en apps nativas de Apple mediante MLX para tareas de preguntas visuales (VQA) en local, con latencia aceptable y sin datos en la nube.
- Generación de descripciones para accesibilidad: convertir imágenes en descripciones textuales para usuarios con discapacidad visual, ejecutándose completamente en el dispositivo.
- Benchmarking y comparación de cuantizaciones: usar este checkpoint mxfp4 como referencia para medir la pérdida de calidad de la cuantización 4 bits frente al modelo base de 9B sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 5,7 GB en 4 bits, por lo que se requiere al menos ~6 GB de memoria disponible para los pesos, más overhead de contexto y activaciones; con 16 GB de memoria unificada debería caber con comodidad.
- GPU recomendadas: equipos con Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPU NVIDIA/CUDA en este formato.
- En consumer GPU: el formato MLX no se ejecuta en GPU NVIDIA; en NVIDIA habría que buscar la versión safetensors/GGUF del modelo base. En Mac consumer con 8-16 GB de memoria unificada es viable.
- Opciones de despliegue: mlx-vlm (librería documentada en la model card), `python -m mlx_vlm.generate`. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están soportados para el formato MLX de este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-uncensored-9B-mxfp4 (este) | ~9B | No disponible | 4-bit mxfp4 | Apache 2.0 | MLX safetensors | HF, 0 descargas |
| junafinity/Ornith-1.5-9B-uncensored (base) | ~9B | No disponible | Original (sin cuantizar) | No disponible en la info | No disponible | HF |
| Modelos qwen3_5 equivalentes | No disponible | No disponible | Variable | Variable | Variable | HF |

La comparativa con alternativas de la misma categoría (modelos visión-lenguaje de ~9B abliterados) no está disponible en la información proporcionada. La única referencia directa es el modelo base del que deriva este checkpoint.

## Limitaciones y advertencias

- El modelo es "abliterated"/"uncensored": no aplica las salvaguardas de alineamiento estándar y puede generar contenido dañino, ilegal o sensible sin restricción. No es apto para despliegues en producción orientados a usuarios sin capas de moderación propias.
- La abliteración suele degradar la calidad y la coherencia en tareas que dependen de la alineación: es esperable una mayor tasa de alucinaciones y respuestas erráticas.
- No hay datos de benchmarks, context length ni idiomas soportados: no se puede avalar su rendimiento frente a alternativas.
- Formato MLX exclusivo: no es portable a vLLM, TGI, llama.cpp ni Ollama sin reconvertir.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día: madurez y mantenimiento muy limitados; es un artefacto experimental.
- El recuento de parámetros (~9B) proviene del nombre y del modelo base, no de una verificación del repo.
- Licencia Apache 2.0 en el repo; el modelo base y los pesos originales pueden tener sus propias condiciones no detalladas aquí.
- Ids/tags inconsistentes: el README menciona "Ornith-1.5-heretic-9B-mxfp4" mientras que el ID del repo es "Ornith-1.5-uncensored-9B-mxfp4", lo que sugiere copia de plantilla y falta de revisión.

## Enlaces

- Hugging Face: https://huggingface.co/TheWirelessPhoenix/Ornith-1.5-uncensored-9B-mxfp4
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Librería MLX (mlx-vlm): https://github.com/Blaizzy/mlx-vlm
