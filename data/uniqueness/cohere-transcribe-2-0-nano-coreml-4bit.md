# Uniqueness/cohere-transcribe-2.0-nano-coreml-4bit

## Resumen

`Uniqueness/cohere-transcribe-2.0-nano-coreml-4bit` es una conversión a Core ML con cuantización agresiva del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado originalmente por Cohere y Cohere Labs. La variante publicada por el usuario Uniqueness parte de la exportación Core ML de FluidInference y reduce el peso del encoder a 4 bits para su descarga dentro de una aplicación para iPhone, con un tamaño de repositorio de 0,3 GB.

El modelo resuelve la transcripción de voz en el dispositivo (on-device) en iOS, sin depender de servicios en la nube, y está etiquetado para árabe (incluido árabe del Golfo) e inglés. La relevancia actual radica en que demuestra que un ASR de tipo encoder-decoder puede ejecutarse en un móvil con cuantización de 4 bits en el encoder y 8 bits en el decoder manteniendo la tasa de error de palabra (WER) a menos de 2 puntos del build de 8 bits.

La arquitectura concreta no se detalla en la model card; por los nombres de los componentes (`cohere_encoder_v3`, `cohere_decoder_cache_external_v5`, `cohere_cross_kv`) se infiere un esquema encoder-decoder con caché KV externa, típico de modelos de transcripción tipo Whisper. No se dispone de datos de parámetros totales, longitud de contexto ni corpus de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (componentes `cohere_encoder_v3`, `cohere_decoder_cache_external_v5`, `cohere_cross_kv`); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder: cuantizacion lineal de 4 bits en bloques de 32; decoder: 8 bits por canal; exportacion Core ML |
| Idiomas soportados | Arabe (incluye arabe del Golfo) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete `.mlpackage`/`.mlmodelc` con `MANIFEST.json`, `vocab.json`) |

## Arquitectura y entrenamiento

El modelo es una conversión de `CohereLabs/cohere-transcribe-2.0-nano` (Apache-2.0) a Core ML realizada por FluidInference, y posteriormente re-cuantizada por Uniqueness. El encoder (`cohere_encoder_v3`) se recomprimió desde la exportación de 16 bits aplicando cuantización lineal de 4 bits en bloques de 32; el decoder (`cohere_decoder_cache_external_v5`) se cuantizó a 8 bits por canal. Los componentes `cohere_cross_kv` y el vocabulario `vocab.json` permanecen sin cambios respecto al build de FluidInference (revisión `79acae34e5ca9a7f6c21615788db8fd67305423e`).

No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La model card indica que el modelo requiere iOS 18 o posterior y el runtime FluidAudio 0.18.7 o superior con la variante de decoder `DecoderVariant.v5`. En 900 clips de árabe del Golfo (Casablanca-UAE, SADA-Khaliji, Mixat) el WER se mantiene a menos de 2 puntos del build de 8 bits.

## Capacidades

- Reconocimiento automático del habla (ASR) en árabe e inglés.
- Transcripción de audio en el dispositivo en iOS 18 o superior mediante FluidAudio 0.18.7+.
- Soporte específico para árabe del Golfo, validado en los conjuntos Casablanca-UAE, SADA-Khaliji y Mixat.
- Ejecución local sin conexión, adecuada para aplicaciones móviles con descarga de modelo de 0,3 GB.
- Verificación de integridad mediante `MANIFEST.json` con tamaño y SHA-256 de cada fichero.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripción en el dispositivo para aplicaciones de notas de voz en iPhone: el modelo se descarga dentro de la app (0,3 GB) y transcribe audio localmente sin enviar datos a servidores, gracias al runtime FluidAudio y a la cuantización 4/8 bits.
- Subtitulado de contenido en árabe del Golfo: la validación en Casablanca-UAE, SADA-Khaliji y Mixat indica un WER competitivo frente al build de 8 bits, útil para generar subtítulos de vídeo o podcasts en dialectos del Golfo.
- Asistentes de voz bilingües árabe-inglés en movilidad: al soportar ambos idiomas, puede alimentar dictado y comandos de voz en apps que alternan entre inglés y árabe.
- Transcripción de reuniones y llamadas en entornos con requisitos de privacidad: al ejecutarse en local en iOS, evita el envío de audio a la nube, lo que encaja en contextos sanitarios, legales o corporativos.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo real de conversaciones presenciales en el móvil sin dependencia de red.
- Pipelines de análisis de audio en aplicaciones de campo: entrevistas o encuestas recogidas en dispositivos iOS sin cobertura, con posterior sincronización de las transcripciones.
- Integración en apps de terceros mediante FluidAudio 0.18.7+: desarrolladores que ya usan el runtime pueden cargar esta variante `DecoderVariant.v5` para reducir el tamaño de descarga manteniendo precisión cercana al build de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento proporcionado es cualitativo: en 900 clips de árabe del Golfo (Casablanca-UAE, SADA-Khaliji, Mixat), el WER del build de 4 bits está a menos de 2 puntos porcentuales del build de 8 bits. No se indican valores absolutos de WER ni comparaciones con otros modelos ASR.

