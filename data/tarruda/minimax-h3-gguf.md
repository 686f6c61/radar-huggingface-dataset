# tarruda/minimax-h3-gguf

## Resumen

`tarruda/minimax-h3-gguf` es una conversión a formato GGUF de MiniMax H3, un modelo generativo de vídeo con audio sincronizado desarrollado por MiniMax. La ficha la publica el usuario tarruda y está pensada para su uso con `llamp.cpp`, un runtime de inferencia que consume pesos GGUF. El modelo resuelve la generación de vídeo a partir de texto, imágenes o referencias multimodales (imagen, vídeo y audio), con dos variantes de denoiser según el tipo de entrada: FL2VA (primer y último fotograma) y Ref2VA (imágenes, vídeo o audio de referencia).

La conversión mantiene los 50 bloques transformer de cada denoiser y el diseño original de atención con cabezas intercaladas, pero introduce una aproximación de rango 16 del embedding de timestep y sus proyecciones AdaLN, compartida entre variantes. El repositorio ocupa 306,3 GB y se distribuye con cuantizaciones Q8_0 y Q6_K. La licencia es la MiniMax H3 Community License Agreement, que excluye expresamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos, un factor crítico para cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser transformer con 50 bloques y atención con cabezas intercaladas (head-interleaved), más encoder Qwen3-VL, códec de audio y códec de vídeo |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q6_K (bloques); ficheros compartidos en GGUF |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (excluye UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se compone de dos denoisers (FL2VA y Ref2VA), cada uno con 50 bloques transformer y atención con cabezas intercaladas. Ambos comparten las características de texto de la capa 50 del encoder Qwen3-VL, el encoder de visión, el códec de audio y el códec de vídeo. La conversión a GGUF sustituye el embedding de timestep y sus proyecciones AdaLN por una aproximación de rango 16 almacenada en un fichero compartido, y el servidor interpola entre 8.193 muestras durante la inferencia. Según el autor, esto puede provocar diferencias en las salidas respecto al checkpoint denso original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona adaptadores opcionales de LightX2V (Minimax-h3-Turbo) para reducir el número de pasos: el adaptador de 8 pasos se usa con FL2VA y el de 4 pasos con Ref2VA. Los LoRA personalizados que ataquen al embedding de timestep o a las proyecciones AdaLN originales requieren el checkpoint denso, no la conversión GGUF.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de vídeo a partir de primer y último fotograma (FL2VA).
- Generación condicionada por imágenes, vídeo o audio de referencia (Ref2VA).
- Generación de audio sincronizado con el vídeo.
- Soporte de adaptadores LoRA y de adaptadores de destilación LightX2V para inferencia en menos pasos.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Creación de vídeos cortos a partir de prompts de texto: el modelo genera vídeo con audio sincronizado, útil para prototipado rápido de piezas publicitarias o contenido para redes.
- Interpolación entre primer y último fotograma: la variante FL2VA permite construir transiciones controladas entre dos imágenes fijas, adecuada para animaciones de storyboard o secuencias de montaje.
- Vídeo condicionado por referencias visuales: la variante Ref2VA permite mantener consistencia de personaje o estilo usando imágenes o vídeos de referencia, útil en producción de contenido con identidad visual estable.
- Doblaje y sincronización de audio: al generar audio junto al vídeo, el modelo puede emplearse en flujos donde se necesita pista sonora alineada con la imagen.
- Investigación en modelos generativos de vídeo: el formato GGUF y el runtime `llamp.cpp` facilitan experimentación en CPU y comparación de cuantizaciones Q8_0 frente a Q6_K.
- Integración en pipelines de postproducción: los adaptadores LightX2V de 4 y 8 pasos reducen el coste de inferencia, lo que permite iterar rápido en entornos de prueba con hardware limitado.
- Evaluación de cuantizaciones: el autor indica usar Q8_0 para comparaciones en CPU, ya que el kernel Q6_K cuantiza también las activaciones y puede producir predicciones distintas ante pequeños cambios en la entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 306,3 GB, pero el tamaño por fichero y por variante no se detalla en la información proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `llamp.cpp` (runtime objetivo de esta conversión). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor menciona que los adaptadores LightX2V permiten inferencia en 8 pasos (FL2VA) y 4 pasos (Ref2VA), lo que reduce el coste frente a la inferencia densa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| tarruda/minimax-h3-gguf | Vídeo + audio (GGUF de MiniMax H3) | No disponible | No disponible | MiniMax H3 Community License (excluye UE, UK, Corea del Sur, EE. UU.) | GGUF |
| MiniMaxAI/MiniMax-H3 | Vídeo + audio (checkpoint denso) | No disponible | No disponible | MiniMax H3 Community License | No disponible |
| lightx2v/Minimax-h3-Turbo | Adaptadores de destilación sobre MiniMax H3 | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de otras familias (por ejemplo, generadores de vídeo de otros proveedores) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Restricción territorial: la MiniMax H3 Community License excluye la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos. El uso o la redistribución en esas regiones no está permitido según la model card.
- Aproximación de rango 16 en el embedding de timestep y las proyecciones AdaLN: las salidas pueden diferir del checkpoint denso original.
- Interpolación entre 8.193 muestras durante la inferencia: puede introducir artefactos o desviaciones frente a la inferencia densa.
- El kernel Q6_K cuantiza también las activaciones, por lo que pequeños cambios en la entrada pueden producir predicciones distintas; el autor recomienda Q8_0 para comparaciones en CPU.
- Los LoRA personalizados que ataquen al embedding de timestep o a las proyecciones AdaLN requieren el checkpoint denso, no esta conversión GGUF.
- El encoder Qwen3-VL incluido tiene su propia licencia Apache 2.0, distinta de la licencia principal.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni límites de contexto.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tarruda/minimax-h3-gguf
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Adaptadores LightX2V: https://huggingface.co/lightx2v/Minimax-h3-Turbo
