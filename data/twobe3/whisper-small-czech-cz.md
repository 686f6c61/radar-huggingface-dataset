# twobe3/whisper-small-czech-cz

## Resumen

Whisper Small CZ es un ajuste fino en checo del modelo openai/whisper-small, publicado por el usuario twobe3 (Libor Kovář) en diciembre de 2026. Resuelve un problema concreto: el modelo original de OpenAI comete numerosos errores al transcribir checo (WER del 40,70 % en la muestra de desarrollo del autor), y este ajuste lo reduce hasta el 15,63 % en la misma muestra, es decir, un 61,6 % menos de errores léxicos. El modelo está orientado al reconocimiento automático del habla (ASR) en checo con fines de dictado y notas de voz locales.

Se trata de una arquitectura Whisper estándar con 241.734.912 parámetros (12 capas de codificador y 12 de decodificador), lo que permite distribuir los pesos en un único fichero safetensors de 967,0 MB, por debajo de 1 GB. El modelo se entrenó en el superordenador LUMI con GPU AMD Instinct MI250X y se distribuye con una licencia propia, whisper-small-czech-cz-1.0, que permite uso gratuito incluso en implantaciones internas de empresa, pero exige aprobación previa escrita si los clientes pagan principalmente por el modelo o por la transcripción.

Aunque las cifras de descargas son nulas en el momento de la consulta (modelo recién publicado), el ajuste resulta relevante porque demuestra que un Whisper Small bien afinado con corpus checos públicos (ParCzech, FLEURS, YODAS-Granary y VoxPopuli) alcanza una precisión razonable para transcripción local sin depender de API externas ni de GPU de alta gama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), 12 capas de encoder y 12 de decoder |
| Parametros totales | 241.734.912 (241,73 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de hasta 30 segundos) |
| Tipos de cuantizacion | No disponible (la model card solo documenta pesos en float32; se puede aplicar cuantizacion externa via herramientas estandar de Whisper) |
| Idiomas soportados | Checo (cs) |
| Licencia | whisper-small-czech-cz-1.0 (licencia propia, categorizada como "other") |
| Formato de pesos | safetensors (model.safetensors, 967,0 MB) |
| Modelo base | openai/whisper-small |
| Pipeline | automatic-speech-recognition |
| Entrada / salida | Audio mono a 16 kHz (hasta 30 s) -> texto checo con diacriticos |
| Libreria | transformers |
| Hardware de entrenamiento | Superordenador LUMI, AMD Instinct MI250X |
| Tamano del repositorio | 1,0 GB |
| Fecha de creacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder con 12 capas en cada bloque, entrenado para recibir representaciones log-Mel de audio mono a 16 kHz y generar texto. El ajuste no modifica la arquitectura; se parte de la revision concreta `973afd24965f72e36ca33b3055d56a652f456b4d` de openai/whisper-small y se reentrena sobre datos en checo.

Los corpora declarados en la model card son `ufal/parczech4speech-segmented`, `google/fleurs`, `espnet/yodas-granary` y `facebook/voxpopuli`. El entrenamiento se ejecutó en el superordenador LUMI con aceleradores AMD Instinct MI250X. La model card menciona que el modelo se compara con el base de OpenAI sobre una muestra de desarrollo de 4.409 grabaciones checas (29.899 palabras de referencia) y que esa muestra se usó también para la selección del modelo, por lo que los resultados pueden ser más favorables que sobre datos nuevos. No se detalla en la información disponible el número de tokens de audio, la composición exacta ni si se empleó RLHF o DPO (un modelo ASR como Whisper no suele usarlos, pero no consta explicitamente).

La configuración de decodificación recomendada por el autor es `num_beams=4`, `max_new_tokens=444`, `repetition_penalty=1.08`, `no_repeat_ngram_size=5`, `do_sample=False` y `language="cs"`, con `task="transcribe"`. La model card advierte de que la configuración por defecto (un solo candidato) puede producir un texto distinto.

## Capacidades

