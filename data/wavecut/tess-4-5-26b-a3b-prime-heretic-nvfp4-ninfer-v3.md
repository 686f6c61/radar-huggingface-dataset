# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-Prime-heretic NVFP4 (NInfer v3) es un artefacto cuantizado en formato `.ninfer` publicado por WaveCut, derivado de Tess-4.5-26B-A3B-Prime-heretic, una versión "decensored" de Duckets/Tess-4.5-26B-A3B-Prime (Inkling 2 Mini con el LoRA Prime de nokeep fusionado). El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) y bucle iterativo (looped transformer) de 26,4B parámetros totales y 3,4B activos por token, con torre de visión y soporte de tool calling y razonamiento.

Este artefacto concreto empaqueta en un único fichero de 18.995.885.056 bytes (17,7 GiB) el modelo cuantizado en NVFP4, la torre de visión, dos drafters de decodificación especulativa (DSpark y DFlash2) y el tokenizador. Está diseñado exclusivamente para ejecutarse en NInfer-all, un fork de NInfer mantenido por el propio autor; las builds estándar de NInfer rechazan el fichero. Su relevancia radica en ofrecer una vía de despliegue compacta y con decodificación especulativa integrada para un modelo multimodal de 26B con contexto extenso y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas almacenadas ejecutadas como 48 visitas; capas núcleo 6-17 repetidas tres veces) |
| Parametros totales | 26,4B (modelo base Inkling 2 Mini) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | Hasta 65.536 tokens (configurado con `--max-context 65536` en el ejemplo de ejecución) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados capas 0-19), Q8_0 (atención, head, tabla de tokens, expertos capas 20-23), Q8_G32 (proyecciones DFlash2), IQ4_NL (drafter DSpark), FP32 (router, convoluciones, controladores de bucle, normas), BF16 (tablas Markov, proyección de parches de visión) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (fichero único, librería `ninfer`; tags incluyen gguf y nvfp4) |
| Tamano del repositorio | 19,0 GB (fichero único de 17,7 GiB) |
| Torre de vision | Incluida (Q8_0, 346 MB, derivada de `mmproj-Inkling-2-Mini-Q8_0.gguf`) |
| Drafters de decodificacion especulativa | DSpark (373 MB, IQ4_NL) y DFlash2 (Q8_G32) |
| Revision de tokenizador | `4560e975` de `WaveCut/Tess-4.5-26B-A3B-Prime-heretic` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con bucle (looped transformer): 24 capas almacenadas que se ejecutan como 48 visitas, repitiendo tres veces las capas núcleo 6-17. Sobre esta columna vertebral se aplica una mezcla de expertos con 26,4B parámetros totales y 3,4B activos por token, lo que reduce el coste computacional por token manteniendo capacidad de representación. El checkpoint incluye además una torre de visión para entrada image-text-to-text y dos drafters de decodificación especulativa (DSpark y DFlash2) que aceleran la generación.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Se sabe que el modelo deriva de Duckets/Tess-4.5-26B-A3B-Prime (Inkling 2 Mini) con el LoRA Prime de nokeep fusionado, y que la variante "heretic" es una versión decensored/uncensored. El artefacto NInfer v3 preserva los valores NVFP4 originales del checkpoint en los expertos enrutados de las capas 0-19 y sigue la receta de cuantización de `Tess-4.5-26B-A3B-NVFP4-NInfer-all` para el resto; la torre de visión, ambos drafters, el router, los controladores de bucle, las normas, la tabla de tokens y el head son idénticos byte a byte a ese artefacto.

## Capacidades

