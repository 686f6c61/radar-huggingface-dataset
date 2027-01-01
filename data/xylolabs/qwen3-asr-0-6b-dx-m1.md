# Xylolabs/Qwen3-ASR-0.6B-DX-M1

## Resumen

Qwen3-ASR-0.6B-DX-M1 es un empaquetado en INT8 del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B de Qwen, preparado por Xylolabs para ejecutarse sobre la NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime y el formato compilado DXNN v9. El paquete cubre tanto el codificador de audio (Conv2d/Transformer) como el decodificador de texto Qwen3 en 319 grafos de NPU, con un uso residente de 1,156 GiB de memoria en la NPU.

El modelo resuelve la transcripcion de voz a texto en dispositivos de borde con aceleracion NPU, un escenario donde no hay GPU y donde el consumo y la memoria son criticos. Su relevancia actual radica en que demuestra la portabilidad de un modelo ASR de 0,6B parametros a un formato de cuantizacion INT8 especifico de hardware (DXNN), manteniendo una tasa de error de palabras del 0,00 % frente al modelo FP32 de referencia en la prueba publicada.

La arquitectura combina un codificador de audio basado en Conv2d y Transformer con un decodificador de texto de la familia Qwen3, con una ventana de contexto de 512 tokens configurada en el ejemplo de ejecucion y una duracion maxima de audio de 30 segundos por pasada segun el script de preprocesado incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio Conv2d/Transformer + decodificador de texto Qwen3 (transformer) |
| Parametros totales | 0,6B (heredados de Qwen/Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el ejemplo de ejecucion; longitud maxima del modelo base no disponible |
| Tipos de cuantizacion | INT8 (formato DXNN v9, 319 grafos de NPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (packs de audio y texto); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete reutiliza el modelo base Qwen/Qwen3-ASR-0.6B (revision `5eb144179a02`) y lo recompila en 319 grafos de NPU separados en dos conjuntos: el codificador de audio (`audio_pack` y `audio_graphs`) y el decodificador de texto (`text_pack` y `text_graphs`). El codificador procesa log-mel de 16 kHz mono con una mascara y un prompt, y el decodificador consume los embeddings de audio insertados mediante un token de empalme (`splice-token 151676`). El reparto de memoria residente en la DX-M1 es de 0,181 GiB para el audio y 0,975 GiB para el texto, 1,156 GiB en total.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion tecnica del paquete es la cuantizacion INT8 especifica para NPU DEEPX DX-M1: la comparacion del codificador de audio cuantizado frente a FP32 arroja una similitud de coseno de 0,993000 y una transcripcion identica (36/36 tokens exactos) en la utterance de LibriSpeech `test-clean` de 11,065 s utilizada como referencia.

## Capacidades

- Reconocimiento automatico del habla (ASR) de audio a texto a partir de grabaciones de 16 kHz mono de hasta 30 segundos por pasada (limite del script `prep.py`).
- Ejecucion completa en NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime, sin dependencia de GPU.
- Codificador de audio y decodificador de texto empaquetados por separado, lo que permite ejecutar el codificador y el decodificador como etapas independientes.
- Transcripcion con calidad equivalente a FP32 en la prueba publicada (WER 0,00 % frente a la referencia).
- Soporte de prompt de texto auxiliar (`asr_prompt.ids`), util para condicionar la transcripcion.
- No se documentan capacidades de vision, tool calling, agentes, razonamiento multi-paso ni un modo de pensamiento especifico; el modelo es un ASR puro.

## Casos de uso

- Transcripcion en dispositivos de borde sin GPU: el paquete cabe en 1,156 GiB residentes de NPU DX-M1 y procesa una utterance de 11,065 s en 1,891,62 ms (factor de tiempo real 0,1710), adecuado para dictado o notas de voz en hardware embebido.
- Subtitulado y actas de reuniones cortas: con el preprocesado `prep.py` que acepta hasta 30 s por pasada, se pueden encadenar segmentos cortos para transcribir reuniones o clases sin enviar el audio a la nube.
- Asistentes de voz en tiempo casi real: el codificador de audio consume 351,85 ms para 11,065 s de audio (factor de tiempo real 0,0318), lo que deja margen para construir un pipeline de escucha continua sobre la NPU.
- Integracion en productos de consumo con NPU DEEPX: el formato DXNN v9 y el runtime dx-open-runtime permiten desplegar el modelo en tarjetas DX-M1 M.2 (PCIe Gen3 x4) dentro de equipos industriales o set-top boxes.
- Automatizacion de llamadas y transcripcion de comandos: el prompt de texto auxiliar (`asr_prompt.ids`) condiciona la transcripcion, util para vocabulario de dominio o formularios por voz.
- Evaluacion y comparacion de cuantizacion: el paquete incluye benchmarks reproducibles (WER 36/36 tokens exactos frente a FP32) y Bifurca la ejecucion en audio y texto, lo que facilita medir el impacto de la cuantizacion INT8 en cada etapa por separado.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1-open 3.0.0`, mediana de 10 ejecuciones sobre una utterance de 11,065 s de LibriSpeech `test-clean` (144 tokens de audio, 36 tokens de salida):

| Metrica | Valor |
|---|---|
| Memoria residente en DX-M1 | 1,156 GiB (0,181 GiB audio + 0,975 GiB texto) |
| Latencia del codificador de audio (11,065 s) | 351,85 ms (factor de tiempo real 0,0318) |
| Decodificador de texto (TTFT / velocidad) | 522,61 ms / 35,47 tokens por segundo |
| Latencia de transcripcion extremo a extremo | 1.891,62 ms (factor de tiempo real 0,1710) |
| Similitud de coseno del codificador de audio frente a FP32 | 0,993000 |
| WER de transcripcion frente a FP32 y a la verdad de referencia | 0,00 % (36/36 tokens exactos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER en conjuntos completos) en la informacion disponible; el autor remite a BENCHMARKS.md y a los datos cruzados de NPU en github.com/XylolabsInc/npu-benchmarks.

## Requisitos de hardware

- VRAM/residente no aplica en GPU: el modelo esta compilado para la NPU DEEPX DX-M1 y requiere 1,156 GiB de memoria residente en la NPU (0,181 GiB audio + 0,975 GiB texto).
- Hardware objetivo: tarjeta DEEPX DX-M1 M.2 con interfaz PCIe Gen3 x4, firmware 2.7.6.
- No cabe ni se ha probado en GPU de consumo (RTX 4090, etc.); el formato DXNN v9 no es ejecutable fuera de la NPU DEEPX con dx-open-runtime.
- Opciones de despliegue: dx-open-runtime (commit `cpp-runtime-3.2.2`) con los binarios compilados `qwen3_asr_enc` y `dxm1_new_rt`, mas `prep.py` para el preprocesado (requiere transformers 5.22.2 y soundfile). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 522,61 ms, 35,47 tokens por segundo en el decodificador y 1.891,62 ms extremo a extremo para 11,065 s de audio, con un factor de tiempo real de 0,1710.
- Uso de memoria del host: el paquete repositorio ocupa 1,6 GB; no se indica memoria adicional en CPU aparte de la necesaria para los binarios C++ y el preprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-ASR-0.6B-DX-M1 | 0,6B | 512 tokens en el ejemplo de ejecucion | DXNN v9 / NPU DEEPX DX-M1 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-ASR-0.6B | 0,6B | no disponible | Modelo base sin cuantizar; fuera de NPU DEEPX no especificado | Apache 2.0 | Hugging Face (repositorio oficial) |

No se dispone de datos de rendimiento de otros modelos ASR en NPU DEEPX ni de comparativas publicadas en la informacion proporcionada, por lo que no es posible establecer una comparacion numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- El paquete esta compilado exclusivamente para la NPU DEEPX DX-M1 con dx-open-runtime; no es portable a GPU, CPU ni a otros aceleradores sin recompilacion al formato DXNN.
- La cuantizacion INT8 y la compilacion en 319 grafos pueden degradar la precision fuera de la utterance de referencia; el WER de 0,00 % corresponde a una sola utterance de LibriSpeech, no a un conjunto completo.
- El preprocesado `prep.py` admite grabaciones de 16 kHz mono de hasta 30 segundos; audios mas largos requieren segmentacion externa.
- La ventana de contexto empleada en el ejemplo es de 512 tokens y la salida maxima de 96 tokens, lo que limita la longitud de las transcripciones.
- No se indican los idiomas soportados ni el comportamiento multilingue del modelo base; no se debe asumir cobertura de idiomas concretos.
- Riesgo de alucinacion y errores en audio con ruido, acentos o vocabulario de dominio no evaluados; no hay datos de sesgo publicados en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base Qwen/Qwen3-ASR-0.6B; se recomienda revisar el NOTICE para obligaciones de atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Repositorio con 0 descargas y 0 likes y creado el 14 de diciembre de 2026, sin validacion comunitaria; conviene verificar la fidelidad de los benchmarks publicados en un entorno propio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-asr-0.6b-deepx/
- Repositorio del runtime: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Assets del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
