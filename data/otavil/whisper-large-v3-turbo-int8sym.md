# otavil/whisper-large-v3-turbo-int8sym

## Resumen

`otavil/whisper-large-v3-turbo-int8sym` es una conversión a OpenVINO IR del modelo de reconocimiento automático de voz `openai/whisper-large-v3-turbo`, con cuantización INT8 simétrica por canal (`INT8_SYM`) aplicada al codificador y al decodificador. Lo publica el usuario otavil en Hugging Face y está pensado como alternativa directa a `OpenVINO/whisper-large-v3-turbo-int8-ov` en Intel NPU.

El problema que resuelve es concreto: las compresiones INT8 asimétricas publicadas (pesos `u8` con punto cero) se expanden a FP16 al compilarse para la NPU de Intel, de modo que el codificador compilado ocupa 1.320 MiB frente a los 615 MiB de pesos reales. Con pesos `i8` sin punto cero, la NPU mantiene la compresión: 704 MiB para el mismo codificador. En las mediciones del autor, el modelo completo usa 1.357 MiB de memoria de dispositivo NPU frente a 2.073 MiB de la versión asimétrica y 2.284 MiB de la FP16.

Es relevante ahora porque permite ejecutar Whisper large-v3-turbo (reconocimiento multilingüe, incluido turco e inglés) en NPUs integradas de clase portátil con menor huella de memoria y menor latencia, sin cambiar el pipeline de OpenVINO GenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) convertido a OpenVINO IR |
| Parametros totales | no disponible (repo de 0,8 GB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper; el autor evaluó segmentos de 25 s) |
| Tipos de cuantizacion | INT8 simétrico por canal (`INT8_SYM`), solo pesos, sin datos de calibración |
| Idiomas soportados | Multilingüe; la model card destaca turco (`tr`) e inglés (`en`) en las pruebas |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`openvino_encoder_model.xml/.bin`, `openvino_decoder_model.xml/.bin`) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para reconocimiento automático de voz. La conversión parte de `OpenVINO/whisper-large-v3-turbo-fp16-ov` (revisión `0250c28d68c7c10d6b5cb39707e876c0c66ab6f8`) y aplica `nncf.compress_weights(model, mode=nncf.CompressWeightsMode.INT8_SYM)` con `nncf==3.5.0` y `openvino==2026.5.1`.

Solo se comprimen `openvino_encoder_model` y `openvino_decoder_model`: 194 capas de pesos del codificador y 42 del decodificador, todas por canal. El tokenizador, el detokenizador y los ficheros de configuración se copian sin cambios. No se emplean datos de calibración y la conversión es determinista: repetirla produjo ficheros idénticos byte a byte. El script `convert_int8_sym.py` y `requirements-convert.txt` se incluyen en el repositorio. No hay información sobre el entrenamiento original de Whisper large-v3-turbo en la documentación disponible.

## Capacidades

- Transcripción de voz a texto multilingüe, con selección explícita de idioma (`language="<|tr|>"`) y tarea (`transcribe`).
- Traducción de voz a texto mediante el parámetro `task` del pipeline de Whisper.
- Ejecución en Intel NPU mediante `openvino_genai.WhisperPipeline` con dispositivo `"NPU"`.
- Compatibilidad con el ecosistema OpenVINO GenAI y con el formato de entrada de audio a 16 kHz en punto flotante.
- Compilación cacheable en NPU (`CACHE_DIR`) para evitar recompilaciones de varios minutos.
- No dispone de tool calling, modo agente, visión ni audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción en local en portátiles con Intel Core Ultra: el modelo cabe en la NPU con 1.357 MiB de memoria de dispositivo, lo que permite dictado y subtitulado sin ocupar la GPU ni consumir cuota de nube.
- Subtitulado de vídeo en turco e inglés: con 2,50 s por segmento de 25 s en turco y 1,83 s por segmento en inglés sobre NPU, el procesado es más rápido que tiempo real en el hardware medido.
- Atención al cliente con voz en dispositivos de borde: integración en aplicaciones de escritorio que transcriben llamadas o mensajes de voz antes de pasarlos a un LLM.
- Accesibilidad y dictado para usuarios con movilidad reducida: inferencia local sin conexión y con latencia baja en equipos con NPU.
- Pipelines de archivado y búsqueda de audio: transcripción por lotes de grabaciones en turco e inglés para indexación posterior.
- Prototipado de ASR en Windows 11 con OpenVINO: alternativa con menos memoria de dispositivo que la versión INT8 asimétrica oficial cuando el objetivo es desplegar en NPU.

## Benchmarks y rendimiento

Mediciones del autor en Intel Core Ultra 7 265HX con Intel AI Boost NPU, Windows 11, OpenVINO 2026.5.1 y OpenVINO GenAI 2026.5.1 (`WhisperPipeline`, dispositivo `NPU`). Clips: seis segmentos de 25 s de habla leída en turco y cinco en inglés (cuatro de 25 s y uno de 11 s). Ejecuciones en caliente; tiempos medios por segmento.