## Requisitos de hardware

- Tamaño del repositorio: 0,3 GB, lo que determina el espacio de almacenamiento necesario en el dispositivo.
- Entorno de ejecución: iOS 18 o posterior; runtime FluidAudio 0.18.7 o posterior con `DecoderVariant.v5`.
- VRAM/RAM estimada: no disponible de forma explícita; por el tamaño del paquete (0,3 GB) se espera un consumo de memoria en el rango de cientos de MB a ~1 GB en el dispositivo, aunque no se confirma en la model card.
- GPU recomendadas: no aplica a GPU de servidor; el destino es Apple Neural Engine/GPU de iPhone mediante Core ML.
- Cabe en GPU de consumo: no está pensado para GPU de escritorio; es una exportación Core ML para Apple Silicon y dispositivos iOS.
- Opciones de despliegue: Core ML en iOS con FluidAudio 0.18.7+; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Uniqueness/cohere-transcribe-2.0-nano-coreml-4bit | no disponible | no disponible | ar, en | Apache-2.0 | Core ML (4-bit encoder / 8-bit decoder) | Build de 0,3 GB para iOS 18+ con FluidAudio 0.18.7+ |
| FluidInference/cohere-transcribe-2.0-nano-coreml | no disponible | no disponible | ar, en | Apache-2.0 | Core ML (16-bit encoder / 8-bit decoder) | Build de referencia; el 4-bit queda a menos de 2 puntos de WER |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | ar, en | Apache-2.0 | no disponible (pesos originales) | Modelo base de Cohere Labs |

No se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparativa cuantitativa con alternativas de otros fabricantes (por ejemplo, modelos ASR tipo Whisper); la información proporcionada solo permite comparar entre las tres variantes de la misma familia.

## Limitaciones y advertencias

- Solo se documentan árabe (incluido árabe del Golfo) e inglés; no hay evidencia de soporte para otros idiomas.
- La cuantización de 4 bits en el encoder introduce una degradación de hasta 2 puntos de WER frente al build de 8 bits en los conjuntos evaluados; no se han publicado métricas en otros dominios o condiciones de ruido.
- Requiere iOS 18 o posterior y FluidAudio 0.18.7+ con `DecoderVariant.v5`; no es portable a otros runtimes sin reconversión.
- No se detallan sesgos conocidos, tasas de alucinación ni comportamiento en audio de baja calidad, música o solapamiento de hablantes.
- La licencia Apache-2.0 permite uso comercial, pero la model card aclara que no implica respaldo de Cohere, Cohere Labs ni FluidInference.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (16 de diciembre de 2026), por lo que no hay validación comunitaria ni histórico de uso en producción.
- No se proporcionan datos de parámetros, contexto máximo ni requisitos exactos de memoria, lo que dificulta dimensionar el despliegue sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Uniqueness/cohere-transcribe-2.0-nano-coreml-4bit
- Build de referencia en Core ML: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime FluidAudio: https://github.com/FluidInference/FluidAudio
