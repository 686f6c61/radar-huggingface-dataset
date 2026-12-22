# SEAStudio/FireRedASR2-AED-CoreML

## Resumen

FireRedASR2-AED-CoreML es una conversión no oficial a Core ML de los modelos FireRedASR2-AED (reconocimiento automático de voz en mandarín e inglés) y FireRedPunc (puntuación), ambos desarrollados por FireRedTeam. El paquete está publicado por SEAStudio y está pensado para dictado en local en macOS 15 o superior sobre Apple Silicon. Es el motor que hay detrás de la entrada por voz de BearSpark (熊熊注音), un método de entrada con Zhuyin para macOS.

La conversión mantiene la arquitectura original: un codificador Conformer que se ejecuta en el Neural Engine y un decodificador Transformer con caché K/V en estado de Core ML que se ejecuta en CPU. Los pesos están cuantizados a int8 (simétrico lineal por canal) y el cálculo se realiza en float16. El paquete incluye además un modelo BERT de puntuación que inserta signos de puntuación (coma, punto, interrogación y exclamación) sobre la salida del reconocedor.

Su relevancia actual radica en que permite reconocimiento de voz y puntuación completamente en local, sin conexión y con un consumo de memoria de entre 100 y 250 MB, con latencias de aproximadamente 0,35 s para 5 s de audio y 4,1 s para 52 s de audio medidas en un M4 Pro. No está afiliado ni respaldado por FireRedTeam ni por Xiaohongshu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (codificador) + Transformer (decodificador) + BERT (puntuación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entradas fijas de 10, 20, 30 y 60 s de audio) |
| Tipos de cuantizacion | int8 simétrico lineal por canal; cálculo en float16 |
| Idiomas soportados | chino mandarín (simplificado) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage en .zip); encoder 733 MB, decoder 341 MB, punc 91 MB |
| Tamano del repo | 1,2 GB |
| Plataforma | macOS 15 o superior, Apple Silicon |
| Libreria | coreml |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo original FireRedASR2-AED emplea un codificador Conformer y un decodificador Transformer con decodificación voraz (greedy). En esta conversión, el codificador se ejecuta en el Neural Engine y el decodificador en CPU, manteniendo la caché clave/valor en el estado de Core ML (`k_cache`, `v_cache`). Cada paquete es multifunción y almacena los pesos una sola vez para las cuatro longitudes de entrada fijas (10, 20, 30 y 60 segundos, en tramas de 10 ms); las características se rellenan hasta la siguiente longitud y se pasa una máscara, y el audio más largo se trocea en piezas.

La entrada son características fbank de Kaldi de 80 bins sobre audio mono a 16 kHz a escala int16, con ventana de 25 ms y desplazamiento de 10 ms, seguidas de la normalización CMVN incluida en `cmvn.txt`. La salida del reconocedor son identificadores de token del vocabulario `dict.txt` (con `<sos>` = 3 y `<eos>` = 4), en chino simplificado y con el inglés en mayúsculas y sin puntuación; a continuación, FireRedPunc recibe los tokens BERT y asigna uno de ninguno, coma, punto, interrogación o exclamación tras cada token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático de voz en chino mandarín simplificado e inglés.
- Inserción de puntuación (coma, punto, signo de interrogación y signo de exclamación) mediante un modelo BERT independiente.
- Ejecución completamente en local en Apple Silicon, con codificador en Neural Engine y decodificador en CPU.
- Procesamiento de audio en cuatro longitudes fijas (10, 20, 30 y 60 s) con troceado para audio más largo.
- Decodificación voraz con caché K/V persistente en estado de Core ML.
- Compilación en el dispositivo con `MLModel.compileModel(at:)` (unos 2,5 s para los tres modelos en un M4 Pro).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del reconocimiento y la puntuación.

## Casos de uso

