# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3

## Resumen
DeepSeek-V4.1-Flash-1214 es la actualización de diciembre de 2026 del modelo de mezcla de expertos (MoE) de DeepSeek que procesa texto e imágenes. Esta ficha corresponde a una cuantización concreta: la conversión a formato NInfer v4 realizada por WaveCut a partir del GGUF IQ2_XXS de Atomic Chat, el codificador DSpark en STQ de beamster y la tabla Engram en IQ4_NL.

Se trata de un artefacto de inferencia de precisión mixta pensado para ejecutar un modelo MoE de gran tamaño en una única GPU de 24 GB, dejando los expertos enrutados en memoria del host o en disco. Incluye en un solo archivo el modelo de texto, la torre de visión de la release y el borrador (drafter) DSpark para decodificación especulativa.

Su relevancia técnica es doble: por un lado, permite ejecutar un modelo multimodal y MoE de nivel frontera con hardware de consumo mediante cuantización IQ2_XXS con imatriz; por otro, exige un runtime específico (NInfer-all 2026-12-23.4 o posterior) y una tabla Engram externa de 103,32 GiB, por lo que no es un GGUF portable a llama.cpp ni a Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con torre de visión y drafter DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS con imatriz (GSQ-RCO, precisión mixta) para pesos de texto; IQ4_NL para la tabla Engram; STQ de 1,75 bpw para el drafter; NInfer v4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .ninfer (NInfer v4), 133,50 GiB; tabla Engram .ninfer aparte, 103,32 GiB |
| Modelo base | AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (revisión ba936ab8c9ed) y deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relacion con el modelo base | cuantizado |
| Pipeline | image-text-to-text |
| Libreria / runtime | ninfer (requiere NInfer-all 2026-12-23.4 o posterior) |
| Tamano del repositorio | 290,8 GB |
| Descargas | 128.989 |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer de mezcla de expertos de DeepSeek en su variante V4.1-Flash del 14 de diciembre de 2026, con capacidad multimodal: lee texto e imágenes y genera texto. La conversión de WaveCut empaqueta en un mismo archivo los pesos de texto cuantizados por Atomic Chat desde las asignaciones de quantización de ISTA-DASLab, la torre de visión de la release y el único drafter disponible en la versión, denominado DSpark. Este drafter se toma del codificador STQ de beamster (1,75 bits por peso, revisión 46af6eb13ef4) y habilita decodificación especulativa.

La cuantización es de precisión mixta con etiquetas del autor como GSQ, RCO e imatriz sobre el esquema IQ2_XXS, además de una tabla Engram (en el modelo original, DeepSeek forme Engram) en IQ4_NL que debe cargarse por separado. Los expertos enrutados ocupan 123,0 GiB y quedan en memoria del host o en disco, mientras que el resto del modelo se aloja en la GPU. No hay información disponible sobre el número de tokens de entrenamiento, la composición del corpus ni el uso de RLHF, DPO u otras técnicas de alineamiento en esta ficha.

Los únicos datos de calidad publicados son las perplejidades de las cuantizaciones. En la comparativa propia de WaveCut, esta variante obtiene 1,848 de perplejidad sobre 16 KB de WikiText en NInfer frente a 2,036 de la variante IQ1_M (9 % peor esta última) y 1,850 de la variante sin censura. Atomic Chat midió el GGUF intermedio en llama.cpp frente a los pesos originales: perplejidad de 2,854 frente a 2,515 y 85,2 % de concordancia top-1 en texto neutro; 2,093 frente a 1,896 y 90,3 % de concordancia en código, sobre 12 ventanas de 4.096 tokens cada una.

## Capacidades
- Generación de texto y respuesta conversacional multi-turno con un modelo de gran tamaño cuantizado a IQ2_XXS.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text) mediante la torre de visión incluida en el archivo.
- Razonamiento de varios pasos orientado a agentes, según la categorización del modelo base (no hay benchmark específico disponible en esta ficha).
- Decodificación especulativa nativa mediante el drafter DSpark incluido, orientada a reducir latencia en inferencia autoregresiva.
- Soporte de cuantización de precisión mixta con tabla Engram externa: el modelo usa una memoria de asociación de gran tamaño separada de los pesos de texto.
- Capacidades multilingües: los idiomas soportados no están disponibles en la información proporcionada.

## Casos de uso
- Asistentes de atención al cliente con contexto visual: el modelo puede recibir capturas de pantalla o fotos junto con texto para resolver incidencias de productos, guiando al usuario con pasos precisos gracias a su torre de visión integrada.
- Automatización de flujos documentales: extracción de información a partir de facturas, formularios o contratos escaneados, combinando lectura de imagen y razonamiento sobre los datos obtenidos.
- Desarrollo de software asistido: asistencia en revisión de código y generación de parches en entornos con GPU de 24 GB, aprovechando la medición de Atomic Chat que sitúa la concordancia top-1 del GGUF en código en un 90,3 %.
- Análisis técnico de alto nivel: resolución de problemas complejos de ingeniería o matemáticas mediante razonamiento multi-paso, con la ventaja de la decodificación especulativa para mantener la interactividad.
- Evaluación de sistemas de agentes: pruebas de razonamiento en cadena y uso de herramientas en laboratorios de investigación que dispongan de una única GPU de 24 GB y memoria de host suficiente.
- Despliegue de un modelo de nivel frontera en infraestructura personal: las 128.989 descargas registradas reflejan un uso real de ejecución local del modelo frente a servidores en la nube, con los expertos en disco o en RAM del host.
- Fine-tuning de bajo impacto o estudio de cuantización: referencias de perplejidad y concordancia top-1 para investigar el efecto de IQ2_XXS con imatriz en modelos MoE.

