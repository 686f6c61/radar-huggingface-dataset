# sairaph-official/cohere-transcribe-2.0-nano-f5426b1

## Resumen

Cohere Transcribe 2.0 nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por CohereLabs, disenado para transcripcion de audio en ingles con puntuacion y en ventanas de 30 segundos. Esta ficha concreta es una conversion del modelo original al formato `.litertlm` de LiteRT-LM y MediaPipe, realizada por el usuario sairaph-official para su uso en la aplicacion ASR Server. El archivo resultante ocupa 451 MB y esta pensado para inferencia en dispositivo (on-device), tanto en movil como en servidor.

La relevancia de esta version radica en su empaquetado: un unico archivo `.litertlm` que integra el modelo cuantizado a int8 y que puede ejecutarse en CPU de un Pixel 11 Pro con Android 17 o en un servidor x86-64 con Ubuntu 24.04, sin necesidad de GPU. El modelo base es CohereLabs/cohere-transcribe-2.0-nano, y esta conversion mantiene los pesos byte a byte identicos al original de litert-community, anadiendo solo una nota en el README.

La licencia es Apache 2.0, lo que facilita su uso comercial. El modelo solo soporta ingles (aunque el modelo fuente declara 14 idiomas, este archivo concreto esta fijado a ingles en el momento de su creacion). No se dispone de informacion sobre el numero de parametros ni la longitud de contexto del modelo original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Cohere Transcribe 2.0 nano, tipo Whisper en LiteRT-LM) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | int8 (archivo `.litertlm` de 451 MB) |
| Idiomas soportados | Ingles (el modelo fuente declara 14 idiomas, pero este archivo esta fijado a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / MediaPipe) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la informacion proporcionada. La conversion utiliza el tipo de modelo Whisper de LiteRT-LM, lo que sugiere una arquitectura encoder-decoder basada en transformer orientada a ASR. El proceso de conversion se realizo con la herramienta hf-to-litertlm (commit `3c4dc07`), que reconstruye el modelo en PyTorch plano sobre los pesos del checkpoint original y genera un grafo int8. La verificacion indica que las diferencias con la implementacion en transformers son minimas: 3.4e-7 en la salida del encoder y 1.82e-5 en los logits del decoder, con el mismo argmax en cada posicion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La conversion elimina las cabezas CTC y de limites (boundary heads) del modelo fuente, por lo que no se generan marcas de tiempo por palabra.

## Capacidades

- Transcripcion de voz a texto en ingles con puntuacion.
- Procesamiento de audio en ventanas de 30 segundos.
- Ejecucion en CPU en dispositivos moviles (Pixel 11 Pro con Android 17) y en servidores x86-64 (Ubuntu 24.04).
- Integracion con MediaPipe `AudioTranscriber` (Python) y con LiteRT-LM `omni_runner`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje general).
- No soporta agentes ni razonamiento multi-paso.
- No soporta otros idiomas en este archivo concreto (solo ingles).
- No genera marcas de tiempo por palabra.
- No se ha probado en GPU, iOS ni MediaPipe fuera de Linux.

## Casos de uso

- Transcripcion de reuniones en ingles: el modelo puede procesar audio en ventanas de 30 segundos y generar texto con puntuacion, adecuado para actas o resumenes posteriores en entornos corporativos.
- Subtitulado de videos en ingles: al ejecutarse en CPU y en un archivo de 451 MB, puede integrarse en pipelines de postproduccion para generar subtitulos automaticos sin depender de servicios en la nube.
- Asistentes de voz en dispositivos moviles: su formato `.litertlm` y su ejecucion en CPU de un Pixel 11 Pro lo hacen adecuado para aplicaciones Android que requieran transcripcion local sin conexion.
- Transcripcion en servidores de bajo coste: al funcionar en CPU x86-64 con MediaPipe, puede desplegarse en servidores sin GPU para procesar lotes de audio en ingles.
- Accesibilidad para personas con discapacidad auditiva: permite transcribir conversaciones o contenido audiovisual en tiempo casi real en dispositivos locales.
- Analisis de llamadas de atencion al cliente: puede transcribir grabaciones de llamadas en ingles para su posterior analisis de calidad o extraccion de informacion, con la ventaja de que los datos no salen del dispositivo o servidor local.
- Prototipado rapido de aplicaciones ASR: al ser un archivo unico y ligero, facilita la experimentacion en entornos de desarrollo con MediaPipe o LiteRT-LM.

