# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-Prime-heretic NVFP4 NInfer v3 es un artefacto cuantizado del modelo Tess-4.5-26B-A3B-Prime-heretic, publicado por WaveCut. Se trata de una variante "decensored" (sin los filtros de rechazo típicos de los modelos alineados) de Duckets/Tess-4.5-26B-A3B-Prime, al que se le ha fusionado el LoRA Prime de nokeep. El modelo subyacente es Inkling 2 Mini, un transformer con mezcla de expertos (MoE) y arquitectura looped-transformer de 26,4 mil millones de parámetros totales, de los cuales 3,4 mil millones están activos por token.

El artefacto empaqueta en un único fichero `.ninfer` de 17,7 GiB el modelo cuantizado en NVFP4, la torre de visión, el drafter DSpark y el drafter DFlash2 de incoai, además del tokenizador y la plantilla de chat. Está diseñado específicamente para ejecutarse en NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor. La relevancia de este lanzamiento radica en que permite desplegar un modelo multimodal de 26B con razonamiento, tool calling y decodificación especulativa en GPUs NVIDIA de consumo, algo que las versiones sin cuantizar o los motores estándar no permiten de forma tan directa.

La ventana de contexto máxima indicada en el ejemplo de ejecución es de 65.536 tokens, y el modelo está etiquetado únicamente para inglés. La licencia es Apache 2.0, lo que facilita su uso tanto comercial como de investigación, siempre que se respeten las condiciones de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y looped-transformer; 24 capas almacenadas que se ejecutan como 48 visitas (capas núcleo 6-17 tres veces) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 65.536 tokens (según el ejemplo de ejecución con `--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados en capas 0-19), Q8_0 (atención, cabeza, tabla de tokens y expertos de capas 20-23), Q8_G32 (proyecciones DFlash2), IQ4_NL (drafter DSpark), BF16 (proyección de parches de visión, tablas Markov), FP32 (router, convoluciones, controladores de bucle, normas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (fichero único de 18.995.885.056 bytes, SHA-256 `2e819068b80b78f242bd00c6f58aab2adc717dfd1100cead3e13ad9548209f86`); también etiquetado como gguf y nvfp4 |

## Arquitectura y entrenamiento

El modelo base, Inkling 2 Mini, emplea una arquitectura de mezcla de expertos (MoE) con 24 capas almacenadas que se ejecutan en 48 visitas mediante un esquema de bucle (looped-transformer): las capas núcleo 6-17 se recorren tres veces, lo que aumenta la profundidad efectiva sin incrementar los parámetros almacenados. Con 26,4B parámetros totales y 3,4B activos por token, el coste de inferencia por token es comparable al de un modelo denso de ~3,4B, mientras que la capacidad representacional se acerca a la de un modelo de 26B. El checkpoint original proviene de Duckets/Tess-4.5-26B-A3B-Prime, al que nokeep añadió el LoRA Prime, y posteriormente WaveCut aplicó una modificación "heretic" para eliminar los mecanismos de rechazo aprendidos por alineamiento.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se empleó RLHF o DPO; estos datos no están disponibles en la model card proporcionada. La cuantización de este artefacto mantiene los valores NVFP4 originales de los expertos enrutados en las capas 0-19 (bit a bit respecto al checkpoint) y aplica la receta de Tess-4.5-26B-A3B-NVFP4-NInfer-all al resto de componentes. Se incluyen dos drafters para decodificación especulativa: DSpark (del propio modelo Tess, en IQ4_NL con cuantización ponderada por entrada y tablas Markov en BF16) y DFlash2 (de incoai, entrenado para el modelo base, con proyecciones Q8_G32 y convoluciones y códecs en BF16). La torre de visión procede de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org y ocupa 346 MB.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo de pensamiento (thinking mode) según las etiquetas del modelo.
- Generación de código y manejo de matemáticas, coherente con el rango de capacidad de un MoE de 26B/3,4B activos.
- Capacidades de visión: pipeline `image-text-to-text`, con torre visual incluida en el artefacto.
- Soporte de tool calling / function calling, según las etiquetas del modelo.
- Soporte de agentes y razonamiento multi-paso, según las etiquetas.
- Decodificación especulativa integrada mediante dos drafters (DSpark y DFlash2), que acelera la generación.
- Capacidades multilingües limitadas al inglés (único idioma etiquetado).
- Variante "heretic"/"decensored": elimina los filtros de rechazo del modelo alineado original, lo que permite respuestas sin negativas prefijadas en temas sensibles.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para mantener el historial completo de una sesión y documentación de soporte adjunta, con respuestas rápidas gracias a los 3,4B parámetros activos por token.
- Generación de código en producción: el soporte de tool calling y la ventana de 65.536 tokens permiten integrarlo en pipelines de CI/CD para revisión automática de pull requests, generación de pruebas o corrección de errores con contexto de repositorio.
- Análisis de documentos con imágenes: la torre de visión integrada permite procesar capturas de pantalla, diagramas o formularios escaneados junto con texto, útil para extracción de información en flujos de back office.
- Agentes autónomos multi-paso: el soporte de razonamiento multi-paso y tool calling lo hace apto para orquestar tareas que requieren llamadas a APIs, consultas a bases de datos y decisiones encadenadas.
- Asistente de investigación sin restricciones temáticas: al ser una variante "decensored", es adecuado para entornos de investigación donde se necesita explorar temas sensibles sin que el modelo rechace la consulta por política de contenido.
- Despliegue en estaciones de trabajo con GPUs de consumo: al caber en 17,7 GiB de pesos cuantizados, permite uso local en GPUs como RTX 4090 (24 GB) para prototipado e inferencia personal.
- Traducción y generación en inglés: aunque no cubre otros idiomas, es adecuado para tareas de generación y reescritura en inglés con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye una gráfica de velocidad de decodificación y memoria GPU para los pesos (`assets/speed-memory.png`), pero no se proporcionan valores numéricos de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,7 GiB para los pesos en el fichero `.ninfer`, más overhead de contexto KV y activaciones; con 65.536 tokens de contexto se requiere margen adicional.
- GPU recomendadas: NVIDIA con soporte CUDA; el autor indica compatibilidad con CUDA 13.4 y CUDA 12.9 para Pascal y Volta. No se especifican modelos concretos, pero por tamaño encaja en RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB) y Tesla V100 (con CUDA 12.9).
- Cabe en GPU de consumo: sí, en GPUs con al menos 24 GB de VRAM como la RTX 4090 o la RTX 3090, siempre que se ejecute con NInfer-all.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), en Linux y Windows con GPUs NVIDIA, mediante binario `ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). El NInfer estándar rechaza el fichero.
- Latencia y throughput estimados: no disponibles; la model card solo incluye una gráfica sin valores numéricos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor de despliegue | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic NVFP4 NInfer v3 (este) | 26,4B totales / 3,4B activos | 65.536 | Apache 2.0 | NInfer-all únicamente | Variante decensored, con visión y dos drafters |
| Tess-4.5-26B-A3B-NVFP4-NInfer-all | 26,4B / 3,4B activos | no disponible | Apache 2.0 | NInfer-all | Mismo modelo base sin el LoRA Prime ni la modificación heretic |
| WaveCut/Tess-4.5-26B-A3B-Prime-heretic (base) | 26,4B / 3,4B activos | no disponible | Apache 2.0 | NInfer estándar | Versión sin cuantizar NVFP4 ni empaquetado en fichero único |
| Duckets/Tess-4.5-26B-A3B-Prime | 26,4B / 3,4B activos | no disponible | no disponible | no disponible | Modelo original con alineamiento estándar |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; como modelo entrenado principalmente en inglés, es probable que presente sesgos culturales y lingüísticos propios de los datos de entrenamiento en ese idioma.
- Riesgo de alucinación: inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones específicas de fidelidad factual.
- Limitaciones de contexto o idioma: el modelo solo está etiquetado para inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado. La ventana máxima documentada es de 65.536 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el artefacto depende de NInfer-all, un fork mantenido por un particular que solicita patrocinio para sufragar GPU; la continuidad del soporte no está garantizada.
- Caveat importante para producción: el fichero solo funciona con NInfer-all (rama `master`, release `2026-12-05.6` o posterior); el NInfer estándar lo rechaza. No es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- La variante "heretic"/"decensored" elimina los filtros de rechazo, lo que puede producir contenido inapropiado o no seguro si se despliega sin moderación adicional. Para usos públicos es recomendable añadir una capa de filtrado propia.
- El tamaño del repo (19,0 GB) y el requerimiento de CUDA 13.4 (o 12.9 para Pascal/Volta) limitan el despliegue a entornos concretos y actualizados.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3
- Modelo base heretic: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo original con LoRA Prime: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Artefacto de referencia NVFP4 NInfer-all: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release específica `2026-12-05.6`: https://github.com/iamwavecut/ninfer-all/tree/2026-12-05.6
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y `cuda12.9` para Pascal y Volta)
- Contacto del autor para patrocinio: https://selit.ski/#contact
