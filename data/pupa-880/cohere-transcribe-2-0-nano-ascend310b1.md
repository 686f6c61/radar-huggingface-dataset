# pupa-880/cohere-transcribe-2.0-nano-ascend310b1

## Resumen

Cohere Transcribe 2.0 Nano para Ascend 310B1 es una adaptación precompilada del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano` (unos 456 M de parámetros) para el acelerador NPU Ascend 310B1 mediante el stack CANN 8.5.0. La publica el usuario pupa-880 y no es un checkpoint de Transformers: el repositorio contiene grafos `.om` ya compilados, tablas de embeddings en FP16 y un runtime Python independiente basado en `pyacl` y NumPy. El objetivo es ejecutar ASR multilingüe con marcas de tiempo a nivel de palabra en hardware de borde Ascend, sin necesidad de PyTorch ni Transformers en el dispositivo.

El modelo subyacente es un encoder-decoder de tipo FastConformer: un encoder de 24 capas y 768 dimensiones que procesa ventanas de 35 segundos (3504 tramas Mel convertidas en 438 tramas de encoder) y un decoder autorregresivo de 4 capas y 1024 dimensiones con atención de 8 cabezas de consulta y 4 de clave-valor. Soporta 14 idiomas con detección automática de lengua, marcas de tiempo nativas a 10 ms y 80 ms, y modos de transcripción `verbatim` y `clean`.

La relevancia de esta ficha es doble: por un lado documenta un caso real de despliegue de un modelo ASR en NPU de borde con cifras medidas en placa (hasta 5,06x de tiempo real en chino), y por otro advierte de que se trata de un artefacto específico de hardware, no de un modelo reutilizable en GPU o CPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder FastConformer (encoder 24 capas, 768 dim; decoder 4 capas, 1024 dim, 8Q/4KV) |
| Parametros totales | Aproximadamente 456 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 35 s por chunk (3504 tramas Mel a 438 tramas de encoder); chunk maximo configurable de 35 s |
| Tipos de cuantizacion | Pesos convertidos a FP16 en grafos estaticos (`force_fp16`); no se distribuyen GGUF ni otras cuantizaciones |
| Idiomas soportados | zh, ja, en, ko, vi, ar, de, el, es, fr, it, nl, pl, pt (14 idiomas, con deteccion automatica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos `.om` precompilados (7 modelos), embeddings `.npy` FP16, cabecera de alineamiento `.npz`; no incluye safetensors ni ONNX |

## Arquitectura y entrenamiento

El modelo base es un encoder-decoder FastConformer orientado a ASR. El encoder consta de 24 capas de 768 dimensiones y se ha troceado en seis grafos estáticos de cuatro capas cada uno para su compilación en el NPU. El decoder es autorregresivo, con 4 capas de 1024 dimensiones, atención con 8 cabezas de consulta y 4 de clave-valor, y una caché KV estática de forma `[512, 4, 4, 128]` que se actualiza token a token en el dispositivo. La adaptación emplea Scaled-RMSNorm, plegado de BatchNorm, un workspace compartido entre grafos y actualizaciones D2D de la caché KV, con parámetros de compilación `force_fp16` y `--disable_reuse_memory=1`.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si hubo fases de RLHF o DPO en el modelo original; la model card de esta adaptación no los detalla. La innovación técnica destacable de esta versión es el pipeline de exportación y compilación a Ascend (ATC), junto con una capa de protección en inferencia: dither determinista de 1e-5 con semilla fija para evitar alucinaciones en silencios digitales puros, cortocircuito cuando el pico de señal es inferior a 1e-6, y un mecanismo de fusión de seguridad ante repeticiones descontroladas del decoder (bloqueos de 48-70 o más tokens, o deriva de baja diversidad a 80 tokens). La alineación de marcas de tiempo se ejecuta en CPU con NumPy.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de lengua.
- Marcas de tiempo nativas a nivel de palabra con granularidad de 10 ms y 80 ms.
- Dos modos de salida: `verbatim` (transcripción literal) y `clean` (texto limpiado).
- Salida opcional en JSON con marcas de tiempo (`--timestamps --json-out`).
- Modo `--ctc-only` para obtener únicamente la salida CTC con alineamientos.
- Procesamiento por chunks de hasta 35 segundos (`--max-chunk-s`).
- Protecciones configurables frente a alucinaciones en silencio y repeticiones del decoder.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado automático de vídeo en borde: el modelo genera marcas de tiempo a nivel de palabra, lo que permite construir ficheros de subtítulos alineados sin un paso posterior de forced alignment. En la placa de referencia, un flujo de subtitulado de 300 segundos de audio chino se completó en 76,215 segundos (3,94x de tiempo real).
- Transcripción de reuniones y notas de voz multilingües: la detección automática de idioma entre 14 lenguas permite procesar grabaciones sin etiquetar la lengua de antemano, útil en entornos corporativos internacionales.
- Despliegue en dispositivos de borde sin GPU: al ejecutarse sobre Ascend 310B1 con un consumo de memoria de aproximadamente 1,55 GiB (849,91 MiB de pesos más 736,40 MiB de workspace), encaja en placas como OrangePi AIpro 20T para asistentes de voz locales.
- Accesibilidad y dictado en tiempo real: con velocidades de 4,58x a 5,06x sobre tiempo real en audio de 10 a 25 segundos, es viable un dictado con latencia baja en un dispositivo empotrado.
- Indexación y búsqueda de archivos de audio: la salida JSON con marcas de tiempo permite segmentar y anotar archivos largos para su posterior búsqueda por texto.
- Transcripción por lotes en entornos con restricciones de privacidad: al no requerir PyTorch ni Transformers y ejecutarse íntegramente en local, el audio no sale del dispositivo, lo que facilita el cumplimiento en sectores regulados.
- Investigación en eficiencia de ASR en NPU: el repositorio incluye los scripts de exportación y compilación en el repositorio de código fuente, lo que sirve como referencia para portar otros modelos Conformer a Ascend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. La model card solo aporta mediciones de latencia y velocidad en placa:

| Prueba | Duracion de audio | Tiempo de transcripcion | Velocidad en tiempo real |
|---|---:|---:|---:|
| Ingles | 10,02 s | 2,187 s | 4,58x |
| Japones | 10,02 s | 2,171 s | 4,61x |
| Chino | 25,02 s | 4,943 s | 5,06x |
| Flujo de subtitulado en chino | 300 s | 76,215 s | 3,94x |

Además, se indica que una carga del modelo tarda 17,835 s y que conviene reutilizar la instancia del motor entre ficheros. Tres muestras públicas de FLEURS (chino, japonés e inglés) coincidieron token a token con una referencia independiente en PyTorch FP32. No se evaluó la precisión en todos los idiomas ni el error de las marcas de tiempo frente a las fronteras oficiales.

## Requisitos de hardware

- NPU Ascend 310B1 con CANN 8.5.0 y HDK 25.2.0; validado en OrangePi AIpro 20T. Otros modelos de Ascend requieren recompilar y volver a validar.
- Memoria en dispositivo: aproximadamente 1,55 GiB entre pesos (849,91 MiB) y workspace compartido (736,40 MiB), más buffers de entrada y salida y memoria de CPU.
- No está pensado para GPU de consumo (RTX 4090, etc.) ni para CPU convencional: los pesos se distribuyen como grafos `.om` específicos del NPU.
- Runtime: Python 3.10.12, NumPy 1.26.4, tokenizers 0.22.2, SoundFile y `acl` (proporcionado por CANN). No requiere PyTorch, Transformers ni torchaudio.
- Despliegue mediante `run.sh` con `uv run --locked`; se puede indicar el script de entorno de CANN con `CANN_ENV` o reutilizar un Python existente con `COHERE_PYTHON`.
- Ejecución secuencial por instancia de motor (workspace compartido); para concurrencia multiproceso se necesitan instancias independientes del modelo.
- Latencia y throughput medidos: de 2,171 s a 76,215 s según duración del audio, con velocidades de 3,94x a 5,06x sobre tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Ascend 310B1, esta ficha) | ~456 M | 35 s por chunk | 14 | Apache 2.0 | Grafos `.om` para Ascend 310B1 |
| CohereLabs/cohere-transcribe-2.0-nano (original) | ~456 M | No disponible en la informacion | 14 | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Artefacto específico de hardware: solo se ha validado en Ascend 310B1 con CANN 8.5.0; no funciona en GPU, CPU ni en otras versiones de Ascend sin recompilación y validación.
- No es un checkpoint de Transformers: no se puede cargar con `from_pretrained` ni con llama.cpp, vLLM, TGI u Ollama.
- No se ha realizado una evaluación de precisión en los 14 idiomas; solo se verificaron tres muestras de FLEURS contra una referencia FP32.
- Las marcas de tiempo se comprobaron como no vacías, monótonas y dentro del rango de audio, pero no se evaluó su error frente a las fronteras oficiales.
- El flujo de subtitulado de 5 minutos solo valida el pipeline, no la calidad de la transcripción.
- Riesgo de alucinación en silencios y de repeticiones del decoder; las protecciones por defecto (dither, cortocircuito de silencio, fusión por repetición) mitigan el problema, pero pueden desactivarse y conviene mantenerlas en producción.
- La caché KV estática de 512 posiciones limita la longitud de secuencia del decoder por chunk.
- La ejecución es secuencial por instancia; el despliegue concurrente exige múltiples copias del modelo en memoria.
- La licencia Apache 2.0 cubre el modelo y esta adaptación, pero CANN y `pyacl` se rigen por sus propios términos y no se distribuyen en el repositorio.
- El autor no es Cohere: se trata de una conversión de la comunidad, no de un binario oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pupa-880/cohere-transcribe-2.0-nano-ascend310b1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Código fuente y reproducción: https://github.com/pupa880/orangepi-ascend310b-asr/tree/main/cohere-transcribe-2-nano
- Repositorio de código fuente (raíz): https://github.com/pupa880/orangepi-ascend310b-asr
