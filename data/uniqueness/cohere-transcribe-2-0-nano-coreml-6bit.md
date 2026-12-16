# Uniqueness/cohere-transcribe-2.0-nano-coreml-6bit

## Resumen

`Uniqueness/cohere-transcribe-2.0-nano-coreml-6bit` es una build modificada y recomprimida del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado originalmente por Cohere y Cohere Labs. La conversión a Core ML la realizó FluidInference, y el usuario Uniqueness la ha reempaquetado en una variante de menor tamaño pensada para descarga en dispositivo dentro de una aplicación para iPhone. El repositorio ocupa 0,4 GB y la licencia es Apache-2.0.

El modelo resuelve transcripción de voz a texto en árabe e inglés, con un enfoque de despliegue local en hardware Apple. Frente a la build de referencia de FluidInference (exportación a 16 bits), esta versión recompone el encoder con una paleta k-means de 6 bits por tensor y cuantiza el decoder a 8 bits por canal, manteniendo sin cambios los tensores `cohere_cross_kv` y el `vocab.json`. El resultado es un artefacto más ligero que, según el autor, se mantiene a menos de 2 puntos de WER respecto a la build de 8 bits en 900 clips de árabe del Golfo.

Su relevancia es práctica: permite ejecutar ASR neuronal en un iPhone sin conexión, con requisitos de versión de sistema (iOS 17 o superior) y un runtime específico (FluidAudio 0.18.7 o posterior, con `DecoderVariant.v5`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (encoder `cohere_encoder_v3` y decoder `cohere_decoder_cache_external_v5` en formato Core ML) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoder: paleta k-means de 6 bits por tensor; decoder: 8 bits por canal; `cohere_cross_kv` y `vocab.json` sin cambios |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete con `MANIFEST.json` que lista tamaño y SHA-256 de cada fichero) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de la nomenclatura de sus componentes exportados: un encoder identificado como `cohere_encoder_v3`, un decoder con caché externa `cohere_decoder_cache_external_v5` y unos tensores de atención cruzada `cohere_cross_kv`. No se detallan el número de capas, la dimensión de los estados ocultos, el mecanismo de atención ni el esquema de entrenamiento del modelo original `CohereLabs/cohere-transcribe-2.0-nano`.

Lo que sí se documenta es el proceso de conversión y compresión aplicado por el autor de esta build: se parte de la exportación a 16 bits de FluidInference (revisión `79acae34e5ca9a7f6c21615788db8fd67305423e`), se recomprime el encoder con una paleta k-means de 6 bits por tensor y se cuantiza el decoder a 8 bits por canal. El vocabulario y los tensores de atención cruzada se conservan intactos, lo que sugiere que el impacto de la compresión se concentra en los pesos del encoder y del decoder. No se menciona ningún tipo de ajuste fino adicional, RLHF ni DPO sobre el modelo base.

## Capacidades

- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`) en árabe e inglés.
- Transcripción en dispositivo sobre hardware Apple compatible con Core ML, sin necesidad de conexión a red.
- Ejecución mediante el runtime FluidAudio 0.18.7 o superior, usando la variante de decoder `DecoderVariant.v5`.
- Compatibilidad declarada con iOS 17 o posterior.
- Verificación de integridad del paquete mediante `MANIFEST.json` (tamaño y SHA-256 por fichero).
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo, tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Transcripción de notas de voz en una app de iPhone: el paquete de 0,4 GB se descarga una vez y se ejecuta localmente con Core ML, de modo que el usuario puede dictar y convertir audio en texto sin enviar datos a servidores externos.
- Subtitulado offline de grabaciones en árabe o inglés: al no requerir red, resulta adecuado para material grabado en entornos con conectividad limitada o para contenido sensible que no debe salir del dispositivo.
- Dictado en aplicaciones de productividad: integrado vía FluidAudio en una app nativa, permite convertir entrada de voz en texto editable en campos de formulario o editores, con la ventaja de que el modelo ya está empaquetado para descarga bajo demanda.
- Procesamiento por lotes de archivos de audio en el dispositivo: el modelo puede transcribir colecciones de clips almacenados localmente (por ejemplo, grabaciones de reuniones) sin coste de API ni cuota de servicio.
- Evaluación de precisión en árabe dialectal: el autor reporta que el WER se mantiene a menos de 2 puntos de la build de 8 bits sobre 900 clips de Casablanca-UAE, SADA-Khaliji y Mixat, lo que lo hace útil como referencia para validar pipelines de ASR en árabe del Golfo.
- Integración en apps de accesibilidad: transcripción de voz a texto para usuarios con dificultades de escritura, funcionando íntegramente en el teléfono y sin depender de servicios externos.
- Prototipado de ASR en Apple Silicon: al ser un paquete Core ML, sirve para probar el pipeline completo de transcripción en macOS/iOS antes de decidir si se adopta la build de mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es cualitativo y comparativo: sobre 900 clips de árabe del Golfo (conjuntos Casablanca-UAE, SADA-Khaliji y Mixat), el WER de esta build de 6 bits está a menos de 2 puntos del de la build de 8 bits. No se indican valores absolutos de WER, latencia ni throughput.

## Requisitos de hardware

- Tamaño del repositorio: 0,4 GB, lo que acota el espacio de almacenamiento necesario para la descarga en el dispositivo.
- Plataforma objetivo: hardware Apple con Core ML; requisito de sistema iOS 17 o posterior.
- Runtime: FluidAudio 0.18.7 o posterior, con `DecoderVariant.v5`.
- VRAM/RAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el despliegue declarado es en dispositivo Apple, no en GPU de servidor.
- Opciones de despliegue: Core ML con FluidAudio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `Uniqueness/cohere-transcribe-2.0-nano-coreml-6bit` | No disponible | No disponible | ar, en | Apache-2.0 | Core ML (6 bits encoder / 8 bits decoder) | Build recompimida para descarga en iPhone; WER a menos de 2 puntos de la build de 8 bits |
| `FluidInference/cohere-transcribe-2.0-nano-coreml` | No disponible | No disponible | ar, en (según modelo base) | Apache-2.0 (según modelo base) | Core ML (exportación a 16 bits) | Build de referencia de la que deriva esta versión; mayor tamaño |
| `CohereLabs/cohere-transcribe-2.0-nano` | No disponible | No disponible | ar, en | Apache-2.0 | No disponible | Modelo base original de Cohere y Cohere Labs |

No se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparación cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Cobertura lingüística restringida a árabe e inglés; no se declaran otros idiomas.
- La cuantización a 6 bits del encoder introduce una pérdida de precisión medible: el propio autor reporta hasta 2 puntos de WER de diferencia frente a la build de 8 bits en árabe del Golfo. No se documenta el impacto en inglés.
- Dependencia estricta de versión: requiere iOS 17 o superior y FluidAudio 0.18.7 o posterior con `DecoderVariant.v5`; versiones anteriores del runtime no son compatibles.
- El modelo está empaquetado para Core ML y hardware Apple; no es directamente desplegable en GPUs NVIDIA ni en los runtimes habituales de servidor.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento en audio con ruido, solapamiento de hablantes o acentos no representados en los conjuntos de evaluación citados.
- Aunque la licencia es Apache-2.0, el autor declara explícitamente que no implica aval de Cohere, Cohere Labs ni FluidInference; conviene revisar el fichero `LICENSE` del repositorio antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se proporcionan datos de latencia, consumo de memoria ni rendimiento en dispositivos concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Uniqueness/cohere-transcribe-2.0-nano-coreml-6bit
- Build de referencia en Core ML: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime FluidAudio: https://github.com/FluidInference/FluidAudio
