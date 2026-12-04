# yzk9/whisper-ja-760M-ggml

## Resumen

whisper-ja-760M-ggml es una conversión al formato GGML para whisper.cpp del modelo de reconocimiento automático de habla efwkjn/whisper-ja-760M, un Whisper afinado para transcripción de audio en japonés. Lo publica el usuario yzk9 como artefacto listo para su uso en la aplicación Android Yogurt, que emplea estos pesos para generar subtítulos en japonés de forma totalmente offline durante la reproducción de vídeo.

El modelo hereda la arquitectura encoder-decoder transformer de OpenAI Whisper en su variante de tamano medio (unos 760 millones de parámetros), pero no se distribuye en safetensors ni en formato original de Hugging Face, sino como un único binario GGML cuantizado en Q4_0 de 452,4 MiB. Esto reduce el peso del repositorio a unos 0,5 GB y hace viable la inferencia en dispositivos móviles sin conexión.

Su relevancia es acotada pero concreta: cubre el nicho de la subtitulación japonesa en Android con un modelo especializado, cuantizado y verificado por hash SHA-256, bajo licencia Apache-2.0. No es un modelo de propósito general ni compite con los Whisper grandes en tareas multilingües; su valor está en el emparejamiento entre un fine-tune japonés y un runtime ligero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper), convertido a GGML |
| Parámetros totales | 760M (según el nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la información) |
| Tipos de cuantización | Q4_0 (único binario publicado) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 (modelo base); pesos derivados de OpenAI Whisper bajo MIT |
| Formato de pesos | GGML (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un encoder que procesa espectrogramas log-Mel del audio y un decoder autorregresivo que genera tokens de texto, con atención multi-cabeza estándar. El modelo original efwkjn/whisper-ja-760M es un fine-tune de un Whisper de tamano medio orientado exclusivamente al japonés. No se dispone en la información proporcionada de detalles sobre el dataset de afinado, el número de tokens de audio utilizados ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta ficha no está en el entrenamiento sino en la conversión: el autor restauró las posiciones del vocabulario a partir del mapping.txt del modelo original y, en tiempo de decodificación, Yogurt enmascara los tokens recortados del vocabulario. La cuantización Q4_0 reduce los pesos a 4 bits por parámetro, lo que permite ejecutar el modelo en Android mediante whisper.cpp. Se incluye un listado SHA-256 para verificar la integridad del binario descargado.

## Capacidades

- Reconocimiento automático de habla (ASR) en japonés, con salida de transcripción en texto.
- Generación de subtítulos sincronizados en la app Yogurt durante la reproducción de audio o vídeo.
- Funcionamiento totalmente offline una vez descargado el binario.
- Ejecución en dispositivos Android mediante el runtime whisper.cpp.
- Verificación de integridad del modelo por tamano de archivo y hash SHA-256.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Subtitulación offline de vídeo en Android: Yogurt carga el binario GGML y transcribe el audio japonés en tiempo de reproducción, sin enviar datos a la nube; el tamano de 452 MiB y la cuantización Q4_0 lo hacen viable en almacenamiento móvil.
- Transcripción de reuniones o clases en japonés: el modelo puede procesar grabaciones de audio en local para generar actas o apuntes, manteniendo la privacidad del contenido.
- Accesibilidad para contenido en japonés: generación de subtítulos para personas con discapacidad auditiva en bibliotecas de vídeo personales.
- Archivado y búsqueda de audio: transcripción por lotes de grabaciones japonesas para indexar y permitir búsqueda textual sobre el contenido hablado.
- Investigación en ASR japonés de bajo recurso: sirve como referencia cuantizada para comparar el rendimiento de un fine-tune japonés frente a Whisper original en entornos con recursos limitados.
- Integración en apps de terceros basadas en whisper.cpp: cualquier aplicación Android que use la librería puede cargar este binario para ASR japonés sin reentrenar ni convertir pesos.
- Prototipado rápido en escritorio: whisper.cpp también corre en Linux, macOS y Windows, por lo que el mismo binario sirve para pruebas de transcripción japonesa antes de desplegar en móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario Q4_0 ocupa 452,4 MiB; whisper.cpp requiere memoria adicional para el grafo de computación y el buffer de audio, aunque no se especifica una cifra exacta en la información.
- GPU recomendadas: no disponible; el modelo está pensado para CPU en Android, aunque whisper.cpp admite aceleración por GPU en otras plataformas.
- Cabe en GPU de consumo: sí, por tamano (452 MiB de pesos), en cualquier GPU con al menos 1-2 GB de memoria libre; no se documentan requisitos específicos.
- Opciones de despliegue: whisper.cpp (runtime principal), app Yogurt en Android; no se mencionan vLLM, TGI, llama.cpp ni Ollama, que no soportan este formato de forma nativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-ja-760M-ggml | 760M | no disponible | ja | Apache-2.0 / MIT | GGML Q4_0 |
| efwkjn/whisper-ja-760M (original) | 760M | no disponible | ja | Apache-2.0 | safetensors (Hugging Face) |
| yzk9/whisper-ja-51M-ggml | 51M | no disponible | ja | no disponible en la información | GGML |
| OpenAI Whisper medium | 769M | 30 s de audio | multilingüe | MIT | safetensors, GGML, etc. |

La comparación directa con Whisper medium es la más informativa: mismo orden de parámetros, pero el fine-tune japonés debería superar al modelo multilingüe en japonés, aunque no hay datos de benchmarks que lo confirmen. La variante de 51M del mismo autor es una alternativa mucho más ligera para dispositivos con menos recursos, a costa de precisión.

## Limitaciones y advertencias

- Solo soporta japonés; no es adecuado para otros idiomas ni para traducción.
- Al ser una cuantización Q4_0, puede presentar una ligera pérdida de precisión frente al modelo original en safetensors.
- No se han publicado métricas de calidad (WER, CER) en la información disponible, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente con audio ruidoso, silencios largos o música.
- El vocabulario está recortado respecto al original y los tokens eliminados se enmascaran en decodificación; esto puede afectar a la salida en casos límite.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero los pesos derivados de OpenAI Whisper están sujetos también a la licencia MIT original; conviene revisar ambas.
- Depende del runtime whisper.cpp y, en la práctica, de la app Yogurt para el caso de uso documentado; no hay garantías de compatibilidad con otras herramientas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yzk9/whisper-ja-760M-ggml
- Modelo base original: https://huggingface.co/efwkjn/whisper-ja-760M
- Revisión concreta del modelo base citada: https://huggingface.co/efwkjn/whisper-ja-760M/tree/c20dcc99c561d20f2fa20986bb82f3fbc1dde16c
- Descarga directa del binario Q4_0: https://huggingface.co/yzk9/whisper-ja-760M-ggml/resolve/main/whisper-ja-760M-q4_0.bin
- Listado de checksums SHA-256: https://huggingface.co/yzk9/whisper-ja-760M-ggml/blob/main/SHA256SUMS
- Otro modelo del mismo autor (51M): https://huggingface.co/yzk9/whisper-ja-51M-ggml
- Otro modelo del mismo autor (large-v2 translate zh): https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- OpenAI Whisper: https://github.com/openai/whisper
