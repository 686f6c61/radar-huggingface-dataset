# tabluka90/georgian-whisper-medium-MEI

## Resumen

Georgian Whisper Medium MEI es un modelo de reconocimiento automatico del habla (ASR) especializado en georgiano, desarrollado por el usuario tabluka90 y publicado en Hugging Face. Se trata de un ajuste fino del modelo base `openai/whisper-medium` de OpenAI, con 763.857.920 parametros, orientado a la transcripcion de voz en georgiano y a la produccion de texto en escritura mkhedruli (მხედრული). El nombre MEI responde a "Mkhedruli Engine for Intelligent Transcription".

El modelo aborda un problema concreto: el rendimiento deficiente de Whisper en georgiano sin ajuste. Segun la model card, el modelo base sin modificar alcanza un 100% de WER en audio externo de narracion literaria, mientras que MEI lo reduce al 27,96% en ese mismo conjunto fuera de dominio, y al 3,85% de WER en validacion interna. Es relevante para desarrolladores que necesiten ASR en georgiano con licencia permisiva (Apache 2.0) y despliegue sencillo mediante transformers.

La arquitectura es la de Whisper Medium: encoder-decoder transformer con aproximadamente 769M parametros. El entrenamiento se realizo en dos etapas sobre Mozilla Common Voice en georgiano, con aumentacion de canal sintetica para mejorar la robustez acustica. El repositorio incluye pesos, processor y una aplicacion Python con interfaz Gradio y CLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Medium (encoder-decoder transformer) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper: 30 segundos por segmento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | georgiano (ka) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper Medium de OpenAI, un transformer encoder-decoder disenado para ASR multilingue, con aproximadamente 769M parametros. La entrada de audio se procesa a 16.000 Hz mono mediante Librosa/SoundFile, y la generacion se fuerza al idioma georgiano (`language="ka"`) con tarea de transcripcion (`task="transcribe"`), produciendo salida en escritura mkhedruli.

El entrenamiento se realizo en dos etapas con ajuste fino continuado. La etapa 1 (adaptacion de dominio) partio de `openai/whisper-medium` y entreno sobre el subconjunto georgiano de Mozilla Common Voice v.22.0 (116.586 clips de 2.316 hablantes) durante 20.000 pasos. La etapa 2 (aumentacion de canal y escala) continuo el entrenamiento otros 20.000 pasos (40.000 acumulados) sobre Common Voice Scripted Speech 26.0 en georgiano (334.062 clips de 3.146 hablantes), aplicando previamente una pipeline de aumentacion de canal en cuatro vias: radio simulada (filtro Butterworth de 4.o orden, 400-4.500 Hz, con ruido blanco gaussiano a ~32 dB SNR), telefono simulado (filtro Butterworth de 5.o orden, 300-3.400 Hz, con recorte hiperbolico suave), ruido de fondo (ruido blanco gaussiano a 12-25 dB SNR) y audio limpio sin modificar (~25% de la distribucion). El entrenamiento se ejecuto en 2x NVIDIA A100 de 40 GB mediante el servidor HPC MICM, con PyTorch y Hugging Face Transformers.

## Capacidades

- Reconocimiento automatico del habla en georgiano con salida en escritura mkhedruli.
- Transcripcion de audio de fichero y de grabacion de microfono en vivo (la aplicacion adjunta incluye CLI e interfaz Gradio).
- Robustez ante condiciones de canal degradado: radio simulada, telefonia y ruido de fondo, gracias a la aumentacion de entrenamiento.
- Procesamiento de audio a 16.000 Hz mono con ventanas estandar de Whisper.
- Integracion directa con `transformers` mediante `pipeline` o `WhisperForConditionalGeneration` + `WhisperProcessor`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No dispone de tool calling, capacidades de agente, vision ni audio multimodal mas alla de la transcripcion.

## Casos de uso

