# pavel00002013/Jarvis-models

## Resumen

Jarvis-models es un paquete de pesos empaquetado por el usuario pavel00002013 para el asistente local Jarvis, orientado a un pipeline de voz en ruso sobre audio.cpp v0.9.9, Burn 0.22 y speakrs 0.7.0. No es un modelo único, sino un conjunto de cuatro componentes: reconocimiento de voz (GigaAM-v4 en GGUF F16), síntesis de voz (GigaEdge-TTS en F32, voz `voice_2`, 24 kHz), embeddings de texto (Giga-Embeddings-instruct-480M convertido a Burnpack) y segmentación de hablante (speakrs, con pyannote, WeSpeaker y PLDA).

El paquete suma unos 240,9 millones de parámetros en pesos y 1,8 GB de repositorio, con etiquetas `gguf`, `jarvis`, `burn`, `speech` y `ru`. Su relevancia es acotada: sirve para desplegar un stack de voz completamente local en ruso con dependencias fijadas, pero no aporta un modelo de lenguaje generativo ni capacidades de razonamiento.

La model card indica que el contenido de cada carpeta debe copiarse al subdirectorio correspondiente de `JARVIS_MODELS_DIR` sin renombrar archivos y verificarse con `shasum -a 256 -c SHA256SUMS`. El paquete no incluye LLM, claves, perfiles locales ni pesos para conversión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: RNN-T (ASR), TTS, encoder de embeddings y pipeline de diarización (pyannote, WeSpeaker, PLDA) |
| Parametros totales | 240.919.325 (metadatos del Hub, suma de componentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 GGUF (GigaAM-v4), F32 (GigaEdge-TTS), FP16 con RMSNorm y pooling FP32 (embeddings en Burnpack), safetensors nativos (speakrs) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | No disponible a nivel de paquete; componentes con MIT (GigaAM-v4, Giga-Embeddings-instruct-480M) y CC BY 4.0 (speakrs); GigaEdge-TTS remite a las licencias y NOTICE incluidos |
| Formato de pesos | GGUF, Burnpack, safetensors |

## Arquitectura y entrenamiento

El paquete no entrena modelos propios: reempaqueta artefactos de terceros con versiones fijadas. GigaAM-v4 es un modelo RNN-T de reconocimiento de voz en GGUF F16, con variantes `raw` y `e2e`. GigaEdge-TTS es un modelo de síntesis en F32 con la voz `voice_2` a 24 kHz. Giga-Embeddings-instruct-480M se convierte a Burnpack con matrices FP16, RMSNorm y pooling en FP32, y requiere el grafo de encoder de Jarvis. speakrs conserva sin cambios la segmentación pyannote, WeSpeaker y PLDA, y su pipeline nativo de CPU lee safetensors directamente.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas más allá de la conversión de formatos y de la integración con el runtime de Jarvis. La model card tampoco detalla el proceso de entrenamiento de los modelos originales.

## Capacidades

- Reconocimiento automático de voz en ruso mediante GigaAM-v4 (RNN-T, modos `raw` y `e2e`).
- Síntesis de voz en ruso con GigaEdge-TTS, voz `voice_2` a 24 kHz.
- Generación de embeddings de texto e instrucciones con Giga-Embeddings-instruct-480M.
- Segmentación y diarización de hablante con pyannote, WeSpeaker y PLDA.
- Ejecución local en CPU para el pipeline de segmentación (lectura directa de safetensors).
- Integración con audio.cpp v0.9.9, Burn 0.22 y speakrs 0.7.0.
- No incluye generación de texto libre, razonamiento, código, matemáticas, visión ni tool calling.
- No se menciona soporte de agentes, modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones en ruso: GigaAM-v4 convierte audio en texto y speakrs asigna cada segmento a un hablante, lo que permite generar actas con intervenciones etiquetadas.
- Asistentes de voz locales: el pipeline ASR + embeddings + TTS permite construir un asistente en ruso que escucha, recupera información de una base vectorial y responde con voz, todo en local.
- Búsqueda semántica sobre documentos en ruso: Giga-Embeddings-instruct-480M indexa corpus y responde a consultas por similitud, sin depender de APIs externas.
- Atención al cliente con lectura de voz: transcripción de llamadas y síntesis de respuestas pregrabadas o dinámicas mediante GigaEdge-TTS.
- Accesibilidad y subtitulado: generación de subtítulos en ruso con separación de hablantes para vídeos o grabaciones.
- Investigación en procesamiento de voz: banco de pruebas reproducible con versiones fijadas y verificación de integridad mediante SHA256SUMS.
- Evaluación de pipelines de diarización: uso de speakrs como referencia para comparar algoritmos de segmentación de hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,8 GB y los pesos suman unos 241 millones de parámetros, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles; el pipeline de speakrs está diseñado para CPU y los componentes GGUF/Burnpack pueden ejecutarse en CPU o GPU según el runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4-8 GB de VRAM, aunque no hay cifras oficiales.
- Opciones de despliegue: audio.cpp v0.9.9, Burn 0.22 y speakrs 0.7.0, según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jarvis-models (paquete) | 240,9 M en conjunto | No disponible | Sin benchmarks | No disponible (componentes MIT y CC BY 4.0) | Hugging Face |
| ai-sage/GigaAM-v4 | No disponible | No disponible | No disponible | MIT | Hugging Face |
| ai-sage/Giga-Embeddings-instruct-480M | 480 M | No disponible | No disponible | MIT | Hugging Face |
| avencera/speakrs-models | No disponible | No disponible | No disponible | CC BY 4.0 | Hugging Face |

La comparativa se limita a los componentes originales, ya que no se dispone de datos de rendimiento ni de modelos alternativos documentados en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre ruso; no hay soporte multilingüe documentado.
- No es un modelo de lenguaje generativo: no sirve para chat, razonamiento, código ni tool calling.
- La licencia del paquete no está declarada; cada componente mantiene su licencia propia (MIT, CC BY 4.0 y las incluidas en GigaEdge-TTS), por lo que el uso comercial debe revisarse componente a componente.
- Los diccionarios CC BY-SA adicionales de GigaEdge-TTS no están incluidos en el paquete.
- La model card advierte de no renombrar archivos y de verificar checksums; un empaquetado incorrecto rompe la integración.
- No se incluye Silero VAD en el flujo de voz actual.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Dependencias de versiones concretas (audio.cpp v0.9.9, Burn 0.22, speakrs 0.7.0) que pueden quedar obsoletas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pavel00002013/Jarvis-models
- GigaAM-v4: https://huggingface.co/ai-sage/GigaAM-v4
- GigaEdge-TTS-GGUF: https://huggingface.co/amx-community/GigaEdge-TTS-GGUF
- GigaEdge-Models: https://huggingface.co/ai-sage/GigaEdge-Models
- Giga-Embeddings-instruct-480M-0826: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-480M-0826/tree/1763d603adac8057bd6482a708001b0ed2e0a903
- speakrs-models: https://huggingface.co/avencera/speakrs-models/tree/67f963b6a1d94fcd4678948237b3cc8bd69bf1d8
- Licencia MIT: https://opensource.org/license/mit
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
