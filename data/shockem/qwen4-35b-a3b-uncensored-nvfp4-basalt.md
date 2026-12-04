# Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B Uncensored NVFP4 Basalt es un empaquetado en formato `.basalt` (version 2) del checkpoint abliterado y sin censura de Qwen4-35B-A3B publicado por Kitani. El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B. La intervencion de Kitani aplica Heretic 2.1.0 sobre 34 tensores de proyeccion mediante una ablacion ortogonal que preserva la magnitud, eliminando los mecanismos de rechazo del modelo original.

El pack lo distribuye el usuario Shockem y su interes tecnico reside en el formato de empaquetado: los expertos enrutados se almacenan en NVFP4 (formato de cuantizacion de 4 bits en punto flotante de NVIDIA), las proyecciones densas en Q6_K y la tabla de n-gramas en Q8_0. El fichero ocupa 42,2 GiB (45.358.982.945 bytes), de los cuales 16,9 GiB corresponden a los expertos y 23,1 GiB a la seccion GGUF, dominada por la tabla de n-gramas.

Es relevante ahora porque combina tres tendencias recientes: la cuantizacion de precisión ultra-baja (NVFP4) aplicada a un MoE de gran tamano, la eliminacion de alineamiento via ablacion de pesos (abliteration) y un formato de empaquetado propietario (Basalt) que integra en un solo fichero los pesos, la tabla de n-gramas, el drafter MTP y el proyector de vision. No obstante, el propio autor advierte de que el pack no ha sido validado sobre pesos reales en el motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision y MTP, base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (nomenclatura del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q6_K (proyecciones densas), Q8_0 (tabla de n-gramas), Q2_0 (blobs de expertos del drafter MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | `.basalt` (formato version 2), no safetensors ni GGUF estandar |
| Tamano del fichero | 42,2 GiB (45.358.982.945 bytes) |
| Revision base del modelo original | c06f0c1 |
| Herramienta de ablacion | Heretic 2.1.0 (34 tensores de proyeccion) |
| Motor de inferencia | Basalt (arbol en `53aa09a6`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Incluye un proyector visual (`model.visual.*`) y un drafter de decodificacion especulativa multi-token (MTP), ademas de una tabla de n-gramas (`per_layer_token_embd.weight`) de 160.003.584 filas de 128 dimensiones repartida en 128 shards. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF o DPO del modelo original.

La modificacion de Kitani aplica Heretic 2.1.0, una tecnica de ablacion ortogonal que preserva la magnitud sobre 34 tensores de proyeccion, manteniendo el layout upstream (vision y MTP incluidos). El empaquetado posterior en Basalt cuantiza los expertos enrutados a NVFP4 mediante la regla de Model Optimizer, las proyecciones densas a Q6_K y la tabla de n-gramas a Q8_0 directamente desde los shards BF16 originales, sin recuantizar desde un pack previo. La innovacion tecnica destacable es la integracion en un unico fichero de pesos cuantizados, tabla de n-gramas, drafter MTP y proyector de vision, algo que los formatos convencionales no empaquetan de forma nativa.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: el pack incluye el proyector visual (`vision/mmproj` y `vision/text_vocab`) del checkpoint original.
- Decodificacion especulativa mediante el drafter MTP incluido en el fichero.
- Recuperacion aumentada por n-gramas: la tabla `per_layer_token_embd.weight` permite mecanismos de memoria o retrieval basados en n-gramas.
- Comportamiento sin censura: la ablacion de Kitani elimina los mecanismos de rechazo del modelo alineado original.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre abliteration: el pack permite estudiar el efecto de la ablacion ortogonal de Heretic 2.1.0 sobre 34 tensores comparando el comportamiento con el Qwen4-35B-A3B original, con la ventaja de disponer de pesos cuantizados listos para cargar en el motor Basalt.
- Experimentacion con cuantizacion NVFP4 en MoE: sirve para evaluar la perdida de calidad al cuantizar los expertos enrutados a 4 bits en punto flotante manteniendo proyecciones densas en Q6_K, un escenario poco documentado en modelos de este tamano.
- Evaluacion de decodificacion especulativa con MTP: el drafter incluido permite medir la aceleracion por especulacion en un MoE de 35B con solo 3B activos, util para calibrar expectativas de latencia en produccion.
- Procesamiento de documentos con vision: al incluir el proyector visual, puede emplearse en tareas de extraccion de informacion de imagenes o documentos escaneados, siempre que el motor Basalt soporte la ruta multimodal.
- Generacion de texto sin restricciones de rechazo: adecuado para entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin los filtros de alineamiento, como analisis de sesgos o red teaming controlado.
- Recuperacion y memoria por n-gramas: la tabla Q8_0 de 160 millones de filas puede aprovecharse para tareas de continuacion guiada o recuperacion de patrones frecuentes en dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ninguna prueba de velocidad en el motor capaz de cargar esta forma y que la nota upstream de "no validado sobre pesos reales" sigue aplicando hasta que exista dicha prueba.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 42,2 GiB, por lo que se necesita al menos 48 GB de VRAM para cargarlo completo sin offloading; con offloading parcial a RAM puede ejecutarse en GPUs de 24 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para carga completa; RTX 4090 (24 GB) solo con offloading.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 mediante offloading parcial, con penalizacion de latencia.
- Opciones de despliegue: exclusivamente el motor Basalt (formato `.basalt` version 2); no es compatible con vLLM, llama.cpp, Ollama ni TGI en su estado actual.
- Latencia y throughput: no disponibles; no se ha ejecutado ninguna prueba de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored NVFP4 Basalt | 35B totales / ~3B activos | no disponible | NVFP4 + Q6_K + Q8_0 | Apache 2.0 | `.basalt` v2 | Hugging Face, 0 descargas |
| kitaniai/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | safetensors | Hugging Face (checkpoint origen) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | safetensors | Hugging Face (modelo base) |

La comparativa se limita a las tres variantes de la misma familia presentes en la informacion. No se dispone de datos de rendimiento para contrastar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo sin censura: la ablacion elimina los rechazos de seguridad, por lo que puede generar contenido danino, ilegal o sesgado sin filtro. No apto para despliegue publico sin moderacion externa.
- Sin validacion en motor real: el autor confirma que no se ha ejecutado ninguna prueba de carga ni de velocidad; el pack puede no funcionar correctamente en el motor Basalt.
- Formato propietario: el `.basalt` version 2 solo lo carga el motor Basalt, lo que limita la portabilidad frente a GGUF o safetensors.
- Forma provisional: la forma Qwen4-35B-A3B esta marcada como provisional en el motor upstream, lo que anade riesgo de incompatibilidad.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones especificas tras la ablacion.
- Idiomas y contexto: no se dispone de informacion sobre cobertura linguistica ni longitud de ventana, lo que impide garantizar su comportamiento en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en entornos regulados.
- Cero traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni informes de calidad.

## Enlaces

- [Hugging Face: Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt](https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt)
- [Checkpoint origen: kitaniai/Qwen4-35B-A3B-Uncensored](https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio del motor Basalt](https://github.com/jesdga95/basalt)
