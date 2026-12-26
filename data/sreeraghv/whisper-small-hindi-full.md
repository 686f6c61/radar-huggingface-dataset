# Sreeraghv/whisper-small-hindi-full

## Resumen

whisper-small-hindi-full es un ajuste fino (fine-tuning) de openai/whisper-small, el modelo de reconocimiento automatico del habla (ASR) de OpenAI, publicado por el usuario Sreeraghv en Hugging Face. El identificador del repositorio sugiere un ajuste orientado al hindi, aunque la model card no documenta el conjunto de datos ni los idiomas objetivo, por lo que esa orientacion es una inferencia a partir del nombre y no un dato confirmado.

El modelo mantiene la arquitectura y el tamano del checkpoint base: aproximadamente 241,7 millones de parametros, formato safetensors compatible con transformers y licencia Apache 2.0. La relevancia practica es limitada pero concreta: se trata de un checkpoint de transcripcion con metricas de evaluacion declaradas (WER 37,74 %, CER 20,28 %) que puede servir como punto de partida para quien necesite ASR en hindi o como referencia de un ajuste experimental de bajo coste.

El autor no ha publicado descripcion del modelo, usos previstos ni composicion del dataset de entrenamiento, y el repositorio registra cero descargas y cero likes en el momento de la consulta. Todo lo que sigue se basa exclusivamente en los metadatos del Hub, la configuracion de entrenamiento y la tabla de resultados incluida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder de OpenAI, checkpoint small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el checkpoint base whisper-small usa ventanas de audio de 30 segundos, dato no declarado en este repositorio) |
| Tipos de cuantizacion | no disponible en el repositorio; el checkpoint base es compatible con cuantizacion a 8 y 4 bits mediante llama.cpp/whisper.cpp |
| Idiomas soportados | no disponible en los metadatos; el nombre del repositorio indica hindi, sin confirmacion en la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base openai/whisper-small: un transformer encoder-decoder con atención completa, diseñado para transcripcion de audio a texto. El repositorio no aporta modificaciones estructurales; es un ajuste fino estandar generado con el Trainer de transformers a partir del checkpoint preentrenado.

