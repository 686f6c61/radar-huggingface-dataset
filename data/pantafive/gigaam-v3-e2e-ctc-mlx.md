# pantafive/gigaam-v3-e2e-ctc-mlx

## Resumen

GigaAM v3 E2E CTC para MLX es una conversión de los pesos del modelo de reconocimiento automático del habla (ASR) GigaAM-v3 de SberDevices (ai-sage), adaptada para ejecutarse en Apple Silicon mediante la librería MLX. El autor de la conversión es pantafive, que publica estos pesos como parte de su proyecto gigaam-swift, una implementación en Swift que permite usar el modelo de forma nativa en macOS e iOS. El modelo base es un sistema ASR end-to-end con decodificador CTC entrenado específicamente para ruso, con salida que incluye puntuación, mayúsculas y dígitos.

La relevancia de esta ficha radica en que traslada un modelo ASR de referencia para ruso al ecosistema Apple, un nicho donde las alternativas de reconocimiento de voz en ruso de calidad son escasas. Con 220,9 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto que puede ejecutarse en hardware de consumo Apple. La conversión mantiene el dtype original de cada tensor y verifica la integridad bit a bit respecto al checkpoint de origen.

El modelo se distribuye bajo licencia MIT y está pensado para cargarse exclusivamente a través de la librería gigaam-swift, que descarga la revisión fijada y comprueba el tamaño y el SHA-256 de cada archivo. No está diseñado para uso directo con transformers ni con otras librerías de inferencia convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR end-to-end con decodificador CTC (GigaAM-v3) |
| Parametros totales | 220.889.985 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors con dtype original del checkpoint) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `v3_e2e_ctc.ckpt` de GigaAM-v3, un sistema de reconocimiento automático del habla end-to-end con decodificador CTC. La arquitectura concreta del backbone no se detalla en la información disponible; se sabe que el modelo base es GigaAM-v3 de ai-sage y que la conversión conserva cada tensor con el dtype del checkpoint original, comparándolo bit a bit con la referencia. El tokenizador asociado es `v3_e2e_ctc_tokenizer.model`, y el repositorio incluye además el detector de actividad de voz (VAD) de GigaAM en el directorio `vad/`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente documenta el proceso de conversión: los archivos de origen, el código de referencia de GigaAM en el commit 323ca69, y el conversor `gigaam-convert` de gigaam-swift en el commit 667746a. El archivo `SOURCE.json` lista la URL y el SHA-256 de cada archivo de origen, lo que permite auditar la procedencia de los pesos.

## Capacidades

- Reconocimiento automático del habla en ruso con salida de texto que incluye puntuación, mayúsculas y dígitos.
- Decodificación CTC end-to-end, sin necesidad de un modelo de lenguaje externo para la transcripción base.
- Detección de actividad de voz (VAD) incluida en el repositorio mediante el checkpoint `vad.ckpt`, útil para segmentar audio antes de la transcripción.
- Ejecución nativa en Apple Silicon mediante MLX, a través de la librería gigaam-swift.
- Verificación de integridad de los pesos (tamaño y SHA-256) en el momento de la carga por parte de la librería.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en ruso: el modelo genera texto con puntuación y mayúsculas directamente, lo que reduce el postprocesado necesario para actas o resúmenes.
- Subtitulado de vídeo en ruso: la salida con puntuación y dígitos facilita la generación de subtítulos legibles sin corrección manual extensa.
- Aplicaciones macOS e iOS de dictado: al ejecutarse sobre MLX en Apple Silicon, puede integrarse en apps nativas del ecosistema Apple sin depender de servicios en la nube.
- Preprocesado de audio con VAD: el detector de actividad de voz incluido permite recortar silencios y segmentar grabaciones largas antes de pasarlas al reconocedor, mejorando la eficiencia del pipeline.
- Archivado y búsqueda de contenido hablado: transcripción por lotes de grabaciones en ruso para indexación y búsqueda textual posterior.
- Investigación en ASR para ruso: al ser una conversión verificable bit a bit y con licencia MIT, sirve como base reproducible para experimentos y comparativas en entornos Apple.
- Prototipado rápido en local: con 220,9 millones de parámetros y 0,4 GB de pesos, es viable iterar en un portátil Apple sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 220,9 millones de parámetros y 0,4 GB de pesos, el modelo es muy ligero y cabe holgadamente en la memoria unificada de cualquier equipo Apple Silicon moderno.
- GPU recomendadas: el modelo está diseñado para Apple Silicon mediante MLX; no se documenta soporte para GPU NVIDIA (A100, H100) ni RTX en esta conversión.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada; no se especifican modelos concretos de Mac.
- Opciones de despliegue: exclusivamente mediante la librería gigaam-swift, que carga los pesos MLX y verifica su integridad; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/ecosistema |
|---|---|---|---|---|---|
| pantafive/gigaam-v3-e2e-ctc-mlx | 220,9 M | no disponible | ruso | MIT | safetensors MLX, gigaam-swift |
| ai-sage/GigaAM-v3 (base) | no disponible | no disponible | ruso | MIT | checkpoint original (PyTorch) |
| Whisper (variantes pequenas) | no disponible en la informacion | no disponible | multilingue | MIT | transformers, whisper.cpp, etc. |

La comparación con Whisper se incluye como referencia cualitativa de categoría (ASR multilingüe de propósito general), pero no se dispone de datos de parámetros ni de rendimiento en la información proporcionada para establecer una comparación numérica rigurosa.

## Limitaciones y advertencias

- Solo soporta ruso; no se documentan otros idiomas.
- La carga está pensada exclusivamente a través de gigaam-swift; no es un modelo utilizable directamente con transformers u otras librerías de inferencia estándar.
- Requiere hardware Apple Silicon con MLX; no hay soporte documentado para CUDA ni para CPU genérica.
- No se dispone de información sobre sesgos del modelo base, tasas de alucinación en transcripción ni comportamiento en audio ruidoso o con acentos.
- No se documentan límites de duración de audio ni de contexto; conviene validar el comportamiento en grabaciones largas antes de usarlo en producción.
- La licencia MIT permite uso comercial, pero al derivar de GigaAM-v3 conviene revisar también las condiciones del proyecto original de SberDevices.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria; la verificación bit a bit del conversor es la principal garantía de fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/pantafive/gigaam-v3-e2e-ctc-mlx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Repositorio gigaam-swift: https://github.com/pantafive/gigaam-swift
- Conversor gigaam-convert (commit): https://github.com/pantafive/gigaam-swift/tree/667746ae7020385d3a0591089fe2ea8bc5a8962f
- Repositorio GigaAM de SberDevices: https://github.com/salute-developers/GigaAM
- Código de referencia GigaAM (commit): https://github.com/salute-developers/GigaAM/tree/323ca6982c2238f9a7dd728e769dce09e1bcb908
