# valendra/duende-expressive-1.7b-experimental

## Resumen

Duende Expressive 1.7B Experimental es un ajuste fino (fine-tune) del modelo oficial Qwen3-TTS 1.7B CustomVoice, desarrollado por el usuario valendra. Se trata de un modelo de texto a voz (text-to-speech) que anade control de estilo expresivo mediante etiquetas en linea insertadas en el propio texto: `[happy]…[/happy]`, `[sad]…[/sad]`, `[angry]…[/angry]`, `[calm]…[/calm]`, `[excited]…[/excited]` y `[whisper]…[/whisper]`. El texto sin marcar se mantiene neutro. El modelo resuelve el problema de dirigir la emocion de un pasaje concreto dentro de una locucion larga sin recurrir a prompts de instruccion externos.

El modelo conserva los nueve presets de voz originales de Qwen3-TTS y anade dos voces nuevas: Dave (`dave`) orientada a castellano de Espana y Chujus (`chujus`) para espanol. Con 1.916.676.352 parametros, un repositorio de 8,4 GB y licencia Apache 2.0, es relevante porque demuestra un flujo de personalizacion de TTS expresivo sobre una base abierta, con soporte para diez idiomas (zh, en, ja, ko, de, fr, ru, pt, es, it) y publicacion de ejemplos comparativos auditivos frente al modelo original.

La ficha corresponde a una version marcada explicitamente como provisional por el autor, con fecha de creacion en diciembre de 2026 y muy pocas descargas (63) y likes (1) en el momento de la consulta, lo que indica un modelo experimental de nicho mas que una solucion consolidada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_tts (modelo de texto a voz de Qwen3-TTS, 12 Hz); detalles internos de capas no disponibles |
| Parametros totales | 1.916.676.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | qwen-tts |
| Pipeline | text-to-speech |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice |
| Dataset de ajuste | valendra/duende-expressive-audio |
| Tamano del repositorio | 8,4 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3-TTS 1.7B CustomVoice, un sistema de sintesis de voz de la familia Qwen3-TTS con representacion de audio a 12 Hz. La innovacion principal no reside en la arquitectura de red, que se hereda del modelo base, sino en el mecanismo de control de estilo: el texto se anota con etiquetas en linea que delimitan pasajes y solicitan una emocion concreta, y el modelo debe cambiar de estilo al inicio del pasaje marcado y volver a neutro al cerrarlo. El autor describe este comportamiento como "hablar una locucion completa en una sola llamada CustomVoice".

El ajuste se realizo sobre el dataset valendra/duende-expressive-audio. La model card no detalla el numero de tokens, la composicion del corpus ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. Si se documenta el proceso de evaluacion: los clips comparativos usan texto reservado (held-out), se renderizaron en la misma GPU H100, comparten semilla salvo en la repeticion etiquetada como "Happy", y se publican un manifiesto de ejemplos con prompts, ajustes, IDs de origen y hashes WAV, ademas de comprobaciones automaticas de transcripcion lexica.

## Capacidades

