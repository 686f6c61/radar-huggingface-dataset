# OzzyGT/drama_3_custom_blocks

## Resumen

Drama 3 es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz y generación de diálogo multi-hablante, desarrollado originalmente por Fish Audio. Este repositorio concreto, `OzzyGT/drama_3_custom_blocks`, no contiene los pesos del modelo, sino los bloques modulares de Diffusers que permiten ejecutar el modelo base `fishaudio/drama-3` a través de la librería Diffusers (versión 0.41.0 o superior). Los pesos reales se cargan desde el repositorio `OzzyGT/drama_3_diffusers`.

El modelo emplea una arquitectura de mezcla de expertos (MoE) distribuida en 40 capas, con un tamaño aproximado de 35 GiB en bfloat16. Su rasgo diferencial es la generación de diálogos con múltiples hablantes, etiquetas de estilo libres en brackets (risas, suspiros, susurros) y la posibilidad de editar tomas previas pasando el historial de códigos generados. Requiere mucho hardware: unos 29 GiB de VRAM con la caché de expertos configurada en 128 slots, o 21 GiB con 64 slots.

Es relevante para investigadores y desarrolladores que quieran integrar TTS expresivo y clonación de voz dentro de pipelines de Diffusers, con control fino sobre el sampler y la gestión de memoria de los expertos. La licencia de los bloques es Apache-2.0, pero los pesos quedan sujetos a la Fish Audio Community License, que restringe la clonación de voces reales sin consentimiento y la oferta del modelo como servicio alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre backbone de difusion, 40 capas; pipeline text-to-speech con audio decoder y codec |
| Parametros totales | no disponible (pesos de aproximadamente 35 GiB en bfloat16) |
| Parametros activos | no disponible (cada slot de cache aloja un experto por capa, aproximadamente 120 MB de VRAM por slot) |
| Longitud de contexto | no disponible; `max_new_frames` por defecto 2048 (aproximadamente 95 segundos de audio por generacion) |
| Tipos de cuantizacion | no disponible (el ejemplo usa bfloat16 para el backbone y float32 para audio decoder y codec) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 para los bloques; pesos bajo Fish Audio Community License |
| Formato de pesos | safetensors cargados via Diffusers (repositorio `OzzyGT/drama_3_diffusers`) |

## Arquitectura y entrenamiento

El modelo base `fishaudio/drama-3` es una arquitectura de mezcla de expertos con 40 capas, ejecutada a través de un pipeline modular de Diffusers que separa el backbone, un audio decoder y un codec. Los bloques de este repositorio no incluyen pesos: implementan el codigo del modelo y delegan la carga en `OzzyGT/drama_3_diffusers`. El ejemplo de la model card utiliza bfloat16 para el backbone y float32 para el decoder y el codec, lo que sugiere que la precision del decodificador de audio es critica para la calidad final.

La innovacion tecnica mas destacable es la cache de expertos (`moe_cache.py`), que mantiene un numero configurable de expertos residentes en VRAM (slots ajustables) mientras el resto permanece en memoria de sistema, reduciendo el consumo de VRAM a costa de copiar mas expertos por paso. Tambien se documenta el uso de group offloading de Diffusers como alternativa, aunque mas lenta. El codec decodifica el audio por fragmentos (`decode_chunk_frames`, 256 frames por defecto, aproximadamente 12 segundos), lo que mantiene el consumo de decodificacion en torno a 1,5 GiB independientemente de la duracion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de voz a partir de texto con control de estilo mediante etiquetas libres en brackets (`[laughs]`, `[sighs]`, `[whisper]`, `[excited]`).
- Clonacion de voz zero-shot pasando un clip como `reference_audio` y su transcripcion limpia como `reference_text`.
- Generacion de dialogo multi-hablante mediante etiquetas `<|speaker:N|>` y una referencia de audio por hablante.
- Edicion de tomas: permite corregir palabras concretas de una generacion previa pasando el historial `(text, codes)` y conservando la interpretacion original.
- Control de entrega mediante etiquetas de estilo y spans envueltos (`<whisper>...</whisper>`).
- Seleccion de sampler: `reference` (por defecto, el de Fish Audio), `reference_ras` o `top_k_top_p`, con parametros `temperature`, `top_k`, `top_p` y `epsilon_cutoff`.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la referencia de clonacion.

## Casos de uso

