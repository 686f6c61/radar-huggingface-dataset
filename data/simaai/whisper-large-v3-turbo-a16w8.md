# simaai/whisper-large-v3-turbo-a16w8

## Resumen

Whisper Large v3 Turbo A16W8 es una versión precompilada y cuantizada del modelo de reconocimiento automático del habla (ASR) Whisper Large v3 Turbo de OpenAI, publicada por el equipo de SiMa.ai para su ejecución en la plataforma de hardware Modalix. El modelo conserva la arquitectura encoder-decoder Transformer original de Whisper, con un encoder de 32 capas y un decoder podado de 4 capas, lo que reduce el coste de generación manteniendo la calidad del encoder de la familia Large v3. Cuenta con 809 millones de parámetros y soporta 100 idiomas para transcripción y traducción de voz a inglés.

La relevancia de esta ficha está en que no se trata de un checkpoint estándar de Transformers, sino de un paquete de artefactos compilados (`elf_files/` y `devkit/`) que consume el runtime Neat de SiMa.ai sobre el acelerador Modalix. La cuantización aplicada es A16W8: activaciones de 16 bits y pesos de 8 bits, una combinación orientada a maximizar el rendimiento por vatio en hardware de borde en lugar de en GPUs de centro de datos.

El modelo está pensado para despliegues de ASR en dispositivos embebidos, con una ventana de audio máxima de 30 segundos y 448 posiciones de decoder. Su licencia MIT y su base en Whisper Large v3 Turbo lo hacen atractivo para integraciones comerciales en productos de borde, aunque su uso queda condicionado a disponer de hardware Modalix y del runtime Neat en versión 0.6.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder Transformer |
| Parametros totales | 809 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos; 448 posiciones de decoder; 128 bins mel |
| Tipos de cuantizacion | A16W8 (activaciones de 16 bits, pesos de 8 bits) |
| Idiomas soportados | 100 idiomas (transcripcion) y traduccion de voz a ingles |
| Licencia | MIT |
| Formato de pesos | artefactos compilados para Modalix (`elf_files/`, `devkit/`); no es un checkpoint estandar de Transformers |
| Capas del encoder | 32 |
| Capas del decoder | 4 (podado respecto a Large v3) |
| Plataforma objetivo | SiMa.ai Modalix |
| Runtime compatible | Neat/LLiMa v0.6.1 (existe tag v0.5.0 para LLiMa v0.5.0) |
| Modelo base | openai/whisper-large-v3-turbo |
| Tamano del repositorio | 6.9 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Large v3 Turbo: un Transformer encoder-decoder con preprocesado de audio en 128 bins mel. El encoder mantiene las 32 capas de Whisper Large v3, mientras que el decoder se poda a 4 capas para acelerar la generacion autoregresiva. Esta asimetria es la innovacion central de la variante Turbo: se preserva la capacidad de representacion acustica del encoder y se reduce drasticamente el coste computacional del decoder, que es el cuello de botella en inferencia secuencial.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni sobre si hubo etapas de RLHF o DPO, ya que esta publicacion es una cuantizacion del modelo original de OpenAI y no un reentrenamiento. La innovacion tecnica propia de esta ficha es el pipeline de compilacion y cuantizacion A16W8 para el acelerador Modalix, que incluye scripts de compilacion (`compile.sh` y `gen_models--openai--whisper.py`) para reproducibilidad y procedencia. El repositorio incluye ademas configuracion de runtime, tokenizer y embeddings en `devkit/`.

## Capacidades

- Transcripcion automatica del habla multilingue en 100 idiomas, incluyendo espanol, catalan, euskera, gallego y una cobertura amplia de lenguas de bajos recursos.
- Traduccion de voz a texto en ingles desde cualquiera de los idiomas soportados.
- Procesamiento de ventanas de audio de hasta 30 segundos por pasada, con 448 posiciones de decoder para la secuencia de salida.
- Integracion mediante la API `ASRModel` del runtime Neat para transcripcion en proceso de baja latencia.
- Servicio HTTP mediante `GenAIServer`, con endpoint `/v1/models` para registro y verificacion del modelo.
- Soporte de flujos en C++ y Python, incluyendo tensores de audio y streaming segun la documentacion de SiMa.ai.
- No se dispone de informacion sobre soporte de tool calling, capacidades de agente o modos de razonamiento extendido, ya que es un modelo puramente ASR.

## Casos de uso

