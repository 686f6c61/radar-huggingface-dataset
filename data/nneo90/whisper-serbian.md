# nneo90/whisper-serbian

## Resumen

`nneo90/whisper-serbian` es una conversion al formato ggml de whisper.cpp del modelo de reconocimiento automatico del habla (ASR) `Sagicc/whisper-large-v3-sr-cmb`, un ajuste fino de `openai/whisper-large-v3` especializado en serbio. El autor del repositorio (nneo90) no ha entrenado el modelo: se ha limitado a convertir la revision `ee8c1d786f4119c41c6b6da6a7ee12dcef1279cb` a ggml y a cuantizarla en q5_0, empaquetando el resultado en un unico fichero de 1,08 GB. Todo el entrenamiento previo corresponde a Sagicc.

Su relevancia radica en que permite ejecutar un modelo ASR de calidad equivalente a Whisper large-v3 para serbio en entornos sin GPU o con recursos limitados, usando el runtime en C/C++ de whisper.cpp (CPU, Apple Silicon, Raspberry Pi, movil, etc.). Al derivar de large-v3, hereda la arquitectura encoder-decoder transformer de 1550 millones de parametros y una ventana de entrada de 30 segundos de audio.

La principal advertencia es que se trata de un artefacto derivado con cero descargas y sin resultados de benchmarks publicados en la informacion disponible; la eleccion de cuantizacion q5_0 implica una perdida de precision respecto al modelo original en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper large-v3) |
| Parametros totales | 1550 millones (arquitectura Whisper large-v3; no se indica explicitamente en la model card) |
| Parametros activos | No procede (modelo denso, no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por peticion (limite nativo de Whisper) |
| Tipos de cuantizacion | q5_0 (formato ggml); no se publican otras variantes en el repo |
| Idiomas soportados | Serbio (sr); etiqueta de idioma declarada en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML binario (`ggml-large-v3-sr-cmb-q5_0.bin`, 1,08 GB) para whisper.cpp |
| SHA-256 del fichero | `44e108e65fa9738c970ea910f65f961b4003cf77373943afc46050c84f5de540` |
| Tamano del repositorio | 1,1 GB |
| Modelo base | `Sagicc/whisper-large-v3-sr-cmb` (revision `ee8c1d786f4119c41c6b6da6a7ee12dcef1279cb`) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper: un encoder transformer que procesa espectrogramas Mel de 30 segundos y un decoder transformer autoregresivo que genera tokens de texto con marcas de tiempo e identificadores de idioma. En la variante large-v3 se emplea una capa convolucional stem de dos capas, 32 capas de encoder y 32 de decoder, y cabezales de atencion de 20 dimensiones (aproximadamente 1550 millones de parametros en total).

No hay entrenamiento adicional atribuible a nneo90: la model card especifica que el proceso consistio en convertir el checkpoint de `Sagicc/whisper-large-v3-sr-cmb` a ggml y cuantizarlo a q5_0. El ajuste fino en serbio de Whisper large-v3 fue realizado por Sagicc y no se documenta en esta ficha el detalle del corpus, el numero de tokens de audio ni si se uso RLHF/DPO (no disponible). Como innovacion practica, la conversion habilita la ejecucion con whisper.cpp, que incluye decodificacion con marcas de tiempo y opciones de aceleracion (CPU AVX/AVX2/NEON, Metal, CUDA, Vulkan) segun la compilacion.

## Capacidades

- Reconocimiento automatico del habla en serbio con traduccion a texto; la model card indica que la salida es mayoritariamente en alfabeto cirilico.
- Transcripcion con soporte de marcas de tiempo (comportamiento nativo de Whisper; la model card menciona que, en sus pruebas, fragmentos de 8 a 16 segundos sin marcas de tiempo dejaron menos texto fuera que fragmentos mas largos).
- Ejecucion offline y local mediante whisper.cpp, sin dependencia de una pila Python ni de servicios externos.
- Inferencia en CPU, Apple Silicon, Raspberry Pi y dispositivos moviles gracias al formato ggml y al runtime en C/C++.
- Posible identificacion de idioma y transcripcion multilingue heredada de Whisper large-v3, aunque el modelo esta especializado y solo declara serbio.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento; al ser un modelo puramente ASR estas capacidades no aplican.

## Casos de uso

- Transcripcion de reuniones y entrevistas en serbio en servidores sin GPU: al ejecutarse con whisper.cpp y un fichero q5_0 de 1,08 GB, puede procesarse audio en CPU de forma offline y con marcas de tiempo para fragmentar la reunion.
- Subtitulado de video y podcast en serbio: el pipeline nativo de Whisper permite generar segmentos con timestamps; conviene trocear el audio en ventanas de 8 a 16 segundos sin marcas para reducir la perdida de texto, segun las pruebas del autor.
- Sistemas de actas y notas medicas o legales locales: la ejecucion offline con whisper.cpp encaja con requisitos de confidencialidad que impiden enviar audio a APIs en la nube.
- Transcripcion en dispositivos de borde (Raspberry Pi, portatiles sin GPU): el formato ggml esta disenado para estos entornos, aunque con latencia mayor que en GPU y perdida de precision por la cuantizacion q5_0.
- Alimentacion de pipelines de analisis de texto posterior: la salida en cirilico puede pasarse a un modelo de lenguaje para resumen, busqueda o clasificacion de tematicas en corpus de audio serbio.
- Investigacion en ASR para serbio: permite comparar rapidamente el efecto de la cuantizacion q5_0 frente al checkpoint original en `transformers` sin montar infraestructura compleja.
- Aplicaciones de dictado o accesibilidad en serbio empaquetadas dentro de una aplicacion de escritorio, dado el bajo requisito de dependencias del runtime whisper.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El unico fichero disponible ocupa 1,08 GB en cuantizacion q5_0, por lo que el pico de memoria RAM/VRAM durante la inferencia debe situarse alrededor de 1,5-2 GB (estimacion a partir del tamano del modelo; no se publican cifras oficiales).
- Ejecutable en CPU sin GPU, en Apple Silicon y en dispositivos de borde mediante whisper.cpp; cabe en tarjetas consumer como RTX 3060/4070/4090 si se compila con soporte CUDA o Vulkan, con mayor margen del necesario.
- Despliegue soportado: whisper.cpp (unico formato publicado). No se ofrecen pesos en safetensors ni GGUF, por lo que vLLM, TGI, Ollama o llama.cpp no son aplicables directamente a este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del numero de hilos, del backend (CPU/Metal/CUDA) y de la longitud de audio; la cuantizacion q5_0 reduce el tamano y acelera la ejecucion frente a FP16 al coste de precision.
- Para GPU de centro de datos (A100, H100) este formato no es el adecuado; en su lugar se usaria el checkpoint original en `transformers` con Faster-Whisper o WhisperX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idioma principal | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `nneo90/whisper-serbian` | ~1550 M (q5_0, 1,08 GB) | 30 s de audio | Serbio | GGML (whisper.cpp) | Apache 2.0 | HF, 0 descargas, 2 likes |
| `Sagicc/whisper-large-v3-sr-cmb` | ~1550 M | 30 s de audio | Serbio | Safetensors (transformers) | Apache 2.0 (heredada) | HF |
| `openai/whisper-large-v3` | 1550 M | 30 s de audio | Multilingue (~99 idiomas) | Safetensors, GGML/GGUF no oficiales | Apache 2.0 | HF, muy extendido |
| `openai/whisper-large-v3-turbo` | 809 M | 30 s de audio | Multilingue | Safetensors | Apache 2.0 | HF |

Comparativamente, el modelo de nneo90 ofrece el mejor equilibrio de tamano por descarga para despliegue local en serbio, pero no se dispone de metricas de error (WER) que permitan afirmar que iguala al checkpoint de Sagicc ni a Whisper large-v3 en serbio tras la cuantizacion.

## Limitaciones y advertencias

- La cuantizacion q5_0 introduce perdida de precision respecto al modelo en FP16; el impacto exacto en WER no esta documentado.
- La salida es mayoritariamente en cirilico; si la aplicacion requiere alfabeto latino hace falta una transliteracion posterior.
- Ventana fija de 30 segundos: audios mas largos deben segmentarse y la calidad puede degradarse en fragmentos largos, segun las observaciones del propio autor.
- Solo declara soporte de serbio; el comportamiento en otros idiomas no esta garantizado aunque herede la arquitectura multilingue.
- Riesgo de alucinacion tipico de Whisper en silencios, ruido de fondo, musica o audio con acentos marcados; conviene aplicar filtros de segmentos vacios o baja confianza.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar la atribucion a OpenAI, Sagicc y nneo90 en la redistribucion.
- Repositorio recien creado (30 de diciembre de 2026) con cero descargas: no existe validacion independiente ni soporte del autor.
- No se publican metricas, ni script de conversion, ni datos del entrenamiento original; para uso en produccion se recomienda validar con un conjunto propio en serbio antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/nneo90/whisper-serbian
- Modelo base (ajuste fino en serbio): https://huggingface.co/Sagicc/whisper-large-v3-sr-cmb
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Runtime whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Repositorio original de Whisper: https://github.com/openai/whisper
