# VixoStudio/WinVLM-Hear-1.0

## Resumen

WinVLM Hear 1.0 es un empaquetado en formato ggml del modelo de reconocimiento automático de voz Whisper large-v3-turbo de OpenAI, publicado por VixoStudio bajo la nomenclatura de su linea WinVLM. Se distribuye como un unico fichero binario cuantizado en Q5_0 (547,45 MiB) listo para ejecutarse con `whisper-cli` de whisper.cpp, lo que permite transcripcion local de audio sin enviar datos a la nube.

El modelo no incorpora ningun ajuste fino adicional: los pesos de Whisper large-v3-turbo (809 millones de parametros) no se han modificado y el trabajo de VixoStudio se limita a la preparacion, renombrado y publicacion del archivo ggml oficial del repositorio de modelos de whisper.cpp. La ficha se publica para dejar claro que se trata de un artefacto derivado de un modelo de terceros con licencia MIT.

Su relevancia practica es la de una opcion ligera (2 GB de RAM recomendados, sin GPU) para transcribir mensajes de voz, notas y generar subtitulos SRT en local, con deteccion automatica de idioma entre ruso e ingles. La informacion disponible ha documentado un modelo base perteneciente a la familia Whisper con arquitectura encoder-decoder transformer, aunque no se detallan aqui sus especificaciones internas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), segun la familia del modelo base `openai/whisper-large-v3-turbo` |
| Parametros totales | 809 millones (0,8B) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, segun el comportamiento estandar de Whisper) |
| Tipos de cuantizacion | Q5_0 (unica publicada) |
| Idiomas soportados | ruso (ru) e ingles (en); deteccion automatica de idioma |
| Licencia | MIT |
| Formato de pesos | ggml (`.bin`) para whisper.cpp |

Datos adicionales del fichero:

| Campo | Valor |
|---|---|
| Fichero | `WinVLM-Hear-1.0-large-v3-turbo-q5_0.bin` |
| Tamano | 574 041 195 bytes (547,45 MiB) |
| SHA-256 | `394221709cd5ad1f40c46e6031ca61bce88931e6e088c188294c6d5a55ffa7e2` |
| RAM recomendada | 2 GB |
| Modelo base | `openai/whisper-large-v3-turbo` |
| Origen del fichero | `ggerganov/whisper.cpp` / `ggml-large-v3-turbo-q5_0.bin` |

## Arquitectura y entrenamiento

El artefacto parte de Whisper large-v3-turbo de OpenAI, un modelo de reconocimiento de voz de tipo encoder-decoder transformer con 809 millones de parametros. No se ha realizado ningun entrenamiento adicional: la model card califica explicitamente el estado como "base", con pesos sin modificar, y el unico proceso aplicado ha sido la preparacion, renombrado y publicacion del archivo ggml cuantizado en Q5_0 en la linea WinVLM.

No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa. La cuantizacion Q5_0 es el unico cambio respecto a los pesos de referencia y reduce el fichero a 547,45 MiB frente al modelo de origen.

## Capacidades

- Reconocimiento automatico de voz (speech-to-text) en local, sin dependencia de servicios en la nube.
- Deteccion automatica de idioma (`-l auto`) para audio en ruso o ingles.
- Transcripcion de audio WAV a 16 kHz mono, con conversion previa necesaria mediante herramientas como ffmpeg para otros formatos.
- Generacion de subtitulos en formato SRT (`-osrt`).
- Ejecucion con `whisper-cli` de whisper.cpp y con bibliotecas whisper.cpp en Android (JNI) y runners compatibles.
- No soporta diarizacion de hablantes ni traduccion de voz a texto; la model card remite a herramientas adicionales para esas funciones.
- No incorpora tool calling, agentes ni capacidades multimodales mas alla del audio.

## Casos de uso

- Transcripcion de mensajes de voz: el fichero Q5_0 se ejecuta con `whisper-cli` sobre grabaciones WAV de 16 kHz y produce texto plano o SRT en la propia maquina, adecuado para aplicaciones de mensajeria que procesan notas de audio en ruso o ingles sin salida a la nube.
- Generacion de subtitulos para video: el flag `-osrt` genera archivos SRT sincronizados a partir de la pista de audio, util en flujos de edicion donde no se quiere depender de un servicio externo de transcripcion.
- Notas de reunion y dictado: con 2 GB de RAM recomendados y 547 MiB de fichero, puede ejecutarse en equipos de escritorio o portatiles modestos para transcribir sesiones grabadas en ruso o ingles.
- Integracion en aplicaciones moviles Android: la model card indica compatibilidad con las bibliotecas whisper.cpp para JNI, por lo que el modelo puede embeberse en apps que transcriban audio en el dispositivo.
- Punto de partida para pipelines de ASR autohospedados: al ser un ggml estandar de whisper.cpp, encaja en servidores internos que necesiten transcripcion por lotes sin exponer datos a terceros.
- Base para evaluacion y comparacion: al corresponder exactamente a Whisper large-v3-turbo Q5_0, sirve como referencia para medir el impacto de la cuantizacion Q5_0 frente a versiones en otros formatos en tareas de transcripcion en ruso e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM recomendada: 2 GB por la model card (el fichero ocupa 547,45 MiB en disco).
- GPU: no se especifica ninguna; el formato ggml para whisper.cpp esta pensado para ejecucion en CPU, con soporte opcional de aceleracion segun el backend compilado.
- GPU de consumo: no disponible; el modelo no requiere GPU para funcionar.
- Opciones de despliegue: `whisper-cli` de whisper.cpp, bibliotecas whisper.cpp en Android/JNI y runners compatibles. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Entrada de audio: WAV a 16 kHz, mono; otros formatos requieren conversion previa (por ejemplo, con ffmpeg).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| WinVLM Hear 1.0 | 809M | no disponible (ventana de audio de 30 s) | MIT | ggml Q5_0 | Hugging Face (VixoStudio/WinVLM-Hear-1.0) |
| openai/whisper-large-v3-turbo | 809M | no disponible | MIT | safetensors (repo original de OpenAI) | Hugging Face |
| ggml-large-v3-turbo-q5_0 (whisper.cpp) | 809M | no disponible | MIT | ggml Q5_0 | Repositorio de modelos de whisper.cpp |

WinVLM Hear 1.0 es, en la practica, una redistribucion renombrada del fichero Q5_0 del repositorio oficial de modelos de whisper.cpp, por lo que su rendimiento y calidad son identicos a los de ese archivo base.

## Limitaciones y advertencias

- No ha habido ajuste fino: los pesos son los de Whisper large-v3-turbo sin cambios, por lo que la calidad y los sesgos coinciden con los del modelo de OpenAI.
- Errores posibles en grabaciones silenciosas o con ruido, con acentos marcados, con varios hablantes superpuestos y en idiomas poco frecuentes.
- Sobre silencio o musica el modelo puede emitir fragmentos repetidos, comportamiento tipico de Whisper; conviene revisar las transcripciones importantes.
- No realiza diarizacion de hablantes ni traduccion de voz; se requieren herramientas adicionales.
- La calidad depende de la cuantizacion Q5_0 y de la calidad del audio de entrada; se recomienda WAV a 16 kHz.
- No se publican benchmarks ni datos de entrenamiento en la informacion disponible.
- Los pesos se ofrecen "tal cual", sin garantias de idoneidad para una tarea concreta.
- Licencia MIT: permite uso comercial y modificacion, pero obliga a conservar el aviso de copyright y el texto de la licencia, incluido el del modelo base de OpenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VixoStudio/WinVLM-Hear-1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
