# oxalis-ink/shamrock-0-e4b

## Resumen

shamrock-0-e4b es un ajuste fino de Gemma 4 E4B-it desarrollado por Oxalis (oxalis.ink) para las funciones de aprendizaje de idiomas de su aplicación de escritorio: traducción por cámara, traducción de texto, tutor conversacional, práctica oral y diccionario, orientadas a japonés, coreano y chino simplificado. El modelo parte del checkpoint instructivo de Google DeepMind y ha sido fusionado, cuantizado y empaquetado para distintos entornos de despliegue (llama.cpp, MLX y transformers).

El modelo tiene 7.941.100.832 parámetros en formato safetensors (fp16 fusionado) y se distribuye junto a un borrador de predicción multi-token (MTP) para decodificación especulativa, lo que permite acelerar la inferencia en llama.cpp y en Apple Silicon. El repositorio ocupa 100,4 GB e incluye pesos en safetensors, GGUF y MLX.

Su relevancia es acotada: el propio autor advierte que el ajuste fino rinde mal fuera de la aplicación Oxalis. Es un modelo de nicho para un producto concreto, con licencia no comercial, y no debe evaluarse como un modelo de propósito general. El interés técnico está en su empaquetado multiformato y en el uso de un drafter MTP para acelerar la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 E4B-it; no se detalla la variante interna |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (checkpoint fusionado), Q4_K_M (GGUF), Q8_0 (drafter MTP GGUF), 4-bit MLX, 8-bit MLX (drafter móvil) |
| Idiomas soportados | no disponible en la model card; los tags indican japonés, coreano y chino simplificado como idiomas objetivo del ajuste |
| Licencia | CC BY-NC 4.0 (modificaciones de Oxalis); pesos base Gemma 4 bajo Apache 2.0 |
| Formato de pesos | safetensors (raíz y `MTP/assistant/`), GGUF (`gguf/`, `MTP/`), MLX (`mlx/`, `mlx-mobile/`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino y posterior fusión de google/gemma-4-E4B-it, un transformer multimodal que acepta imagen y texto como entrada. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO durante el ajuste. Tampoco se detalla si la arquitectura base incorpora atención lineal u otras innovaciones propias de la familia Gemma 4.

La innovación técnica documentada es el empaquetado: además del checkpoint fp16 fusionado, se incluye un cabezal de predicción multi-token (MTP) que actúa como drafter para decodificación especulativa. En llama.cpp se sirve con `--spec-type draft-mtp`; en Apple Silicon, el mismo cabezal en formato HF sirve como drafter del build MLX 4-bit, y existe una variante de 8 bits para el build móvil. El build móvil elimina el audio y consolida los pesos en un único `model.safetensors`.

## Capacidades

- Generación de texto conversacional multilingüe, con foco en japonés, coreano y chino simplificado.
- Traducción de texto y de imagen (image-text-to-text), pensada para la función de traducción por cámara.
- Tutoría conversacional y práctica oral dentro de la aplicación Oxalis.
- Consulta de diccionario y explicaciones léxicas.
- Decodificación especulativa mediante drafter MTP para reducir la latencia.
- Despliegue en llama.cpp, MLX (incluido móvil) y transformers.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Traducción por cámara en la app Oxalis: el modelo recibe una imagen con texto en japonés, coreano o chino simplificado y devuelve la traducción, aprovechando su naturaleza image-text-to-text.
- Traducción de texto dentro de la aplicación: conversión de fragmentos entre el idioma objetivo y el idioma del usuario, integrada en la interfaz de escritorio.
- Tutor de idiomas: conversaciones multi-turno con correcciones y explicaciones gramaticales adaptadas al nivel del estudiante.
- Práctica oral: el modelo genera respuestas y material de conversación para las sesiones de speaking de la app.
- Diccionario contextual: definiciones y ejemplos de uso generados a partir de la consulta del usuario.
- Despliegue local en Apple Silicon: el build MLX 4-bit y el drafter MTP permiten ejecutar el modelo en Macs sin GPU dedicada, con latencia reducida por decodificación especulativa.
- Investigación sobre decodificación especulativa: el par modelo + drafter MTP sirve como referencia reproducible para medir aceleraciones en llama.cpp y MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint fp16 de 7,94 mil millones de parámetros requiere aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; la variante GGUF Q4_K_M reduce los pesos a unos 4,5-5 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en A100, H100, L40S y RTX 4090 en fp16; en Q4_K_M cabría en GPUs consumer de 8 GB o más.
- Consumer GPU: sí, en cuantización Q4_K_M o en los builds MLX 4-bit para Apple Silicon.
- Opciones de despliegue: llama.cpp (con `--spec-type draft-mtp`), MLX y mlx-vlm, transformers; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles; la decodificación especulativa con el drafter MTP está pensada para reducirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| shamrock-0-e4b | 7,94 B | no disponible | CC BY-NC 4.0 | Traducción y tutoría JA/KO/ZH para app Oxalis |
| google/gemma-4-E4B-it | no disponible | no disponible | Apache 2.0 | Modelo base multimodal de propósito general |
| oxalis-ink/shamrock-0-e2b | no disponible | no disponible | CC BY-NC 4.0 | Hermano menor del mismo ajuste |

Los parámetros y el contexto del modelo base y del hermano E2B no están disponibles en la información proporcionada. No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El autor advierte explícitamente que el ajuste fino rinde mal fuera de la aplicación Oxalis; no es un modelo de propósito general.
- Licencia CC BY-NC 4.0: prohibido el uso comercial, incluida la venta de pesos, el servicio en productos o APIs de pago y la inclusión en aplicaciones comerciales. Se requiere licencia comercial aparte.
- Los pesos base Gemma 4 están bajo Apache 2.0, pero los términos no comerciales cubren las modificaciones de Oxalis; hay que respetar ambas licencias y el fichero NOTICE.
- Riesgo de alucinación: no documentado en la información disponible, pero inherente a los modelos generativos; mayor en consultas fuera del dominio de traducción JA/KO/ZH.
- Sesgos conocidos: no documentados.
- Idiomas soportados: la model card no los enumera formalmente; el ajuste se centra en japonés, coreano y chino simplificado, por lo que el rendimiento en otros idiomas es incierto.
- Longitud de contexto: no disponible, lo que impide planificar conversaciones o documentos largos.
- El build móvil elimina el audio, por lo que no admite entradas de audio.
- El repositorio ocupa 100,4 GB por incluir múltiples formatos; conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oxalis-ink/shamrock-0-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Hermano E2B: https://huggingface.co/oxalis-ink/shamrock-0-e2b
- Sitio del autor: https://oxalis.ink
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