- Doblaje y audiolibros multi-personaje: el modelo acepta una referencia por hablante y etiquetas `<|speaker:N|>`, lo que permite generar dialogos completos con voces distintas en una sola llamada, manteniendo coherencia de estilo por turno.
- Prototipado de asistentes de voz: con clonacion zero-shot se puede fijar la voz de marca a partir de un clip corto y su transcripcion, y generar respuestas expresivas con etiquetas de emocion.
- Postproduccion y correccion de tomas: la funcion de edicion con `history` permite cambiar palabras de una toma ya generada sin regenerar toda la locucion, util en flujos de revision editorial.
- Generacion de contenido para videojuegos: las etiquetas de estilo y los spans permiten marcar susurros, risas o suspiros en puntos concretos del guion, adecuado para dialogos ramificados.
- Investigacion en TTS expresivo: la exposicion del sampler (`reference`, `reference_ras`, `top_k_top_p`) y de sus parametros permite experimentar con el compromiso entre naturalidad y control.
- Integracion en pipelines de Diffusers: los bloques modulares permiten insertar el modelo en flujos existentes de Diffusers, combinando group offloading y cache de expertos para ajustar el consumo de VRAM al hardware disponible.
- Generacion de material de accesibilidad: locucion de textos largos en ingles con control de velocidad y estilo, teniendo en cuenta el limite de `max_new_frames` y la necesidad de trocear manualmente textos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 29 GiB con `slots=128` en la cache de expertos; aproximadamente 21 GiB con `slots=64`. Menos slots implica mas copias de expertos por paso y generacion mas lenta.
- Memoria de sistema: aproximadamente 33 GiB de RAM en ambos casos.
- Tamano de pesos: aproximadamente 35 GiB en bfloat16.
- Decodificacion de audio: aproximadamente 1,5 GiB con decodificacion por fragmentos (por defecto 256 frames, unos 12 segundos); sin fragmentacion, aproximadamente 0,1 GiB por segundo de audio.
- GPU recomendadas: no se especifican modelos concretos; por el consumo de VRAM, el modelo no cabe en GPUs de consumo habituales (RTX 4090 con 24 GiB queda por debajo de los 29 GiB del ajuste por defecto, aunque los 21 GiB con `slots=64` se acercan al limite).
- Opciones de despliegue: Diffusers (>=0.41.0) con `ModularPipelineBlocks`, `transformers>=5.3.0`, PyTorch, numpy y soundfile; group offloading a nivel de bloque como alternativa en GPUs pequenas (mas lento).
- Limitaciones de despliegue: `leaf_level` offloading y `use_stream=True` no funcionan con este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Drama 3 (este repositorio) | no disponible (aproximadamente 35 GiB) | no disponible (maximo aproximado de 95 s por generacion) | en | Apache-2.0 (bloques) / Fish Audio Community License (pesos) | MoE con clonacion y dialogo multi-hablante |
| Alternativas de TTS open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- No hay troceado automatico de textos largos: `max_new_frames` (por defecto 2048, unos 95 segundos) limita cada generacion y el texto largo debe dividirse manualmente.
- La licencia de los pesos (Fish Audio Community License) prohibe clonar la voz de una persona real sin su consentimiento y ofrecer la generacion de voz a terceros como servicio alojado; la licencia Apache-2.0 solo cubre los bloques de codigo.
- Riesgo de alucinacion y artefactos en la voz clonada: la model card advierte que una transcripcion literal con hesitaciones hace que la voz clonada exagere esas hesitaciones; se recomienda transcripcion limpia.
- El consumo de VRAM (21-29 GiB) excluye la mayoria de GPUs de consumo y complica el despliegue en produccion sin hardware de datacenter.
- Menos slots de cache implican mas lentitud; el group offloading alternativo es notablemente mas lento que la cache de expertos.
- `leaf_level` offloading y `use_stream=True` no son compatibles con el modelo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/drama_3_custom_blocks
- Pesos del modelo: https://huggingface.co/OzzyGT/drama_3_diffusers
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Licencia de los bloques: https://huggingface.co/OzzyGT/drama_3_custom_blocks/blob/main/LICENSE
- Cache de expertos: https://huggingface.co/OzzyGT/drama_3_custom_blocks/blob/main/moe_cache.py
- Ejemplo de audio: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/drama_3/dialogue.wav