| Modelo | Memoria NPU (`NPU_DEVICE_ALLOC_MEM_SIZE`) | Turco / 25 s | Inglés / segmento | Diferencia de palabras vs FP16 (tr / en) |
|---|---:|---:|---:|---:|
| `OpenVINO/whisper-large-v3-turbo-fp16-ov` | 2.284 MiB | 3,70 s | 2,63 s | — |
| `OpenVINO/whisper-large-v3-turbo-int8-ov` (`u8` asimétrico) | 2.073 MiB | 2,91 s | 2,23 s | 0,0 % / 0,0 % |
| `otavil/whisper-large-v3-turbo-int8sym` (`i8` simétrico) | 1.357 MiB | 2,50 s | 1,83 s | 0,3 % / 0,0 % |

La única diferencia de palabras se produjo en el corte duro de un segmento de 25 s ("Mart ayıran" → "Mart ayı"); también difirieron dos comas. El autor advierte de que es una muestra pequeña de habla leída y no un benchmark de WER. No se han publicado resultados de benchmarks estándar (WER en Common Voice, FLEURS, MMLU u otros) en la información disponible.

## Requisitos de hardware

- Memoria NPU: 1.357 MiB de memoria de dispositivo asignada en la configuración medida; el codificador compilado ocupa 704 MiB.
- Memoria en disco: repositorio de 0,8 GB.
- GPU/CPU recomendadas: Intel NPU (Intel AI Boost) es el objetivo principal; Intel GPU y CPU no se han evaluado con este modelo según la model card.
- Hardware de referencia: Intel Core Ultra 7 265HX con NPU Intel AI Boost, Windows 11.
- Cabe en portátiles de consumo con NPU Intel; no hay datos para GPU convencionales (NVIDIA, AMD) porque el formato es OpenVINO IR.
- Despliegue: `openvino_genai.WhisperPipeline` con dispositivo `NPU`; se recomienda `CACHE_DIR` para reutilizar la compilación, que tarda varios minutos la primera vez.
- Latencia medida: 2,50 s por segmento de 25 s en turco y 1,83 s por segmento en inglés (media en caliente).
- Throughput: no disponible de forma agregada.

## Comparativa con modelos similares

| Modelo | Formato y cuantización | Memoria NPU | Turco / 25 s | Inglés / segmento | Licencia |
|---|---|---:|---:|---:|---|
| `otavil/whisper-large-v3-turbo-int8sym` | OpenVINO IR, INT8 simétrico `i8` | 1.357 MiB | 2,50 s | 1,83 s | MIT |
| `OpenVINO/whisper-large-v3-turbo-int8-ov` | OpenVINO IR, INT8 asimétrico `u8` | 2.073 MiB | 2,91 s | 2,23 s | MIT |
| `OpenVINO/whisper-large-v3-turbo-fp16-ov` | OpenVINO IR, FP16 | 2.284 MiB | 3,70 s | 2,63 s | MIT |

Los tres derivan de `openai/whisper-large-v3-turbo` (MIT) y comparten arquitectura y calidad de referencia; las diferencias están en la memoria de dispositivo y la latencia en NPU. No hay datos de comparación con modelos ASR de otros ecosistemas (por ejemplo, formatos GGUF de whisper.cpp) en la información disponible.

## Limitaciones y advertencias

- Puede alucinar texto en silencios o ruido, igual que Whisper large-v3-turbo.
- La calidad varía según idioma, acento y condiciones de grabación; el autor solo aporta evidencia cualitativa en turco e inglés.
- La compresión INT8 puede alterar palabras poco frecuentes y la puntuación respecto a FP16 (0,3 % de diferencia de palabras en la muestra turca).
- Las mediciones provienen de una muestra pequeña de habla leída y no sustituyen una evaluación de WER; hay que evaluar con audio propio antes de fiarse.
- Otras generaciones de NPU, controladores o versiones de OpenVINO pueden comportarse de forma distinta.
- Intel GPU y CPU no se han evaluado con este modelo.
- La primera compilación en NPU tarda varios minutos; sin `CACHE_DIR` se repite.
- Licencia MIT con aviso de copyright de OpenAI; el texto completo está en el fichero `LICENSE`. NNCF y OpenVINO son software Apache-2.0 y no se incluyen en el repositorio.
- No hay soporte de tool calling, agentes ni otras modalidades; es únicamente un modelo ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/otavil/whisper-large-v3-turbo-int8sym
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Fuente FP16 en OpenVINO: https://huggingface.co/OpenVINO/whisper-large-v3-turbo-fp16-ov
- Alternativa INT8 asimétrica oficial: https://huggingface.co/OpenVINO/whisper-large-v3-turbo-int8-ov
- Repositorio del modelo: https://huggingface.co/otavil/whisper-large-v3-turbo-int8sym/tree/main
