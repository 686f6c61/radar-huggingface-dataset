# WorkOffline/distil-large-v3.5-ggml

## Resumen

distil-large-v3.5-ggml es un espejo (mirror) del repositorio de ficheros GGML para whisper.cpp del modelo Distil-Whisper distil-large-v3.5, publicado por el usuario WorkOffline. No se trata de un modelo nuevo ni de un fine-tune: los bytes son identicos a los del repositorio upstream `distil-whisper/distil-large-v3.5-ggml`, y el unico cambio es el nombre del fichero, que pasa de `ggml-model.bin` a `ggml-distil-large-v3.5.en.bin`. El autor lo mantiene para que su aplicacion WorkOffline pueda descargar los pesos desde un unico punto, fijados a una revision concreta y verificados mediante SHA-256.

El modelo subyacente es Distil-Whisper distil-large-v3.5, desarrollado por Hugging Face. Se trata de una destilacion de Whisper large-v3, orientada a reconocimiento automatico del habla (ASR) en ingles, con una arquitectura encoder-decoder de tipo transformer y aproximadamente la mitad de parametros que el modelo original, lo que reduce la latencia de inferencia manteniendo una calidad cercana. La relevancia de este repositorio es practica: ofrece un artefacto GGML listo para usar con whisper.cpp, con integridad verificable, para aplicaciones de transcripcion local y offline.

Al ser un espejo, toda la documentacion tecnica, benchmarks y limitaciones corresponden al modelo original de distil-whisper; este repositorio no aporta informacion adicional sobre entrenamiento, datos o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper destilado, familia Distil-Whisper) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGML (fichero binario unico; nivel de cuantizacion no especificado en la informacion) |
| Idiomas soportados | ingles (sufijo `.en` en el fichero); resto no disponible |
| Licencia | MIT |
| Formato de pesos | GGML (`ggml-distil-large-v3.5.en.bin`, 1.519.521.155 bytes) |
| Tamano del repositorio | 1,5 GB |
| Modelo base | distil-whisper/distil-large-v3.5 |
| Revision upstream | 960ecb5c2ecfba3ebb9ebe485c1032ec266cf436 |
| SHA-256 | ec2498919b498c5f6b00041adb45650124b3cd9f26f545fffa8f5d11c28dcf26 |

## Arquitectura y entrenamiento

El modelo subyacente es Distil-Whisper distil-large-v3.5, una version destilada de Whisper large-v3. La arquitectura es la de Whisper: un encoder que procesa espectrogramas de audio y un decoder autorregresivo que genera tokens de texto, ambos basados en transformers. La destilacion reduce el numero de capas del decoder respecto al modelo original, lo que disminuye el coste computacional y la latencia a costa de una ligera perdida de precision.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. El repositorio en si no contiene proceso de entrenamiento alguno: es una copia byte a byte del fichero GGML generado por el equipo de distil-whisper para whisper.cpp, con verificacion de integridad mediante SHA-256 y fijacion a una revision concreta del repositorio upstream.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles.
- Conversión de pesos GGML lista para su uso con whisper.cpp, orientada a inferencia local y offline.
- Verificacion de integridad del artefacto mediante SHA-256 y fijacion a una revision upstream concreta.
- No se documentan en la informacion proporcionada capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento.
- Capacidades multilingues: el fichero esta marcado como `.en`, por lo que se orienta a ingles; el soporte de otros idiomas no esta disponible en la informacion.

## Casos de uso

- Transcripcion local offline: integracion del fichero GGML en whisper.cpp para transcribir audio en ingles sin conexion a internet, aprovechando que el artefacto esta verificado por SHA-256.
- Aplicaciones de escritorio con descarga controlada: la app WorkOffline descarga este fichero desde un unico punto fijado a una revision, lo que simplifica la gestion de versiones y la verificacion de integridad en el cliente.
- Subtitulado de video en ingles: generacion de subtitulos a partir de pistas de audio mediante whisper.cpp, con latencia reducida respecto a Whisper large-v3 gracias a la destilacion.
- Pipeline de CI/CD con artefacto reproducible: uso del SHA-256 publicado para validar que el binario descargado coincide con el esperado antes de empaquetarlo en una release.
- Prototipado rapido de ASR en entornos sin GPU dedicada: el formato GGML permite ejecucion en CPU con whisper.cpp, adecuado para pruebas y demos.
- Archivado y espejo de dependencias: mantener una copia estable del modelo para evitar roturas si el repositorio upstream cambia o desaparece.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGML ocupa 1,5 GB en disco; la memoria en ejecucion depende del backend y del nivel de cuantizacion, no especificado en la informacion. Como referencia, el tamano del fichero marca el orden de magnitud de la memoria necesaria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; whisper.cpp permite ejecucion en CPU, lo que amplia la compatibilidad.
- Opciones de despliegue: whisper.cpp (formato nativo GGML). Otras opciones (vLLM, TGI, Ollama, llama.cpp) no estan documentadas para este artefacto en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| distil-large-v3.5-ggml (este repo) | no disponible | no disponible | ingles (`.en`) | MIT | GGML |
| distil-whisper/distil-large-v3.5 | no disponible | no disponible | no disponible | MIT (segun este repo) | safetensors (upstream) |
| Whisper large-v3 | no disponible | no disponible | multilingue | MIT | varios |

No se dispone en la informacion proporcionada de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un espejo, no un modelo entrenado por WorkOffline: cualquier problema de calidad, sesgo o rendimiento proviene del modelo upstream de distil-whisper.
- El sufijo `.en` indica orientacion a ingles; el rendimiento en otros idiomas no esta garantizado ni documentado aqui.
- La licencia MIT se atribuye al modelo original; el repositorio upstream no incluye fichero de licencia segun la model card, por lo que la trazabilidad legal debe verificarse en el repositorio de distil-whisper.
- Riesgo de alucinacion en transcripciones, comun en modelos de la familia Whisper, especialmente con audio ruidoso o silencios largos; no se documenta mitigacion especifica en la informacion.
- No se documentan sesgos conocidos en la informacion proporcionada.
- El nivel de cuantizacion del fichero GGML no se especifica, lo que impide estimar con precision memoria y latencia.
- Al depender de un unico fichero fijado a una revision, las actualizaciones del modelo upstream no se reflejaran automaticamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WorkOffline/distil-large-v3.5-ggml
- Modelo original: https://huggingface.co/distil-whisper/distil-large-v3.5
- Ficheros GGML upstream: https://huggingface.co/distil-whisper/distil-large-v3.5-ggml
