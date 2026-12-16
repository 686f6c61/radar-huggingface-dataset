# nikolas-doan/VoiceTecx-models

## Resumen

VoiceTecx-models es un repositorio de distribucion que empaqueta dos modelos de reconocimiento automatico del habla (ASR) en formato whisper.cpp/ggml, cuantizados, para su uso sin conexion en la aplicacion de dictado VoiceTecx de TECXMATE para Macs con Apple Silicon. El autor del repositorio es nikolas-doan, y su funcion es servir de espejo de descarga verificado por hash para la app.

El primer modelo es una conversion a ggml y cuantizacion q8_0 de Breeze-ASR-25 (MediaTek Research), orientado a mandarin de Taiwan y mezcla mandarin-ingles. El segundo es una conversion a ggml y cuantizacion q6_k de PhoWhisper-large (VinAI), orientado a vietnamita. En ambos casos no se ha reentrenado ni modificado los pesos: solo se han convertido de formato y cuantizado.

Su relevancia es practica: permite ejecutar modelos ASR derivados de Whisper en local, en CPU/GPU de Apple Silicon, con tamanos de fichero de aproximadamente 1,66 GB y 1,28 GB respectivamente, y con verificacion de integridad sha256 en la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en formato whisper.cpp/ggml |
| Parametros totales | no disponible (no se indica el numero exacto en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no se especifica en la ficha) |
| Tipos de cuantizacion | q8_0 (Breeze-ASR-25) y q6_k (PhoWhisper-large) |
| Idiomas soportados | zh, en (Breeze-ASR-25); vi (PhoWhisper-large) |
| Licencia | apache-2.0-and-bsd-3-clause (Apache 2.0 para Breeze-ASR-25; BSD 3-Clause para PhoWhisper-large) |
| Formato de pesos | ggml (.bin) para whisper.cpp; los originales eran fp16 .pt (Breeze) y pytorch_model.bin (PhoWhisper) |

## Arquitectura y entrenamiento

Ambos ficheros son conversiones de modelos Whisper preentrenados por terceros. Breeze-ASR-25 procede de MediaTek-Research/Breeze-ASR-25 en fp16 (.pt) y se convirtio con `convert-pt-to-ggml.py` de whisper.cpp, seguido de `whisper-quantize q8_0`. PhoWhisper-large procede de vinai/PhoWhisper-large (pytorch_model.bin) y se convirtio con `convert-h5-to-ggml.py`, seguido de `whisper-quantize q6_k`.

No se ha realizado reentrenamiento ni ajuste fino en este repositorio: los pesos son los originales de MediaTek Research y VinAI, solo convertidos y cuantizados. No se detallan en la informacion disponible los datos de entrenamiento originales, el numero de tokens, ni si hubo RLHF/DPO en los modelos base.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en mandarin de Taiwan y mezcla mandarin-ingles (Breeze-ASR-25).
- Reconocimiento automatico del habla en vietnamita (PhoWhisper-large).
- Ejecucion local sin conexion mediante whisper.cpp, pensada para dictado en Macs con Apple Silicon.
- Verificacion de integridad de las descargas mediante sha256.
- PhoWhisper-large debe ejecutarse sin tokens de marca de tiempo (`whisper-server -nt`), ya que fue ajustado sin ellos y con ellos descarta o inventa el inicio de la frase.
- El modelo en ingles (Whisper large-v3-turbo) no se incluye en este repositorio; se obtiene de ggerganov/whisper.cpp.

## Casos de uso

- Dictado por voz sin conexion en macOS: la app VoiceTecx descarga el fichero ggml correspondiente en el primer uso y transcribe audio en local en Apple Silicon, sin enviar datos a la nube.
- Transcripcion de mandarin de Taiwan con mezcla de ingles: Breeze-ASR-25 cubre conversaciones bilingues mandarin-ingles, adecuado para usuarios taiwaneses que alternan idiomas.
- Transcripcion de vietnamita: PhoWhisper-large ofrece un rendimiento medido de 6,8 errores de palabra por cada 100 en 201 clips de Common Voice vietnamita (67 hablantes), frente a 14,2 de Whisper large-v3-turbo.
- Integracion en servidores locales de ASR: los ficheros ggml se cargan con `whisper-server` de whisper.cpp, util para pipelines de transcripcion en servidor sin dependencias de Python.
- Verificacion de integridad en distribucion de software: el uso de sha256 permite que la app rechace ficheros alterados, un patron reutilizable en despliegues de modelos en produccion.
- Prototipado de ASR multilingue en local: combinando Breeze-ASR-25 y PhoWhisper-large se cubren zh, en y vi con dos ficheros de menos de 2 GB cada uno.

## Benchmarks y rendimiento

| Modelo | Benchmark | Resultado | Comparativa |
|---|---|---|---|
| PhoWhisper-large (q6_k) | Common Voice vietnamita (201 clips, 67 hablantes) | 6,8 errores de palabra por 100 | Whisper large-v3-turbo: 14,2 |
| Breeze-ASR-25 (q8_0) | jfk.wav de whisper.cpp | Transcripcion exacta | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los ficheros cuantizados ocupan aproximadamente 1,66 GB (Breeze-ASR-25 q8_0) y 1,28 GB (PhoWhisper-large q6_k), por lo que la memoria necesaria es del orden de esos tamanos mas overhead.
- GPU recomendadas: no se especifican; el caso de uso declarado es Apple Silicon (Macs), ejecutando whisper.cpp.
- Cabe en GPU consumer: si, dado el tamano de los ficheros cuantizados; no se detallan modelos concretos de GPU.
- Opciones de despliegue: whisper.cpp, `whisper-server` (con `-nt` para PhoWhisper-large), y la app VoiceTecx.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceTecx-models (Breeze-ASR-25 q8_0) | no disponible | no disponible | transcripcion exacta de jfk.wav | Apache 2.0 | Hugging Face (este repo) |
| VoiceTecx-models (PhoWhisper-large q6_k) | no disponible | no disponible | 6,8 errores/100 en Common Voice vi | BSD 3-Clause | Hugging Face (este repo) |
| Whisper large-v3-turbo | no disponible | no disponible | 14,2 errores/100 en Common Voice vi | no disponible en la informacion | ggerganov/whisper.cpp |
| MediaTek-Research/Breeze-ASR-25 (original fp16) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| vinai/PhoWhisper-large (original) | no disponible | no disponible | no disponible | BSD 3-Clause | Hugging Face |

## Limitaciones y advertencias

- Los modelos no han sido reentrenados: cualquier limitacion de Breeze-ASR-25 y PhoWhisper-large se hereda.
- PhoWhisper-large debe ejecutarse sin tokens de marca de tiempo (`whisper-server -nt`); con ellos descarta o inventa el inicio de la frase.
- PhoWhisper-large escribe en minusculas y solo con punto final; las mayusculas y la puntuacion se toman de Whisper large-v3-turbo en la app VoiceTecx.
- La licencia es compuesta (Apache 2.0 y BSD 3-Clause); el nombre de VinAI no se usa para respaldar VoiceTecx.
- No se incluye el modelo en ingles (Whisper large-v3-turbo) en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un espejo de distribucion, no un modelo entrenado por el autor.
- No se dispone de datos sobre sesgos, riesgo de alulcinacion especifico ni limites de contexto en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nikolas-doan/VoiceTecx-models
- Modelo base Breeze-ASR-25: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Modelo base PhoWhisper-large: https://huggingface.co/vinai/PhoWhisper-large
- Whisper.cpp (modelo en ingles large-v3-turbo): https://huggingface.co/ggerganov/whisper.cpp
