# VocaHQ/whisperkit-coreml

## Resumen

VocaHQ/whisperkit-coreml es un repositorio de modelos de reconocimiento automatico del habla (ASR) de Whisper convertidos al formato CoreML para WhisperKit, de modo que se ejecutan en dispositivo sobre Apple Silicon (Neural Engine) sin conexion y sin que el audio salga del Mac. Lo mantiene VocaHQ, el equipo detras de VocaMac, una aplicacion de dictado para macOS de codigo abierto, y el repositorio sigue el mismo esquema de carpetas que argmaxinc/whisperkit-coreml: una carpeta por modelo con tokenizer y configuraciones incluidas.

El repositorio contiene dos variantes. La principal, `vocahq_voca-hinglish_820MB`, es una conversion del fine-tune Oriserve/Whisper-Hindi2Hinglish-Apex (Whisper large-v3-turbo ajustado sobre unas 700 horas de hindi con acento indio y ruido), cuantizada a 8 bits con palettization k-means y un peso de 824 MB. La segunda, `whisper-medium-hindi-hinglish`, es una conversion fp16 de Whisper medium (1,53 GB) derivada de shujaAK/whisper-medium-hindi-hinglish-asr-fine-tuned.

Su relevancia es practica: cubre el caso de dictado con code-switching hindi-ingles (Hinglish) en local, con licencia Apache-2.0, y demuestra que un Whisper large-v3-turbo cuantizado a 8 bits conserva casi exactamente la calidad del fp16 (0,9 % de WER relativo) ocupando menos de 1 GB. No es un modelo nuevo entrenado desde cero, sino una distribucion de inferencia optimizada para hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (32 capas de encoder, 4 capas de decoder) en la variante principal; Whisper medium en la segunda |
| Parametros totales | no disponible (large-v3-turbo y medium, sin recuento publicado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la card) |
| Tipos de cuantizacion | 8 bits con palettization uniforme k-means (encoder y decoder); mel spectrogram en fp16; la variante medium en fp16 |
| Idiomas soportados | Hindi (Devanagari o romanizado) e ingles, incluido code-switching; no soporta otras lenguas indias |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML (`.mlpackage`/`.mlmodelc` para WhisperKit), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La variante principal parte de Oriserve/Whisper-Hindi2Hinglish-Apex, un fine-tune de Whisper large-v3-turbo sobre aproximadamente 700 horas de audio hindi ruidoso con acento indio. Whisper large-v3-turbo mantiene el encoder completo de large-v3 (32 capas) y reduce el decoder a 4 capas, lo que baja el coste de decodificacion manteniendo la calidad del encoder. El objetivo del fine-tune es transcribir hindi en escritura romana (Hinglish) cuando se decodifica con `language: "en"`, en lugar de producir Devanagari o traducir al ingles.

VocaHQ no reentrena: convierte los pesos a CoreML con whisperkittools y aplica palettization uniforme de 8 bits (k-means) sobre encoder y decoder, dejando el mel spectrogram en fp16. La receta de bits mixtos de Argmax se probo primero y fallo en este modelo. Una version a 6 bits se descarto por degradar el WER un 3,4 % frente a fp16. La fidelidad de la compresion se valido contra la conversion fp16 CoreML sin cuantizar sobre 60 clips del test FLEURS `hi_in`: 0,9 % de WER relativo, 0,3 % de CER, 48 de 60 transcripciones identicas y PSNR de 53,2 dB en encoder y 32-34 dB en decoder (el decoder fp16 obtiene 34,3 dB).

## Capacidades

- Transcripcion de voz a texto en hindi, ingles y mezcla de ambos en una misma frase (code-switching).
- Salida en Hinglish (hindi en alfabeto latino) con la variante `vocahq_voca-hinglish_820MB` forzando `language: "en"`.
- Salida en Devanagari o en ingles con la variante `whisper-medium-hindi-hinglish` (`language: "hi"` o autodeteccion).
- Inferencia 100 % en dispositivo sobre Neural Engine de Apple Silicon, sin conexion y sin enviar audio a servidores.
- Integracion nativa con WhisperKit y la aplicacion VocaMac; tambien cargable desde cualquier app basada en WhisperKit.
- Sin soporte de tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion; es un modelo ASR puro.

## Casos de uso

- Dictado en macOS para usuarios bilingues hindi-ingles: VocaMac carga `vocahq_voca-hinglish_820MB`, fija el decoder en `en` y escribe lo dictado en Hinglish tal como se teclea en mensajeria, con procesamiento local.
- Notas de voz y reuniones en entornos con ruido y acento indio: el fine-tune se entreno sobre unas 700 horas de audio ruidoso, lo que lo hace adecuado para grabaciones de movil o llamadas.
- Aplicaciones de productividad con requisitos de privacidad: al ejecutarse en Neural Engine sin red, encaja en sectores donde el audio no puede salir del dispositivo (salud, legal, banca).
- Subtitulado y transcripcion de contenido en Hinglish para plataformas de video, usando la salida romana directamente sin postprocesado de transliteracion.
- Prototipado rapido de ASR en apps Swift: el paquete argmax-oss-swift permite cargar el modelo con `WhisperKitConfig` y transcribir en pocas lineas.
- Despliegue offline en portatiles Apple Silicon para trabajo de campo o entornos sin conectividad, descargando previamente la carpeta con `hf download` y apuntando `modelFolder` al directorio local.
- Transcripcion con formato Devanagari para documentos formales en hindi, usando la variante medium en lugar de la Hinglish.

