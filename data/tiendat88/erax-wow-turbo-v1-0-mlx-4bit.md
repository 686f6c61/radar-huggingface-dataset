# Tiendat88/EraX-WoW-Turbo-V1.0-mlx-4bit

## Resumen

EraX-WoW-Turbo-V1.0-mlx-4bit es una cuantizacion de 4 bits en formato MLX del modelo de reconocimiento automatico del habla (ASR) en vietnamita erax-ai/EraX-WoW-Turbo-V1.0. La conversion la ha realizado el usuario de Hugging Face Tiendat88 y es de caracter comunitario: no esta afiliada al autor original erax-ai. El modelo esta pensado para ejecutarse en Mac con chip Apple Silicon a traves de la libreria mlx-whisper, con un objetivo claro: acercar la inferencia del ASR vietnamita a equipos de consumo reduciendo el peso de 1,61 GB (MLX 16 bits) a 463 MB.

El modelo base es de arquitectura Whisper (transformer encoder-decoder para speech-to-text) y esta especializado en vietnamita (`language: vi`). La cuantizacion solo afecta a las capas Linear y Embedding, con `group_size=64`; el resto de la red se mantiene en 16 bits. Esta ficha documenta la variante cuantizada y, donde corresponde, los datos heredados del modelo base no disponibles.

Por que es relevante ahora: permite transcribir audio vietnamita localmente en portatiles Mac sin GPU dedicada y con un pico de memoria medido de 1,3 GB, a costa de una perdida moderada de precision (WER de 9,23 % en FLEURS vi frente a 8,20 % de la variante MLX 16 bits). Es un ejemplo de divulgacion comunitaria de modelos de codigo abierto con licencia MIT y resultados de evaluacion replicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) segun los tags; detalle arquitectonico del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (Linear y Embedding cuantizados, `group_size=64`); resto en 16-bit. Existen variantes 8-bit y 16-bit del mismo autor |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | MLX (biblioteca `mlx`, uso con `mlx-whisper`) |
| Tamano del repo | 0,5 GB (peso efectivo indicado: 463 MB) |
| Pipeline | automatic-speech-recognition |
| Idiomas en model card | vi |

## Arquitectura y entrenamiento

El modelo es una cuantizacion comunitaria de erax-ai/EraX-WoW-Turbo-V1.0, que a su vez se basaba en la arquitectura Whisper segun los tags (`whisper`). La conversion aplica cuantizacion de 4 bits a las capas Linear y Embedding con un tamano de grupo (`group_size`) de 64, dejando el resto del modelo en 16 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; dichos detalles se remiten en la model card al repositorio del modelo base.

La model card de esta variante no documenta ninguna innovacion tecnica adicional a la cuantizacion. Como referencia de la metodologia de evaluacion: se empleo decodificacion greedy (`temperature=0`), fijando `language="vi"`, con `without_timestamps=True`, y se normalizo el texto (minusculas, sin puntuacion, unificacion de la colocacion de marcas de tono como hoa/hoa); las diferencias de formato numerico (cifras frente a palabras) se contabilizan como errores. Cada conjunto de evaluacion consta de 300 clips aleatorios del set de test.

## Capacidades

- Reconocimiento automatico del habla (ASR) en vietnamita: transcribe audio a texto (`automatic-speech-recognition`).
- Salida de texto sin marcas de tiempo opcional (`without_timestamps=True`) y control de continuidad de contexto (`condition_on_previous_text`).
- Ejecucion local en Apple Silicon mediante `mlx-whisper`, sin necesidad de GPU dedicada.
- Uso desde Python con la API `mlx_whisper.transcribe(...)`; requiere `ffmpeg` instalado para la carga de audio.
- Capacidad multilingue: no soportada; el idioma declarado es exclusivamente vietnamita (`vi`).
- Tool calling, agentes, vision, audio-to-audio o modos de razonamiento: no disponibles / no aplicables.

## Casos de uso

- Transcripcion de reuniones y notas de voz en vietnamita en un portatil Mac: el modelo pesa 463 MB, usa 1,3 GB de pico y se ejecuta con `mlx-whisper`, lo que permite dictar o transcribir localmente sin subir audio a la nube.
- Subtitulado offline de contenido en vietnamita: aunque la evaluacion se hizo con `without_timestamps=True`, la llamada a `mlx_whisper.transcribe` permite otras opciones; la precision evaluada (WER 9,23 % en FLEURS vi) es adecuada para borradores de subtitulos con revision humana.
- Prototipado de asistentes de voz en vietnamita: integracion en pipelines de Python para alimentar un LLM con la transcripcion de la entrada de microfono en aplicaciones de consumo.
- Archivado y busqueda de audio historico en vietnamita: transcripcion por lotes de grabaciones para indexar texto y habilitar busqueda semantica posterior, siempre que la calidad acustica sea razonable (la model card advierte que no se ha evaluado con ruido o multiples hablantes).
- Sistemas de accesibilidad: dictado en vietnamita para usuarios con movilidad reducida en entornos Mac, aprovechando el reducido consumo de memoria.
- Investigacion en ASR de bajo recurso y cuantizacion: este repositorio sirve como referencia reproducible de evaluacion (300 clips por conjunto, intervalos de confianza bootstrap) para estudiar el impacto de 4-bit frente a 8-bit y 16-bit en vietnamita.

