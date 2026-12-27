# thepatch/Magenta-RealTime-2-GGUF

## Resumen

Magenta RealTime 2 GGUF es un repositorio de conversiones a formato GGUF del modelo Magenta RealTime 2 (MRT2) de Google DeepMind, desarrolladas por el usuario thepatch para su uso con el runtime `mrt.cpp`. MRT2 es un transformer de generacion musical en tiempo real que reproduce notas MIDI en el estilo indicado por un prompt de texto, tanto en modo en directo como offline. El modelo base cuenta con 2.406.695.942 parametros en su variante completa y dispone tambien de una variante pequena de 230 millones de parametros.

La relevancia de este repositorio radica en que ofrece versiones cuantizadas (Q8_0 y Q4_K_M) del modelo original de Google, reduciendo el peso en disco de 2,7 GB a 1,7 GB en la variante base y a 311 MB en la variante small, lo que permite ejecutar generacion musical en tiempo real en GPUs de consumo. Para el funcionamiento completo se requiere adicionalmente el codec SpectroStream (`spectrostream-mrt3-F32.gguf`) y los recursos de MusicCoCa para los prompts de estilo.

El pipeline declarado en el Hub es `text-to-audio` y la licencia heredada es CC BY 4.0, la misma que el modelo original de Google. No se especifican idiomas soportados ni datos de contexto en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible) |
| Parametros totales | 2.406.695.942 (variante base); variante small de 230 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M (GGML); codec auxiliar en F32 |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

Ficheros publicados:

| Fichero | Tamano | Uso |
|---|---|---|
| `magenta-realtime-2-base-Q8_0.gguf` | 2,7 GB | Mas cercano al original; opcion por defecto en MRT2Keys |
| `magenta-realtime-2-base-Q4_K_M.gguf` | 1,7 GB | Menor descarga y menos memoria GPU; opcion por defecto en `darius-server` |
| `magenta-realtime-2-small-Q8_0.gguf` | 311 MB | Variante de 230 M para GPUs mas ligeras |

## Arquitectura y entrenamiento

El modelo base es un transformer de generacion musical de Google DeepMind disenado para sintetizar audio a partir de prompts de estilo textuales y control de notas MIDI. La conversion a GGUF transforma los pesos originales `mrt2_base.safetensors` y `mrt2_small.safetensors` (revision `010aa0dcb0dfd27b24f0ad07b4dad63e8f9521cc` del repositorio `google/magenta-realtime-2`) mediante el script `tools/convert-mrt2.py` de `mrt.cpp`. Durante la conversion, el factor de escala aprendido de las query de cada atencion se pliega en la proyeccion de query y la sink key, y las proyecciones del transformer se cuantizan con GGML.

El pipeline completo requiere el codec SpectroStream (`spectrostream-mrt3-F32.gguf`, compartido con MRT3) y recursos de MusicCoCa (`spm.model`, `text_encoder.tflite`, `mapper.tflite`, `pretrained_vector_quantizer.tflite`) para procesar los prompts de estilo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales en la model card.

## Capacidades

- Generacion musical en tiempo real a partir de prompts de estilo textuales, con salida controlada por eventos de notas MIDI.
- Funcionamiento tanto en modo en directo (streaming) como offline.
- Control de la interpretacion por nota: el modelo reproduce las notas que se le indican aplicandoles el estilo solicitado.
- Soporte de cuantizacion en dos niveles (Q8_0 y Q4_K_M) para ajustar calidad y consumo de memoria.
- Variante ligera (230 M) para entornos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada o multilingueismo.

## Casos de uso

