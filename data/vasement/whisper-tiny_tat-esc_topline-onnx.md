# vasement/whisper-tiny_tat-esc_topline-ONNX

## Resumen

`vasement/whisper-tiny_tat-esc_topline-ONNX` es la version en formato ONNX del modelo de reconocimiento automatico del habla (ASR) `jethrowang/whisper-tiny_tat-esc_topline`, un ajuste fino de `openai/whisper-tiny` orientado a la transcripcion de taiwanes (TAT). El modelo original fue entrenado sobre el dataset `formospeech/tat_asr_aligned` y esta conversion a ONNX esta pensada para su ejecucion en el navegador o en entornos JavaScript mediante Transformers.js.

La relevancia de esta ficha radica en que permite desplegar un ASR de taiwanes en cliente (web, edge) sin necesidad de infraestructura Python, a costa de heredar las limitaciones de un modelo Whisper Tiny (unos 39 millones de parametros) y de un ajuste fino con una tasa de error de caracteres (CER) de aproximadamente 20,3 en el conjunto de evaluacion. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y sin resultados de benchmarks publicados en el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder Transformer) |
| Parametros totales | no disponible (heredados de whisper-tiny, aproximadamente 39 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizacion no especificada) |
| Idiomas soportados | zh (etiqueta declarada); taiwanes (TAT) segun el ajuste fino |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-tiny`, un transformer encoder-decoder disenado para ASR con ventanas de audio de 30 segundos. El ajuste se realizo sobre el dataset `formospeech/tat_asr_aligned` con los siguientes hiperparametros declarados: learning rate 1e-4, batch de entrenamiento 64, batch de evaluacion 32, semilla 42, optimizador AdamW (betas 0,9 y 0,999, epsilon 1e-8), scheduler lineal con 1362 pasos de warmup, 13620 pasos totales y precision mixta nativa (Native AMP). El entrenamiento se ejecuto con Transformers 4.49.0, PyTorch 2.0.0.post304, Datasets 3.3.2 y Tokenizers 0.21.0.

La curva de entrenamiento muestra sobreajuste a partir de la epoca 4-5: la perdida de entrenamiento cae de 0,6758 a 0,0011 mientras la perdida de validacion sube de 0,5875 (epoca 3) a 1,0400 (epoca 20). El CER de validacion mejora de 35,66 en la primera epoca hasta 20,31 en la ultima, con un minimo intermedio de 20,28 en la epoca 18. La conversion a ONNX se realizo de forma automatica mediante el Space `onnx-community/convert-to-onnx`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en taiwanes (TAT).
- Ejecucion en navegador y entornos JavaScript mediante Transformers.js (pipeline `automatic-speech-recognition`).
- Procesamiento de audio en ventanas de hasta 30 segundos, propio de la arquitectura Whisper.
- No se declaran capacidades de traduccion, diarizacion, tool calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada: la etiqueta de idioma es `zh` y el ajuste es especifico de taiwanes.

## Casos de uso

- Transcripcion en navegador de grabaciones en taiwanes: el modelo ONNX puede cargarse con Transformers.js en una pagina web para transcribir audio del usuario sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones de privacidad y para entornos sin backend Python.
- Subtitulado de contenido audiovisual en taiwanes: integrado en un pipeline de procesado de audio (por ejemplo, extraccion de audio con ffmpeg y segmentacion en ventanas de 30 s) para generar subtitulos en una lengua con pocos recursos.
- Herramientas de accesibilidad para hablantes de taiwanes: transcripcion en tiempo casi real de conversaciones o notas de voz en aplicaciones moviles o web, aprovechando el tamano reducido del modelo Whisper Tiny.
- Archivado y busqueda de audio historico en taiwanes: transcripcion por lotes de grabaciones para indexar y buscar por texto, usando el modelo en un servicio ONNX Runtime.
- Prototipado de ASR en edge: despliegue en dispositivos con recursos limitados (Raspberry Pi, moviles) donde un modelo de 39 M de parametros en ONNX es viable frente a variantes mayores de Whisper.
- Evaluacion comparativa de ASR de bajo recurso: uso como linea base para medir el impacto de ajustes finos posteriores sobre taiwanes, dado el CER de referencia de 20,31 en validacion.

## Benchmarks y rendimiento

El model-index declarado por el autor no contiene resultados (`results: []`). Los unicos datos de rendimiento disponibles son los de la curva de entrenamiento del modelo base:

| Metrica | Valor | Epoca / paso |
|---|---|---|
| Loss (evaluacion) | 1,0400 | epoca 20 / paso 13620 |
| CER (evaluacion) | 20,3105 | epoca 20 / paso 13620 |
| CER minimo intermedio | 20,2847 | epoca 18 / paso 12258 |
| CER primera epoca | 35,6624 | epoca 1 / paso 681 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo Whisper Tiny (~39 M de parametros) en ONNX se espera un consumo de decenas o pocos cientos de MB, pero el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles; el modelo esta orientado a ejecucion en CPU y navegador via Transformers.js.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, aunque no se aportan cifras concretas.
- Opciones de despliegue: Transformers.js (libreria declarada), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vasement/whisper-tiny_tat-esc_topline-ONNX | ~39 M (heredados de whisper-tiny) | ventanas de 30 s | CER 20,31 en validacion (modelo base) | apache-2.0 | ONNX, Transformers.js |
| jethrowang/whisper-tiny_tat-esc_topline | ~39 M | ventanas de 30 s | CER 20,31 en validacion | no disponible en la informacion | modelo base en PyTorch |
| openai/whisper-tiny | ~39 M | ventanas de 30 s | no disponible en la informacion | apache-2.0 | PyTorch, ONNX, Transformers.js |

No se dispone de datos de benchmarks comparativos con otros modelos de ASR en taiwanes en la informacion proporcionada.

## Limitaciones y advertencias

- CER de evaluacion de 20,31: la tasa de error de caracteres es alta para produccion, especialmente en un modelo Whisper Tiny ajustado sobre un dataset de bajo recurso.
- Sobreajuste evidente: la perdida de validacion aumenta desde la epoca 3-4 mientras la de entrenamiento cae casi a cero, lo que sugiere que el modelo puede generalizar peor de lo que indica el CER final.
- Sesgos conocidos: no se documentan sesgos especificos; al ser un ajuste sobre un unico dataset (`formospeech/tat_asr_aligned`), la cobertura de acentos, dominios y condiciones acusticas es limitada.
- Riesgo de alucinacion: los modelos Whisper pueden generar texto plausible en segmentos de silencio o ruido; no se documenta mitigacion en la model card.
- Limitaciones de idioma: etiqueta `zh` y ajuste especifico de taiwanes; no se garantiza un buen rendimiento en mandarin estandar ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset de entrenamiento.
- Caveat de produccion: el modelo es una conversion automatica a ONNX sin validacion adicional documentada; no se especifican tipos de cuantizacion ni precision de los pesos ONNX.
- Modelo de nicho con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/vasement/whisper-tiny_tat-esc_topline-ONNX
- Modelo base: https://huggingface.co/jethrowang/whisper-tiny_tat-esc_topline
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-tiny
- Space de conversion a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Documentacion del pipeline en Transformers.js: https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.AutomaticSpeechRecognitionPipeline
- Dataset: https://huggingface.co/datasets/formospeech/tat_asr_aligned