El entrenamiento se realizo sobre un dataset no identificado ("an unknown dataset", segun la model card) con los siguientes hiperparametros: learning rate 1e-05, tamano de batch de entrenamiento 16, tamano de batch de evaluacion 8, semilla 42, optimizador AdamW con precision mixta nativa (AMP), planificador linear con 100 pasos de warmup y un total de 1000 pasos de entrenamiento. La tabla de resultados muestra cuatro puntos de evaluacion (pasos 250, 500, 750 y 1000). La perdida de entrenamiento cae de 0,2266 a 0,0172 mientras la perdida de validacion sube de 0,3928 a 0,4674, lo que indica sobreajuste en la segunda mitad del entrenamiento. El mejor WER registrado se alcanza en el paso 1000 (37,7358) pese a la menor perdida de validacion en el paso 250 (WER 41,7145), y el mejor CER se obtiene en el paso 500 (20,1745). Versiones de framework declaradas: Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Transcripcion de voz a texto en audio en formato compatible con el procesador de Whisper (ventanas de hasta 30 segundos por segmento, segun el modelo base).
- Reconocimiento automatico del habla mediante la pipeline `automatic-speech-recognition` de transformers.
- Inferencia directa con `WhisperForConditionalGeneration` y los procesadores estandar de Whisper.
- Compatibilidad con endpoints del Hub (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles; el checkpoint base whisper-small es multilingue, pero no hay confirmacion de que este ajuste conserve todos los idiomas.
- Tool calling, function calling, agentes, razonamiento multi-paso y vision: no disponibles; no son capacidades de un modelo ASR.

## Casos de uso

- Transcripcion de audio en hindi en un pipeline de pruebas: el modelo puede invocarse con la pipeline de transformers para convertir audios cortos en texto y evaluar su calidad con las metricas declaradas (WER 37,74 %) antes de decidir si sirve para produccion.
- Generacion de subtitulos para videos con habla en hindi: se segmenta el audio en fragmentos de hasta 30 segundos y se pasa cada uno por el modelo para obtener transcripciones concatenadas.
- Punto de partida para un ajuste adicional: al derivar de openai/whisper-small y usar licencia Apache 2.0, puede reentrenarse con datos propios sin restricciones de licencia.
- Evaluacion comparativa de ajustes: servir como una de las lineas base en experimentos que comparen checkpoints afinados de whisper-small sobre el mismo conjunto de test en hindi.
- Integracion en servicios de transcripcion por lotes: mediante vLLM u otros servidores que soporten Whisper, se pueden procesar colas de audios en entornos con GPU modesta.
- Prototipos de accesibilidad: transcripcion de notas de voz o mensajes hablados en hindi para alimentar interfaces de texto, asumiendo un margen de error elevado que requiere revision humana.
- Analisis de calidad de datos de voz: usar el modelo para detectar audios mal etiquetados o fuera de dominio en conjuntos de entrenamiento en hindi.

## Benchmarks y rendimiento

La model card no incluye metricas de benchmarks estandar (MMLU, HumanEval, GSM8K u otros); unicamente resultados de evaluacion en el conjunto de validacion del propio entrenamiento.

| Paso | Epoca | Perdida de entrenamiento | Perdida de validacion | WER | CER |
|---|---|---|---|---|---|
| 250 | 1,6556 | 0,2266 | 0,3928 | 41,7145 | 21,4875 |
| 500 | 3,3113 | 0,0764 | 0,4048 | 38,1460 | 20,1745 |
| 750 | 4,9669 | 0,0385 | 0,4341 | 39,1099 | 21,2624 |
| 1000 | 6,6225 | 0,0172 | 0,4674 | 37,7358 | 20,2776 |

El resultado final declarado en la model card es perdida 0,4674, WER 37,7358 y CER 20,2776. No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp32 (241,7 M de parametros a 4 bytes), unos 0,5 GB en fp16 y entorno a 0,25-0,3 GB en cuantizacion de 4 bits, a los que se suman activaciones y buffers de atencion (dependientes de la duracion del audio y del tamano de batch).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problemas. En CPU es viable mediante whisper.cpp pero con mayor latencia.
- Cabe en GPU consumer: si, ampliamente, incluso en portatiles con GPUs integradas modestas en cuantizacion baja.
- Opciones de despliegue: transformers (pipeline de ASR), endpoints del Hub, whisper.cpp/llama.cpp con conversion a GGUF, y servidores de inferencia que soporten Whisper. vLLM y TGI no estan confirmados para este checkpoint en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sreeraghv/whisper-small-hindi-full | 241,7 M | no disponible | WER 37,74 %; CER 20,28 % (validacion propia) | Apache 2.0 | Hub de Hugging Face, 0 descargas |
| openai/whisper-small (base) | 241,7 M | no disponible en la info | no disponible en la info | Apache 2.0 | Hub de Hugging Face |
| openai/whisper-medium | no disponible en la info | no disponible en la info | no disponible en la info | Apache 2.0 | Hub de Hugging Face |
| openai/whisper-large-v3 | no disponible en la info | no disponible en la info | no disponible en la info | Apache 2.0 | Hub de Hugging Face |

Los datos de los modelos alternativos no se han proporcionado en la informacion disponible; la comparativa se limita a lo verificable para este repositorio frente a los checkpoints de la familia Whisper.

## Limitaciones y advertencias

- La model card esta generada automaticamente y deja sin completar las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento; no hay informacion sobre el dataset ni su procedencia.
- El nombre sugiere hindi, pero los metadatos de idioma estan vacios; no se puede confirmar el rendimiento en hindi ni en otros idiomas.
- WER de 37,74 % y CER de 20,28 % son valores altos para ASR en produccion; el modelo no es adecuado para transcripcion sin revision humana.
- La perdida de validacion crece entre el paso 250 y el 1000 (0,3928 a 0,4674), lo que sugiere sobreajuste al conjunto de entrenamiento y riesgo de generalizacion pobre.
- Riesgo de alucinacion tipico de Whisper en audios con ruido, silencios o habla no vista durante el ajuste fino.
- No hay datos sobre sesgos; al derivar de Whisper, hereda los sesgos conocidos del modelo base, no cuantificados aqui.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, aunque no se han publicado avisos de atribucion especificos mas alla de la licencia.
- Repositorio sin descargas ni likes y con model card incompleta: calidad y reproducibilidad no verificadas por la comunidad.
- Compatibilidad de despliegue no confirmada en vLLM o TGI; conviene validar la conversion a GGUF antes de usarlo con whisper.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/Sreeraghv/whisper-small-hindi-full
- Modelo base: https://huggingface.co/openai/whisper-small
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
