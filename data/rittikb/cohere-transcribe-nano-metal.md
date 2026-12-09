# rittikb/cohere-transcribe-nano-metal

## Resumen

Cohere Transcribe 2.0 Nano for Metal es una exportación del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0 Nano de Cohere Labs, empaquetado en un formato binario propietario (`weights.bin`) para ejecutarse sobre el runtime hand-written cohere-metal, optimizado para Apple silicon. No se trata de un fine-tuning ni de una modificación de los pesos: el autor declara explícitamente que el modelo se exporta "unchanged" (sin cambios) desde el checkpoint original.

El interés del artefacto es de infraestructura más que de modelado: permite ejecutar un modelo ASR en hardware Apple (chips M-series) mediante un runtime Metal nativo, en lugar de depender de frameworks de inferencia genéricos. El repositorio ocupa 0,9 GB y contiene tres ficheros (pesos, vocabulario e índice) con hashes SHA-256 publicados, lo que facilita la verificación de integridad.

Se trata de un repositorio con cero descargas y cero likes en el momento de la consulta, creado y actualizado el 9 de diciembre de 2026. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es muy limitada en la model card proporcionada, por lo que varios campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ASR; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el fichero publicado es un binario de pesos sin indicar precision) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | binario propietario `weights.bin` (885.800.960 bytes) para runtime cohere-metal; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura del modelo base Cohere Transcribe 2.0 Nano: no se indica si es un transformer encoder-decoder, un modelo CTC, un híbrido o cualquier otra topología, ni el número de parámetros, capas o cabezas de atención. Tampoco se documentan los datos de entrenamiento (número de tokens, horas de audio, composición del dataset) ni si hubo etapas de alineación o ajuste fino supervisado.

Lo único verificable a partir de la información disponible es el proceso de exportación: los pesos originales del modelo de Cohere Labs se han volcado a un único fichero binario (`weights.bin`) acompañado de `vocab.json` (170.589 bytes) e `index.json` (65.332 bytes), presumiblemente un índice de tensores o de capas para el runtime. El autor publica los hashes SHA-256 de los tres ficheros, lo que permite comprobar que la conversión no ha alterado el contenido respecto al checkpoint original. No se describe ninguna innovación técnica propia de esta exportación más allá del soporte para Metal en Apple silicon.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés, según la etiqueta de pipeline `automatic-speech-recognition`.
- Ejecución nativa en Apple silicon mediante el runtime Metal cohere-metal, sin necesidad de frameworks de inferencia de propósito general.
- Verificación de integridad de los pesos mediante hashes SHA-256 publicados.
- No se documentan capacidades de traducción, diarización de hablantes, timestamps a nivel de palabra, tool calling, razonamiento multi-paso ni procesamiento multimodal más allá del audio de entrada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.

## Casos de uso

- Transcripción local en Mac con chip Apple silicon: el formato está pensado para ejecutarse sobre cohere-metal, lo que permite transcribir audio sin enviar datos a servicios en la nube y sin depender de CUDA.
- Prototipado de aplicaciones de voz en entornos de desarrollo macOS: un equipo de desarrollo puede integrar el modelo en una app de escritorio para probar flujos de dictado o notas de voz antes de mover la carga a producción.
- Verificación de integridad en pipelines de distribución de modelos: los hashes SHA-256 publicados permiten a un equipo de MLOps comprobar que el binario descargado coincide con el checkpoint original antes de desplegarlo.
- Investigación sobre runtimes alternativos: sirve como caso de estudio para evaluar el rendimiento de un runtime Metal hand-written frente a soluciones como whisper.cpp o MLX en tareas de ASR.
- Procesamiento por lotes de audio en inglés en estaciones de trabajo Apple: adecuado para transcripciones offline de reuniones o entrevistas cuando el idioma es el inglés y no se requiere diarización.
- Base para experimentos de cuantización o portabilidad: al ser una exportación de pesos en bruto, puede usarse como punto de partida para reexportar a otros formatos, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate), latencia ni throughput, ni comparaciones con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,9 GB, pero no se especifica la precisión de los pesos ni el consumo en memoria del runtime.
- GPU recomendadas: el artefacto está diseñado específicamente para Apple silicon (chips M-series con soporte Metal); no se documenta compatibilidad con GPU NVIDIA o AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual; está orientado a GPUs integradas de Apple. No se indica si funciona en Macs con GPU Intel.
- Opciones de despliegue: runtime cohere-metal (https://github.com/BradleyFarquharson/cohere-metal). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato binario propietario probablemente no es compatible con ellos sin conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| rittikb/cohere-transcribe-nano-metal | no disponible | no disponible | en | apache-2.0 | binario propietario (Metal) | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | en | apache-2.0 | no disponible en esta ficha | Hugging Face (modelo original) |
| OpenAI Whisper (referencia ASR) | variable por variante | 30 s por ventana | multilingue | MIT | safetensors, GGUF, etc. | amplia |

La comparación con Whisper se incluye solo como referencia de categoría (ASR open source); no se dispone de datos de rendimiento del modelo de Cohere Labs que permitan una comparación cuantitativa rigurosa. Cualquier afirmación sobre calidad relativa sería especulativa.

## Limitaciones y advertencias

- Cobertura lingüística limitada al inglés; no apto para transcripción en castellano u otros idiomas sin un modelo distinto.
- No es un modelo oficial de Cohere: el autor declara que la conversión de formato es no oficial y no está afiliada a Cohere Labs.
- El formato de pesos es propietario y específico del runtime cohere-metal; no se puede cargar directamente en transformers, vLLM, llama.cpp u Ollama sin una conversión adicional no documentada.
- Sin datos publicados de WER, latencia ni robustez ante ruido, acentos o audio de baja calidad; el riesgo de errores de transcripción es desconocido.
- Riesgo de alucinación inherente a los modelos ASR (inserción de texto no presente en el audio), no cuantificado en la información disponible.
- Repositorio sin tracción (0 descargas, 0 likes) y con una única actualización el mismo día de su creación; no hay evidencia de mantenimiento.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la dependencia de un runtime de terceros (cohere-metal) añade un riesgo de soporte y mantenimiento que conviene evaluar antes de usarlo en producción.
- No se documentan sesgos demográficos o acústicos del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rittikb/cohere-transcribe-nano-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