## Benchmarks y rendimiento

Datos publicados en la model card. El WER de Oriserve corresponde al modelo original sin cuantizar; las metricas de fidelidad comparan la conversion 8 bits con la conversion fp16 CoreML.

| Metrica | Resultado |
|---|---|
| WER FLEURS `hi_in` (original, Oriserve) | 29,8 % |
| WER Common Voice 20 Hindi (original, Oriserve) | 36,0 % |
| WER de la version 8 bits frente a fp16 | 0,9 % |
| CER de la version 8 bits frente a fp16 | 0,3 % |
| Transcripciones identicas (60 clips FLEURS) | 48 / 60 |
| PSNR encoder frente a PyTorch | 53,2 dB |
| PSNR decoder frente a PyTorch | 32-34 dB (fp16: 34,3 dB) |
| WER de la version 6 bits (descartada) | 3,4 % frente a fp16 |

## Requisitos de hardware

- Hardware: Apple Silicon M1 o superior; mismo soporte de dispositivo que `openai_whisper-large-v3-v20240930_626MB`.
- Memoria: la primera compilacion CoreML para Neural Engine alcanzo un pico de 3,1 GB en un M1 Pro, principalmente en `ANECompilerService` de macOS; las cargas posteriores usan la cache de compilacion y tardan segundos.
- Tiempo de primera carga: unos 5 minutos en M1 Pro por la compilacion del modelo palettizado.
- Tamano en disco: 824 MB (variante Hinglish 8 bits) y 1,53 GB (variante medium fp16).
- Despliegue: WhisperKit mediante el paquete argmax-oss-swift; descarga previa con `hf download` para uso offline o empaquetado.
- GPU NVIDIA, vLLM, llama.cpp, Ollama y TGI no son compatibles: el formato es CoreML y esta pensado para Neural Engine.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VocaHQ/whisperkit-coreml (Hinglish 8 bits) | Whisper large-v3-turbo | no disponible | hi, en, code-switching | Apache-2.0 | CoreML |
| Oriserve/Whisper-Hindi2Hinglish-Apex | Whisper large-v3-turbo | no disponible | hi, en, code-switching | Apache-2.0 | safetensors/PyTorch |
| shujaAK/whisper-medium-hindi-hinglish-asr-fine-tuned | Whisper medium | no disponible | hi, en | no disponible | safetensors/PyTorch |
| argmaxinc/whisperkit-coreml (openai_whisper-large-v3) | Whisper large-v3 | no disponible | multilingue | MIT (Whisper) | CoreML |

La ventaja frente al modelo original de Oriserve es el despliegue en dispositivo con un 0,9 % de WER adicional y menos de 1 GB de descarga; frente a Whisper large-v3 estandar, la especializacion en Hinglish y el menor tamano, a costa de perder cobertura multilingue.

## Limitaciones y advertencias

- La romanizacion es informal y variable (`nahi`/`nahin`, `thik`/`theek`); no sigue un esquema estandar de transliteracion.
- Puede emitir palabras o frases sueltas en Devanagari aunque se pida salida romana.
- Bucles del decoder: como otros Whisper, puede repetir una frase o un token al final de una locucion larga, a veces en alfabetos no relacionados. VocaMac detecta y filtra estos bucles; si se usa el modelo directamente hay que filtrar caracteres fuera de latin y Devanagari.
- Solo hindi e ingles; no soporta otras lenguas indias.
- El decodificador debe fijarse en `language: "en"` con deteccion de idioma desactivada para obtener Hinglish; con `hi` o autodeteccion cae a Devanagari o traduce al ingles.
- La primera carga exige compilacion CoreML de varios minutos y un pico de 3,1 GB de memoria.
- Dependencia exclusiva de Apple Silicon: no hay ruta de inferencia en GPU NVIDIA ni en CPU convencional.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Oriserve y de Whisper.
- Riesgo de alucinacion en audio de baja calidad o silencios, comun en modelos Whisper; no disponible informacion especifica de sesgos mas alla de los del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VocaHQ/whisperkit-coreml
- Modelo base principal: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Apex
- Modelo base secundario: https://huggingface.co/shujaAK/whisper-medium-hindi-hinglish-asr-fine-tuned
- WhisperKit (argmax-oss-swift): https://github.com/argmaxinc/argmax-oss-swift
- Herramientas de conversion whisperkittools: https://github.com/argmaxinc/whisperkittools
- Repositorio de referencia de modelos CoreML: https://huggingface.co/argmaxinc/whisperkit-coreml
- Aplicacion VocaMac: https://vocamac.com