- Transcripcion en tiempo real en dispositivos de borde: el modelo se ejecuta sobre el acelerador Modalix con cuantizacion A16W8, lo que permite transcribir audio localmente sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Subtitulado automatico de video en produccion: con ventanas de 30 segundos y soporte de 100 idiomas, se puede integrar en pipelines de postproduccion para generar subtitulos en espanol, catalan o ingles y traducir al ingles cuando sea necesario.
- Asistentes de voz embebidos: la API `ASRModel` permite invocar la transcripcion dentro de la propia aplicacion con el minimo overhead, lo que encaja en interfaces de voz de electrodomesticos, automocion o dispositivos industriales.
- Actas y notas de reuniones: el servicio `GenAIServer` expone el modelo por HTTP, de modo que una aplicacion web puede enviar fragmentos de audio y recibir transcripciones para generar resumenes posteriores.
- Atencion al cliente telefónica: la transcripcion multilingue permite procesar grabaciones de llamadas y alimentar sistemas de analisis de calidad o enrutamiento por idioma detectado.
- Accesibilidad para personas con discapacidad auditiva: el modelo puede generar transcripciones en tiempo real de conversaciones presenciales o de contenidos audiovisuales en el dispositivo, sin depender de servicios externos.
- Investigacion lingüistica de campo: la cobertura de 100 idiomas, incluyendo lenguas de bajos recursos como hawaiano, maori o yiddisch, facilita la recogida y transcripcion de corpus en contextos con recursos computacionales limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con el runtime Neat instalado o actualizado. El modelo no esta pensado para ejecutarse en GPU convencional ni en CPU mediante llama.cpp u Ollama.
- Runtime compatible: Neat/LLiMa v0.6.1. Para LLiMa v0.5.0 debe descargarse el tag `v0.5.0` del repositorio.
- Almacenamiento: el repositorio ocupa 6.9 GB; la ruta de instalacion recomendada es `/media/nvme/llima/models/whisper-large-v3-turbo-a16w8`.
- VRAM estimada: no disponible, al tratarse de un acelerador dedicado y no de una GPU con memoria unificada convencional.
- GPU recomendadas: no aplica; el modelo esta compilado para el acelerador Modalix.
- Despliegue: API `ASRModel` en C++/Python para integracion en proceso, o `GenAIServer` con el tutorial `tutorial_021_serve_genai_models` para servicio HTTP en el puerto 9998.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cuantizacion A16W8 y el decoder de 4 capas estan disenados para reducir latencia frente a Whisper Large v3 completo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simaai/whisper-large-v3-turbo-a16w8 | 809 M | 30 s de audio, 448 posiciones de decoder | 100 | MIT | Solo Modalix con Neat |
| openai/whisper-large-v3-turbo | 809 M | 30 s de audio, 448 posiciones de decoder | 100 | MIT | Pesos estandar, GPU/CPU |
| openai/whisper-large-v3 | 1550 M | 30 s de audio, 448 posiciones de decoder | 100 | MIT | Pesos estandar, GPU/CPU |
| openai/whisper-small | 244 M | 30 s de audio | 99 | MIT | Pesos estandar, GPU/CPU |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks de esta cuantizacion frente a alternativas ASR de otros autores. Frente a Whisper Large v3 Turbo original, esta version intercambia portabilidad por eficiencia en hardware Modalix: no puede ejecutarse en GPU convencional, pero ofrece un paquete compilado y reproducible para borde. Frente a Whisper Large v3, reduce el decoder de 32 a 4 capas, lo que disminuye el coste de generacion a costa de algo de calidad, segun el diseno original de OpenAI.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el modelo solo funciona en SiMa.ai Modalix con el runtime Neat; no es utilizable en GPU, CPU ni en plataformas en la nube convencionales.
- No es un checkpoint estandar de Transformers: los artefactos en `elf_files/` y `devkit/` estan compilados y no pueden cargarse con `transformers`, vLLM, llama.cpp ni Ollama.
- Ventana de audio limitada a 30 segundos por pasada; para audio mas largo es necesario segmentar y gestionar la continuidad entre fragmentos.
- El decoder podado de 4 capas puede degradar la calidad en tareas de traduccion o en idiomas de bajos recursos en comparacion con Whisper Large v3 completo.
- Riesgo de alucinacion inherente a los modelos ASR de Whisper, especialmente en segmentos con silencio, ruido o habla solapada; se recomienda validacion y filtros posteriores en produccion.
- Sesgos conocidos del modelo base de OpenAI no documentados en esta publicacion; no se aporta informacion sobre evaluaciones de equidad o robustez acustica.
- La licencia MIT del repositorio se aplica a los artefactos publicados, pero el uso comercial esta condicionado a la adquisicion del hardware Modalix y al cumplimiento de los terminos del runtime Neat de SiMa.ai.
- La version del runtime debe coincidir: usar el tag `v0.5.0` con LLiMa v0.5.0 y la version principal con Neat/LLiMa v0.6.1.
- No se dispone de informacion sobre latencia, throughput ni consumo energetico reales en Modalix.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simaai/whisper-large-v3-turbo-a16w8
- Tag v0.5.0 para LLiMa v0.5.0: https://huggingface.co/simaai/whisper-large-v3-turbo-a16w8/tree/v0.5.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Guia de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- Documentacion de GenAI Model: https://developer.sima.ai/software/develop-apps/development-workflow/genai-model
- Tutorial Serve GenAI Models: https://developer.sima.ai/software/tutorials/serve-genai-models
