# SIXlabdesign/ccvox-seaco-paraformer-zh

## Resumen

ccvox-seaco-paraformer-zh es una conversión a Core ML del modelo SeACo-Paraformer de Tongyi Lab (FunASR), un reconocedor de voz no autorregresivo especializado en mandarín con soporte de mezcla de inglés y decodificación con hotwords. El modelo original se distribuye en ModelScope bajo el identificador `iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch`, y esta versión ha sido convertida por Sixlab para ccVox, una aplicación nativa de dictado para macOS.

La relevancia de esta ficha reside en que empaqueta un ASR de calidad de producción en formato Core ML, ejecutable de forma local en Apple Silicon sin dependencias de Python ni de servidores externos. Se ofrecen dos variantes: FP32 (unos 930 MB) y 8 bits con cálculo en FP32 (unos 240 MB), ambas con idéntico resultado en las pruebas del autor. El modelo no incluye puntuación; esta se delega al modelo complementario ccvox-ct-punc-zh.

La arquitectura es un encoder de 50 capas con decoder no autorregresivo basado en CIF (Continuous Integrate-and-Fire) y un sesgo de decodificación SeACo para hotwords. La longitud de audio está limitada a unos 3 minutos por invocación (3000 frames de características), y el modelo está pensado para ejecutarse con `MLComputeUnits.cpuOnly` para evitar recompilaciones de GPU por formas variables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 50 capas + decoder no autorregresivo con CIF y sesgo SeACo para hotwords (Paraformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 3000 frames de características (unos 3 minutos de audio por invocación) |
| Tipos de cuantizacion | FP32 (variante `original/`) y 8 bits lineal simétrica con cálculo FP32 (variante `8bit/`) |
| Idiomas soportados | chino (mandarín) e inglés (mezcla intra-frase) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`); vocabulario en `tokens.json`, estadísticas CMVN en `am.mvn`, segmentación inglesa en `seg_dict` |

## Arquitectura y entrenamiento

El modelo es un Paraformer con mecanismo SeACo (Semantic-Aware Contextual), una variante no autorregresiva que predice todos los tokens de una secuencia en paralelo. El encoder procesa características Kaldi fbank de 80 bins con LFR 7/6 y CMVN, generando representaciones de 512 dimensiones y pesos CIF que determinan cuántos frames acústicos corresponden a cada token. El decoder incorpora el sesgo SeACo, que permite inyectar hotwords (nombres propios, términos técnicos) mediante un `HotwordEncoder` basado en LSTM que produce embeddings de 512 dimensiones alineados con la secuencia acústica.

La conversión a Core ML mantiene el cálculo en FP32 en ambas variantes porque el encoder de 50 capas desborda en FP16. La variante de 8 bits solo cuantiza los pesos (almacenamiento), no la computación. El modelo opera con batch 1 y sin padding: las máscaras de atención se derivan de las formas de entrada, lo que permite longitudes flexibles. Los scripts de conversión (`convert.py`, `quantize.py`, `verify.py`, `package.py`) están publicados en el repositorio ccVox bajo `Tools/paraformer`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento de voz en mandarín con salida de caracteres chinos y soporte de mezcla intra-frase con inglés.
- Decodificación con hotwords: permite sesgar el reconocimiento hacia nombres propios, identificadores y términos técnicos definidos por el usuario.
- Manejo de palabras en inglés que se descomponen en word pieces (por ejemplo, "Claude" → `c@@ la@@ u@@ de`), con limitaciones en la sustitución mediante hotwords alineados por sílabas.
- Procesamiento de audio de hasta unos 3 minutos por invocación (3000 frames de características); audios más largos requieren segmentación.
- Ejecución local en macOS sobre Apple Silicon mediante Core ML, sin dependencia de servicios en la nube.
- No incluye puntuación ni capitalización; estas funciones se delegan al modelo complementario `ccvox-ct-punc-zh`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.

## Casos de uso

- Dictado local en macOS: integración en aplicaciones nativas mediante Core ML para transcribir voz a texto en mandarín sin enviar audio a servidores, gracias a la variante de 8 bits (240 MB) que reduce el espacio en disco y el tiempo de carga.
- Reconocimiento de nombres propios y jerga técnica: uso de hotwords para sesgar la decodificación hacia identificadores de código, marcas o terminología de dominio, con la salvedad de que los términos en inglés muy fragmentados en word pieces pueden no alinearse bien.
- Transcripción de reuniones cortas: procesamiento de segmentos de hasta 3 minutos con una latencia de unos 290 ms por frase de 4 a 8 segundos en un Apple M3, adecuado para notas de voz y actas breves.
- Subtitulado de contenido en mandarín con mezcla de inglés: útil para vídeos o pódcasts donde el hablante alterna entre chino e inglés, aceptando un CER del 7,6 % en la mezcla según las pruebas del autor.
- Prototipado de asistentes de voz en el ecosistema Apple: al estar en Core ML, se puede integrar en apps de iOS y macOS con Swift (`ccVoxCore`) sin necesidad de un backend Python.
- Investigación en ASR no autorregresivo: la conversión permite comparar el comportamiento de Paraformer con SeACo frente a modelos autorregresivos en entornos Apple, reutilizando los scripts de conversión y verificación publicados.
- Automatización de accesibilidad: dictado por voz para usuarios con movilidad reducida en aplicaciones de escritorio, con ejecución totalmente offline y sin cuotas de API.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las mediciones del autor sobre 10 frases en chino y 10 frases mixtas chino-inglés, con un solo hablante y un Apple M3, usando el vocabulario como hotwords. Con solo 10 frases, un carácter de diferencia altera el CER en aproximadamente 0,8 puntos porcentuales.

| Variante | CER chino | CER mixto | Tiempo por frase (4–8 s de audio) |
|---|---|---|---|
| `original/` (FP32) | 0,5 % | 7,6 % | 290 ms |
| `8bit/` | 0,5 % | 7,6 % | 290 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; el modelo se ejecuta en memoria unificada de Apple Silicon. El repositorio ocupa 1,2 GB y las variantes pesan aproximadamente 930 MB (FP32) y 240 MB (8 bits).
- GPU recomendadas: no se requieren GPU dedicadas; el modelo está diseñado para ejecutarse con `MLComputeUnits.cpuOnly` en Apple Silicon (probado en Apple M3). No se documenta soporte para A100, H100 ni RTX 4090, al ser un formato Core ML orientado a macOS.
- Cabe en cualquier Mac con Apple Silicon; no se documenta compatibilidad con GPUs de consumo x86 ni con CUDA.
- Opciones de despliegue: Core ML en macOS/iOS mediante Swift (`ccVoxCore`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: unos 290 ms por frase de 4–8 segundos de audio en Apple M3, según las mediciones del autor; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ccvox-seaco-paraformer-zh | no disponible | hasta ~3 min por invocación | zh, en (mezcla) | Apache 2.0 | Core ML |
| ccvox-qwen3-asr-0.6b | 0,6 B (según nombre) | no disponible | zh, en (mezcla con nombres en inglés) | no disponible en la información | Core ML (según el enlace) |
| SeACo-Paraformer original (FunASR) | no disponible | no disponible | zh, en | Apache 2.0 | PyTorch |

El modelo complementario `ccvox-qwen3-asr-0.6b` se recomienda en la propia model card para mezcla de chino con nombres propios en inglés, donde el Paraformer fragmenta los términos en excesivos word pieces. El SeACo-Paraformer original de FunASR es la referencia de calidad: la variante FP32 de esta conversión produce texto idéntico en todas las grabaciones de referencia, mientras que la de 8 bits puede diferir en alguna palabra en habla mixta rápida.

## Limitaciones y advertencias

- El modelo no genera puntuación ni mayúsculas; requiere el modelo complementario `ccvox-ct-punc-zh` para texto legible.
- Los términos en inglés que se fragmentan en muchos word pieces (por ejemplo, "Claude" → `c@@ la@@ u@@ de`) no se pueden corregir eficazmente mediante hotwords alineados por sílabas; para esos casos se recomienda `ccvox-qwen3-asr-0.6b`.
- La variante de 8 bits puede producir diferencias puntuales en habla mixta rápida respecto a FunASR, aunque coincide en las grabaciones limpias de referencia.
- El audio debe segmentarse en fragmentos de hasta unos 3 minutos (3000 frames); no se admite entrada de mayor duración en una sola invocación.
- El cálculo debe mantenerse en FP32: FP16 desborda en el encoder de 50 capas, lo que limita optimizaciones de precisión mixta.
- Se recomienda `MLComputeUnits.cpuOnly`; el uso de GPU provoca recompilaciones por formas variables y degrada el rendimiento.
- Las mediciones de CER se basan en solo 10 frases de un único hablante, por lo que la variabilidad estadística es alta (aproximadamente 0,8 puntos por carácter).
- No se documentan sesgos específicos, pero al ser un modelo entrenado principalmente en mandarín, el rendimiento en otras variedades dialectales o en inglés puro no está caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo original es obra de Tongyi Lab / FunASR y este repositorio solo realiza la conversión; conviene conservar la atribución.

## Enlaces

- Hugging Face: https://huggingface.co/SIXlabdesign/ccvox-seaco-paraformer-zh
- Modelo original en ModelScope: https://modelscope.cn/models/iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch
- Modelo de puntuación complementario: https://huggingface.co/SIXlabdesign/ccvox-ct-punc-zh
- Alternativa para mezcla con nombres en inglés: https://huggingface.co/SIXlabdesign/ccvox-qwen3-asr-0.6b
