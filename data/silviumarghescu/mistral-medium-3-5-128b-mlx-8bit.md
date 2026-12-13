# silviumarghescu/Mistral-Medium-3.5-128B-MLX-8bit

## Resumen

Mistral-Medium-3.5-128B-MLX-8bit es una conversión a formato MLX de 8 bits del modelo mistralai/Mistral-Medium-3.5-128B, publicada por el usuario silviumarghescu. Se trata de una cuantización pensada para ejecutar el modelo base en hardware Apple Silicon mediante la librería mlx-vlm, que da soporte tanto a generación de texto como a entrada multimodal (visión). El modelo base pertenece a la familia Mistral 3 y cuenta con aproximadamente 127.700 millones de parámetros, según los pesos en safetensors del repositorio.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala grande (128B) en estaciones de trabajo Mac con memoria unificada, algo que con los pesos originales en bf16 sería inviable en ese hardware. El repositorio ocupa unos 139,7 GB, por lo que requiere configuraciones de 192 GB o más de memoria unificada para cargar los pesos completos con margen para el sistema y la caché KV.

No se dispone de información publicada sobre el pipeline, los idiomas soportados ni resultados de benchmarks en la información proporcionada. La licencia es mistral-modified-mit, heredada del modelo base, y conviene revisar sus términos antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Mistral 3, según tags mistral3 / mlx-vlm) |
| Parámetros totales | 127.704.210.176 (~127,7B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); el autor sugiere alternativas de 4 y 6 bits para equipos de 128 GB |
| Idiomas soportados | no disponible |
| Licencia | mistral-modified-mit (license: other) |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de las etiquetas del repositorio, que lo identifican como mistral3 y multimodal, con soporte de visión a través de mlx-vlm. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta publicación concreta no es un modelo entrenado desde cero, sino una conversión de cuantización: el autor transformó los pesos de mistralai/Mistral-Medium-3.5-128B a 8 bits en formato MLX usando mlx-vlm. Por tanto, las características de entrenamiento y las innovaciones técnicas corresponden al modelo base, sobre el que no se aportan detalles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Mistral-Medium-3.5-128B.
- Procesamiento multimodal de imágenes: el repositorio incluye mlx-vlm y ejemplos de CLI con `--image`, lo que confirma soporte de entrada visual.
- Generación de código: la model card incluye un ejemplo de petición para escribir una función Python que parsee JSON.
- Ejecución local en Apple Silicon mediante MLX, con API de Python (`mlx_vlm.load` / `generate`) y CLI (`python -m mlx_vlm.generate`).
- Integración con oMLX para servir el modelo como servidor local y flujos agénticos, según la model card.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede generar y explicar funciones (el ejemplo de la model card pide una función Python para parsear JSON), aprovechando la cuantización de 8 bits para mantener calidad con un consumo de disco de ~140 GB.
- Análisis de documentos con imágenes en estaciones de trabajo Apple: gracias al soporte multimodal de mlx-vlm, se pueden enviar capturas, diagramas o páginas escaneadas junto a una pregunta de texto mediante el flag `--image`.
- Servidor de inferencia privado con oMLX: la model card recomienda oMLX para servir el modelo localmente y para flujos agénticos, lo que permite desplegar un endpoint interno sin enviar datos a la nube.
- Prototipado de pipelines multimodales: el API de Python permite aplicar la plantilla de chat (`apply_chat_template`) y controlar el número de imágenes (`num_images`), útil para experimentar con prompts que combinan texto e imagen.
- Evaluación comparativa de cuantizaciones: al existir alternativas de 4 y 6 bits sugeridas por el autor, este repositorio sirve para medir la pérdida de calidad de 8 bits frente a cuantizaciones más agresivas en el mismo hardware.
- Investigación sobre modelos de 128B en hardware de consumo profesional: permite estudiar el comportamiento de un modelo grande en memoria unificada de 192 GB o más, un escenario poco habitual fuera de clústeres con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Disco: aproximadamente 140 GB para los pesos en 8 bits.
- RAM recomendada: 192 GB o más de memoria unificada (Mac Studio M2/M3 Ultra o Mac Pro), según la model card, para cargar los ~140 GB con margen para macOS y la caché KV.
- Equipos de 128 GB: no caben en RAM sin swap intensivo; el autor recomienda usar cuantizaciones MLX de 4 o 6 bits en su lugar.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este formato; los pesos están en MLX, orientado a Apple Silicon.
- Despliegue: mlx-vlm (CLI y Python), oMLX (servidor local y flujos agénticos) y descarga vía `hf download`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Medium-3.5-128B-MLX-8bit (esta ficha) | ~127,7B | no disponible | MLX safetensors 8-bit | mistral-modified-mit | Hugging Face (0 descargas, 0 likes) |
| mistralai/Mistral-Medium-3.5-128B (base) | ~127,7B (según esta conversión) | no disponible | safetensors (bf16 presumiblemente) | mistral-modified-mit | Hugging Face |
| Cuantizaciones MLX 4-bit / 6-bit del mismo base | ~127,7B | no disponible | MLX safetensors | mistral-modified-mit | no disponible (sugeridas por el autor) |

No se dispone de datos de rendimiento comparado ni de otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 8 bits puede introducir degradación de calidad frente a los pesos originales; no se han publicado evaluaciones que la cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (13 de diciembre de 2026): es una conversión reciente y sin validación comunitaria.
- Requiere hardware Apple Silicon con 192 GB o más de memoria unificada para un uso cómodo; en equipos de 128 GB el rendimiento se degradará por swap.
- Los pesos en formato MLX no son directamente utilizables en ecosistemas CUDA (vLLM, TGI) ni en llama.cpp/Ollama sin conversión adicional.
- Licencia mistral-modified-mit: es necesario revisar el enlace de licencia del modelo base antes de cualquier uso comercial; la model card la etiqueta como `license: other`.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni límites de contexto; deben asumirse los del modelo base, no documentados aquí.
- Al ser una conversión de terceros, no está respaldada oficialmente por Mistral AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/silviumarghescu/Mistral-Medium-3.5-128B-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Licencia del modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B/blob/main/LICENSE
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
