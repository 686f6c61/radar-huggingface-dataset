# T8RIN/imagetoolbox-litert-assistant-models

## Resumen

`T8RIN/imagetoolbox-litert-assistant-models` es un repositorio de modelos conversacionales empaquetados en formato LiteRT-LM para su uso local en Android dentro de la aplicación Image Toolbox. El autor, T8RIN, publica seis variantes derivadas de la familia Qwen3 y Qwen3.5 de Alibaba Cloud: tres asistentes solo de texto (Lite, Advanced y Max, basados en Qwen3-0.6B, Qwen3-1.7B y Qwen3-8B) y tres asistentes multimodales con entrada de texto e imagen (Vision Lite, Vision Advanced y Vision Max, basados en Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-9B).

El problema que resuelve es disponer de un asistente de IA que funcione íntegramente en el dispositivo, sin depender de la nube, con tamaños que van desde 343 MB hasta 9,52 GB por fichero `.litertlm`. Cada paquete incluye el tokenizador, lo que simplifica la integración en la app Android.

El repositorio ocupa 20,2 GB en total y se distribuye bajo licencia Apache 2.0. Es relevante para desarrolladores móviles que necesitan asistentes ligeros con capacidades de visión integradas en aplicaciones de edición de imagen, aunque la información técnica publicada en la model card es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 / Qwen3.5 (detalles internos no disponibles) |
| Parametros totales | 0,6B / 1,7B / 8B / 0,8B / 2B / 9B segun variante |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en los modelos Max; no disponible en el resto |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen precompilados en `.litertlm`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

Variantes publicadas:

| Variante | Modelo base | Entrada | Tamano |
|---|---|---|---|
| Lite | Qwen3-0.6B | Texto | 343 MB |
| Advanced | Qwen3-1.7B | Texto | 977 MB |
| Max | Qwen3-8B | Texto | 4,89 GB |
| Vision Lite | Qwen3.5-0.8B | Texto e imagen | 1,30 GB |
| Vision Advanced | Qwen3.5-2B | Texto e imagen | 3,15 GB |
| Vision Max | Qwen3.5-9B | Texto e imagen | 9,52 GB |

## Arquitectura y entrenamiento

Los modelos son conversiones de los modelos Qwen3 y Qwen3.5 de Alibaba Cloud al formato LiteRT-LM, orientado a inferencia en dispositivos Android. La variante Vision Max está basada en la exportación multimodal de Kremov228 (`Kremov228/Qwen3.5-9B-LiteRT`). No se publican detalles sobre el proceso de conversión, cuantización aplicada ni ajuste específico para la app Image Toolbox.

La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se describen innovaciones técnicas propias más allá del empaquetado en LiteRT-LM y la inclusión del tokenizador en cada fichero.

## Capacidades

- Generación de texto conversacional en las seis variantes.
- Comprensión de imágenes en las variantes Vision (preguntas sobre una foto).
- Asistencia integrada en la app Image Toolbox para edición de imagen.
- Ejecución local en Android mediante LiteRT-LM.
- Soporte de contexto de 4.096 tokens en los modelos Max (texto y visión).
- Capacidades heredadas de Qwen3/Qwen3.5 (razonamiento, código, multilingüe): no verificadas en la documentación del repositorio.
- Tool calling / function calling: no disponible en la información publicada.
- Modo thinking: no disponible en la información publicada.

## Casos de uso

