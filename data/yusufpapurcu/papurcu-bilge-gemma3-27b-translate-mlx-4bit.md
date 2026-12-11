# yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-4bit

## Resumen

El modelo `papurcu-Bilge-gemma3-27b-translate-mlx-4bit` es una cuantizacion de 4 bits en formato MLX del modelo `BILGEM-AI/Bilge-gemma3-27b-translate`, desarrollado originalmente por BILGEM-AI (TUBITAK BILGEM, Turquia). Se trata de un modelo especializado en traduccion bidireccional turco-ingles construido sobre la arquitectura Gemma 3 de Google, con aproximadamente 27.000 millones de parametros en su version completa. Esta variante concreta ha sido adaptada por el usuario yusufpapurcu para su ejecucion eficiente en hardware Apple Silicon mediante el framework MLX.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de gran tamano (27B) orientado especificamente a traduccion, una cuantizacion agresiva a 4 bits que reduce el peso del repositorio a unos 15,2 GB, y el runtime MLX optimizado para chips de la serie M de Apple. Esto permite ejecutar localmente un traductor de calidad profesional en equipos de consumo como un MacBook con memoria unificada, algo impensable con los pesos originales en bf16.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia es Gemma, lo que implica restricciones de uso comercial que conviene revisar con detalle antes de integrar el modelo en produccion. El modelo declara soporte para turco (tr) e ingles (en) como idiomas principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), cuantizado a 4 bits para MLX |
| Parametros totales | 27.009.346.304 (27,0 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del repositorio | 15,2 GB |
| Modelo base | BILGEM-AI/Bilge-gemma3-27b-translate |
| Pipeline | text-generation |
| Modalidad | texto unicamente |

## Arquitectura y entrenamiento

El modelo base `BILGEM-AI/Bilge-gemma3-27b-translate` se construye sobre la arquitectura Gemma 3, un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternada, disenado por Google DeepMind. La variante de 27B corresponde a la configuracion de mayor tamano de la familia Gemma 3 y esta afinada especificamente para tareas de traduccion entre turco e ingles. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del corpus paralelo utilizado ni si se aplicaron fases de RLHF o DPO en la informacion proporcionada.

La version aqui descrita es una cuantizacion de 4 bits realizada con el toolkit MLX, que convierte los pesos originales en safetensors optimizados para ejecucion en Apple Silicon. La cuantizacion a 4 bits reduce el peso del modelo de aproximadamente 54 GB (bf16) a 15,2 GB, un factor de compresion cercano a 3,5x, manteniendo presumiblemente la mayor parte de la calidad del modelo original, aunque no se han publicado evaluaciones que cuantifiquen la degradacion introducida. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Traduccion bidireccional turco-ingles, tanto de texto general como de contenido tecnico y especializado.
- Generacion de texto conversacional en turco e ingles, heredada del modelo base Gemma 3.
- Razonamiento y comprension lectora en los dos idiomas soportados.
- Soporte de conversaciones multi-turno mediante el pipeline `text-generation` con formato conversacional.
- Capacidad de tool calling y function calling: no confirmada en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo unicamente de texto).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica turco-ingles en pipelines de localizacion: el modelo puede procesar parrafos completos y mantener terminologia consistente, adecuado para equipos que necesitan traducir manuales, READMEs o articulos cientificos sin enviar datos a servicios en la nube.
- Atencion al cliente bilingue en Turquia: integrado en un backend de chat, el modelo puede responder en turco a usuarios locales y generar resumenes en ingles para supervisores, aprovechando su naturaleza conversacional.
- Traduccion de correos y comunicaciones corporativas: para empresas turcas con socios internacionales, permite traducir hilos de correo completos manteniendo el tono y el registro, ejecutandose localmente en un Mac de la oficina.
- Prototipado de aplicaciones de traduccion en Apple Silicon: gracias al formato MLX y los 15,2 GB de pesos, un desarrollador puede montar un servidor de traduccion local en un Mac Studio o MacBook Pro con 32 GB o mas de memoria unificada, sin necesidad de GPU dedicada.
- Investigacion en traduccion automatica: el modelo sirve como punto de partida para experimentos de fine-tuning o evaluacion de tecnicas de cuantizacion en pares de idiomas de bajos recursos como el turco.
- Generacion de subtitulos y transcripciones bilingues: combinado con un ASR, el modelo puede traducir transcripciones del turco al ingles para publicacion de contenido audiovisual, con la ventaja de que los datos no salen del dispositivo.
- Preprocesamiento de datasets multilingues: para investigadores que necesitan alinear corpus turcos con ingleses, el modelo puede generar traducciones de referencia a gran escala ejecutandose en hardware local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de datos de MMLU, HumanEval, GSM8K, BLEU, COMET ni de ninguna otra metrica para este modelo o para su base `BILGEM-AI/Bilge-gemma3-27b-translate` en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 15,2 GB solo para los pesos en 4 bits; con overhead de contexto y cache KV, se recomienda un minimo de 20-24 GB de memoria unificada.
- Hardware objetivo: exclusivamente Apple Silicon (serie M1, M2, M3, M4 y variantes Pro, Max y Ultra), ya que el formato es MLX y no es compatible con CUDA.
- Cabe en consumer hardware: si, en Mac con 24 GB o mas de memoria unificada (por ejemplo, MacBook Pro M3 Pro de 36 GB, Mac Studio M2 Max de 32 GB). En equipos de 16 GB no es recomendable.
- GPU NVIDIA: no compatible directamente con el formato MLX; seria necesario reconvertir los pesos a otro formato (GGUF, safetensors estandar) para usar con CUDA.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX para modelos de lenguaje), `mlx_lm.server` para exponer una API compatible con OpenAI, y potencialmente `mlx-community` tooling. No es compatible con vLLM, llama.cpp, Ollama o TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| papurcu-Bilge-gemma3-27b-translate-mlx-4bit | 27,0B | no disponible | tr, en | Gemma (gated) | MLX 4-bit | Hugging Face, acceso restringido |
| BILGEM-AI/Bilge-gemma3-27b-translate | 27,0B | no disponible | tr, en | Gemma | safetensors (bf16) | Hugging Face |
| Google Gemma 3 27B (instruccion general) | 27,0B | no disponible | multilingue | Gemma | safetensors, GGUF, MLX | Amplia disponibilidad |
| Helsinki-NLP opus-mt-tc-big-tr-en | ~230M | 512 tokens aprox. | tr, en | CC-BY-4.0 | safetensors | Hugging Face |

