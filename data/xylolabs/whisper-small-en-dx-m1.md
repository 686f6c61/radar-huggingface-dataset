# Xylolabs/whisper-small.en-DX-M1

## Resumen

whisper-small.en-DX-M1 es una version cuantizada a INT8 en formato DXNN del modelo de reconocimiento automatico del habla openai/whisper-small.en, preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1. El modelo mantiene la arquitectura original de Whisper (encoder-decoder transformer) y se distribuye como un conjunto de 95 grafos DXNN que se ejecutan mediante el runtime dx-open-runtime.

La relevancia de esta ficha radica en que permite desplegar ASR en ingles sobre hardware de borde con aceleracion NPU, reduciendo el coste computacional frente a la inferencia en FP32 en CPU o GPU. En la NPU DX-M1 se ejecutan el encoder, las proyecciones del decoder y la cabeza de vocabulario; el host se encarga del calculo log-mel, LayerNorm, la atencion del decoder y la decodificacion greedy.

El modelo esta orientado exclusivamente a transcripcion de audio en ingles de hasta 30 segundos a 16 kHz mono, con una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | no disponible (el modelo base whisper-small tiene aproximadamente 244 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de hasta 30 s a 16 kHz) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (95 grafos), ejecutados con dx-open-runtime; tamano del repo 0.5 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion INT8 del checkpoint openai/whisper-small.en (revision `e8727524f962`), que conserva la arquitectura encoder-decoder de Whisper. La particion de ejecucion es hibrida: la NPU DX-M1 ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host calcula el espectrograma log-mel, las capas LayerNorm, la atencion del decoder y la decodificacion greedy.

No se proporcionan datos sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el procedimiento de cuantizacion mas alla de que se trata de grafos INT8 DXNN. La model card indica que el numero de tokens generados en el clip de benchmark coincide con el de PyTorch FP32.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio de 16 kHz mono de hasta 30 segundos.
- Transcripcion sin timestamps segun el prompt incluido en `pack/manifest.txt`.
- Ejecucion acelerada en NPU DEEPX DX-M1 mediante dx-open-runtime.
- Decodificacion greedy en el host.
- No se documentan capacidades de traduccion, identificacion de idioma, tool calling, agentes ni vision.

## Casos de uso

- Transcripcion de notas de voz y reuniones en ingles en dispositivos de borde: el modelo procesa clips de hasta 30 s con un factor de tiempo real de 0,0893 en DX-M1, lo que permite transcripcion casi instantanea en hardware embebido.
- Subtitulado y actas en tiempo casi real en kioscos o terminales con NPU: la baja latencia (0,988 s para un clip de 11,065 s) facilita flujos interactivos sin depender de la nube.
- Procesamiento de audio en entornos con privacidad estricta: al ejecutarse localmente sobre la NPU, el audio no sale del dispositivo, lo que encaja en aplicaciones sanitarias, industriales o de defensa.
- Integracion en pipelines C++ en Linux: el runner incluido en `src/` (C++20 con OpenMP) permite compilar y desplegar la transcripcion dentro de aplicaciones nativas existentes.
- Evaluacion y prototipado de ASR en hardware DEEPX: util para equipos que validan el rendimiento de la NPU DX-M1 frente a CPU/GPU con una carga de trabajo estandar (LibriSpeech test-clean).
- Automatizacion de transcripcion por lotes en el borde: con 500 clips de test-clean procesados y un WER del 3,88%, el modelo es adecuado para tareas de dictado o indexacion de audio en ingles con requisitos moderados de precision.

## Benchmarks y rendimiento

Mediciones en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip de 11,065 s `6930-75918-0004` de LibriSpeech test-clean, y WER sobre 500 clips adicionales (10.027 palabras):

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion (clip de 11,065 s) | 0,988 s (RTF 0,0893) |
| Tiempo del encoder | 0,545 s |
| Memoria del dispositivo | 430,6 MB (95 grafos) |
| Tokens en el clip de benchmark | igual que PyTorch FP32 |
| WER en 500 clips de test-clean | 3,88% (PyTorch FP32: 3,78%) |

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open 3.2.2` sobre Linux.
- Memoria del dispositivo: 430,6 MB para los 95 grafos DXNN.
- Host: se ha medido con un Ryzen 5 9600X; se recomienda CPU x86-64 con OpenMP (el ejemplo usa `OMP_NUM_THREADS=6`).
- Memoria del host: `WHISPER_MODE=fast` reserva aproximadamente 116 MiB para DMA, por lo que `ulimit -l` debe permitir mas de esa cantidad.
- No cabe en GPU consumer ni se documenta despliegue con vLLM, llama.cpp, Ollama o TGI; el unico runtime documentado es dx-open-runtime con el runner C++ incluido.
- Latencia y throughput: 0,988 s por clip de 11,065 s (RTF 0,0893); no se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small.en-DX-M1 | no disponible (base whisper-small) | audio hasta 30 s | WER 3,88% en 500 clips test-clean (DX-M1) | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| openai/whisper-small.en (FP32) | no disponible | audio hasta 30 s | WER 3,78% en 500 clips test-clean (referencia PyTorch FP32) | Apache 2.0 | Hugging Face, transformers |
| whisper.cpp | no disponible | audio hasta 30 s | no disponible en la informacion proporcionada (la model card remite a BENCHMARKS.md) | MIT (no confirmado en la informacion) | Repositorio whisper.cpp |

## Limitaciones y advertencias

- Solo soporta ingles; no cubre otros idiomas ni tareas multilingues de Whisper.
- El audio debe ser de 16 kHz mono y de hasta 30 segundos por clip.
- La cuantizacion INT8 introduce una degradacion moderada de precision: WER 3,88% frente a 3,78% en FP32.
- Dependencia fuerte de hardware y software especificos: NPU DEEPX DX-M1, firmware 2.7.6, driver `dxm1-open 3.2.2` y Linux; no es portable a GPU o CPU sin recompilar o reconvertir.
- El runner disponible es C++ y se indica que un runner en Rust esta planificado; no hay integracion directa con transformers para inferencia.
- Riesgo de alucinacion propio de Whisper en audio ruidoso o silencioso; no se documentan mitigaciones especificas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de NOTICE y la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-small.en-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-small.en/tree/e8727524f962ee844a7319d92be39ac1bd25655a
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa proporcionada)
