# PatrykT/whisper.cpp-ggml-mirror

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un espejo sin modificaciones de los pesos de OpenAI Whisper en formato ggml, el formato que consume whisper.cpp. PatrykT lo publica para servir los ficheros de descarga de Local Scribe, una aplicacion Android de transcripcion de voz en el dispositivo. Los modelos originales fueron entrenados por OpenAI y convertidos y cuantizados por el proyecto whisper.cpp; el autor del repositorio solo ha verificado los SHA-256 y los ha subido tal cual.

El contenido abarca varias tallas de la familia Whisper: tiny, tiny.en, base, base.en, small y large-v3-turbo, en cuantizaciones q5_0 y q5_1, ademas del base sin cuantizar. Whisper es un modelo de reconocimiento automatico del habla (ASR) de tipo encoder-decoder transformer, entrenado con 680 000 horas de audio etiquetado o pseudo-etiquetado, y esta pensado para transcripcion multilingue y traduccion de voz a texto.

La relevancia practica del repositorio es de infraestructura: ofrece una copia estable y verificable de los binarios ggml que necesita whisper.cpp, util para aplicaciones que descargan modelos en tiempo de ejecucion y para reproducir entornos sin depender del repositorio original. No aporta mejoras de calidad ni cambios en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), pesos en formato ggml |
| Parametros totales | No disponible en la informacion proporcionada (varia por talla: tiny, base, small, large-v3-turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q5_1 (tiny, tiny.en, base, base.en, small) y q5_0 (large-v3-turbo); base tambien sin cuantizar |
| Idiomas soportados | No disponible en la informacion proporcionada (Whisper es multilingue en las variantes sin sufijo .en) |
| Licencia | MIT |
| Formato de pesos | ggml (.bin), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

Los pesos corresponden a los modelos Whisper de OpenAI, un transformer encoder-decoder disenado para ASR. El encoder procesa espectrogramas mel logaritmicos de 30 segundos de audio y el decoder genera tokens de texto con atencion cruzada sobre la salida del encoder. La conversion a ggml y la cuantizacion (q5_0 y q5_1, ambas de 5 bits) las realizo el proyecto whisper.cpp; este repositorio no ha modificado ningun byte respecto al origen.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos pertenecen a las model cards originales de OpenAI Whisper, no a este espejo. La unica garantia tecnica documentada es la integridad: cada fichero se descargo de la revision `5359861c739e955e79d9a303bcbc70fb988958b1` de `ggerganov/whisper.cpp` y se comprobo contra su SHA-256, que coincide con el object ID de Git LFS del repositorio fuente.

## Capacidades

- Reconocimiento automatico del habla: transcripcion de audio a texto con marcas de tiempo a nivel de segmento.
- Transcripcion multilingue en las variantes sin sufijo `.en`; las variantes `.en` estan especializadas en ingles.
- Traduccion de voz a texto en ingles para audio en otros idiomas (capacidad heredada de Whisper).
- Deteccion de idioma en las variantes multilingues.
- Ejecucion en CPU y en dispositivos moviles gracias al formato ggml y a las cuantizaciones de 5 bits.
- Soporte de voz con actividad y pausas: whisper.cpp gestiona el troceado de audio largo en ventanas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No tiene vision, audio de salida ni modo de pensamiento.

## Casos de uso

- Transcripcion local en Android: Local Scribe descarga `ggml-base.bin` o las variantes q5 desde este repositorio y transcribe en el propio telefono, sin enviar audio a servidores externos.
- Subtitulado de video: generar ficheros de subtitulos con marcas de tiempo usando `ggml-small-q5_1.bin` o `ggml-large-v3-turbo-q5_0.bin` en una pipeline de whisper.cpp.
- Actas de reuniones: transcribir grabaciones de voz con el modelo small o large-v3-turbo en un portatil, priorizando calidad o velocidad segun la talla elegida.
- Prototipado rapido de ASR: usar `ggml-tiny-q5_1.bin` (32 MB) para iterar en pruebas de integracion sin apenas coste de descarga ni de computo.
- Traduccion de voz a texto en ingles: emplear las variantes multilingues para convertir audio en otros idiomas a texto en ingles en flujos de documentacion.
- Despliegue en entornos con red restringida: servir los binarios desde un espejo verificado por SHA-256 cuando no se quiera depender del repositorio original de whisper.cpp.
- Aplicaciones de accesibilidad: dictado y transcripcion en tiempo real en dispositivos de bajos recursos con las variantes tiny o base cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun el fichero: tiny q5_1, unos 32 MB; base q5_1, unos 60 MB; small q5_1, unos 190 MB; large-v3-turbo q5_0, unos 574 MB. Estas cifras son el tamano de los pesos; el consumo en ejecucion es algo mayor por el estado de inferencia y el audio de entrada.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre sirve para las tallas pequenas; para large-v3-turbo conviene disponer de 2 GB o mas. No se dispone de datos de latencia o throughput medidos en la informacion proporcionada.
- Cabe en GPU de consumo: si, todas las tallas, incluidas GTX 1650, RTX 3060 y superiores; tambien funciona en CPU.
- Opciones de despliegue: whisper.cpp (formato nativo), bindings de whisper.cpp para Android, iOS, Python y Rust, y aplicaciones que lo integren como Local Scribe. No es compatible con vLLM, TGI ni Ollama, que esperan otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este espejo (Whisper ggml) | Varia por talla (tiny a large-v3-turbo) | No disponible | ggml | MIT | Hugging Face, espejo verificado |
| openai/whisper (original) | Varia por talla | No disponible | PyTorch (safetensors/bin) | MIT | Hugging Face, repositorio oficial |
| ggerganov/whisper.cpp | Varia por talla | No disponible | ggml | MIT | Hugging Face, fuente de este espejo |
| faster-whisper | Varia por talla | No disponible | CTranslate2 | MIT | Hugging Face, implementacion optimizada |

La diferencia frente al original y frente a whisper.cpp es unicamente de empaquetado e integridad: mismos pesos, mismo formato y misma licencia. faster-whisper es una implementacion alternativa con backend CTranslate2, no un conjunto de pesos distinto.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: no corrige errores, sesgos ni alucinaciones de Whisper; cualquier limitacion del modelo original se hereda intacta.
- Riesgo de alucinacion conocido en ASR: Whisper puede inventar texto en silencios, musica o audio de baja calidad; conviene filtrar con deteccion de voz.
- Las variantes `.en` solo transcriben ingles; las multilingues pueden degradarse en idiomas con pocos datos.
- No hay informacion sobre idiomas soportados ni sobre el contexto en la model card de este repositorio; hay que consultar la documentacion de OpenAI Whisper.
- La licencia MIT se mantiene, pero el credito corresponde a OpenAI y a los autores de whisper.cpp; el autor del espejo no respalda ni certifica el contenido mas alla de la verificacion SHA-256.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; su mantenimiento futuro no esta garantizado.
- No usar este repositorio como fuente de documentacion: para la lista completa de modelos y actualizaciones hay que acudir a `ggerganov/whisper.cpp`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PatrykT/whisper.cpp-ggml-mirror
- Fuente de los ficheros: https://huggingface.co/ggerganov/whisper.cpp
- Revision concreta de origen: https://huggingface.co/ggerganov/whisper.cpp/tree/5359861c739e955e79d9a303bcbc70fb988958b1
- Modelos originales de OpenAI: https://github.com/openai/whisper
- Licencia de OpenAI Whisper: https://github.com/openai/whisper/blob/main/LICENSE
- Proyecto whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Licencia de whisper.cpp: https://github.com/ggml-org/whisper.cpp/blob/927cfce34f31707e17f2bff35c349632fb9e2c3a/LICENSE