La comparativa con `opus-mt-tc-big-tr-en` ilustra el salto de escala: un modelo especializado de 230M parametros frente a uno de 27B afinado para traduccion. El modelo de BILGEM ofrece presumiblemente mayor calidad y cobertura de matices, a costa de un consumo de recursos mucho mayor. Frente a Gemma 3 27B generico, la ventaja del modelo de BILGEM es su especializacion en el par turco-ingles, aunque no se dispone de metricas que cuantifiquen esa mejora.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de Hugging Face y de la licencia Gemma antes de la descarga.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; es imprescindible revisar los terminos antes de cualquier despliegue en produccion.
- Solo dos idiomas: el modelo esta disenado para turco e ingles; su rendimiento en otros idiomas no esta garantizado y probablemente sea deficiente.
- Cuantizacion a 4 bits: no se han publicado evaluaciones de la degradacion de calidad respecto al modelo base en bf16; es esperable cierta perdida en tareas de traduccion fina o terminologia especializada.
- Riesgo de alucinacion: como todo modelo generativo, puede producir traducciones plausibles pero incorrectas, especialmente en textos muy tecnicos, nombres propios o expresiones idiomaticas; se recomienda revision humana en contextos criticos.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon; no es desplegable en infraestructura NVIDIA o TPU sin reconversion.
- Sin datos de benchmarks: no hay evidencia publica de calidad (BLEU, COMET, MMLU) que permita comparar objetivamente con alternativas.
- Repositorio con 0 descargas y 0 likes: no hay senales de validacion por parte de la comunidad; conviene tratar la cuantizacion como no auditada.
- Fecha de creacion futura (2026-12-11): la metadata del repositorio indica una fecha posterior a la actual, lo que sugiere que la informacion puede estar incompleta o que el repositorio se ha publicado con metadatos inconsistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