## Benchmarks y rendimiento

| Dispositivo y runtime | Audio | Tasa de error de palabra (WER) |
|---|---|---|
| Servidor Ubuntu CPU (Intel Xeon Platinum 8488C, 16 vCPUs), MediaPipe 1.2.0 | 73 clips de LibriSpeech dev-clean (1.6–29.4 s cada uno, 481.0 s en total) | 2.78% (32 errores en 1,150 palabras) |
| Mismo servidor | 3 archivos de 59.6–70.1 s (clips consecutivos con 0.3 s de separacion, una llamada a transcribe por archivo) | 2.01% (9 errores en 448 palabras) |
| Pixel 11 Pro CPU (Android 17), LiteRT-LM v0.19.0 | Los primeros 3 de los 73 clips | 0% (las 3 transcripciones coinciden con la referencia) |

En el servidor Ubuntu, las 73 llamadas a transcribe tardaron 93.8 s en total. La velocidad aun se esta ajustando. Frente al modelo fuente en transformers (greedy, float32, mismo prompt en ingles), en los primeros 8 de los 73 clips, 7 transcripciones son identicas y el clip de 29.4 s difiere en 3 ediciones de palabra respecto a la transcripcion de 66 palabras del modelo fuente.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo esta disenado para ejecucion en CPU.
- GPU recomendadas: no se ha probado en GPU; el modelo esta optimizado para CPU.
- Cabe en GPU consumer: no se ha probado, pero al ser un archivo de 451 MB, cabria en cualquier GPU consumer si se adaptara el runtime.
- Opciones de despliegue: MediaPipe 1.2.0 (Python) con `AudioTranscriber`, LiteRT-LM v0.19.0 con `omni_runner`, y el exporter `asr/export_cohere_asr_v2.py` de hf-to-litertlm para generar archivos en otros idiomas.
- Latencia y throughput: en el servidor Ubuntu, 73 llamadas a transcribe sobre 481 s de audio tardaron 93.8 s en total (aproximadamente 5.1x tiempo real). En el Pixel 11 Pro no se proporciona una cifra de velocidad.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El modelo fuente CohereLabs/cohere-transcribe-2.0-nano es la referencia directa, pero no se detallan sus especificaciones ni su rendimiento frente a alternativas. No disponible.

## Limitaciones y advertencias

- Solo soporta ingles en este archivo concreto; para otros idiomas del modelo fuente (14 en total) es necesario generar un nuevo archivo con la opcion `--language` del exportador.
- No genera marcas de tiempo por palabra, ya que las cabezas CTC y de limites no se exportaron.
- No se ha probado en GPU, iOS ni MediaPipe fuera de Linux; no hay cifras de velocidad en movil.
- Si se configura un idioma de sesion en LiteRT-LM (incluso `en`), la sesion Whisper reconstruye el prompt con tokens de control que no existen en el tokenizador de este archivo (sin `<|translate|>`), cayendo en la tabla de idiomas de Whisper con IDs fuera del vocabulario de 16,384 tokens. Se debe dejar el idioma de sesion sin establecer.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada, pero es un riesgo inherente a los modelos ASR en condiciones de audio ruidoso o acentos no representados.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se deben respetar los terminos del modelo original y la atribucion correspondiente.
- El modelo esta pensado para ventanas de 30 segundos; audios mas largos requieren segmentacion manual o el uso de archivos compuestos con llamadas sucesivas.

## Enlaces

- Hugging Face: https://huggingface.co/sairaph-official/cohere-transcribe-2.0-nano-f5426b1
- Modelo original en litert-community: https://huggingface.co/litert-community/cohere-transcribe-2.0-nano/tree/f5426b1e94ab3f4db66fda8fcbe473b39b5b6e4a
- Modelo base CohereLabs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Notas del conversor (ruta ASR): https://github.com/john-rocky/hf-to-litertlm/blob/3c4dc07bd240fc003ab346ead7dfa27185c8484c/docs/asr-route.md#cohere-transcribe-2-cohere_asr_v2-the-whisper-type
- Dataset de evaluacion LibriSpeech dummy: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
