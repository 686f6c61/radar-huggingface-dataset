# WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-all

## Resumen

Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-all es un artefacto cuantizado en formato `.ninfer` (v3) del modelo Tess-4.5-26B-A3B-Prime-heretic, publicado por el usuario WaveCut. El modelo subyacente es una variante "decensored" (sin los filtros de rechazo habituales) de Duckets/Tess-4.5-26B-A3B-Prime, que a su vez es Tess-4.5-26B-A3B con el LoRA "Prime" de nokeep fusionado. Se trata de un modelo MoE de tipo "looped transformer" (Inkling 2 Mini) con 26,4 mil millones de parámetros totales y 3,4 mil millones activos por token.

El artefacto empaqueta en un único archivo de 17,7 GiB el modelo, la torre de visión, el drafter DSpark y el drafter DFlash2 de incoai, lo que permite decodificación especulativa y entrada imagen-texto. La cuantización combina NVFP4 en los expertos enrutados de las capas 0-19, Q8_0 en atención y cabeza, y FP32 en router, convoluciones y normas. Está pensado exclusivamente para NInfer-all, el fork de NInfer mantenido por el propio autor, y no funciona con builds estándar de NInfer.

Su relevancia radica en ofrecer un modelo multimodal con razonamiento, tool calling y decodificación especulativa en un tamaño (~18 GB) que cabe en GPUs de consumo de gama alta con cuantización NVFP4, aunque con la limitación importante de depender de un runtime muy específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (Inkling 2 Mini); 24 capas almacenadas ejecutadas como 48 visitas (capas núcleo 6-17 tres veces) |
| Parámetros totales | 26,4 B |
| Parámetros activos | 3,4 B por token |
| Longitud de contexto | Hasta 65.536 tokens (flag `--max-context 65536` en el ejemplo de ejecución) |
| Tipos de cuantización | NVFP4 (expertos enrutados capas 0-19), Q8_0 (atención, cabeza, tabla de tokens, expertos capas 20-23), Q8_G32, IQ4_NL (drafter DSpark), BF16 (proyección de parches, tablas Markov), FP32 (router, convoluciones, controladores de bucle, normas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (un único archivo de 17,7 GiB; SHA-256 `2e819068b80b78f242bd00c6f58aab2adc717dfd1100cead3e13ad9548209f86`); tags indican también `gguf` y `nvfp4` |

Componentes incluidos en el archivo:

| Componente | Representación |
|---|---|
| Modelo | 1.241 objetos convertidos: 856 FP32, 246 Q8_0, 48 BF16, 40 NVFP4, 36 Q8_G32, 15 IQ4_NL |
| Torre de visión (`vision`) | Q8_0, FP32, BF16; 346 MB; procedente de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org |
| Drafter DSpark (`dspark`) | IQ4_NL con cuantización ponderada por entrada, tablas Markov BF16; 373 MB |
| Drafter DFlash2 (`dflash2`) | Inkling-2-Mini-DFlash2 de incoai; Q8_G32, BF16 |
| Tokenizer, plantilla de chat, config de generación | De `WaveCut/Tess-4.5-26B-A3B-Prime-heretic` (revisión `4560e975`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con arquitectura "looped": 24 capas almacenadas que se ejecutan como 48 visitas, revisitando las capas núcleo 6-17 tres veces. Los expertos enrutados de las capas 0-19 conservan los valores NVFP4 del checkpoint original bit a bit; el resto sigue la receta de Tess-4.5-26B-A3B-NVFP4-NInfer-all. Las matrices de atención y los bancos de expertos son lo único que difiere respecto a ese artefacto; la torre de visión, ambos drafters, el router, los controladores de bucle, las normas, la tabla de tokens y la cabeza son idénticos byte a byte.

El modelo es una versión "heretic" (decensored) del Tess-4.5-26B-A3B-Prime, que a su vez incorpora el LoRA "Prime" de nokeep fusionado sobre Tess-4.5-26B-A3B. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en ninguna de las etapas. Sí se indica que el drafter DFlash2 de incoai fue entrenado para el modelo base, lo que habilita decodificación especulativa nativa.

## Capacidades

- Generación de texto y razonamiento (tag `reasoning`).
- Comprensión de imágenes en modo imagen-texto (`image-text-to-text`, torre de visión incluida).
- Generación de código y matemáticas (no se detalla explícitamente, pero es esperable en un modelo de razonamiento de esta categoría).
- Tool calling / function calling (tag `tool-calling`).
- Decodificación especulativa mediante dos drafters integrados (DSpark y DFlash2).
- Capacidades multilingües: limitadas a inglés (`en`).
- Variante "heretic/uncensored/decensored": sin los filtros de rechazo del modelo original.

## Casos de uso

- Asistente multimodal en local: el modelo procesa imágenes junto con texto gracias a la torre de visión incluida (346 MB), por lo que puede describir capturas, diagramas o documentos escaneados en una máquina con GPU NVIDIA y ~18 GB de VRAM.
- Atención al cliente automatizada: con hasta 65.536 tokens de contexto y tool calling, puede gestionar conversaciones multi-turno con historial largo e integrarse con APIs internas.
- Generación de código en producción: el soporte de tool calling y razonamiento permite integrarlo en pipelines de CI/CD como agente que consulta herramientas y valida resultados.
- Agentes multi-paso: la combinación de razonamiento y function calling lo hace apto para flujos de agente que encadenan llamadas a herramientas.
- Inferencia de baja latencia con decodificación especulativa: los drafters DSpark y DFlash2 integrados en el mismo archivo permiten acelerar la generación sin infraestructura adicional.
- Despliegue en GPU de consumo: con 17,7 GiB de pesos en NVFP4, cabe en GPUs de gama alta con 24 GB o más (por ejemplo, RTX 4090), siempre que se use NInfer-all.
- Investigación sobre modelos sin censura: útil para estudiar comportamientos de modelos "decensored" en entornos controlados, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen (`assets/speed-memory.png`) con datos de velocidad de decodificación y memoria de GPU para los pesos, pero no se proporcionan cifras numéricas en el texto.

## Requisitos de hardware

- VRAM estimada: ~17,7 GiB solo para pesos; con contexto de 65.536 tokens y caché KV habrá que sumar varios GB adicionales (no se da cifra exacta).
- GPU recomendadas: NVIDIA con soporte CUDA; el ejemplo Docker menciona `cuda13.4` y `cuda12.9` para Tesla V100.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (RTX 4090, RTX 3090), aunque el margen para contexto largo es ajustado.
- Opciones de despliegue: exclusivamente NInfer-all (fork de `iamwavecut/ninfer-all`), release `2026-12-05.6` o posterior; imagen Docker `ghcr.io/iamwavecut/ninfer-all` (tags `cuda13.4` o `cuda12.9`). Las builds estándar de NInfer rechazan el archivo. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; la model card remite a la gráfica `speed-memory.png`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-all (este) | 26,4 B totales / 3,4 B activos | 65.536 | Apache 2.0 | NInfer-all | Multimodal, dos drafters, decensored |
| Tess-4.5-26B-A3B-Prime-heretic | 26,4 B / 3,4 B | no disponible | Apache 2.0 | NInfer | Modelo base sin cuantizar |
| Tess-4.5-26B-A3B-NVFP4-NInfer-all | 26,4 B / 3,4 B | no disponible | Apache 2.0 | NInfer-all | Misma receta de cuantización, sin LoRA Prime ni decensoring |
| Duckets/Tess-4.5-26B-A3B-Prime | 26,4 B / 3,4 B | no disponible | no disponible | no disponible | Modelo original con LoRA Prime |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estándar de NInfer rechazan el archivo y no hay soporte para otros runtimes (vLLM, llama.cpp, Ollama, TGI).
- Modelo "heretic/uncensored/decensored": no aplica los filtros de rechazo habituales, lo que implica riesgos de generar contenido inapropiado y requiere salvaguardas externas en producción.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación: no se han publicado evaluaciones de benchmarks que permitan cuantificarlo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las variantes intermedias tienen licencias no detalladas en la información disponible.
- El autor solicita patrocinio para costear las GPUs de desarrollo; el proyecto depende de un único mantenedor y de un fork no oficial.
- El artefacto está pensado para Linux y Windows con GPUs NVIDIA; no se menciona soporte para macOS/Apple Silicon ni para CPU.
- Contexto máximo de 65.536 tokens: superior a muchos modelos de su tamaño, pero insuficiente para casos que requieran ventanas de 128K o más.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic-NVFP4-NInfer-all
- Modelo base: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Modelo original con LoRA Prime: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Variante de referencia de cuantización: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-all
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Build de referencia: https://github.com/iamwavecut/ninfer-all/tree/2026-12-05.6
- Contacto del autor: https://selit.ski/#contact
