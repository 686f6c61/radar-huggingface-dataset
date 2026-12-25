# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-all

## Resumen

Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-all es un artefacto cuantizado en formato NVFP4 y empaquetado para NInfer v3 del modelo Tess-4.5-26B-A3B-Prime-heretic, publicado por el usuario WaveCut. Se trata de una variante "decensored" (sin los filtros de rechazo habituales) de Duckets/Tess-4.5-26B-A3B-Prime, una mezcla de expertos (MoE) de tipo looped-transformer con 26,4 mil millones de parametros totales y 3,4 mil millones activos por token, a la que se ha fusionado el LoRA Prime de nokeep. Toda la informacion disponible indica que el modelo esta orientado a la familia Inkling 2 Mini.

El artefacto empaqueta en un unico fichero `.ninfer` de 17,7 GiB el modelo principal, la torre de vision, un drafter DSpark y un drafter DFlash2 de incoai, ademas del tokenizador y la plantilla de chat. La cuantizacion es mixta: expertos enrutados en NVFP4 (capas 0-19), atencion y cabeza en Q8_0, router y controladores de bucle en FP32 y proyecciones especificas en BF16 o IQ4_NL.

Es relevante ahora porque combina tres tendencias activas a finales de 2026: arquitecturas MoE con capas recurrentes (looped-transformer), decodificacion especulativa integrada con doble drafter y cuantizacion de baja precision (NVFP4) para reducir la huella de memoria en GPUs NVIDIA. La licencia Apache 2.0 y el caracter "uncensored" lo hacen atractivo para proyectos que necesitan control total sobre las respuestas del modelo, aunque con las precauciones propias de los modelos sin alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer MoE (24 capas almacenadas ejecutadas como 48 visitas; capas core 6-17 repetidas tres veces) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token (MoE) |
| Longitud de contexto | 65.536 tokens (configurado con `--max-context 65536` en el ejemplo de ejecucion) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados capas 0-19), Q8_0 (atencion, cabeza, token table, expertos capas 20-23), Q8_G32 (proyecciones DFlash2), IQ4_NL (drafter DSpark), FP32 (router, convoluciones, controladores de bucle, normas), BF16 (proyeccion de parches, tablas Markov) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (unico fichero de 18.995.885.056 bytes; SHA-256 `2e819068b80b78f242bd00c6f58aab2adc717dfd1100cead3e13ad9548209f86`) |

## Arquitectura y entrenamiento

El modelo base es Duckets/Tess-4.5-26B-A3B-Prime, una arquitectura looped-transformer de tipo mezcla de expertos de la familia Inkling 2 Mini. Almacena 24 capas pero ejecuta 48 visitas: las capas nucleares 6 a 17 se recorren tres veces, lo que aumenta la profundidad efectiva sin incrementar el numero de parametros almacenados. Con 26,4B totales y 3,4B activos por token, el coste computacional por token se mantiene en el rango de un modelo denso de ~3B.

Este artefacto concreto no es un entrenamiento nuevo, sino una cuantizacion y empaquetado del checkpoint heretic (a su vez derivado del Prime con el LoRA de nokeep fusionado). Los expertos enrutados de las capas 0-19 conservan los valores NVFP4 del checkpoint original bit a bit; el resto sigue la receta del artefacto Tess-4.5-26B-A3B-NVFP4-NInfer-all, del que solo difieren las matrices de atencion y los bancos de expertos. La torre de vision proviene de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org (346 MB), el drafter DSpark es el de Tess en IQ4_NL con cuantizacion ponderada por entrada y tablas Markov en BF16 (373 MB), y el drafter DFlash2 es el Inkling-2-Mini-DFlash2 de incoai, entrenado sobre el modelo base y con proyecciones Q8_G32 y convoluciones y codebooks en BF16. No se dispone de informacion sobre el fracaso de tokens de entrenamiento, composicion del dataset ni el proceso de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): soporta entrada de imagenes y texto mediante la torre de vision integrada.
- Razonamiento multi-paso con etiquetas think (modo thinking).
- Soporte de tool calling y function calling, segun los tags del modelo.
- Capacidad de agentes y razonamiento encadenado (los tags incluyen `tool-calling` y `reasoning`).
- Decodificacion especulativa integrada con dos drafters independientes (DSpark y DFlash2) dentro del mismo fichero, lo que acelera la generacion.
- Multilingue: unicamente en ingles segun la model card.
- Sin filtros de rechazo (uncensored/decensored), lo que permite generar contenido que modelos alineados rechazarian.