- Reconocimiento automático del habla en checo con diacriticos, sobre audio mono a 16 kHz y ventanas de hasta 30 segundos.
- Transcripción con número de referencia de flechas de tiempo desactivado por defecto en el ejemplo (`return_timestamps=False`), aunque la arquitectura Whisper soporta marcas de tiempo.
- Reconocimiento de números hablados y escritos con equivalencia (el autor normaliza "pět" y "5" en la evaluación).
- Procesamiento offline tras la primera descarga (el autor indica `HF_HUB_OFFLINE=1`).
- Generación de texto mediante `WhisperForConditionalGeneration` de transformers.
- No dispone de tool calling, function calling, modo de razonamiento, visión ni audio de salida; es un modelo específicamente ASR.
- Soporte multilingüe limitado: la model card solo declara checo (`cs`); no se documenta funcionamiento en otras lenguas.

## Casos de uso

- Dictado y notas de voz locales: el modelo transcribe grabaciones personales de hasta 30 segundos en checo con una precisión útil (WER del 7,23 % en la muestra de reserva), y al ocupar menos de 1 GB en safetensors puede ejecutarse en portátiles sin depender de servicios en la nube.
- Transcripción de actas parlamentarias y registros oficiales: la muestra de reserva contiene 3.746 clips de ParCzech y el modelo obtiene un WER del 7,23 % en ella, lo que lo hace adecuado para digitalizar discursos de dominio público con revisión humana posterior.
- Subtitulado de reuniones internas en empresas checas: la licencia permite uso gratuito en implantaciones internas, y el modelo puede integrarse en un pipeline local que trocee audio en ventanas de 30 segundos y una los resultados.
- Sistemas de accesibilidad para personas con discapacidad auditiva: al transcribir voz checa en tiempo casi real con un modelo small, se puede alimentar una interfaz de texto en directo en entornos sin conexión.
- Prototipado de asistentes de voz checos: el resultado ASR puede enviarse a un LLM de texto para construir un pipeline conversacional completo mantenido en local.
- Evaluación académica de ASR checo: los resultados reportados sobre cinco fuentes públicas (4.229 clips, WER del 12,69 %) sirven como referencia para comparar otros ajustes finos de Whisper en checo.
- Indexación de archivos de audio para búsqueda textual: transcripción masiva de un archivo de grabaciones para generar un índice buscable, manteniendo el coste de infraestructura bajo gracias al tamano pequeño del modelo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub, `verified: false`).

Comparación con el modelo base en la muestra de desarrollo (4.409 grabaciones checas, 29.899 palabras de referencia):

| Modelo | Errores por palabra (numeros normalizados) | WER (numeros normalizados) | WER estandar | CER |
|---|---:|---:|---:|---:|
| openai/whisper-small | 12 168 | 40,70 % | 41,07 % | 14,53 % |
| Whisper Small CZ | 4 673 | 15,63 % | 15,74 % | 5,54 % |

Resultados del modelo en las otras dos muestras (declarados en `model-index`):

| Muestra | Clips | Palabras de referencia | WER (numeros normalizados) | WER estandar | CER |
|---|---:|---:|---:|---:|---:|
| Cinco fuentes (czech-asr-max-broad, split comparison) | 4 229 | 42 922 | 12,56 % | 12,69 % | 3,95 % |
| Grabaciones adicionales (czech-asr-max-reserve, split reserve) | 4 326 | 67 220 | 7,19 % | 7,23 % | 2,16 % |

