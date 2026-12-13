# shameez/cohere-transcribe-2-nano-ov

## Resumen

Cohere Transcribe 2 Nano es un modelo de reconocimiento automático del habla (ASR) de 450 millones de parámetros desarrollado por Cohere Labs, publicado bajo licencia Apache 2.0. El repositorio que nos ocupa, `shameez/cohere-transcribe-2-nano-ov`, no es la versión oficial del modelo, sino una conversión a OpenVINO IR realizada por un tercero (shameez) para integrarla en la aplicación de escritorio Scrybe, una herramienta de transcripción local para Windows. El modelo base destaca por ofrecer marcas de tiempo a nivel de palabra (word timestamps) en 14 idiomas, una capacidad poco frecuente en modelos ASR de este tamaño.

La conversión a OpenVINO permite ejecutar la inferencia en la NPU, GPU o CPU de un PC convencional sin enviar audio a ningún servidor, lo que resulta relevante para aplicaciones de transcripción con requisitos de privacidad. El modelo original está pensado para transcripción de voz a texto con alineación temporal precisa, y esta variante cuantizada a FP16 ocupa aproximadamente 0,9 GB en disco, lo que la hace viable en hardware de consumo.

Es importante señalar que estos archivos no son un reemplazo directo del checkpoint original: los grafos han sido divididos y editados para el runtime propio de Scrybe, no cargan con Transformers y requieren OpenVINO 2026.4.1. Para cualquier otro uso, debe partirse del checkpoint original de Cohere Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (arquitectura exacta no detallada en la informacion disponible) |
| Parametros totales | 450 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (pesos en OpenVINO IR); el checkpoint original admite otras cuantizaciones no detalladas |
| Idiomas soportados | Arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); el modelo base usa safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de 450 millones de parámetros con arquitectura encoder-decoder, disenado para producir transcripciones con marcas de tiempo a nivel de palabra. La conversión a OpenVINO separa el encoder en un tronco (`nano_trunk`) y cabezas de frontera de palabra (`nano_heads`), y convierte el decoder (`nano_decoder`) en un grafo con estado que gestiona su propia caché de clave/valor y las entradas de atención cruzada como estados de OpenVINO. Las cinco convoluciones puntuales de la cabeza de frontera de palabra se reescribieron como multiplicaciones matriciales equivalentes, y el tronco conserva únicamente las salidas que usa la aplicación (logits de marcas de tiempo, claves y valores de atención cruzada y el estado oculto que leen las cabezas).

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La conversión se realizó con OpenVINO 2026.4.1, openvino_tokenizers 2026.4.1.0, PyTorch 2.15.0, Transformers 5.27.1 y Python 3.12, mediante scripts del código fuente de Scrybe. El proceso de congelado y conversión de tokenizadores es reproducible byte a byte sobre las mismas entradas. Los archivos de autodiagnóstico (`selftest`) se derivaron del corpus AMI Meeting Corpus (CC BY 4.0), concretamente de la reunión ES2004a.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generación de marcas de tiempo a nivel de palabra (word timestamps), lo que permite alinear cada palabra transcrita con su intervalo temporal en el audio.
- Inferencia local en NPU, GPU o CPU mediante OpenVINO, sin envío de datos a servidores externos.
- Procesamiento de audio mediante características log-mel (el modelo recibe features log-mel, no audio crudo).
- Tokenizador de alineación específico (`alignment_tokenizer`) para la producción de marcas temporales.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local en aplicaciones de escritorio: el modelo se integra en la app Scrybe para transcribir reuniones y notas de voz en el propio PC, sin conexión a internet, gracias a su ejecución sobre OpenVINO en NPU, GPU o CPU.
- Generación de subtítulos con sincronización: las marcas de tiempo a nivel de palabra permiten crear subtítulos (SRT/VTT) alineados con precisión con el audio, útil en herramientas de accesibilidad y edición de vídeo.
- Actas de reuniones multilingües: con soporte para 14 idiomas, puede transcribir reuniones en entornos corporativos internacionales y facilitar la búsqueda posterior en el texto generado.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps permite construir índices de texto buscable sobre archivos de audio y vídeo, con enlaces directos al momento exacto de cada palabra.
- Investigación en ASR y evaluación de cuantizaciones: al ser una conversión OpenVINO de un modelo Apache 2.0, sirve como referencia para estudiar el impacto de la conversión y el FP16 en la calidad de transcripción y en la alineación temporal.
- Procesamiento por lotes en estaciones de trabajo sin GPU dedicada: al poder ejecutarse en CPU y NPU, es adecuado para pipelines de transcripción masiva en equipos de oficina convencionales.
- Herramientas de análisis de llamadas o entrevistas: la transcripción con marcas temporales facilita la revisión manual de segmentos concretos y la extracción de citas con su posición exacta en el audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,9 GB en disco; el tronco del encoder pesa unos 757 MB en FP16 y el decoder unos 151 MB, por lo que la inferencia requiere del orden de 1 GB de memoria, aunque la cifra exacta depende del runtime y de los buffers intermedios.
- GPU recomendadas: no se especifican modelos concretos; el modelo está pensado para ejecutarse en la NPU, GPU integrada o CPU de un PC con Windows mediante OpenVINO.
- Cabe en GPU de consumo: sí, por su tamano (450M de parámetros en FP16), aunque la información disponible no detalla compatibilidad con GPUs discretas concretas como RTX 4090 o A100.
- Opciones de despliegue: exclusivamente OpenVINO 2026.4.1 (con openvino_tokenizers 2026.4.1.0) dentro del runtime de Scrybe; no es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Timestamps por palabra | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano (esta conversion) | 450M | 14 | Si | Apache 2.0 | OpenVINO IR (solo runtime Scrybe) |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 450M | 14 | Si | Apache 2.0 | PyTorch/safetensors (Transformers) |
| Whisper (variantes de tamano pequeno/medio) | No disponible en la informacion | Multiples | A nivel de segmento, no de palabra por defecto | MIT (modelo original) | Multiples (Transformers, whisper.cpp, etc.) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Esta conversión no es una versión oficial de Cohere: Cohere no ha revisado ni respaldado estos archivos.
- Los grafos están divididos y editados para el runtime de Scrybe; no cargan con Transformers y no se han probado con otros runtimes.
- Requiere versiones muy específicas: OpenVINO 2026.4.1 y openvino_tokenizers 2026.4.1.0; otras versiones pueden no funcionar.
- Uso previsto limitado a la app Scrybe en Windows; para otros fines debe usarse el checkpoint original.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan evaluaciones de sesgo.
- Cobertura lingüística limitada a 14 idiomas; no se especifica el rendimiento relativo por idioma.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución y el archivo NOTICE con la lista de cambios.
- Los archivos de autodiagnóstico derivan del corpus AMI (CC BY 4.0), con obligaciones de atribución si se redistribuyen.
- No se dispone de información sobre latencia, throughput ni calidad de transcripción medible en esta conversión.

## Enlaces

- Repositorio de la conversión OpenVINO: https://huggingface.co/shameez/cohere-transcribe-2-nano-ov
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Corpus AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Licencia Creative Commons BY 4.0: https://creativecommons.org/licenses/by/4.0/
- OpenVINO: https://docs.openvino.ai/
- openvino_tokenizers: https://github.com/openvinotoolkit/openvino_tokenizers
