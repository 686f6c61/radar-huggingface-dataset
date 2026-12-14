# WorkOffline/whisper-large-v3-turbo-ggml

## Resumen

`WorkOffline/whisper-large-v3-turbo-ggml` es un espejo (mirror) sin modificaciones de los ficheros GGML del modelo Whisper large-v3-turbo de OpenAI, en su cuantizacion Q5_0 para whisper.cpp. El repositorio lo publica el usuario WorkOffline con el unico proposito de servir de origen de descarga fiable para su aplicacion WorkOffline: fija una revision concreta del fichero y verifica su integridad mediante SHA-256. No introduce ningun cambio en los pesos ni en el proceso de conversion.

El modelo subyacente, Whisper large-v3-turbo, es un sistema de reconocimiento automatico del habla (ASR) de OpenAI basado en la arquitectura encoder-decoder Transformer de la familia Whisper. La variante "turbo" reduce el numero de capas del decodificador respecto a large-v3, lo que rebaja el coste computacional manteniendo una calidad de transcripcion cercana. El fichero GGML Q5_0 ocupa unos 574 MB, lo que permite ejecutar la inferencia en CPU y en GPUs de consumo.

La relevancia de este repositorio es logistica, no tecnica: ofrece un artefacto reproducible y verificado para aplicaciones que necesitan descargar el modelo de forma determinista. Cualquier evaluacion de capacidades debe remitirse al modelo original de OpenAI y a los ficheros de ggerganov/whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper, variante turbo con decodificador reducido) |
| Parametros totales | no disponible (el modelo original large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en la familia Whisper, no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | Q5_0 (unico fichero incluido en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGML binario para whisper.cpp (`ggml-large-v3-turbo-q5_0.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Whisper de OpenAI: un Transformer encoder-decoder entrenado para transcripcion y traduccion de voz. La variante large-v3-turbo se caracteriza por un decodificador con menos capas que large-v3, lo que acelera la inferencia a costa de una perdida minima de precision segun la documentacion de OpenAI. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del corpus ni las tecnicas de alineacion empleadas.

Este repositorio concreto no entrena ni modifica nada: es una copia byte a byte del fichero `ggml-large-v3-turbo-q5_0.bin` publicado en `ggerganov/whisper.cpp`, fijado a la revision `5359861c739e955e79d9a303bcbc70fb988958b1`. La unica aportacion del autor es la verificacion de integridad: tamano de 574 041 195 bytes y SHA-256 `394221709cd5ad1f40c46e6031ca61bce88931e6e088c188294c6d5a55ffa7e2`. La cuantizacion Q5_0 es una conversion a 5 bits por peso realizada por el proyecto whisper.cpp, no por el autor del espejo.

## Capacidades

- Transcripcion de voz a texto (ASR) mediante el modelo Whisper large-v3-turbo subyacente.
- Traduccion de voz a texto al ingles, segun las capacidades documentadas de la familia Whisper (no verificado en la informacion proporcionada para esta variante concreta).
- Deteccion de idioma, si el modelo original la expone a traves de whisper.cpp (no confirmado en la informacion proporcionada).
- Ejecucion en CPU y GPU mediante whisper.cpp gracias al formato GGML.
- No incluye soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multimodal mas alla del audio: no procesa vision ni texto generativo general.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion local de reuniones: ejecutar whisper.cpp con el fichero Q5_0 en un portatil sin conexion, transcribiendo audio de forma privada sin enviar datos a la nube.
- Subtitulado de video: generar subtitulos para contenido audiovisual en pipelines de postproduccion usando el modelo en CPU, con la ventaja de que el fichero verificado por SHA-256 garantiza que el artefacto desplegado es exactamente el esperado.
- Aplicaciones de escritorio offline: integrar el modelo en herramientas tipo WorkOffline que necesitan una fuente de descarga fijada a una revision concreta para reproducibilidad y auditoria.
- Asistentes de voz en dispositivos sin GPU dedicada: la cuantizacion Q5_0 reduce el peso a 574 MB, lo que permite inferencia en CPU en equipos modestos.
- Investigacion en ASR: usar el espejo como referencia reproducible en experimentos que requieran comparar resultados con una version exacta del modelo.
- Pipelines de accesibilidad: transcripcion en tiempo casi real de audio para personas con discapacidad auditiva, desplegando whisper.cpp en servidores sin acelerador hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q5_0 pesa 574 MB; la inferencia con whisper.cpp requiere memoria adicional para el contexto de audio y el estado del decodificador, aunque no se dispone de cifras exactas en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; whisper.cpp soporta aceleracion CUDA, Metal y Vulkan, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido del fichero, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: whisper.cpp (formato nativo GGML); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorkOffline/whisper-large-v3-turbo-ggml (este repo) | no disponible | no disponible | GGML Q5_0 | MIT | Hugging Face (espejo) |
| openai/whisper-large-v3-turbo (original) | no disponible | no disponible | safetensors/PyTorch | MIT | Hugging Face |
| ggerganov/whisper.cpp (conversiones GGML) | no disponible | no disponible | GGML (multiples cuantizaciones) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo sin modificaciones: no aporta mejoras ni correcciones sobre el modelo original; cualquier limitacion de Whisper large-v3-turbo aplica integramente.
- Solo incluye la cuantizacion Q5_0; no hay otras variantes (Q8_0, Q4_0, etc.) en este repositorio.
- La model card no declara la lista de idiomas soportados ni datos de benchmarks; debe consultarse la documentacion del modelo original de OpenAI.
- Riesgo de alucinacion inherente a los modelos ASR de la familia Whisper, especialmente en audio con ruido o silencios largos (caveat conocido de la familia, no documentado especificamente en esta model card).
- La licencia MIT se hereda del modelo original; el autor del espejo indica que el modelo original declara MIT pero no incluye fichero de licencia, y que el `LICENSE` del repositorio es el de OpenAI Whisper.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en una fecha futura respecto a la redaccion habitual de fichas; conviene verificar su vigencia antes de usarlo en produccion.
- No se garantiza soporte ni mantenimiento por parte del autor; la integridad depende del SHA-256 declarado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WorkOffline/whisper-large-v3-turbo-ggml
- Modelo original: https://huggingface.co/openai/whisper-large-v3-turbo
- Conversiones GGML de whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Licencia MIT de OpenAI Whisper: https://github.com/openai/whisper/blob/main/LICENSE
