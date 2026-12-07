# tchamna/whisper-tiny-nufi

## Resumen

Whisper Tiny for Nufi es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-tiny, desarrollado por el usuario tchamna, orientado especificamente a la transcripcion del idioma nufi (tambien conocido como fe'efe'e o bamileke-fefe, codigo ISO fmp), hablado en la region de los Bamileke, en Camerun. El modelo parte de la arquitectura encoder-decoder transformer de Whisper y conserva sus 37,76 millones de parametros, pero ha sido reentrenado sobre grabaciones de hablantes nativos para adaptar el decodificador a la ortografia y fonetica del nufi.

El modelo se publica como checkpoint de produccion desde el 7 de diciembre de 2026 (checkpoint-376), fruto de un ajuste sobre el checkpoint anterior (checkpoint-10956), combinando grabaciones revisadas de recopiladores, ejercicios de alfabeto y ejemplos historicos. La relevancia actual radica en que cubre una lengua de bajos recursos practicamente ausente en los sistemas ASR comerciales, y lo hace con un modelo pequeno (0,5 GB de repositorio) que puede ejecutarse en hardware modesto.

El rendimiento reportado por el autor sobre un banco de pruebas compartido de 1.204 clips arroja un character error rate (CER) global del 21,8 %, con una mejora notable en el reconocimiento del alfabeto (del 108,6 % al 19,0 % en el conjunto "Alphabet, Bertin and Shck"), aunque con un ligero empeoramiento en frases nuevas (del 22,4 % al 23,9 %). Se trata, por tanto, de un modelo de nicho, en fase de produccion interna, con calidad variable segun hablante y calidad de grabacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nufi (fmp); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper Tiny: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto, con un total de 37,76 millones de parametros. El ajuste fino parte de openai/whisper-tiny y se realiza sobre datos especificos del nufi, incluyendo grabaciones de recopiladores revisadas, ejercicios de alfabeto y ejemplos historicos. La configuracion de generacion guardada incorpora el prompt de transcripcion especifico del nufi, lo que orienta al decoder hacia la ortografia objetivo.

El entrenamiento se organizo en al menos dos iteraciones de produccion: el checkpoint-10956 (2 de diciembre de 2026) y el checkpoint-376 (7 de diciembre de 2026), este ultimo ajustado sobre el anterior. No se dispone de informacion sobre el numero de tokens de audio, la composicion exacta del dataset, ni sobre el uso de tecnicas como RLHF o DPO. El autor mantiene el checkpoint anterior accesible mediante la etiqueta `checkpoint-10956` y en un repositorio separado.

## Capacidades

- Reconocimiento automatico del habla (ASR) para el idioma nufi, con salida de texto en la ortografia utilizada por el proyecto.
- Transcripcion de audio de hasta 30 segundos por segmento, segun la ventana estandar de Whisper.
- Reconocimiento de alfabeto y ejercicios de deletreo (mejora sustancial en el conjunto de alfabeto).
- Transcripcion de palabras sueltas y frases del corpus historico.
- Integracion con la libreria transformers y el pipeline `automatic-speech-recognition`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, vision, audio mas alla de ASR, ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de grabaciones de campo en linguistica: el modelo permite convertir entrevistas y elicitaciones en nufi a texto para su analisis, aprovechando el ajuste sobre grabaciones de recopiladores.
- Documentacion y preservacion de lengua: util para digitalizar corpus orales de nufi y construir archivos textuales alineados con audio.
- Herramienta de aprendizaje del alfabeto: dado el buen rendimiento en el conjunto de alfabeto (CER del 19,0 %), puede emplearse en ejercicios de deletreo y practicas de lectoescritura.
- Subtitulado de contenido audiovisual en nufi: transcripcion de videos o podcasts para accesibilidad, con revision humana posterior dada la tasa de error.
- Asistencia a traductores e investigadores: generacion de transcripciones preliminares que el linguista corrige, reduciendo el tiempo de trabajo manual.
- Prototipos de asistentes de voz en entornos con recursos limitados: al ser un modelo de 37,76 millones de parametros y 0,5 GB, puede desplegarse en CPU o GPU de gama baja para pruebas de concepto.
- Demo interactiva via el Space del autor, para que hablantes nativos graben y evaluen la calidad de reconocimiento.

## Benchmarks y rendimiento

El autor publica el character error rate (CER) sobre un banco de pruebas compartido de 1.204 clips, comparando el checkpoint de produccion actual (checkpoint-376) con el anterior (checkpoint-10956):

| Conjunto de prueba | Clips | checkpoint-10956 | checkpoint-376 |
|---|---:|---:|---:|
| Alphabet, Bertin and Shck | 208 | 108,6 % | 19,0 % |
| Alphabet, unseen reader | 159 | 162,6 % | 61,8 % |
| New sentences | 41 | 22,4 % | 23,9 % |
| December 2 collector test | 250 | 25,4 % | 27,2 % |
| Legacy single words | 445 | 7,1 % | 7,2 % |
| Legacy phrases | 101 | 20,9 % | 20,3 % |
| All clips | 1.204 | 27,9 % | 21,8 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER sobre Common Voice) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un modelo de 37,76 millones de parametros; puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) es mas que suficiente; tambien A100/H100 para despliegues por lotes.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (pipeline de ASR), integracion con endpoints de Hugging Face; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tchamna/whisper-tiny-nufi | 37,76 M | ventana de audio de 30 s (Whisper) | nufi | no disponible | Hugging Face |
| openai/whisper-tiny | 37,76 M | ventana de audio de 30 s | multilingue (99 idiomas) | MIT (modelo base) | Hugging Face |
| whisper-small | 244 M | ventana de audio de 30 s | multilingue | MIT (modelo base) | Hugging Face |

El modelo se diferencia de los Whisper genericos en su especializacion en nufi, a costa de perder cobertura multilingue. Frente a whisper-small, ofrece menor capacidad pero un ajuste especifico que probablemente supera al modelo generico en esta lengua de bajos recursos, aunque no se dispone de una comparacion directa publicada con whisper-small en nufi.

## Limitaciones y advertencias

- El CER global del 21,8 % sobre el banco de pruebas indica una calidad moderada; en lectores no vistos el CER del alfabeto alcanza el 61,8 %.
- El rendimiento varia segun hablante, calidad de grabacion y ortografia empleada, segun advierte el propio autor.
- Ligero empeoramiento en frases nuevas y en el conjunto de recopiladores de diciembre respecto al checkpoint anterior.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Modelo de nicho con solo 25 descargas y sin likes, lo que limita la validacion comunitaria.
- Al ser un ajuste de Whisper Tiny, hereda las limitaciones del modelo base en audio ruidoso, acentos no vistos y segmentos largos.
- Riesgo de alucinacion en pasajes de audio ambiguo o silencioso, comun en modelos ASR generativos.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla del banco de pruebas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tchamna/whisper-tiny-nufi
- Checkpoint anterior: https://huggingface.co/tchamna/whisper-tiny-nufi-checkpoint-10956
- Space de demostracion ASR en nufi: https://huggingface.co/spaces/tchamna/nufi-asr
- Modelo base: https://huggingface.co/openai/whisper-tiny