- Generación de texto y razonamiento multi-paso (tag `reasoning`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, torre de visión incluida).
- Tool calling y function calling (tag `tool-calling`).
- Decodificación especulativa integrada mediante dos drafters (DSpark y DFlash2).
- Soporte de agentes y razonamiento encadenado.
- Capacidades multilingües limitadas al inglés.
- Modo "decensored"/"uncensored" (sin filtros de contenido, según los tags `heretic`, `uncensored`, `decensored`).
- Contexto de hasta 65.536 tokens.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para mantener el historial completo de una sesión de soporte sin truncar, y con tool calling para consultar sistemas de tickets o bases de conocimiento.
- Generación de código asistida en producción: el soporte de tool calling y razonamiento permite integrarlo en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias, con la decodificación especulativa reduciendo la latencia en bucles de generación largos.
- Análisis de documentos con imágenes: la torre de visión y el contexto de 65K tokens permiten procesar capturas de pantalla, diagramas o documentos escaneados junto con texto largo, útil en extracción de información de informes o facturas.
- Agentes autónomos multi-paso: la combinación de reasoning, tool calling y contexto extenso lo hace adecuado para tareas que requieren planificación iterativa y llamadas a herramientas externas, como automatización de flujos de trabajo.
- Asistente de investigación técnica: el modelo puede resumir y razonar sobre documentación extensa (hasta 65K tokens) en inglés, con capacidad de citar y estructurar respuestas.
- Procesamiento batch de contenido multimodal: al empaquetar visión, modelo y drafters en un único fichero de 17,7 GiB, es viable desplegarlo en una sola GPU para tareas de clasificación o descripción de imágenes a escala.
- Entornos con requisitos de contenido sin filtros: la variante heretic/decensored está pensada para casos donde se necesita generar contenido sin restricciones editoriales, aunque esto conlleva riesgos que se detallan en la sección de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen (`assets/speed-memory.png`) sobre velocidad de decodificación y memoria GPU para los pesos, pero no se proporcionan cifras numéricas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 17,7 GiB, por lo que se necesita una GPU con al menos ~18-20 GiB de VRAM para cargar los pesos; la memoria adicional para el contexto (hasta 65.536 tokens) y la torre de visión incrementará el requisito total.
- GPU recomendadas: NVIDIA con soporte CUDA. La imagen Docker ofrece variantes `cuda13.4` y `cuda12.9` (esta última para Tesla V100). No se especifican modelos concretos recomendados.
- Cabe en GPU de consumo: no se confirma explícitamente, pero 17,7 GiB de pesos excede la VRAM de la mayoría de GPU de consumo (RTX 4090 con 24 GB podría alojar los pesos, aunque el margen para contexto y activaciones es limitado).
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), en Linux y Windows con GPU NVIDIA. Se puede ejecutar vía binario `ninfer-serve` o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el fichero; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras numéricas. La inclusión de dos drafters de decodificación especulativa sugiere optimización de velocidad de decodificación, pero no hay datos cuantitativos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic NVFP4 NInfer v3 (este) | 26,4B / 3,4B | 65.536 | Apache 2.0 | Solo NInfer-all |
| Tess-4.5-26B-A3B-NVFP4-NInfer-all | 26,4B / 3,4B (mismo base) | no disponible | Apache 2.0 | Solo NInfer-all |
| Duckets/Tess-4.5-26B-A3B-Prime (base sin decensored) | 26,4B / 3,4B | no disponible | no disponible | Hugging Face |
| WaveCut/Tess-4.5-26B-A3B-Prime-heretic (base sin cuantizar) | 26,4B / 3,4B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La principal diferencia de este artefacto frente a sus alternativas es el empaquetado en un único fichero `.ninfer` con visión y drafters integrados, y su dependencia exclusiva de NInfer-all.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el fichero solo funciona con el fork `iamwavecut/ninfer-all` (release `2026-12-05.6` o posterior). Las builds estándar de NInfer lo rechazan, lo que limita la portabilidad y el soporte comunitario.
- Modelo "decensored"/"uncensored": la variante heretic elimina filtros de contenido, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o dañino en producción.
- Idioma: solo soporta inglés; no hay capacidades multilingües confirmadas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al derivar de un modelo decensored y de un LoRA fusionado, los sesgos del modelo base pueden amplificarse.
- Riesgo de alucinación: no se proporcionan evaluaciones de fiabilidad; como cualquier LLM, existe riesgo de alucinación, especialmente en razonamiento multi-paso.
- Contexto: aunque se configura hasta 65.536 tokens, no se documenta el rendimiento real a esa longitud ni si hay degradación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el LoRA fusionado pueden tener condiciones adicionales no detalladas en la información disponible.
- Cuantización NVFP4: la cuantización de los expertos enrutados a 4 bits puede introducir pérdida de precisión frente al modelo en BF16/FP16; no se cuantifica el impacto.
- Mantenimiento: el autor solicita patrocinio para costear las GPU de NInfer-all, lo que plantea dudas sobre la sostenibilidad a largo plazo del runtime.
- Fecha de creación: el artefacto está fechado en diciembre de 2026, lo que puede indicar un modelo muy reciente con poca validación comunitaria (41 descargas, 3 likes).

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-v3
- Modelo base (heretic): https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo base original (Prime): https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Artefacto de referencia NVFP4 NInfer-all: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor (patrocinio): https://selit.ski/#contact