## Casos de uso

- Inferencia multimodal en producción sobre GPU NVIDIA: al combinar torre de vision, modelo y drafters en un solo fichero de 17,7 GiB, se simplifica el despliegue y se reduce la gestion de artefactos multiples.
- Aplicaciones de analisis de imagenes y documentos: el pipeline image-text-to-text con contexto de 65.536 tokens permite procesar capturas de pantalla, diagramas o documentos con texto largo asociado.
- Generacion de codigo asistida por agentes: el soporte de tool calling y razonamiento multi-paso encaja en pipelines de desarrollo donde el modelo invoca herramientas (ejecucion de tests, lectura de ficheros) en bucles.
- Investigacion en modelos sin alineamiento: la variante heretic/uncensored permite estudiar comportamiento del modelo sin capas de rechazo en tareas de seguridad o red-teaming.
- Experimentacion con decodificacion especulativa: al incluir dos drafters distintos, sirve como banco de pruebas para medir ganancias de consumo y latencia frente a generacion autoregresiva estandar.
- Despliegue con cuantizacion NVFP4 en GPUs Blackwell o Ada: aprovecha el formato NVFP4 para reducir el ancho de banda de memoria en modelos MoE de tamaño medio-alto.
- Sustitucion de modelos GGUF en flujos NInfer existentes: al ser un artefacto NInfer v3, los usuarios de este runtime pueden evaluar una variante MoE looped sin cambiar su stack de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 17,7 GiB; con overhead de runtime (cache KV, buffers de drafter y vision) se recomienda al menos 24 GB de VRAM, con margen adicional para contexto largo.
- GPUs recomendadas: NVIDIA Blackwell o Ada (RTX 4090, RTX 5090) por soporte nativo de NVFP4; en GPUs con VRAM suficiente tambien funciona la imagen Docker `cuda13.4`. Para Pascal y Volta existe la imagen `cuda12.9`.
- Cabe en GPU de consumo: si, en RTX 4090/5090 con 24 GB o mas, siempre que se ajuste el contexto para dejar espacio a KV cache y drafters.
- Opciones de despliegue: NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`, release `2026-12-05.6` o superior). Upstream NInfer rechaza el fichero. Se proporciona imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal/Volta). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: la model card incluye una imagen con curvas de velocidad de decodificacion y memoria de pesos (`assets/speed-memory.png`), pero no se han extraido cifras numericas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-all (este) | 26,4B totales / 3,4B activos | 65.536 | Apache 2.0 | `.ninfer` v3 en NInfer-all |
| Tess-4.5-26B-A3B-NVFP4-NInfer-all | Misma arquitectura MoE looped-transformer | No disponible en la informacion proporcionada | No especificada en la informacion disponible | Formato `.ninfer` |
| Duckets/Tess-4.5-26B-A3B-Prime | 26,4B totales / 3,4B activos | No disponible en la informacion proporcionada | No especificada en la informacion disponible | Checkpoint original en Hugging Face |
| WaveCut/Tess-4.5-26B-A3B-Prime-heretic | 26,4B totales / 3,4B activos | No disponible en la informacion proporcionada | Apache 2.0 (heredada) | Checkpoint base de este artefacto |

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: upstream NInfer rechaza el fichero; sin el fork `iamwavecut/ninfer-all` o su imagen Docker no se puede cargar.
- Idioma: solo ingles segun la model card, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Modelo uncensored/decensored: no aplica filtros de rechazo, por lo que puede producir contenido sensible o inapropiado; requiere politicas de moderacion propias si se despliega en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; en modelos sin alineamiento el riesgo puede ser mayor.
- Sesgos: no hay informacion sobre el dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Cuantizacion NVFP4 en capas seleccionadas: puede degradar ligeramente la calidad frente al checkpoint en BF16/FP32; la model card no incluye comparativas de calidad frente al modelo base.
- Licencia Apache 2.0 sobre el artefacto, pero el modelo base y sus derivados pueden tener terminos adicionales no detallados en la informacion proporcionada.
- Soporte hardware restringido a NVIDIA; no hay documentacion sobre AMD, Apple Silicon ni CPU.
- El fichero pesa 17,7 GiB y la ejecucion en contextos muy largos puede agotar la VRAM en GPUs de 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-all
- Modelo base heretic: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo original Prime: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Artefacto NVFP4 de referencia: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release especifica: https://github.com/iamwavecut/ninfer-all/tree/2026-12-05.6
- Releases del runtime: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor (patrocinio): https://selit.ski/#contact
