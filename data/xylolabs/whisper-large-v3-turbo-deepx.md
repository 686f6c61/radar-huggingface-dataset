# Xylolabs/whisper-large-v3-turbo-DEEPX

## Resumen

whisper-large-v3-turbo-DEEPX es una compilación en formato DXNN (grafos INT8) del modelo de reconocimiento automático del habla openai/whisper-large-v3-turbo, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: es una cuantización y empaquetado del checkpoint oficial de OpenAI (commit 41f01f3fe87f) orientada a inferencia en hardware de borde con acelerador NPU.

La relevancia de esta ficha radica en que demuestra una partición de cómputo poco habitual: la NPU ejecuta el encoder completo, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host (CPU) se encarga del cálculo log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El resultado es una transcripción de un clip de 11,065 s en 2,922 s (factor de tiempo real 0,2641) con un WER del 3,16 % en 100 clips de LibriSpeech test-clean, ligeramente mejor que la referencia PyTorch FP32 (3,52 %).

El repositorio ocupa 1,3 GB y contiene 94 grafos que consumen 1113,7 MB de memoria de dispositivo. La licencia es MIT, heredada del modelo base, y el pipeline declarado es automatic-speech-recognition con idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) compilado a grafos DXNN INT8 para NPU DX-M1 |
| Parametros totales | no disponible (modelo base: whisper-large-v3-turbo; el repo ocupa 1,3 GB en INT8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de entrada de hasta 30 s a 16 kHz mono; ventana de texto del decoder no disponible |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | en (solo inglés evaluado; otros idiomas y traducción no evaluados) |
| Licencia | MIT |
| Formato de pesos | DXNN (grafos propietarios DEEPX), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder con atención estándar diseñado para transcripción de audio. Esta publicación no entrena ni ajusta el modelo: cuantiza a INT8 el checkpoint oficial y lo compila en 94 grafos DXNN para el acelerador DX-M1. La partición de ejecución es explícita en la model card: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario; el host ejecuta el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO, ya que esta ficha se limita a los datos de la model card de la cuantización. La innovación técnica destacable es la propia partición NPU/host y el uso de un runner C++20 con el runtime dx-open-runtime, que permite ejecutar el modelo en una tarjeta DX-M1 M.2 con PCIe Gen3 x4. Se menciona un runner en Rust como trabajo futuro.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre audio de 16 kHz mono de hasta 30 s por segmento.
- Transcripción sin marcas de tiempo (el prompt incluido en `pack/manifest.txt` es transcripción en inglés sin timestamps).
- Ejecución en NPU de borde con cuantización INT8 y partición de cómputo NPU/host.
- Decodificación greedy en el host; no se documenta decodificación por haz ni decodificación especulativa.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de ese tipo).
- Capacidades multilingües: no evaluadas; la model card indica explícitamente que otros idiomas y la traducción no se han evaluado.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en dispositivos de borde: el modelo cabe en una tarjeta DX-M1 M.2 con 1113,7 MB de memoria de dispositivo y procesa audio en tiempo real (RTF 0,2641), lo que lo hace adecuado para grabadoras, terminales industriales o equipos embebidos que transcriben voz localmente sin enviar audio a la nube.
- Subtitulado y actas de reuniones en inglés: con clips de hasta 30 s por segmento y un WER del 3,16 % en LibriSpeech test-clean, es viable para generar transcripciones de calidad cercana a la referencia FP32 en entornos con NPU dedicada.
- Pipelines de voz a texto en kioscos o mostradores: la partición NPU/host permite liberar CPU para otras tareas mientras la NPU ejecuta el encoder y las proyecciones del decoder, útil en sistemas con restricciones de cómputo.
- Evaluación y prototipado de hardware DEEPX: el repositorio incluye un runner C++20 y un manifiesto de prompt, lo que facilita reproducir los benchmarks y validar el rendimiento de la NPU antes de integrarla en un producto.
- Procesado por lotes offline de grabaciones en inglés: el runner admite `--runs` y `--warmup`, y guarda los IDs de tokens en `out/ids.txt` y los tiempos en `out/timing.json`, lo que simplifica la integración en scripts de procesado masivo.
- Investigación en cuantización INT8 para ASR: comparar el WER de esta compilación (3,16 %) frente a la referencia PyTorch FP32 (3,52 %) en el mismo conjunto de 100 clips permite estudiar el impacto real de la cuantización en un encoder-decoder de voz.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip de LibriSpeech test-clean `6930-75918-0004` (11,065 s) y WER de corpus sobre 100 clips test-clean (2.186 palabras):