Notas del autor: la muestra de desarrollo se empleó para la selección del modelo, por lo que los resultados pueden ser más favorables que en datos nuevos. La muestra de reserva está dominada por discurso parlamentario (3.746 clips de ParCzech, 453 de VoxPopuli y 127 de Common Voice), con 55 grupos de hablantes presentes también en mediciones anteriores, por lo que no se puede extrapolar a reuniones informales ni a voces no vistas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es especifico de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1 GB para los pesos (967 MB en safetensors) mas memoria intermedia del encoder-decoder; en torno a 1,5-2 GB con un lote pequeno.
- Con cuantizacion a float16 se puede reducir a la mitad (alrededor de 500 MB de pesos), aunque la cuantizacion no esta documentada por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas tarjetas de consumo como GTX 1060, RTX 3060 y superiores; tambien puede ejecutarse en CPU, dado el tamano.
- Cabe holgadamente en GPU de consumo (RTX 4090, RTX 3090, RTX 3060, Apple Silicon con Metal mediante Whisper.cpp/MLX si se convierte el modelo).
- Opciones de despliegue: transformers (combinacion verificada por el autor: PyTorch 2.11.0 y Transformers 5.17.0) con `WhisperForConditionalGeneration` y `WhisperProcessor`; tambien es compatible con endpoints del Hub y con servidores basados en transformers/TGI si se convierte a un formato adecuado. No se documenta compatibilidad con llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo indica la configuracion de decodificacion recomendada (beam size 4, hasta 444 tokens nuevos) y el limite de 30 segundos por ventana de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER en checo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Small CZ (twobe3) | 241,73 M | Ventanas de 30 s | 15,63 % (desarrollo), 12,56 % y 7,19 % (otras muestras) | whisper-small-czech-cz-1.0 (propietaria, uso interno gratuito) | Hugging Face, transformers |
| openai/whisper-small | 241,73 M | Ventanas de 30 s | 40,70 % (misma muestra de desarrollo) | MIT (modelo original de OpenAI) | Hugging Face, transformers |
| whisper-small (otras versiones checas) | ~241,73 M | Ventanas de 30 s | No disponible en la informacion | No disponible | No disponible |
| whisper-large-v3 | ~1.550 M | Ventanas de 30 s | No disponible en la informacion | MIT (modelo original de OpenAI) | Hugging Face, transformers |

La comparativa directa con whisper-large-v3 no aparece en la model card; el autor solo concluye que el Small checo tiene aproximadamente la mitad de errores que el Tiny checo en las mismas cinco fuentes, dato tambien declarado por el autor.

## Limitaciones y advertencias

- Sesgos: los datos de ajuste combinan fuentes parlamentarias (ParCzech), audiobooks, VoxPopuli y Common Voice; la muestra de reserva esta dominada por habla parlamentaria, y el autor advierte explicitamente que el rendimiento no se puede trasladar a reuniones ordinarias ni a voces no vistas.
- Riesgo de alucinacion: como cualquier modelo Whisper, puede generar texto inventado en tramos de silencio o audio ininteligible; la configuracion recomendada de `repetition_penalty=1.08` y `no_repeat_ngram_size=5` intenta mitigar repeticiones, pero no elimina el riesgo.
- Limitacion de contexto de audio: cada llamada procesa como maximo 30 segundos; los audios mas largos deben trocearse en pausas y revisar la continuidad de las frases.
- Limitacion idiomatica: el modelo solo se declara para checo; no se documenta su comportamiento en espanol ni en otras lenguas, y el modelo original podria degradarse al reentrenarse.
- Licencia: la licencia whisper-small-czech-cz-1.0 permite uso gratuito incluso en implantaciones internas en toda la empresa, pero exige aprobacion escrita previa si los clientes pagan principalmente por el modelo o por la transcripcion. Es imprescindible revisar el texto completo de la licencia antes de usarlo en produccion.
- Los resultados de benchmark no estan verificados por el Hub (`verified: false`) y la muestra de desarrollo se uso para la seleccion del modelo, lo que puede sobreestimar el rendimiento.
- No se documenta cuantizacion oficial ni compatibilidad con herramientas como llama.cpp u Ollama; la combinacion de dependencias verificada por el autor es concreta (PyTorch 2.11.0, Transformers 5.17.0, Python 3.11).
- El modelo se publico el 24 de diciembre de 2026 con cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twobe3/whisper-small-czech-cz
- Licencia: https://huggingface.co/twobe3/whisper-small-czech-cz/blob/main/LICENSE
- Discusiones (solicitud de permiso comercial): https://huggingface.co/twobe3/whisper-small-czech-cz/discussions
- Configuracion de medicion (beam4_safe.json): https://huggingface.co/twobe3/whisper-small-czech-cz/blob/main/beam4_safe.json
- Pesos (model.safetensors): https://huggingface.co/twobe3/whisper-small-czech-cz/blob/main/model.safetensors
- Perfil del autor: https://huggingface.co/twobe3
- Modelo base: https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
- Superordenador LUMI: https://www.lumi-supercomputer.eu/
- Paper de referencia (arxiv): https://arxiv.org/abs/2212.04356