## Benchmarks y rendimiento

| Metrica | Este modelo (IQ2_XXS) | IQ1_M | Uncensored IQ2_XXS | Referencia |
|---|---|---|---|---|
| Perplejidad WikiText 16 KB en NInfer | 1,848 | 2,036 | 1,850 | menor es mejor |
| Perplejidad GGUF en llama.cpp (texto neutro) | 2,854 | no disponible | no disponible | pesos originales: 2,515 |
| Concordancia top-1 (texto neutro) | 85,2 % | no disponible | no disponible | 12 ventanas de 4.096 tokens |
| Perplejidad GGUF en llama.cpp (código) | 2,093 | no disponible | no disponible | pesos originales: 1,896 |
| Concordancia top-1 (código) | 90,3 % | no disponible | no disponible | 12 ventanas de 4.096 tokens |
| Tamano del archivo | 133,50 GiB | 117,48 GiB | 134,09 GiB | |
| Expertos enrutados | 123,0 GiB | 107,0 GiB | 123,0 GiB | memoria del host o disco |

No hay resultados públicos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware
- VRAM: mínima de 24 GB en una única GPU NVIDIA; los expertos enrutados (123,0 GiB) residen en memoria del host o en disco, por lo que se necesita un sistema con entrada/salida rápida (NVMe) o RAM abundante.
- Almacenamiento: 133,50 GiB para el archivo principal más 103,32 GiB para la tabla Engram IQ4_NL; el repositorio completo ocupa 290,8 GB.
- GPU recomendadas: RTX 4090 u otras tarjetas de 24 GB como mínimo. Para mayor velocidad, tarjetas con más VRAM reducen el traslado de expertos desde el host.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con el esquema de expertos fuera de la GPU.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-23.4 o posterior, en Linux o Windows, o mediante la imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4. No es compatible con llama.cpp, vLLM, TGI ni Ollama, ya que usa formato .ninfer propio.
- Recursos de runtime: la conversión requiere CUDA; no hay datos de latencia ni de tokens por segundo publicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS (esta ficha) | MoE V4.1-Flash, totales no disponibles | no disponible | PPL WikiText 1,848 en NInfer | MIT | Hugging Face, runtime NInfer-all |
| WaveCut DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M | MoE V4.1-Flash, totales no disponibles | no disponible | PPL WikiText 2,036 (+9 %) | MIT | Hugging Face, archivo 16 GiB menor |
| WaveCut DeepSeek-V4.1-Flash-1214 Uncensored IQ2_XXS | MoE V4.1-Flash, totales no disponibles | no disponible | PPL WikiText 1,850 | MIT (62 matrices editadas por OpenUncensored) | Hugging Face |
| AtomicChat DeepSeek-V4.1-Flash-1214 GSQ-RCO GGUF | MoE V4.1-Flash, totales no disponibles | no disponible | PPL 2,854 texto / 2,093 código en llama.cpp | MIT (base) | Hugging Face, formato GGUF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | MoE V4.1-Flash, totales no disponibles | no disponible | PPL 2,515 texto / 1,896 código | no disponible | Hugging Face |

La comparativa queda restringida a variantes del mismo modelo y al GGUF intermedio; no se dispone de modelos alternativos de otra familia con métricas comparables en esta ficha.

## Limitaciones y advertencias
- Artefacto no portable: solo se ejecuta con NInfer-all 2026-12-23.4 o posterior; los pesos .ninfer no funcionan en llama.cpp, Ollama, vLLM ni TGI.
- Dependencia de un archivo externo obligatorio: sin la tabla Engram IQ4_NL de 103,32 GiB el modelo no carga correctamente.
- Degradacion por cuantizacion: el esquema IQ2_XXS reduce la perplejidad en texto neutro (85,2 % de concordancia top-1) y en código (90,3 %); no es apta para tareas sensibles a matices numéricos o de precisión fina sin validación previa.
- Riesgo de alucinación: inherente a los modelos de texto generativos, y probablemente amplificado por la cuantizaci6n extremadamente baja; conviene verificación en dominios críticos.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribución y el origen de los componentes (pesos de Atomic Chat, ISTA-DASLab, beamster) antes de redistribuir.
- Idiomas y contexto: la ficha no documenta idiomas soportados ni longitud de contexto; no se deben asumir prestaciones multilingües o de contexto largo.
- Requisitos severos de memoria: aunque la ejecución cabe en una GPU de 24 GB, necesita recursos de host (memoria o disco NVMe con 133,50 GiB) que pueden dominar la latencia si no estan dimensionados.
- Variante de la comunidad: extrae de una compilación GGUF de terceros; no tiene soporte oficial del equipo de DeepSeek.
- Financiación del autor: WaveCut pide patrocinadores para costear sus rentas de GPU, por lo que el mantenimiento del proyecto y de sus releases no tiene garantía de continuidad.

## Enlaces
- Hugging Face (este artefacto): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3
- Modelo base quantizado (GGUF de Atomic Chat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Drafter STQ de beamster: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Variante IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Variante Uncensored IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guía de configuración DeepSeek-V4.1: https://iamwavecut.github.io/ninfer-all/docs/deepseek-v41.html#deepseek-v41-flash-1214
- Metricas JSON del GGUF: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