| Metrica | Valor |
|---|---|
| Tiempo de transcripcion (clip de 11,065 s) | 2,922 s (factor de tiempo real 0,2641) |
| Tiempo del encoder | 2,640 s |
| Memoria de dispositivo | 1113,7 MB (94 grafos) |
| Tokens en el clip de benchmark | igual que PyTorch FP32 |
| WER en 100 clips test-clean | 3,16 % (PyTorch FP32: 3,52 %) |

La model card remite a `BENCHMARKS.md` para comparaciones con whisper.cpp y con las cifras publicadas por DEEPX, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open 3.2.2`; memoria de dispositivo necesaria: 1113,7 MB para los 94 grafos.
- Host Linux con compilador C++20 y OpenMP; el benchmark se realizó con un Ryzen 5 9600X y `OMP_NUM_THREADS=6`.
- Memoria de host: el modo `WHISPER_MODE=fast` reserva unos 75 MiB para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad.
- No cabe en GPU consumer: el formato DXNN es específico de la NPU DX-M1 y no se ejecuta en CUDA, ROCm ni CPU convencional sin el runtime dx-open-runtime.
- Opciones de despliegue: runner C++20 incluido en `src/` enlazado contra `src/rt/dx_open_rt.cpp`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,922 s por clip de 11,065 s (RTF 0,2641), con 2,640 s correspondientes al encoder; no se publican cifras de throughput para lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-DEEPX | no disponible (repo 1,3 GB INT8) | audio hasta 30 s | WER 3,16 % en 100 clips test-clean; RTF 0,2641 en DX-M1 | MIT | Hugging Face, requiere NPU DX-M1 |
| openai/whisper-large-v3-turbo (FP32) | no disponible en la informacion | audio hasta 30 s | WER 3,52 % en los mismos 100 clips (referencia citada) | MIT | Hugging Face, ejecutable en GPU/CPU |
| whisper.cpp | no disponible en la informacion | audio hasta 30 s | comparación referenciada en `BENCHMARKS.md`, no incluida en la informacion | MIT (modelo base) | Repositorio abierto, ejecución en CPU |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha evaluado el inglés; la model card indica explícitamente que otros idiomas y la traducción no se evaluaron, por lo que el uso multilingüe no está respaldado por datos.
- El prompt incluido genera transcripción sin marcas de tiempo; no se documenta el comportamiento con timestamps.
- El formato DXNN es propietario de DEEPX y requiere la NPU DX-M1 y el driver `dxm1-open`; no hay portabilidad a GPU o CPU estándar.
- La partición NPU/host implica que la atención del decoder, las LayerNorm y la decodificación greedy se ejecutan en CPU, lo que puede limitar el rendimiento en hosts con pocos núcleos.
- El modo `WHISPER_MODE=fast` requiere ampliar `ulimit -l` por encima de 75 MiB; en entornos con límites de memoria bloqueada puede fallar.
- El runner en Rust está anunciado pero no disponible; el runner C++20 es una copia del runtime con el que se midió.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; al tratarse de una cuantización INT8 de Whisper, hereda las limitaciones del modelo base, pero no hay datos específicos en la model card.
- Licencia MIT heredada de openai/whisper-large-v3-turbo; se remite a `NOTICE` para detalles, no incluidos en la información proporcionada.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y referencia de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face
