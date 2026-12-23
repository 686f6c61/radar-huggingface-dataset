# StopTryharding/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-Basalt

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-Basalt es un empaquetado híbrido en formato `.basalt` del modelo multimodal Muse-Glimmer 1.5 de 30.000 millones de parámetros, publicado por el usuario StopTryharding. El paquete combina tres componentes: los pesos de texto cuantizados en GGUF `IQ3_XXS` (generados por ISTA-DASLab con el método GSQ-RCO), un borrador especulativo nativo NVFP4 DFlash 2 de Meta y, en la variante con visión, un codificador visual MXFP8/NVFP4. El objetivo es ejecutar el modelo completo, con ventana de contexto de 262.144 tokens y caché KV en FP8, dentro de una GPU consumer de 16 GB (RTX 5070 Ti, arquitectura Blackwell `sm_120`).

La relevancia de este paquete es de ingeniería de despliegue más que de modelado: demuestra que es posible cargar un modelo de 30B multimodal con 256K de contexto en VRAM consumer mediante cuantización agresiva a 3 bits, decodificación especulativa y paginación del codificador visual en RAM bloqueada. No obstante, requiere un fork personalizado del motor Basalt (`nan0bug00/basalt`, rama `museglimmer-iq-gguf`), ya que el repositorio upstream no puede cargar estos packs.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creación y actualización el 23 de diciembre de 2026, lo que indica un artefacto muy reciente y sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con decodificación especulativa DFlash 2; 39 capas de ventana deslizante con RoPE NEOX |
| Parametros totales | 30.000 millones (30B, según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (caché KV en FP8) |
| Tipos de cuantizacion | IQ3_XXS (pesos de texto, GGUF), NVFP4 (borrador especulativo y visión), MXFP8 (codificador visual), BF16 (embeddings fijados en RAM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (packs híbridos: `vision.basalt` de 15,134 GiB y `novision.basalt` de 13,521 GiB) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5 de 30B, desarrollado por Meta Superintelligence Labs. La arquitectura combina un transformer de texto con 39 capas de atención de ventana deslizante (con permutación de filas RoPE `NORM → NEOX` aplicada sin pérdida durante la conversión) y un codificador de visión separado. El paquete incorpora además un borrador especulativo DFlash 2 en NVFP4 que permite generar varios tokens por paso de verificación, con `--spec 16` como configuración recomendada.

El proceso de empaquetado aplica la cuantización GSQ-RCO `IQ3_XXS` de ISTA-DASLab sobre los pesos de texto, mantiene los embeddings en BF16 en RAM del host y, en la variante con visión, pagina el codificador visual (1,62 GiB) en RAM bloqueada para liberar VRAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento de múltiples pasos y modo de esfuerzo de razonamiento configurable (`reasoning_effort`, con valor `low` en las pruebas publicadas).
- Comprensión de imágenes mediante el codificador visual MXFP8/NVFP4 incluido en el pack `vision.basalt`.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa con borrador DFlash 2 para acelerar la generación (hasta 121,6 tokens/s en código según las mediciones del autor).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto y caché KV en FP8, el modelo puede procesar contratos, informes técnicos o bases de código completas en una sola pasada sin troceado, manteniendo coherencia entre secciones distantes.
- Asistente de código en local: el rendimiento medido de 121,6 tokens/s en generación de código sobre una RTX 5070 Ti lo hace viable para autocompletado y revisión de código en estaciones de trabajo sin GPU de datacenter.
- Atención al cliente multimodal: la variante con visión permite gestionar conversaciones multi-turno donde el usuario adjunta capturas de pantalla, facturas o formularios, con contexto suficiente para recordar interacciones previas.
- Procesamiento de imágenes en pipelines locales: el codificador visual paginado en RAM permite clasificar o describir imágenes en entornos con 16 GB de VRAM, útil para triaje documental o moderación de contenido.
- Investigación sobre cuantización extrema: el paquete sirve como referencia reproducible para estudiar el impacto de IQ3_XXS y la decodificación especulativa NVFP4 en calidad y latencia sobre hardware Blackwell consumer.
- Despliegue en servidor local compatible con OpenAI: el motor Basalt expone un endpoint compatible con la API de OpenAI en streaming, lo que permite sustituir llamadas a APIs externas en prototipos con requisitos de privacidad.
- Evaluación de arquitecturas híbridas de memoria: la combinación de pesos cuantizados, borrador especulativo y visión paginada es un caso de estudio para ingeniería de sistemas de inferencia en VRAM limitada.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en una RTX 5070 Ti (300 W, `kv=fp8`, `ctx=262.144`, `spec=16`, `vision=dynamic`, 14,0/16,3 GiB de VRAM usados, `temperature=0`, `reasoning_effort=low`):

| Carga de trabajo | Prompt (tokens) | Generación (tokens) | TTFT | Prefill | Decode | Tok/Win |
|---|---:|---:|---:|---:|---:|---:|
| Pequeña · prosa | 185 | 256 | 200 ms | 1.544 t/s | 78,7 t/s | 2,84 |
| Pequeña · código | 190 | 256 | 198 ms | 1.706 t/s | 121,6 t/s | 4,41 |
| Mediana · ~2,4K | 2.440 | 128 | 1,36 s | 1.902 t/s | 100,2 t/s | 3,69 |
| Grande · ~9,3K | 9.324 | 128 | 5,02 s | 1.888 t/s | 101,8 t/s | 3,82 |
| Muy grande · ~36,7K | 36.672 | 128 | 20,90 s | 1.761 t/s | 102,0 t/s | 3,96 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,0 GiB en uso pico para el pack con visión a 262K de contexto FP8; 16,3 GiB asignados con `--vram-reserve-mib 256`. El pack sin visión ocupa 13,521 GiB en disco frente a 15,134 GiB del pack con visión.
- GPU recomendadas: NVIDIA Blackwell con `sm_120` (RTX 5070 Ti es la referencia medida). El formato `.basalt` está diseñado específicamente para esta arquitectura y sus instrucciones NVFP4.
- Cabe en GPU consumer: sí, en RTX 5070 Ti de 16 GB según las mediciones del autor. No hay datos para otras GPU consumer.
- Opciones de despliegue: motor Basalt, obligatoriamente desde el fork `nan0bug00/basalt` (rama `museglimmer-iq-gguf`). El repositorio upstream `jesdga95/basalt` no puede cargar estos packs. Se ofrece modo CLI (`basalt.exe`) y modo servidor (`basalt serve`) con endpoint compatible con OpenAI.
- Latencia y throughput: TTFT de 198-200 ms para prompts pequeños y 20,90 s para 36,7K tokens; decodificación entre 78,7 y 121,6 tokens/s según la carga.
- Nota de configuración: con `vram-reserve-mib` a 512 MiB se queda unos 122 MiB por debajo del contexto FP8 de 262K en una tarjeta de 16 GB; el autor recomienda 256 MiB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural:

| Modelo | Parámetros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-Basalt | 30B | 262.144 | `.basalt` (IQ3_XXS + NVFP4) | Apache 2.0 |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | 30B | no disponible | safetensors NVFP4 | no disponible en la información |
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (ISTA-DASLab) | 30B | no disponible | GGUF IQ3_XXS | no disponible en la información |

## Limitaciones y advertencias

- Requiere un fork no oficial del motor Basalt (`nan0bug00/basalt`, rama `museglimmer-iq-gguf`); el repositorio upstream no carga estos packs, lo que supone una dependencia de mantenimiento y un riesgo para producción.
- La cuantización IQ3_XXS a 3 bits implica pérdida de calidad frente a los pesos originales; no hay benchmarks de calidad publicados que cuantifiquen esa degradación.
- El formato `.basalt` está atado a NVIDIA Blackwell `sm_120`; no es portable a GPU Ampere, Ada ni a hardware no NVIDIA.
- El codificador visual se pagina en RAM bloqueada, por lo que el rendimiento con visión depende de la memoria del host y no solo de la VRAM.
- El modelo tiene 0 descargas y 0 likes, sin validación comunitaria; el artefacto es muy reciente.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni restricciones adicionales de la licencia Apache 2.0 más allá de las estándar.
- El contexto de 262.144 tokens en FP8 exige ajustar `vram-reserve-mib` a 256 MiB en tarjetas de 16 GB; configuraciones superiores provocan errores de memoria.
- Las mediciones publicadas usan `reasoning_effort=low` y `temperature=0`; el rendimiento con esfuerzo de razonamiento alto no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StopTryharding/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-Basalt
- Modelo base NVFP4 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Borrador especulativo NVFP4 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- GGUF IQ3_XXS (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Fork de Basalt requerido: https://github.com/nan0bug00/basalt/tree/museglimmer-iq-gguf
- Repositorio upstream de Basalt: https://github.com/jesdga95/basalt
- Script de conversión: https://github.com/nan0bug00/basalt/blob/museglimmer-iq-gguf/tools/convert/museglimmer_gguf_pack.py
