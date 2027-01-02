# Saystroke/whisper-large-v3-gguf

## Resumen
Whisper Large v3 GGUF es una redistribución en formato GGUF del modelo de reconocimiento automático del habla openai/whisper-large-v3, publicada por Saystroke para su uso con el motor transcribe.cpp. El modelo original esta desarrollado por OpenAI y contiene 1.543.516.688 parametros (aproximadamente 1,5B), una arquitectura encoder-decoder transformer disenada para transcripcion de voz, deteccion automatica de idioma, generacion de timestamps y traduccion de audio a texto en ingles.

La relevancia de esta publicacion concreta radica en la cuantizacion Q8_0 (1,67 GB en disco) para inferencia local en CPU o GPU sin necesidad de dependencias de Python pesadas, y en su soporte declarado para 100 codigos de idioma, entre ellos el castellano. Es una opcion practica para integrar transcripcion multilingue en aplicaciones de escritorio como Saystroke o en pipelines locales donde interesa minimizar el consumo de memoria frente a los pesos originales en punto flotante.

No se trata de un entrenamiento nuevo ni de un ajuste fino: la model card indica que es la conversion GGUF de handy-computer del modelo base de OpenAI, redistribuida sin cambios y bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 1.543.516.688 (aproximadamente 1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos en Whisper; longitud en tokens no especificada en la informacion) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado en este repositorio) |
| Idiomas soportados | 100 codigos de idioma, incluidos es, en, fr, de, it, pt, ca, eu, gl y zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero whisper-large-v3-Q8_0.gguf, 1,67 GB) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Whisper Large v3 de OpenAI, un transformer encoder-decoder orientado a audio. En el repositorio no se detallan datos sobre el corpus de entrenamiento, el numero de tokens, composicion del dataset ni si se aplicaron etapas de RLHF o DPO; toda esa informacion corresponde al modelo base openai/whisper-large-v3.

La unica transformacion documentada es la cuantizacion a GGUF con tipo Q8_0, realizada por handy-computer y redistribuida sin cambios por Saystroke. El runtime previsto es transcribe.cpp, segun las etiquetas y la propia model card, lo que permite ejecucion local del decodificador con las funcionalidades de deteccion automatica de idioma, traduccion y timestamps del modelo original.

## Capacidades
- Transcripcion automatica de voz (automatic-speech-recognition) sobre audio de hasta 30 segundos por ventana.
- Deteccion automatica de idioma entre 100 codigos.
- Generacion de timestamps para alinear segmentos de transcripcion.
- Traduccion de audio a texto en ingles.
- Cobertura multilingue amplia, con castellano, catalan, euskera y gallego entre los codigos declarados.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni agentes.

## Casos de uso
- Transcripcion local de reuniones: integracion del GGUF Q8_0 en una aplicacion de escritorio mediante transcribe.cpp para convertir grabaciones en castellano o ingles sin enviar audio a servicios externos.
- Subtitulado de contenido audiovisual: uso de los timestamps y la deteccion automatica de idioma para generar subtitulos en varios idiomas a partir de una misma pista de audio.
- Actas y notas de voz en aplicaciones de productividad: canalizacion de audios cortos (hasta 30 segundos por segmento) hacia un pipeline local que genere texto y permita edicion posterior.
- Traduccion de audio a ingles: empleo del modo de traduccion de Whisper para disponer de transcripciones en ingles de grabaciones en otros idiomas soportados.
- Investigacion en reconocimiento de habla: evaluacion de cuantizacion Q8_0 frente a los pesos originales de Whisper Large v3 en conjuntos como LibriSpeech test-clean (WER de referencia 1,82%).
- Prototipos en entornos con recursos limitados: despliegue en equipos sin GPU con 1,67 GB en disco y memoria adicional para buffers de audio, lo que facilita pruebas de ASR sin infraestructura en la nube.
- Accesibilidad: transcripcion de audio a texto en tiempo casi real para personas con discapacidad auditiva en aplicaciones de escritorio de codigo abierto.

## Benchmarks y rendimiento

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,82% |

Los datos proceden de mediciones upstream citadas por el autor (handy-computer) para esta cuantizacion; Saystroke indica que no ha reproducido independientemente esos resultados. No se han publicado en la informacion disponible benchmarks adicionales como MMLU, HumanEval, GSM8K ni comparativas con otros modelos ASR.

## Requisitos de hardware
- VRAM estimada: el fichero Q8_0 ocupa 1,67 GB en disco; se requiere memoria adicional para el motor de inferencia y los buffers de audio, no cuantificada en la informacion.
- GPU recomendadas: no especificadas por el autor; al tratarse de un modelo de 1,5B cuantizado a Q8_0, es viable en GPUs consumer con al menos 4 GB de VRAM, aunque esta afirmacion no procede de datos publicados en el repositorio.
- Cabe en GPU consumer: si, segun el tamano del fichero, aunque el autor no publica requisitos minimos verificados.
- Opciones de despliegue: runtime transcribe.cpp (declarado); vLLM, llama.cpp, Ollama y TGI no aparecen como soportados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/whisper-large-v3-gguf | 1,5B | GGUF Q8_0 | 30 s por ventana | Apache-2.0 | Repositorio HF listado |
| handy-computer/whisper-large-v3-gguf | 1,5B | GGUF | 30 s por ventana | Apache-2.0 | Origen de la conversion |
| openai/whisper-large-v3 | 1,5B | Pesos originales | 30 s por ventana | Apache-2.0 | Repositorio oficial |

Las tres entradas comparten arquitectura y parametros; las diferencias se limitan al formato de pesos y al empaquetado. No se dispone de datos comparativos de rendimiento frente a otros modelos ASR como Wav2Vec2 o MMS en la informacion proporcionada.

## Limitaciones y advertencias
- La model card no documenta sesgos especificos; al ser un derivado sin cambios de Whisper Large v3, hereda los sesgos del modelo base.
- Riesgo de alucinacion en audio con ruido, silencios prolongados o idiomas con pocos datos, propio de los modelos ASR de esta familia.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion previa.
- Aunque se declaran 100 codigos de idioma, la calidad varia por idioma y no se publican WER por idioma en este repositorio.
- La licencia Apache-2.0 del modelo es independiente de la licencia MIT de la aplicacion Saystroke; cualquier uso comercial debe respetar la licencia del modelo base.
- El fichero Q8_0 es la unica cuantizacion disponible en este repositorio; no se ofrecen variantes Q4, Q5 o F16.
- La SHA-256 del fichero es 2fa1a5f179f8a511a53e2108db270aa4af3ce08cd976af4180e2854666bb4ba3, dato util para verificar la integridad de la descarga.
- No se han documentado pruebas de latencia, throughput ni compatibilidad con aceleradores distintos de transcribe.cpp.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Saystroke/whisper-large-v3-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/whisper-large-v3-gguf/resolve/main/whisper-large-v3-Q8_0.gguf?download=true
- Licencia del repositorio: https://huggingface.co/Saystroke/whisper-large-v3-gguf/blob/main/LICENSE
- Aviso de creditos: https://huggingface.co/Saystroke/whisper-large-v3-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Conversion GGUF de origen: https://huggingface.co/handy-computer/whisper-large-v3-gguf/blob/e3e29bee6389c7da4a141406f07bb80ddac5337c/README.md
- Catalogo de modelos de Saystroke: https://huggingface.co/Saystroke/speech-models
