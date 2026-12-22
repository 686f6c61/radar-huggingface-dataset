# Xylolabs/granite-speech-5.0-2b-GGUF

## Resumen

Granite Speech 5.0 2B es un modelo de lenguaje y voz compacto desarrollado por IBM, disenado para reconocimiento automatico del habla (ASR) y traduccion automatica del habla bidireccional (AST) en ingles, frances, aleman, espanol, portugues y japones. El modelo combina un codificador de audio con un modelo de lenguaje de la familia granite-4.0-1b-base, alineados por modalidad, y se entreno con 390.000 horas de audio procedente de corpus publicos y datasets sinteticos.

La ficha que nos ocupa, Xylolabs/granite-speech-5.0-2b-GGUF, es una cuantizacion en formato GGUF del modelo original de IBM, publicada por Xylolabs. Incluye el modelo de lenguaje en seis tamanos de cuantizacion (de Q8_0 a Q3_K_M) y el codificador de audio en Q8_0, lo que reduce el peso del codificador de 1,16 GB a 515 MB. El modelo completo en BF16 tiene 1.837.275.136 parametros y el repositorio ocupa 8,4 GB.

Su relevancia actual radica en que permite desplegar un sistema de transcripcion y traduccion multilingue de calidad cercana a BF16 en hardware de consumo, gracias a las cuantizaciones con imatrix que mantienen las tasas de error a nivel del modelo original hasta IQ4_XS. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje y voz (codificador de audio + LLM granite-4.0-1b-base alineados por modalidad) |
| Parametros totales | 1.837.275.136 (~1,84 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (LLM); Q8_0 (codificador de audio) |
| Idiomas soportados | Ingles, frances, aleman, espanol, portugues, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de voz y texto: un codificador de audio procesa la entrada de voz y se alinea con un checkpoint intermedio de granite-4.0-1b-base, que actua como modelo de lenguaje. El entrenamiento se realizo con 390.000 horas de audio de corpus publicos para ASR y AST, complementados con datasets sinteticos orientados a ASR en japones, ASR con sesgo de palabras clave y traduccion del habla.

Respecto a su predecesor granite-speech-4.1-2b, mantiene el mismo numero de parametros e incorpora mejoras: mayor precision en ASR de formato corto en ingles, mayor robustez frente a ruido, reverberacion y microfonos lejanos, soporte de prompting de identificacion de idioma de entrada para ASR multilingue, mejora en traduccion de habla conversacional y de formato largo, y ampliacion del listado de palabras clave hasta 2000 para ASR y AST con sesgo de palabras clave (keyword-biased ASR/AST). No se dispone de informacion detallada sobre el uso de RLHF o DPO en el entrenamiento.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, frances, aleman, espanol, portugues y japones.
- Traduccion automatica del habla bidireccional (AST): de cualquier idioma soportado a ingles y de ingles a los demas.
- Prompting de identificacion de idioma de entrada para ASR multilingue.
- ASR con sesgo de palabras clave (keyword-biased ASR) con listas de hasta 2000 terminos, tanto para ASR como para AST.
- Transcripcion de habla de formato largo y conversacional.
- Robustez frente a ruido, reverberacion y microfonos lejanos.
- Generacion de texto con puntuacion y mayusculas adecuadas mediante instrucciones.
- Interfaz compatible con endpoints de chat: la entrada de audio se envia como `input_audio` a `/v1/chat/completions`.
- No se documentan capacidades de vision, audio generativo ni tool calling en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas multilingues: el modelo puede procesar audio de formato largo y conversacional en seis idiomas, generando transcripciones con puntuacion y mayusculas correctas mediante una instruccion simple, lo que lo hace adecuado para actas automaticas y resumenes posteriores.
- Traduccion de habla en tiempo real para atencion al cliente: con soporte bidireccional X->En y En->X, puede integrarse en sistemas de atencion que reciben llamadas en espanol, frances o aleman y las traducen al ingles para el agente, o viceversa.
- Sesgo de palabras clave en dominios tecnicos: con listas de hasta 2000 terminos, el modelo mejora la transcripcion de nombres propios, acronimos y terminologia especializada en entornos como medicina, legal o ingenieria.
- Subtitulado y accesibilidad: la transcripcion con puntuacion y la traduccion integrada permiten generar subtitulos y pistas de audio traducidas para contenido audiovisual en los seis idiomas soportados.
- Despliegue en hardware de consumo: las cuantizaciones GGUF, desde 0,95 GB (Q3_K_M) hasta 1,96 GB (Q8_0), permiten ejecutar el modelo en portatiles y equipos sin GPU dedicada mediante llama.cpp, con tasas de error cercanas al modelo BF16 hasta IQ4_XS.
- Procesamiento de audio ruidoso en campo: la robustez frente a reverberacion y microfonos lejanos lo hace util para transcripcion de grabaciones de vigilancia, entrevistas en exteriores o dispositivos de sala.
- Integracion en pipelines de ASR con vLLM o llama-server: al ser compatible con endpoints de chat y con el formato `input_audio`, puede desplegarse como servicio detras de una API compatible con OpenAI.

## Benchmarks y rendimiento

La model card de la cuantizacion de Xylolabs reporta tasas de error de palabra (WER) sobre 60 clips de test de FLEURS en ingles, aleman, frances, espanol y portugues, y tasa de error de caracteres (CER) en japones, usando el codificador de audio Q8_0. El modelo BF16 con codificador BF16 obtiene 7,42% de WER y 6,50% de CER.

| Cuantizacion | Tamano | WER | CER japones | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 1,96 GB | 7,21% | 6,50% | 0,0030 | 97,27% |
| Xylolabs Q6_K | 1,51 GB | 7,23% | 6,74% | 0,0138 | 94,23% |
| Xylolabs Q5_K_M | 1,32 GB | 7,25% | 6,44% | 0,0204 | 93,41% |
| Xylolabs Q4_K_M | 1,14 GB | 7,19% | 6,47% | 0,0558 | 88,86% |
| Xylolabs IQ4_XS | 1,05 GB | 7,34% | 6,47% | 0,0751 | 87,14% |
| Xylolabs Q3_K_M | 0,95 GB | 7,53% | 6,88% | 0,2621 | 76,87% |

Las metricas KL y top-1 comparan el modelo de texto cuantizado con BF16 sobre WikiText-2, chat y texto reservado. Hasta IQ4_XS las tasas de error se mantienen al nivel del BF16 en esta prueba; Q3_K_M transcribe ligeramente peor.

El modelo original de IBM reporta evaluaciones en el Open ASR leaderboard (resultados oficiales a 21 de octubre de 2026), el FFASR leaderboard (18 de octubre de 2026), CommonVoice para ASR multilingue, CoVoST (X->En) y FLEURS (En->X) para traduccion del habla, y F1 de palabras clave en ASR con y sin sesgo de palabras clave. Los valores numericos concretos de estas graficas no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,95 GB (Q3_K_M) y 1,96 GB (Q8_0) para el modelo de lenguaje, mas 515 MB del codificador de audio en Q8_0. El total en Q4_K_M ronda 1,65 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre, como GTX 1650, RTX 3050, RTX 4060 o superiores; en servidores, A100, H100 o L40S para despliegues concurrentes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 3 GB o mas de VRAM, y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama-server (comando `llama-server -hf Xylolabs/granite-speech-5.0-2b-GGUF:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF y entrada `input_audio`; el modelo original admite vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Xylolabs/granite-speech-5.0-2b-GGUF | ~1,84 B | No disponible | en, fr, de, es, pt, ja | Apache-2.0 | GGUF | Cuantizacion del modelo de IBM; 6 tamanos de LLM |
| ibm-granite/granite-speech-5.0-2b | ~1,84 B | No disponible | en, fr, de, es, pt, ja | Apache-2.0 | Safetensors (BF16) | Modelo original; referencia de calidad |
| ibm-granite/granite-speech-4.1-2b | ~1,84 B | No disponible | No disponible | Apache-2.0 | Safetensors | Predecesor; menor precision y sin algunas capacidades |
| Otros modelos ASR dedicados | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos concretos en la informacion proporcionada |

La comparativa con modelos de otras familias (por ejemplo, Whisper o sistemas ASR dedicados) no puede elaborarse con datos concretos porque la informacion proporcionada no incluye sus especificaciones; la model card original menciona comparaciones frente a otros modelos de voz y sistemas ASR/AST dedicados en las graficas de evaluacion, pero sin valores numericos detallados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con corpus publicos, es probable que herede sesgos de esos datos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de traduccion y transcripcion de audio ruidoso puede producir texto plausible pero incorrecto.
- Limitaciones de contexto: la longitud de contexto no esta documentada; el rendimiento en audio de muy larga duracion no se detalla.
- Limitaciones de idioma: solo se soportan seis idiomas (en, fr, de, es, pt, ja); el resto no estan cubiertos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y el archivo NOTICE del repositorio.
- Caveats para produccion: las evaluaciones de la cuantizacion se basan en solo 60 clips por idioma, por lo que diferencias de unas decimas de punto estan dentro del margen de resolucion de la prueba; Q3_K_M degrada ligeramente la transcripcion y su Mean KL (0,2621) y top-1 (76,87%) son notablemente peores que en cuantizaciones mayores.
- El repositorio tiene muy pocas descargas (10) y ningun like en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su uso en produccion.
- El uso requiere un runtime que soporte entrada de audio como `input_audio` en `/v1/chat/completions`; no todos los clientes compatibles con OpenAI lo implementan.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/granite-speech-5.0-2b-GGUF
- Modelo base original: https://huggingface.co/ibm-granite/granite-speech-5.0-2b
- Modelo de lenguaje base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Predecesor: https://huggingface.co/ibm-granite/granite-speech-4.1-2b
- Open ASR leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- FFASR leaderboard: https://huggingface.co/spaces/treble-technologies/ffasr
- Archivos de benchmarks del repositorio: https://huggingface.co/Xylolabs/granite-speech-5.0-2b-GGUF/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/granite-speech-5.0-2b-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