- Transcripcion de archivos de audio en georgiano: el modelo convierte grabaciones a texto mkhedruli con un WER del 3,85% en voz leida limpia, adecuado para digitalizar material ya producido.
- Subtitulado de contenido audiovisual georgiano: con ventanas de 30 segundos por segmento de Whisper, se puede segmentar video y transcribir por bloques para generar subtitulos.
- Atencion al cliente en georgiano: la aumentacion con canal telefonico (filtro 300-3.400 Hz y recorte tipo microfono de carbono) lo hace apropiado para audio de call center, aunque la model card advierte de degradacion en dialogos conversacionales y solapamiento de hablantes.
- Dictado y toma de notas por microfono: la aplicacion incluida soporta grabacion en vivo, util para herramientas de productividad en georgiano.
- Investigacion linguistica y corpus: permite generar transcripciones de corpus orales georgianos para analisis, con la cautela de revisar manualmente la salida en dominios fuera de entrenamiento.
- Prototipado rapido de ASR: al estar disponible via `transformers` y con licencia Apache 2.0, sirve para validar pipelines de voz en georgiano antes de invertir en modelos propietarios.
- Transcripcion de narracion literaria y audiolibros: es el escenario fuera de dominio evaluado (27,96% WER), por lo que puede usarse como primera pasada con revision humana posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card.

Validacion interna retenida (n = 5.830 clips):

| Checkpoint | Pasos de ajuste | WER (%) | CER (%) | Solapamiento de tokens (%) |
|---|---|---|---|---|
| Etapa 1 (CV 22.0) | 20.000 | 8,92 | 1,41 | 91,53 |
| MEI (etapa 2, CV 26.0 + aumentacion) | 40.000 | 3,85 | 0,64 | 96,32 |

Generalizacion fuera de dominio (audio externo no visto, narracion literaria, 372 palabras de referencia):

| Checkpoint | WER (%) | CER (%) | Solapamiento de tokens (%) | Sustituciones | Eliminaciones | Inserciones |
|---|---|---|---|---|---|---|
| Whisper Medium base sin modificar | 100,00 | 84,29 | no disponible | 261 | 111 | 0 |
| Etapa 1 | 31,72 | 8,33 | 72,85 | 90 | 14 | 14 |
| MEI (etapa 2) | 27,96 | 6,09 | 75,44 | 81 | 15 | 8 |

Respecto a la etapa 1, MEI logra una reduccion relativa del 56,8% en WER y del 54,6% en CER sobre voz retenida.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,5-2 GB para los pesos (763,8M parametros) mas el overhead de activaciones y buffers de audio; en fp32, aproximadamente 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 ofrecen holgura y buen throughput. El autor entreno en 2x A100 de 40 GB, pero la inferencia es mucho mas ligera.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: `transformers` (pipeline o clases nativas), servidor Gradio incluido en el repositorio, y potencialmente vLLM o TGI si se convierte al formato soportado (no confirmado en la informacion disponible). No se menciona soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER georgiano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Georgian Whisper Medium MEI | 763,8M | ventana Whisper de 30 s por segmento | 3,85% (validacion), 27,96% (fuera de dominio) | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769M | ventana Whisper de 30 s por segmento | 100,00% en el mismo audio externo segun la model card | MIT (modelo base de OpenAI) | Hugging Face |
| Georgian Whisper Small (variantes de la comunidad) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otras alternativas georgianas en la informacion proporcionada.

## Limitaciones y advertencias

- Brecha de dominio: existe una diferencia notable entre voz leida limpia (3,85% WER) y narracion larga fuera de dominio (27,96% WER); el rendimiento puede degradarse en dialogo conversacional, conversaciones con solapamiento de hablantes y dialectos regionales marcados.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir texto no presente en el audio, especialmente en segmentos ruidosos o silenciosos.
- Cobertura limitada a un unico idioma (georgiano); no es un modelo multilingue.
- Entrenado sobre Mozilla Common Voice, por lo que puede heredar sesgos de composicion de hablantes y acentos del corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de OpenAI tiene sus propios terminos que conviene revisar.
- No se documentan cuantizaciones ni formatos alternativos de pesos; el despliegue esta orientado a `transformers`.
- El repositorio tiene un volumen de descargas bajo (163) y un solo like, lo que sugiere validacion externa escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tabluka90/georgian-whisper-medium-MEI
- Modelo base: https://huggingface.co/openai/whisper-medium
- Mozilla Common Voice: https://commonvoice.mozilla.org/
