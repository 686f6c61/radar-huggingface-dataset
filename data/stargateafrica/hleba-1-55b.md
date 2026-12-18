# StargateAfrica/Hleba-1.55B

## Resumen

Hleba-1.55B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Stargate Africa, una organización sudafricana, especializado en tres lenguas bantúes: sesotho, sepedi (sotho septentrional) y setswana. Se trata de un ajuste fino (fine-tuning) de OpenAI Whisper Large v3, lo que le confiere una arquitectura transformer encoder-decoder con aproximadamente 1.550 millones de parámetros, orientada a la transcripción de audio en estas tres lenguas habladas principalmente en Sudáfrica, Botsuana y Zimbabue.

El modelo responde a la necesidad de tecnología del habla para lenguas africanas de bajos recursos, un ámbito históricamente desatendido por los grandes modelos multilingües. Su relevancia radica en que cubre una laguna real: sesotho, sepedi y setswana suman aproximadamente 16 millones de hablantes nativos y apenas existen sistemas ASR de calidad para ellas.

La versión publicada corresponde a una model card con acceso restringido (gated) y licencia de investigación académica no comercial. En el momento de la consulta, el repositorio no contiene los archivos de pesos (tamaño 0,0 GB) y los resultados de benchmarks están pendientes de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3) |
| Parametros totales | 1,55 mil millones (1.55B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Large v3 usa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible (formato GGML/GGUF mencionado en el ejemplo de inferencia) |
| Idiomas soportados | Sesotho (st), Sepedi/Northern Sotho (nso), Setswana (tn) |
| Licencia | Stargate Africa Research and Academic Licence (uso no comercial; uso comercial requiere autorización escrita) |
| Formato de pesos | GGML (`ggml-Hleba-1.55B.bin`); los pesos no están subidos al repositorio |

## Arquitectura y entrenamiento

El modelo se basa en OpenAI Whisper Large v3, un transformer encoder-decoder entrenado originalmente para ASR multilingüe. El encoder procesa espectrogramas log-Mel de audio y el decoder genera tokens de texto de forma autorregresiva, con soporte para detección de idioma y marcas de tiempo. Hleba-1.55B es un ajuste fino sobre este checkpoint base, adaptado a las tres lenguas bantúes objetivo con énfasis en acentos y patrones de habla sudafricanos.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo card indica únicamente que los resultados de evaluación están pendientes y que los benchmarks de la versión anterior no se trasladan a esta release.

## Capacidades

- Transcripción automática de voz (ASR) en sesotho, sepedi y setswana.
- Detección de idioma entre las tres lenguas soportadas (códigos ISO 639: `st`, `nso`, `tn`).
- Inferencia mediante PyWhisperCPP con el formato GGML, con opciones de control de hilos, segmentación única y supresión de marcas de tiempo.
- Compatibilidad con el ecosistema Whisper, lo que permite reutilizar herramientas y pipelines existentes.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Investigación académica en ASR para lenguas bantúes: el modelo sirve como punto de partida para estudios comparativos sobre precisión de reconocimiento en sesotho, sepedi y setswana, con datasets de evaluación propios.
- Documentación y preservación lingüística: transcripción de grabaciones orales de archivo (entrevistas, narraciones tradicionales) en las tres lenguas para su catalogación y estudio.
- Evaluación de tecnología del habla para administraciones públicas sudafricanas: pruebas de concepto en servicios de atención ciudadana en las lenguas oficiales de la región.
- Desarrollo de subtitulado experimental: generación de transcripciones para contenido audiovisual en lenguas locales, con revisión humana posterior dado que no hay métricas publicadas de precisión.
- Investigación en accesibilidad: prototipos de interfaces por voz para hablantes de sesotho, sepedi o setswana en entornos educativos o sanitarios, siempre en contexto no comercial.
- Benchmarking de modelos ASR multilingües: uso como referencia para medir la brecha de rendimiento entre Whisper genérico y modelos especializados en lenguas africanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model card indica explícitamente que los resultados de Hleba-1.55B están pendientes de publicación y que los de la versión anterior no son aplicables a esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, Whisper Large v3 en precisión completa (fp16) requiere aproximadamente 3-4 GB de VRAM; en cuantización GGML de 8 bits o inferior puede reducirse por debajo de 2 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo, una GPU consumer como RTX 3060 (12 GB) o superior es suficiente para inferencia en fp16; GPUs de datacenter (A100, H100) solo serían necesarias para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16, y en menos con cuantización GGML.
- Opciones de despliegue: PyWhisperCPP (documentado en el model card), y por compatibilidad con Whisper, potencialmente whisper.cpp, faster-whisper y otras implementaciones del ecosistema. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hleba-1.55B | 1,55B | Ventanas de 30 s (Whisper) | Sesotho, Sepedi, Setswana | Research and Academic (no comercial) | Gated; pesos no subidos |
| OpenAI Whisper Large v3 | 1,55B | Ventanas de 30 s | ~99 idiomas (incluye st, nso, tn con cobertura limitada) | MIT | Abierta |
| Modelos ASR específicos para lenguas sudafricanas (p. ej. variantes de Wav2Vec2/XLS-R) | No disponible | No disponible | Variable | Variable | Variable |

La comparativa directa con alternativas especializadas en estas lenguas no está disponible en la información proporcionada. Frente a Whisper Large v3 genérico, Hleba-1.55B se presenta como una especialización para las tres lenguas, aunque sin métricas publicadas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Pesos no disponibles: en el momento de la consulta el repositorio tiene 0,0 GB y el model card indica que los archivos del modelo de 1,55B se subirán por separado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión (WER) en las lenguas objetivo.
- Licencia restrictiva: uso exclusivamente de investigación, académico y evaluación no comercial. Cualquier uso comercial requiere autorización escrita previa de Stargate Africa NPC (contacto: contact@stargateafrica.org).
- Acceso restringido (gated): requiere aceptar los términos y completar un formulario con organización y uso previsto.
- Riesgo de alucinación: como todos los modelos basados en Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el ajuste fino.
- Cobertura lingüística limitada a tres lenguas; no se documenta soporte para code-switching entre ellas ni con inglés.
- Sin información sobre sesgos demográficos, variación dialectal o rendimiento por género y edad de los hablantes.
- La arquitectura Whisper impone ventanas de audio de 30 segundos, lo que limita el procesamiento de audio largo sin segmentación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Hleba-1.55B
- Términos y condiciones de la licencia: https://stargateafrica.org/model-terms
- Repositorio PyWhisperCPP (ejemplo de inferencia): https://github.com/absadiki/pywhispercpp
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Contacto para uso comercial: contact@stargateafrica.org