- Sintesis de voz multilingue en diez idiomas: chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.
- Control de estilo expresivo por pasaje mediante etiquetas en linea: feliz, triste, enfadado, calmado, emocionado y susurro.
- Retorno a estilo neutro en el texto no marcado, lo que permite alternar emocion y neutralidad dentro de una misma locucion.
- Presets de voz: los nueve altavoces originales de Qwen3-TTS (aiden, ryan, serena, eric, entre otros) mas las voces nuevas `dave` (castellano de Espana) y `chujus` (espanol).
- Generacion de audio a partir de texto plano sin instruccion, manteniendo el estilo neutro.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio de entrada; el modelo es exclusivamente texto a voz.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Locucion de audiolibros con emocion variable: el modelo permite marcar pasajes concretos con `[sad]` o `[excited]` y mantener el resto en neutro, de modo que un narrador puede alternar tono dentro de un mismo capitulo sin regenerar la locucion completa.
- Doblaje y localizacion de contenido: con soporte para diez idiomas y una voz especifica de castellano (`dave`), se puede generar una pista de voz para un mismo guion en varios idiomas manteniendo el control expresivo por segmento.
- Asistentes de voz y atencion al cliente: el control de estilo por pasaje permite que una respuesta automatizada suene calmada en un mensaje de soporte y entusiasta en una confirmacion, usando el mismo preset de voz.
- Produccion de anuncios y promociones: las etiquetas `[excited]` y `[happy]` permiten destacar el mensaje clave de un anuncio mientras el resto del texto se mantiene neutro, reduciendo el trabajo manual de edicion de audio.
- Contenido educativo y narracion de materiales: el estilo `[calm]` resulta adecuado para explicaciones largas, y `[whisper]` para secciones que requieran un tono intimo o de enfasis.
- Prototipado de interfaces de voz: al ser un fine-tune con licencia Apache 2.0 y pesos en safetensors, se puede integrar en pruebas de concepto de asistentes conversacionales y evaluar la expresividad antes de invertir en un modelo propietario.
- Generacion de material de accesibilidad: locucion de articulos o documentos con cambios de enfasis marcados por etiquetas, para lectores de pantalla o podcasts derivados de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MOS, WER, similitud de hablante u otros) en la informacion disponible. La model card incluye comparaciones auditivas cualitativas entre el modelo original y Duende para pasajes neutros, felices, tristes, enfadados y calmados en varios idiomas, con duraciones entre 9,3 y 12,2 segundos por clip, pero no proporciona metricas objetivas agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 1,9 mil millones de parametros en precision de 16 bits requiere aproximadamente 3,8 GB solo para los pesos, a lo que hay que sumar el coste del decodificador de audio y del estado de inferencia.
- GPU recomendadas: la model card indica que los clips comparativos se renderizaron en una H100, lo que sugiere que el autor uso hardware de centro de datos para la evaluacion.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el tamano de pesos sugiere que podria caber en tarjetas con 8 GB o mas, pero no hay datos publicados de pruebas en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: la libreria declarada es qwen-tts; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no a TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Control expresivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duende Expressive 1.7B Experimental | 1,92 B | 10 | Etiquetas en linea por pasaje | Apache 2.0 | Hugging Face |
| Qwen3-TTS 12Hz 1.7B CustomVoice (base) | 1,7 B (nominal) | 10 | Instruccion externa (`instruct`) | no disponible en la informacion | Hugging Face |
| Otros modelos TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base es la mas relevante: Duende anade control por etiquetas en linea y dos voces nuevas, mientras que el original emplea un prompt de instruccion que apunta al pasaje en negrita. No se dispone de datos de benchmarks que permitan comparar calidad objetiva entre ambos.

## Limitaciones y advertencias

- Version provisional: el propio autor etiqueta el modelo como experimental y provisional, sin garantias de estabilidad ni de calidad uniforme entre idiomas y estilos.
- Madurez limitada: 63 descargas y 1 like en el momento de la consulta indican poca validacion por parte de la comunidad.
- Riesgo de prosodia incorrecta: la alternancia entre estilo marcado y neutro puede fallar en pasajes largos o con etiquetas anidadas; la model card deja la comprobacion de acento, estilo y retorno a neutro "para escucha", sin metrica automatica.
- Alucinacion y errores lexicos: las comprobaciones automaticas de transcripcion publicadas muestran discrepancias entre reconocedores y guion, lo que senala riesgo de errores de pronunciacion o de omision de texto.
- Sesgos: no se documentan sesgos de genero, acento o edad en las voces presets; el modelo hereda los sesgos del corpus de ajuste valendra/duende-expressive-audio, cuya composicion no se detalla.
- Cobertura idiomatica desigual: aunque se declaran diez idiomas, el ajuste esta orientado a castellano de Espana y espanol; el rendimiento en zh, ja, ko, ru o pt tras el fine-tune no esta evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-TTS puede tener condiciones adicionales que no se detallan en la informacion disponible; conviene verificar la licencia del modelo base antes de desplegar en produccion.
- Sin soporte documentado de cuantizacion ni de motores de inferencia estandar, lo que limita las opciones de despliegue optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/valendra/duende-expressive-1.7b-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice/tree/0c0e3051f131929182e2c023b9537f8b1c68adfe
- Dataset de ajuste: https://huggingface.co/datasets/valendra/duende-expressive-audio
- Manifiesto de ejemplos: https://huggingface.co/valendra/duende-expressive-1.7b-experimental/blob/main/examples/manifest.json
- Comprobaciones lexicas automaticas: https://huggingface.co/valendra/duende-expressive-1.7b-experimental/blob/main/examples/lexical-checks.json
- Ejemplos comparativos (WAV): https://huggingface.co/valendra/duende-expressive-1.7b-experimental/tree/main/examples/comparison