- Sintesis musical en directo: integrado en un DAW o controlador MIDI mediante `mrt.cpp`, el modelo genera audio en tiempo real a partir de los eventos de nota y un prompt de estilo, permitiendo tocar con instrumentaciones que no estan cargadas fisicamente.
- Prototipado de composicion: un compositor introduce una linea MIDI y obtiene varias versiones con estilos distintos para evaluar rapidamente arreglos antes de producirlos con instrumentos reales.
- Generacion offline de bases musicales: uso en modo offline para renderizar pistas completas a partir de un prompt y una secuencia de notas, con la variante Q8_0 como opcion de mayor fidelidad.
- Despliegue en hardware de consumo: la variante small Q8_0 (311 MB) permite ejecutar inferencia musical en GPUs ligeras o equipos modestos, por ejemplo en aplicaciones educativas o de aficionados.
- Aplicaciones interactivas de juego o instalaciones: el modelo puede responder a entradas MIDI del usuario en tiempo real dentro de experiencias interactivas que necesiten musica generativa adaptativa.
- Herramientas de accesibilidad musical: generacion de acompanamiento a partir de notas de entrada para usuarios que quieran explorar estilos sin necesitar librerias de instrumentos.
- Servidores de generacion musical: el fichero Q4_K_M se configura como opcion por defecto del servidor `darius-server`, lo que sugiere despliegues de servicio con restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,7 GB para `base-Q8_0`, alrededor de 1,7 GB para `base-Q4_K_M` y unos 311 MB para `small-Q8_0`, a los que hay que sumar la memoria del codec SpectroStream y de los recursos de MusicCoCa.
- GPU recomendadas: no disponibles; la variante small esta explicitamente pensada para GPUs mas ligeras.
- Compatibilidad con GPU de consumo: la variante small cabe en practicamente cualquier GPU de consumo moderna; las variantes base requieren al menos 4 GB de VRAM, aunque este dato no esta confirmado en la documentacion.
- Opciones de despliegue: `mrt.cpp` es el runtime de referencia, y la model card advierte que estos ficheros pueden no cargarse en otros programas que ejecuten MRT2 desde GGUF. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modelo esta disenado para generacion musical en tiempo real, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Magenta RealTime 2 GGUF (base Q8_0) | 2.406.695.942 | No disponible | CC BY 4.0 | GGUF | Conversion para `mrt.cpp` |
| Magenta RealTime 2 GGUF (base Q4_K_M) | 2.406.695.942 (cuantizado) | No disponible | CC BY 4.0 | GGUF | Menor peso en memoria |
| Magenta RealTime 2 GGUF (small Q8_0) | 230 M | No disponible | CC BY 4.0 | GGUF | Para GPUs ligeras |
| Magenta RealTime 2 original (Google) | 2.406.695.942 | No disponible | CC BY 4.0 | safetensors | Pesos sin cuantizar de referencia |
| Magenta RealTime 3 GGUF | No disponible | No disponible | No disponible | GGUF | Comparte el codec SpectroStream |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que los ficheros estan hechos para `mrt.cpp` y pueden no cargarse en otros programas que ejecuten MRT2 desde GGUF.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al original; la propia card la describe como "mas pequena" y con menor uso de VRAM, no como equivalente en calidad.
- El modelo no funciona de forma aislada: requiere el codec SpectroStream (`spectrostream-mrt3-F32.gguf`) y los recursos de MusicCoCa, que deben descargarse por separado.
- Los derechos de autor de los pesos originales son de Google LLC (2026) bajo CC BY 4.0; cualquier uso comercial debe respetar la atribucion y las condiciones de la licencia original de Google.
- No se documentan sesgos conocidos, riesgos de alucinacion, limitaciones de idioma ni de contexto en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creo el 27 de diciembre de 2026, por lo que no existen datos de uso en produccion.
- Al ser una conversion realizada por un tercero (`thepatch`), las garantias de integridad y soporte dependen del autor de la conversion, aunque se publican sumas SHA-256 de los ficheros originales y un fichero `SHA256SUMS` de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thepatch/Magenta-RealTime-2-GGUF
- Modelo base: https://huggingface.co/google/magenta-realtime-2
- Revision de los checkpoints originales: https://huggingface.co/google/magenta-realtime-2/tree/010aa0dcb0dfd27b24f0ad07b4dad63e8f9521cc/checkpoints
- Runtime mrt.cpp: https://github.com/betweentwomidnights/mrt.cpp
- Guia de generacion con MRT2 en mrt.cpp: https://github.com/betweentwomidnights/mrt.cpp/blob/main/docs/CLI.md#generate-with-mrt2
- Codec SpectroStream (repositorio Magenta RealTime 3 GGUF): https://huggingface.co/thepatch/Magenta-RealTime-3-GGUF
- Recursos MusicCoCa: https://huggingface.co/google/magenta-realtime-3/tree/d432ee581d834114ee99e1b11cca1b1d91f5b61b/resources/musiccoca
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Terminos de uso del modelo original: https://huggingface.co/google/magenta-realtime-2#terms-of-use