## Benchmarks y rendimiento

Los datos aportados en la model card son de WER (%) en vietnamita, menor es mejor, sobre 300 clips aleatorios por conjunto (FLEURS vi y Common Voice 17 vi).

| Version | Tamano | FLEURS vi (WER %) | Common Voice 17 vi (WER %) | Pico de memoria |
|---|---|---|---|---|
| Original (PyTorch) | no disponible | 7,52 | 13,39 | no disponible |
| 16-bit (MLX, sin cuantizar) | 1,61 GB | 8,20 | 13,80 | 2,5 GB |
| 8-bit (MLX) | 864 MB | 8,22 | 13,89 | 1,7 GB |
| 4-bit (MLX, este repo) | 463 MB | 9,23 | 15,19 | 1,3 GB |

Diferencia de WER frente a 16-bit, con intervalo de confianza bootstrap emparejado al 95 %:

| Version | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8-bit | -0,09 … +0,11 | -0,14 … +0,36 |
| 4-bit | +0,50 … +1,66 | +0,05 … +3,26 |

No hay comparativa en la model card con modelos externos (por ejemplo, Whisper large-v3 o PhoWhisper); esos datos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Pico de memoria medido para la variante 4-bit: 1,3 GB (frente a 1,7 GB en 8-bit y 2,5 GB en 16-bit MLX), segun la model card.
- GPU recomendadas: exclusivamente hardware Apple Silicon (chips de la serie M), dado que se ejecuta sobre MLX. No se documenta soporte de CUDA, ROCm o CPU x86.
- Cabe en un Mac de consumo con Apple Silicon: los 463 MB de pesos y 1,3 GB de pico de memoria son compatibles con equipos de 8 GB de RAM unificada.
- Opciones de despliegue: `mlx-whisper` (`pip install mlx-whisper`, requiere `ffmpeg`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI porque el formato MLX no es compatible con estos backends.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Watios / dimensión | FLEURS vi WER | Common Voice 17 vi WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EraX-WoW-Turbo 4-bit MLX (este) | 463 MB | 4-bit | 9,23 | 15,19 | MIT | Hugging Face (repo comunitario) |
| EraX-WoW-Turbo 8-bit MLX | 864 MB | 8-bit | 8,22 | 13,89 | MIT | Hugging Face |
| EraX-WoW-Turbo 16-bit MLX | 1,61 GB | 16-bit | 8,20 | 13,80 | MIT | Hugging Face |
| EraX-WoW-Turbo original (PyTorch) | no disponible | PyTorch | 7,52 | 13,39 | MIT | Hugging Face (erax-ai) |

Otras alternativas externas (Whisper large-v3, PhoWhisper u otros modelos ASR en vietnamita) no estan comparadas en la informacion proporcionada, por lo que sus datos no se recogen aqui.

## Limitaciones y advertencias

- No se ha evaluado con audio largo, ruidoso, con multiples hablantes solapados ni con calidad de telefonia; fuera de esos contextos el WER puede degradarse notablemente.
- La cuantizacion a 4 bits empeora el WER frente a 16-bit en +0,50 a +1,66 puntos en FLEURS vi y +0,05 a +3,26 en Common Voice 17 vi (IC 95 %); la degradacion es sensible en dominios con vocabulario y ruido mas variados.
- Solo soporta vietnamita; no debe usarse como modelo multilingue generico.
- Las diferencias de formato numerico (palabras frente a cifras) cuentan como errores en la evaluacion y pueden afectar a transcripciones que se usen tal cual en produccion.
- No hay soporte de timestamps por palabra ni de otras tareas de Whisper validadas en esta model card.
- Es una conversion comunitaria y no afiliada a erax-ai; no existe garantia de mantenimiento ni de soporte del autor original sobre esta variante.
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene conservar el aviso de copyright del modelo base y de la conversion.
- Compatibilidad de plataforma limitada a MLX (Apple Silicon).
- El numero de descargas y likes es 0 en el momento de la consulta: repo recien creado (2027-01-01), por lo que no hay senal de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/EraX-WoW-Turbo-V1.0-mlx-4bit
- Modelo base: https://huggingface.co/erax-ai/EraX-WoW-Turbo-V1.0
- Variante 8-bit: https://huggingface.co/Tiendat88/EraX-WoW-Turbo-V1.0-mlx-8bit
- Libreria mlx-whisper: https://pypi.org/project/mlx-whisper/
