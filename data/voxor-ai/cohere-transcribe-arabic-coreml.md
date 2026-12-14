# voxor-ai/cohere-transcribe-arabic-coreml

## Resumen

Cohere Transcribe Arabic audio encoder, Core ML es una conversión del codificador de audio del modelo CohereLabs/cohere-transcribe-arabic-07-2026 a formato Core ML, publicada por el usuario voxor-ai. No se trata de un modelo completo de reconocimiento automático del habla (ASR), sino únicamente del componente encoder: el decodificador de texto del modelo original no forma parte de este repositorio, por lo que no puede usarse de forma autónoma para transcribir audio sin el resto de la pipeline.

La conversión se distribuye como tres submodelos Core ML encadenados (chunk00, chunk01 y chunk02) con pesos en int8 y cómputo en fp16, pensados para ejecutarse en dispositivos Apple con iOS 17 o macOS 14 en adelante. El repositorio ocupa 3,6 GB y los archivos de más de 1 MB están comprimidos con zstd, lo que obliga a descomprimirlos antes de su uso.

Su relevancia es acotada: sirve a desarrolladores que quieran ejecutar el encoder de Cohere Transcribe Arabic de forma nativa en el ecosistema Apple (Core ML) en lugar de en PyTorch, manteniendo una fidelidad alta respecto al original (similitud coseno media de 0,9996 y mínima de 0,9993). La licencia es Apache 2.0 y el modelo base es un ajuste específico para árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio transformer convertido a Core ML (3 submodelos encadenados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 s de audio (128 x 3000 frames log-mel) |
| Tipos de cuantizacion | Pesos int8, computo fp16 |
| Idiomas soportados | Arabe (modelo base cohere-transcribe-arabic); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc), archivos >1 MB comprimidos con zstd (.zst) |

## Arquitectura y entrenamiento

El artefacto es una conversión de ingeniería, no un modelo entrenado desde cero. El encoder original de CohereLabs/cohere-transcribe-arabic-07-2026 se ha troceado en tres submodelos Core ML que se ejecutan en orden. El primero (chunk00) recibe la entrada log-mel de 30 segundos ([1, 128, 3000] float32) y la longitud válida en frames ([1] int32), y produce una salida oculta de [1, 375, 1280] float32. Los chunks 01 y 02 consumen esa salida oculta junto con una máscara de claves ([1, 1, 1, 375]) y una máscara de padding ([1, 375, 1]); el chunk02 emite además las características de audio finales ([1, 375, 1024] float32).

El número de filas válidas se calcula con la fórmula n = floor((floor((floor((length - 1) / 2) + 1 - 1) / 2) + 1 - 1) / 2) + 1, que refleja los sucesivos submuestreos del encoder. No se documentan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base y no se reproducen aquí.

## Capacidades

- Extracción de características de audio: convierte 30 segundos de log-mel en representaciones ocultas de 1024 dimensiones listas para un decodificador.
- Reconocimiento automático del habla en árabe, siempre que se combine con el decodificador del modelo base (no incluido en este repositorio).
- Ejecución nativa en Apple Silicon mediante Core ML, con pesos int8 y cómputo fp16.
- Procesamiento por lotes de un único clip de 30 s por invocación, con gestión de longitud válida mediante máscaras.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento; es un encoder puro.
- Capacidades multilingües: no disponible más allá de la indicación de árabe en el nombre del modelo base.

## Casos de uso

- Transcripción de audio en aplicaciones iOS o macOS: integrando los tres chunks en una app nativa se obtiene el encoder en dispositivo y se delega la decodificación al modelo base, evitando enviar audio a servidores externos.
- Procesamiento offline en dispositivos Apple: útil en entornos sin conectividad o con requisitos de privacidad, ya que la inferencia ocurre localmente en el Neural Engine o la GPU del dispositivo.
- Preprocesado de pipelines ASR híbridas: el encoder Core ML puede generar características de audio que luego consume un decodificador ejecutado en otro runtime, repartiendo la carga entre dispositivo y servidor.
- Prototipado rápido en macOS: permite validar la calidad del encoder de Cohere Transcribe Arabic en Xcode antes de comprometerse con un despliegue en producción.
- Investigación sobre eficiencia en el borde: sirve para medir latencia y consumo energético de un encoder transformer de 30 s de audio en hardware Apple con cuantización int8.
- Indexación y búsqueda de audio en árabe: combinado con el decodificador, permite transcribir archivos por lotes en un Mac para construir índices de búsqueda sobre contenido hablado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Similitud coseno media frente al encoder sin convertir | 0,9996 |
| Similitud coseno mínima frente al encoder sin convertir | 0,9993 |
| WER en FLEURS Arabic (60 clips) | 4,02 % |

El WER de 4,02 % es idéntico al que obtiene el encoder sin convertir dentro de la misma pipeline, según la model card. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un encoder ASR.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para memoria unificada de dispositivos Apple. El repositorio ocupa 3,6 GB comprimido con zstd, por lo que el espacio en disco tras descomprimir será mayor.
- GPU recomendadas: no se especifican modelos concretos; requiere iOS 17 o macOS 14 en adelante, lo que implica Apple Silicon (M1 o posterior) o dispositivos iPhone/iPad compatibles.
- Cabe en hardware de consumo: sí, en equipos Apple con memoria unificada suficiente para cargar los tres submodelos y el decodificador asociado.
- Opciones de despliegue: Core ML (Xcode, coremltools, APIs de Vision o directamente el runtime de Core ML). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| voxor-ai/cohere-transcribe-arabic-coreml | Encoder ASR en Core ML | 30 s de audio | Apache 2.0 | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-arabic-07-2026 | Modelo ASR completo (encoder + decodificador) | no disponible | no disponible en la información | Hugging Face |
| Whisper (variantes de OpenAI) | Modelo ASR completo | 30 s de audio | MIT | Hugging Face, ampliamente adoptado |

La comparación directa con Whisper es limitada porque este repositorio solo contiene el encoder y no ofrece transcripción autónoma. Frente al modelo base de CohereLabs, la diferencia principal es el formato: Core ML para Apple frente al runtime original, con una fidelidad numérica muy alta (similitud coseno de 0,9996). No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el decodificador del modelo base no puede transcribir audio; el repositorio solo incluye el encoder.
- Requiere descomprimir los archivos .zst de más de 1 MB antes de cargarlos en Core ML.
- Dependencia de plataforma: solo funciona en iOS 17 o macOS 14 en adelante, lo que excluye Linux, Windows y Android.
- El modelo base está especializado en árabe; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas ASR, especialmente en audio con ruido, acentos o vocabulario técnico.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredarse del modelo base, conviene evaluarlos en el dominio de uso.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo NOTICE y la atribución correspondiente.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria ni reportes de fallos en producción.
- No se especifican requisitos de memoria exactos ni latencias, lo que dificulta planificar el despliegue sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/voxor-ai/cohere-transcribe-arabic-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