- Dictado en macOS: integración en métodos de entrada (como BearSpark) para convertir voz en texto en chino simplificado o inglés sin conexión, con puntuación automática.
- Transcripción de reuniones y notas de voz en local: trocear grabaciones en segmentos de hasta 60 s y procesar cada pieza con latencias de aproximadamente 4 s por cada 52 s de audio.
- Aplicaciones de accesibilidad: entrada por voz para usuarios con dificultades motoras en equipos Apple Silicon, con memoria contenida (100-250 MB con longitudes de 10 y 20 s cargadas).
- Subtitulado y transcripción de contenido en mandarín o inglés en flujos de edición en macOS, aprovechando la puntuación automática para legibilidad.
- Asistentes y chatbots por voz en local: cadena reconocimiento + puntuación que alimenta un LLM local sin enviar audio a la nube.
- Procesamiento por lotes de archivos de audio en pipelines de macOS (por ejemplo, archivos de atención al cliente) con troceado y máscara de relleno.
- Investigación en ASR en dispositivos Apple: evaluación de un Conformer + Transformer cuantizado a int8 sobre Neural Engine y CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento proporcionados son mediciones de latencia en un M4 Pro:

| Audio | Reconocimiento y puntuación |
|---|---|
| 5 s | aproximadamente 0,35 s |
| 52 s | aproximadamente 4,1 s |

## Requisitos de hardware

- Plataforma objetivo: macOS 15 o superior sobre Apple Silicon (Neural Engine para el codificador, CPU para el decodificador).
- Memoria en ejecución: aproximadamente 100-250 MB con las longitudes de 10 y 20 s cargadas.
- Almacenamiento: repo de 1,2 GB; encoder 733 MB, decoder 341 MB, punc 91 MB.
- GPU recomendadas: no aplica (no se ejecuta en GPU NVIDIA/AMD); requiere Apple Silicon con Neural Engine.
- No cabe en GPU de consumo tipo RTX 4090, A100 o H100 porque el formato es Core ML para macOS.
- Despliegue: Core ML en aplicaciones macOS; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 0,35 s para 5 s de audio y 4,1 s para 52 s de audio en M4 Pro; compilación de los tres modelos en unos 2,5 s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto / entrada | Licencia | Formato |
|---|---|---|---|---|---|
| FireRedASR2-AED-CoreML (SEAStudio) | Conformer + Transformer + BERT punc | zh, en | 10/20/30/60 s fijos | Apache 2.0 | Core ML |
| FireRedASR2-AED (FireRedTeam) | Conformer + Transformer | zh, en | no disponible | Apache 2.0 | PyTorch |
| FireRedPunc (FireRedTeam) | BERT | no disponible | no disponible | Apache 2.0 | PyTorch |
| Whisper (OpenAI) | Transformer encoder-decoder | multilingüe | 30 s | MIT | PyTorch, GGUF, Core ML (conversiones) |

Los datos de parámetros y benchmarks de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por FireRedTeam ni por Xiaohongshu.
- Solo macOS 15 o superior y Apple Silicon; no es portable a otras plataformas sin reconversión.
- Entradas de longitud fija (10, 20, 30 y 60 s): el audio más largo debe trocearse y el más corto rellenarse con máscara.
- Idioma limitado a chino simplificado e inglés; el inglés se emite en mayúsculas.
- La salida del reconocedor no incluye puntuación; depende de FireRedPunc para añadirla.
- Decodificación voraz: no se documenta búsqueda por haz ni rescoring.
- Cuantización int8 y cálculo float16 pueden degradar la precisión frente a los checkpoints originales en PyTorch; no hay benchmarks publicados que lo cuantifiquen.
- Riesgo de errores de reconocimiento y alucinación de texto en audio ruidoso o con acentos no cubiertos; no se documentan sesgos específicos.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE` y atribuir el trabajo original a FireRedTeam.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso y validación comunitaria muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/SEAStudio/FireRedASR2-AED-CoreML
- Modelo base FireRedASR2-AED: https://huggingface.co/FireRedTeam/FireRedASR2-AED
- Modelo base FireRedPunc: https://huggingface.co/FireRedTeam/FireRedPunc
- Repositorio FireRedASR2S: https://github.com/FireRedTeam/FireRedASR2S