- Asistente conversacional offline en Android: las variantes Lite y Advanced (343 MB y 977 MB) permiten integrar un chatbot local en la app sin conexión a red, adecuado para dispositivos con recursos limitados.
- Preguntas sobre fotos en el dispositivo: las variantes Vision Lite y Vision Advanced (1,30 GB y 3,15 GB) permiten al usuario consultar el contenido de una imagen editada sin enviarla a un servidor externo.
- Edición guiada por lenguaje natural: el asistente puede sugerir ajustes o describir acciones sobre la imagen dentro del flujo de Image Toolbox, aprovechando la entrada multimodal de las variantes Vision.
- Privacidad en el tratamiento de imágenes: al ejecutarse localmente, las fotos del usuario no salen del dispositivo, lo que resulta adecuado para aplicaciones con requisitos de privacidad estrictos.
- Asistencia en dispositivos de gama alta: Vision Max (9,52 GB, contexto de 4.096 tokens) está pensado para terminales con suficiente memoria para cargar el modelo completo y mantener conversaciones multi-turno más largas.
- Procesamiento por lotes en el dispositivo: las variantes de texto pueden usarse para generar descripciones o etiquetas de imágenes de forma local en flujos de organización de galerías.
- Prototipado de asistentes móviles: el formato `.litertlm` con tokenizador incluido facilita la integración en proyectos Android que quieran evaluar modelos Qwen sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente el tamaño del fichero `.litertlm` más overhead de ejecución (343 MB a 9,52 GB según variante).
- GPU recomendadas: no disponible; el formato LiteRT-LM está orientado a aceleradores móviles (GPU/NPU de Android) más que a GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible en la documentación; el despliegue previsto es en dispositivos Android.
- Opciones de despliegue: LiteRT-LM en Android; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T8RIN/imagetoolbox-litert-assistant-models (Vision Max) | 9B | 4.096 tokens | Texto e imagen | Apache 2.0 | LiteRT-LM |
| Qwen3.5-9B (Alibaba Cloud) | 9B | no disponible | Texto e imagen | no disponible en esta ficha | Hugging Face |
| Qwen3-8B (Alibaba Cloud) | 8B | no disponible | Texto | no disponible en esta ficha | Hugging Face |
| Kremov228/Qwen3.5-9B-LiteRT | 9B | no disponible | Texto e imagen | no disponible en esta ficha | LiteRT-LM |

Los modelos de este repositorio son conversiones de los Qwen3/Qwen3.5 originales; la diferencia principal es el empaquetado en `.litertlm` para Android y la inclusión del tokenizador. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinación inherente a los modelos Qwen3/Qwen3.5; no hay evaluación publicada en este repositorio.
- Contexto limitado a 4.096 tokens en los modelos Max; el resto no especifica longitud de contexto.
- Idiomas soportados no disponibles; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0 en el repositorio, pero los modelos base Qwen tienen sus propias condiciones; revisar la licencia de Qwen3/Qwen3.5 antes de uso comercial.
- Los ficheros `.litertlm` están precompilados; no se documenta el esquema de cuantización ni la posibilidad de recompilarlos.
- El modelo Vision Max (9,52 GB) requiere dispositivos con memoria suficiente; no es viable en la mayoría de móviles de gama media.
- Repositorio con muy pocas descargas (43) y sin likes; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/T8RIN/imagetoolbox-litert-assistant-models
- Repositorio Image Toolbox: https://github.com/T8RIN/ImageToolbox
- Modelos de edición de foto y OCR: https://huggingface.co/T8RIN/imagetoolbox-litert-models
- Versiones anteriores de asistentes: https://huggingface.co/T8RIN/imagetoolbox-models/tree/main/assistant/v1
- Exportación multimodal de referencia: https://huggingface.co/Kremov228/Qwen3.5-9B-LiteRT
- Manifiesto de fuentes y checksums: https://huggingface.co/T8RIN/imagetoolbox-litert-assistant-models/blob/main/manifest.json
- Licencia: https://huggingface.co/T8RIN/imagetoolbox-litert-assistant-models/blob/main/LICENSE
- Modelos base: https://huggingface.co/Qwen/Qwen3-0.6B · https://huggingface.co/Qwen/Qwen3-1.7B · https://huggingface.co/Qwen/Qwen3-8B · https://huggingface.co/Qwen/Qwen3.5-0.8B · https://huggingface.co/Qwen/Qwen3.5-2B · https://huggingface.co/Qwen/Qwen3.5-9B
- LiteRT Community: https://huggingface.co/litert-community
