# rohithbojja/qwen35-9b-structured-extraction

## Resumen

El modelo `rohithbojja/qwen35-9b-structured-extraction` es un ajuste fino supervisado de `Qwen/Qwen3.5-9B` (Apache-2.0) especializado en extraccion de informacion estructurada. Dado un contexto, una pregunta y un JSON Schema, produce un unico objeto JSON compacto que cumple el esquema, sin modo de razonamiento. Lo desarrolla el usuario de Hugging Face rohithbojja como participacion en la Interfaze System-1 Extraction Challenge (Bengaluru, 13 de diciembre de 2026) y se evalua sobre el Structured Output Benchmark (SOB) con el prompt y el scorer oficiales del benchmark.

La relevancia practica esta en su perfil: el modelo emite aproximadamente 60 tokens de salida por registro, con el `chat_template` parcheado para que el modo no-thinking sea el comportamiento por defecto. Esto permite que un cliente estandar de chat-completions reciba JSON limpio sin necesidad de pasar `enable_thinking=False`. Los pesos estan fusionados (no requiere adaptador) y la arquitectura oficial es `Qwen3_5ForConditionalGeneration`, con 8.955.384.320 parametros reales segun safetensors.

El modelo se entreno con secuencias de hasta 70.000 tokens y se verifico en pruebas de needle-in-haystack hasta 245.000 tokens (`max_model_len` 262.144). La familia incluye variantes de 2B, 4B y 9B, en bf16 y block-FP8, tanto en arquitectura oficial como en repack Qwen3-Next. La model card indica que solo se usaron datos publicos y sinteticos derivados de ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `Qwen3_5ForConditionalGeneration` (arquitectura oficial Qwen3.5) |
| Parametros totales | 8.955.384.320 (8,96B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado hasta 70.000 tokens; verificado en NIAH hasta 245.000; `max_model_len` 262.144 |
| Tipos de cuantizacion | bf16 (pesos publicados); variante block-FP8 disponible en la familia; GGUF no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 17,9 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` con la arquitectura oficial `Qwen3_5ForConditionalGeneration` y pesos fusionados tras el ajuste. El entrenamiento se realizo con LoRA r64 / alpha 128 aplicado a las proyecciones de atencion, MLP y Gated-DeltaNet de todas las capas, con la perdida calculada unicamente sobre el JSON objetivo. Se uso una tasa de aprendizaje de 2e-4 en la etapa 1 y 5e-5 en la etapa 2, y los adaptadores se fusionaron en los pesos base.

Los datos de entrenamiento son exclusivamente publicos y sinteticos. La etapa 1 uso 19.665 filas de texto del split `train` + `validation` de `interfaze-ai/sob` (MIT) durante una epoca. La etapa 2 incorporo 155 filas de imagen (OCR markdown, con augmentacion de poda de esquema x2), 79 filas de audio (transcripciones de reunion, sobremuestreadas x2), 240 filas sinteticas de needle-in-haystack (de 6k a 65k tokens) y 1.500 filas de replay de la etapa 1. Las filas de test del SOB nunca se usaron para entrenar y se descartaron las filas que compartian fuente HotpotQA o contexto con el test.

La innovacion principal es el parcheo del `chat_template.jinja`: la plantilla estandar de Qwen3.5-4B/9B abre un bloque de razonamiento salvo que se pase `enable_thinking=False`; aqui el prompt no-thinking es el comportamiento por defecto. Ademas, el modelo no depende de un system prompt concreto: la precision varia menos de 1 punto entre el prompt oficial, uno generico de "asistente util" y ninguno.

## Capacidades

- Extraccion de informacion estructurada: dado contexto + pregunta + JSON Schema, emite un objeto JSON compacto (`separators=(",",":")`) que cumple el esquema.
- Generacion de JSON de aproximadamente 60 tokens por registro, con `finish_reason` igual a `stop` en las pruebas con vLLM.
- Modo no-thinking por defecto, sin bloques de razonamiento en la salida (etiquetas think desactivadas).
- Contexto largo: manejo verificado de needle-in-haystack hasta 245.000 tokens, con entrenamiento hasta 70.000.
- Compatibilidad con `response_format` `json_object` y `json_schema` estricto en la API de chat-completions.
- Independencia del system prompt: menos de 1 punto de variacion en precision entre prompts distintos.
- Procesamiento de modalidades representadas como texto (OCR markdown para imagenes, transcripciones ASR para audio); no recibe pixeles ni formas de onda.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Extraccion de campos de contratos y facturas: el modelo recibe el texto del documento y un JSON Schema con los campos a extraer (importe, fecha, partes) y devuelve el objeto estructurado listo para insertar en base de datos, gracias a su entrenamiento especifico en seguir esquemas.
- Procesamiento de formularios en pipelines ETL: con `response_format` estricto y temperatura 0, se puede encadenar en lotes de documentos para normalizar entidades y relaciones, ya que la validez JSON reportada es 0,9986 en el test del SOB.
- Analisis de documentos largos: con contexto verificado hasta 245.000 tokens, es adecuado para extraer respuestas de expedientes extensos (informes, transcripciones) mediante needle-in-haystack, donde obtiene 0,797 de precision a 128k tokens.
- Enriquecimiento de transcripciones de reuniones: aunque el audio se representa como transcripcion ASR, el modelo puede extraer acuerdos, asistentes y acciones a partir del texto, con la advertencia de que las respuestas abstractivas largas pueden superar el limite de 2.048 tokens de salida.
- Servicio de extraccion de bajo coste en produccion: con ~60 tokens de salida por registro y 16,4 registros/s en una H100 (bf16), encaja en pipelines de alto volumen donde el coste por token de salida importa.
- Backend de agentes con tool calling estructurado: al devolver JSON valido de forma consistente, puede alimentar funciones que esperan argumentos en formato estricto en flujos multi-paso, sin necesidad de parseo defensivo.
- Digitalizacion de documentos escaneados: combinado con un motor OCR externo que produzca markdown, el modelo extrae los campos del esquema a partir de ese texto, dado que fue entrenado con filas de imagen representadas como OCR.

## Benchmarks y rendimiento

Resultados sobre el SOB (prompt y scorer oficiales, sin thinking), con `python -m sob.run --provider vllm` sobre vLLM 0.17.0 (`max_model_len` 8192) y las 5.000 filas de texto del test:

| Modelo | Value Accuracy | Validez JSON | Overall (media de 7 metricas) | Registros/s (1 H100, compartida) |
|---|---|---|---|---|
| Este modelo (9B, bf16) | 0,8656 (IC 95%: 0,859-0,872) | 0,9986 | 0,9055 | 16,4 |
| Variante 4B, bf16 | 0,8551 (0,848-0,863) | 0,9980 | 0,8993 | 24,6 |
| Variante 4B, block-FP8 | 0,8541 (0,846-0,862) | 0,9972 | 0,8982 | 27,2 |
| GPT-5.4 (leaderboard publico, SOB completo) | 0,825 | no disponible | no disponible | no disponible |

Resultados por modalidad (filas de dev reservadas: 54 de imagen, 36 de audio; intervalos amplios), 9B etapa 2: Value Accuracy 0,643 en imagen y 0,274 en audio. Ponderado con los pesos del leaderboard (13.054 / 602 / 343): 0,846 de Value Accuracy y 0,893 overall.

Contexto largo (needle-in-haystack, 100 filas por longitud): 0,834 a 8k, 0,863 a 32k y 0,797 a 128k tokens.

En servicio con `vllm serve` y `/v1/chat/completions` (primeras 200 filas de test, 32 peticiones concurrentes): todas las respuestas son un objeto JSON limpio, `finish_reason` es `stop` y la validez JSON es 1,000. La Value Accuracy no cambia con `response_format` `json_object` ni con `json_schema` estricto. La decodificacion estructurada (`--use-structured-decoding`) garantiza JSON valido sin alterar la precision, con aproximadamente un 11% menos de velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos (8,96B parametros), mas overhead de activaciones y cache KV; en la practica requiere GPUs de 24 GB o mas para contexto corto y de 40-80 GB para contextos largos.
- Variante block-FP8 de la familia: reduce el peso de pesos a la mitad aproximadamente, lo que permite ajustar en GPUs de 24 GB con contexto moderado.
- GPU recomendadas: H100 (la model card reporta 16,4 registros/s en bf16 con una H100 compartida), A100 40/80 GB para produccion; RTX 4090 (24 GB) viable en bf16 con contexto corto o con block-FP8.
- Cabe en GPU de consumo: si, en RTX 4090 o similares de 24 GB con contexto limitado; en GPUs de 16 GB solo con cuantizacion adicional no publicada por el autor.
- Opciones de despliegue: vLLM (referencia oficial, versiones 0.17.0 y 0.34 probadas), transformers con `trust_remote_code=True`; llama.cpp, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput: 16,4 registros/s en bf16 en una H100 compartida; la decodificacion estructurada reduce la velocidad aproximadamente un 11%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SOB Value Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (9B, bf16) | 8,96B | 262.144 (`max_model_len`), entrenado a 70k | 0,8656 | apache-2.0 | Hugging Face, pesos safetensors |
| Variante 4B de la misma familia | no disponible | no disponible | 0,8551 | apache-2.0 | Hugging Face |
| GPT-5.4 (referencia del leaderboard SOB) | no disponible | no disponible | 0,825 | propietaria | API |
| Qwen3.5-9B base | 8,96B (no confirmado) | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa con el modelo base no incluye cifras SOB porque la informacion proporcionada no las reporta. El dato de GPT-5.4 corresponde al leaderboard publico del SOB completo, no a la ejecucion local con el mismo harness.

## Limitaciones y advertencias

- Entrenado con las convenciones de etiquetado del SOB: los spans se mantienen cortos (por ejemplo, nombres de items sin sufijos de unidad), lo que puede discrepar con otros benchmarks.
- Las respuestas abstractivas largas (resumenes de reunion, listas con muchos elementos) pueden superar el limite de 2.048 tokens de salida o terminar con un error de corchete en el JSON compacto; una respuesta truncada o malformada no es JSON valido. Es la principal debilidad en audio (9B: 7 de 36 filas de dev invalidas; 4B: 3 de 36).
- Los campos de justificacion en texto libre no pueden coincidir exactamente con una cadena de referencia; ningun modelo puntua en ellos bajo igualdad estricta.
- Las 54 filas de imagen y 36 de audio del split de dev son muestras pequenas; los numeros por modalidad deben tratarse como indicativos.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion en la extraccion: no se reportan metricas especificas de fidelidad mas alla de la Value Accuracy del SOB.
- No se han publicado datos sobre sesgos; la model card no los menciona.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohithbojja/qwen35-9b-structured-extraction
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Repositorio del harness SOB (mencionado en la model card): https://github.com/JigsawStack/sob
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
