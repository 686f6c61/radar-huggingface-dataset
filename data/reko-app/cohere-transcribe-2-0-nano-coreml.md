# reko-app/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano (Core ML) es una conversión del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano` al formato Core ML, realizada por Fluid Inference y redistribuida sin modificaciones por el usuario `reko-app`. El artefacto incluye el encoder, el decoder y las cabeceras (*heads*) de marcas temporales a nivel de palabra, empaquetados en una compilación con pesos cuantizados a 8 bits (`q8/`). Su propósito es permitir la inferencia local de transcripción de voz en dispositivos del ecosistema Apple (macOS, iOS, iPadOS) sin depender de servidores externos.

El repositorio ocupa 0,5 GB y se publica bajo licencia Apache 2.0, lo que facilita su integración en aplicaciones comerciales y proyectos de código abierto. La copia se corresponde exactamente con la revisión `e7abe35295a4d6e7cea3d8c81655f7223f10b31f` del repositorio original de FluidInference, manteniendo rutas y contenidos idénticos.

La relevancia actual radica en que ofrece una vía de despliegue *on-device* de un modelo ASR moderno en hardware Apple, algo poco frecuente en el ecosistema Core ML. No obstante, la información pública disponible sobre el modelo base es escasa: no se documentan parámetros totales, longitud de contexto, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con cabeceras de marcas temporales de palabra (conversión Core ML del modelo base Cohere Transcribe 2.0 Nano; arquitectura interna del modelo base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos a 8 bits (build `q8/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodel`/`.mlpackage` compilado para Core ML); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El artefacto distribuido es una conversión a Core ML del modelo `CohereLabs/cohere-transcribe-2.0-nano`, realizada por Fluid Inference. La estructura del paquete incluye tres componentes diferenciados: un encoder de audio, un decoder de texto y cabeceras dedicadas a la predicción de marcas temporales a nivel de palabra. Los pesos se han cuantizado a 8 bits en el subdirectorio `q8/`, lo que reduce el espacio en disco y la huella de memoria durante la inferencia, a costa de una posible pérdida de precisión respecto a pesos en coma flotante.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO, ni sobre innovaciones técnicas específicas del modelo base. Tampoco se documenta si la conversión Core ML introduce cambios en los grafos de cómputo más allá de la cuantización y el empaquetado. La model card indica explícitamente que la copia es "unmodified" respecto al repositorio de Fluid Inference, por lo que cualquier modificación estructural respecto al modelo original proviene de esa conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) en formato Core ML para inferencia local en dispositivos Apple.
- Generación de marcas temporales a nivel de palabra mediante cabeceras específicas, útil para subtitulado y alineación de transcripciones.
- Ejecución *on-device* sin conexión a red, al estar empaquetado como modelo Core ML.
- Inferencia con pesos cuantizados a 8 bits, adecuada para dispositivos con memoria limitada.
- Soporte de *tool calling*, agentes, razonamiento multi-paso, visión, audio bidireccional o modo *thinking*: no disponible / no consta.
- Cobertura multilingüe: no disponible (los idiomas del modelo base no se detallan en la información proporcionada).

## Casos de uso

- Transcripción local en macOS de reuniones y notas de voz: el modelo puede ejecutarse integrado en una app nativa mediante Core ML, sin enviar audio a servidores, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generación de subtítulos con marcas temporales: las cabeceras de *word timestamps* permiten alinear cada palabra con su intervalo de tiempo, facilitando la exportación a formatos SRT o VTT.
- Dictado por voz en aplicaciones iOS/iPadOS: al compilarse como modelo Core ML y usar pesos a 8 bits, puede incrustarse en apps para dispositivos con memoria restringida.
- Indexación y búsqueda de archivos de audio: transcripciones generadas localmente permiten construir índices de texto para búsqueda en bibliotecas de podcasts o grabaciones de larga duración.
- Accesibilidad: subtitulado en tiempo casi real o diferido para personas con discapacidad auditiva en apps de escritorio, ejecutándose sin conexión.
- Pipelines de análisis de llamadas o entrevistas en entornos regulados: el procesamiento completamente local evita el envío de datos sensibles a la nube, un requisito habitual en sectores sanitarios o legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,5 GB, lo que da una cota superior aproximada del espacio en disco necesario; la VRAM/RAM efectiva depende del grafo compilado por Core ML, dato no disponible.
- Al estar en formato Core ML con pesos a 8 bits, está pensado para ejecutarse en Apple Silicon (M1, M2, M3, M4 y sucesores) y en chips A-series de iPhone/iPad compatibles con Core ML.
- No consta soporte para GPU NVIDIA (A100, H100, RTX 4090) mediante este artefacto; para esas plataformas habría que usar el modelo base original u otra conversión.
- Opciones de despliegue: Core ML en macOS/iOS/iPadOS; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño en disco | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reko-app/cohere-transcribe-2.0-nano-coreml | Core ML | 0,5 GB | Apache 2.0 | Hugging Face | Copia de FluidInference, pesos `q8` |
| FluidInference/cohere-transcribe-2.0-nano-coreml | Core ML | no disponible | Apache 2.0 | Hugging Face | Conversión original |
| CohereLabs/cohere-transcribe-2.0-nano | Pesos originales (formato no detallado) | no disponible | no disponible (no consta) | Hugging Face | Modelo base |

No se dispone de datos de benchmarks ni de parámetros que permitan comparar el rendimiento frente a modelos ASR alternativos como Whisper o similares; por tanto, la comparativa se limita a datos de empaquetado, licencia y disponibilidad.

## Limitaciones y advertencias

- No se documentan idiomas soportados ni longitud de contexto; conviene verificar el comportamiento multilingüe y en audios largos antes de usarlo en producción.
- La cuantización a 8 bits (`q8/`) puede degradar la precisión de transcripción frente a los pesos originales del modelo base; no se publican métricas que cuantifiquen esa degradación.
- Riesgo de alucinación en segmentos con ruido, silencios prolongados o audio de baja calidad: inherente a los modelos ASR, sin datos específicos para este modelo.
- Sesgos de género, acento, dialecto o habla no nativa: no disponibles en la documentación; deben evaluarse empíricamente.
- La compatibilidad está limitada al ecosistema Core ML (Apple); para otros entornos es necesario usar el modelo base u otra conversión.
- Licencia Apache 2.0: permite uso comercial y modificación siempre que se mantengan avisos de atribución (`LICENSE` y `NOTICE` incluidos en el repositorio).
- El modelo tiene 0 descargas y 0 *likes* en el momento de la ficha, y procede de una copia de terceros: conviene validar la integridad de los archivos y la trazabilidad frente al repositorio original de Fluid Inference.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reko-app/cohere-transcribe-2.0-nano-coreml
- Conversión original de Fluid Inference: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Revisión concreta copiada: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml/tree/e7abe35295a4d6e7cea3d8c81655f7223f10b31f
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
