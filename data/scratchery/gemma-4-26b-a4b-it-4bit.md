# scratchery/gemma-4-26b-a4b-it-4bit

## Resumen
`scratchery/gemma-4-26b-a4b-it-4bit` es una cuantizacion en 4 bits del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por el usuario `scratchery`. No es un modelo entrenado desde cero: se trata de una conversion al formato MLX (para Apple Silicon) realizada a partir de la version de `mlx-community`, con los fragmentos safetensors reorganizados para que los datos de cada tensor queden alineados a 16 bytes. Los nombres, tipos, formas y bytes de cada tensor se mantienen identicos respecto al original, de modo que cualquier lector de safetensors lo carga igual.

El modelo base, Gemma 4 26B A4B, es un modelo de Google con arquitectura de mezcla de expertos (MoE) y capacidad de entrada imagen-texto, orientado a conversacion. La nomenclatura A4B indica aproximadamente 4 mil millones de parametros activos sobre un total de 26 mil millones, lo que permite inferencia mas ligera que un modelo denso de 26B. Esta version en 4 bits reduce el peso del repositorio a 15,4 GB, lo que facilita su ejecucion en equipos con memoria unificada de Apple Silicon.

La relevancia de esta ficha es doble: por un lado, documenta una variante de cuantizacion concreta para despliegue local en macOS; por otro, advierte de que se trata de una republicacion de terceros con cero descargas y cero likes en el momento de la consulta, por lo que conviene verificar integridad y procedencia antes de usarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal imagen-texto; arquitectura interna detallada no disponible |
| Parametros totales | 26B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | ~4B (segun denominacion A4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Safetensors (MLX), fragmentados en shards |
| Libreria | mlx / mlx-vlm |
| Tamano del repositorio | 15,4 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto, disenada para tareas conversacionales. La denominacion 26B-A4B indica un total de aproximadamente 26 mil millones de parametros con unos 4 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta variante concreta no introduce cambios de arquitectura ni reentrenamiento: es una cuantizacion a 4 bits en formato MLX generada a partir de `mlx-community/gemma-4-26b-a4b-it-4bit` (revision `0d77464eeb233a2da68ebf9d7dc4edaac7db956d`), que a su vez deriva de `google/gemma-4-26B-A4B-it` (revision `20da991ab4afab98e8f910c4a2e8f4fbefc404ad`). La unica modificacion respecto a la version de mlx-community es la reorganizacion de los shards safetensors para alinear los datos de los tensores a 16 bytes, desplazando al final de cada shard los tensores cuyo tamano no es multiplo de 16 bytes. Los nombres, dtypes, formas y bytes de cada tensor son identicos.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (pipeline image-text-to-text): descripcion, respuesta a preguntas sobre imagenes y dialogos que combinan texto e imagen.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Gemma 4, aunque no se documentan de forma especifica en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso
- Asistente visual local en macOS: el modelo puede recibir una imagen y una pregunta en un unico turno mediante `mlx_vlm.generate`, lo que permite construir asistentes de escritorio que describan capturas, documentos escaneados o fotos sin enviar datos a la nube.
- Clasificacion y etiquetado de imagenes en lotes: integrado en un script de Python con mlx-vlm, el modelo puede procesar directorios de imagenes y generar descripciones o etiquetas textuales para catalogos, archivos fotograficos o datasets de entrenamiento.
- Accesibilidad: generacion de descripciones alternativas de imagenes para lectores de pantalla o interfaces web, aprovechando la modalidad imagen-texto y la ejecucion local en Apple Silicon.
- Prototipado de aplicaciones conversacionales multimodales: al ser una cuantizacion 4-bit de 15,4 GB, permite probar flujos de dialogo con imagenes en un Mac con memoria unificada suficiente, sin necesidad de GPU dedicada.
- Extraccion de informacion de documentos con imagenes: preguntas sobre capturas de pantalla, graficos o formularios fotografiados en un entorno local con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: util como variante de referencia para medir el impacto de la cuantizacion 4-bit MLX frente al modelo base en tareas de vision y texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: el repositorio pesa 15,4 GB en pesos 4-bit; se requiere memoria unificada o VRAM adicional para el contexto, las imagenes de entrada y las estructuras de inferencia. No se proporciona una cifra oficial.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (series M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA en esta variante.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada de 24 GB o superior (estimacion basada en el tamano de pesos; no confirmada oficialmente).
- Opciones de despliegue: `mlx-vlm` (libreria indicada en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scratchery/gemma-4-26b-a4b-it-4bit | 26B totales / ~4B activos | No disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (0 descargas) |
| mlx-community/gemma-4-26b-a4b-it-4bit | 26B totales / ~4B activos | No disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | No disponible | Safetensors (precision original) | Apache 2.0 | Hugging Face |

La diferencia principal entre esta variante y la de `mlx-community` es unicamente la alineacion a 16 bytes de los shards safetensors; el contenido numerico es identico. Frente al modelo base de Google, esta version ocupa menos espacio y esta lista para MLX, a cambio de la perdida de precision inherente a la cuantizacion 4-bit.

## Limitaciones y advertencias
- Es una republicacion de terceros: el autor `scratchery` no es Google ni mlx-community; conviene verificar la integridad de los shards antes de usarla.
- En el momento de la consulta el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia publica de uso ni validacion comunitaria.
- La cuantizacion 4-bit puede degradar la calidad en tareas sensibles (razonamiento complejo, OCR fino, matematicas) respecto al modelo base en precision completa.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; revisar los terminos aplicables antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible informacion especifica; son riesgos generales de los modelos de lenguaje multimodales.
- Limitaciones de contexto e idioma: no disponible.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-vlm`; no es directamente portable a stacks CUDA sin reconversion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/scratchery/gemma-4-26b-a4b-it-4bit
- Modelo de origen en mlx-community: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
- Modelo base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
