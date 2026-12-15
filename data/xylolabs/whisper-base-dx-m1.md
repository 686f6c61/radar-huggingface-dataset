# Xylolabs/whisper-base-DX-M1

## Resumen

whisper-base-DX-M1 es una version cuantizada a INT8 de openai/whisper-base, empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y distribuida por Xylolabs. El modelo resuelve reconocimiento automatico del habla (ASR) en ingles sobre audio de hasta 30 segundos a 16 kHz, ejecutando la carga pesada en la NPU y dejando en el host el calculo de log-mel, LayerNorm, la atencion del decodificador y la decodificacion greedy.

Su relevancia radica en que demuestra que un modelo Whisper base puede ejecutarse en hardware de borde con NPU dedicada manteniendo una calidad cercana al original en FP32: en 100 clips de LibriSpeech test-clean obtiene un WER del 7,46% frente al 7,00% de PyTorch FP32, con un factor de tiempo real de 0,0325 en un clip de 11,065 segundos. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper base (transformer encoder-decoder) cuantizado a INT8 en grafos DXNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (audio de entrada de hasta 30 s a 16 kHz) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | ingles (en); otros idiomas y traduccion no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | grafos DXNN (52 grafos, 184,8 MB de memoria de dispositivo); libreria dxrt |

## Arquitectura y entrenamiento

El modelo es una cuantizacion INT8 de openai/whisper-base (commit `e37978b90ca9`), un transformer encoder-decoder de Whisper. La inferencia se reparte entre la NPU y el host: la NPU DX-M1 ejecuta el encoder, todas las proyecciones del decodificador y la cabeza de vocabulario; el host calcula el espectrograma log-mel, las LayerNorm, la atencion del decodificador y la decodificacion greedy. El paquete contiene 52 grafos DXNN que ocupan 184,8 MB de memoria de dispositivo.

No se proporciona informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO), ya que el modelo hereda los pesos de openai/whisper-base y solo aplica cuantizacion. El prompt incluido en `pack/manifest.txt` corresponde a transcripcion en ingles sin marcas de tiempo.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio mono de 16 kHz de hasta 30 segundos.
- Transcripcion sin marcas de tiempo mediante el prompt incluido en el manifiesto.
- Ejecucion acelerada en NPU DEEPX DX-M1 con el runtime dx-open-runtime (libreria dxrt).
- Decodificacion greedy en el host; los tokens generados coinciden con los de PyTorch FP32 en el clip de benchmark.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio adicional.
- Otros idiomas y traduccion no fueron evaluados.

## Casos de uso

- Transcripcion en dispositivos de borde: el modelo ejecuta el encoder y las proyecciones del decodificador en una NPU DX-M1, lo que permite transcribir audio en tiempo real (factor de tiempo real 0,0325) en equipos con recursos limitados de CPU.
- Subtitulado y actas en ingles: con audio de hasta 30 segundos por segmento y un WER del 7,46% en LibriSpeech test-clean, es adecuado para generar transcripciones de reuniones o notas de voz en ingles.
- Integracion en cadenas de procesamiento C++: el runner incluido en `src/` (C++20) permite compilar y desplegar el modelo en hosts Linux con el driver dxm1-open, sin depender de frameworks Python en produccion.
- Procesamiento por lotes de audio corto: el script de uso descarga el repositorio, compila el runner y transcribe archivos WAV de 16 kHz mono, lo que facilita automatizar la transcripcion de colecciones de clips.
- Evaluacion comparativa de hardware de borde: al publicar tiempos de encoder (0,183 s) y transcripcion (0,359 s) sobre un clip de 11,065 s, el modelo sirve como referencia para medir el rendimiento de NPUs DX-M1 frente a alternativas como whisper.cpp.
- Prototipado de ASR en ingles con cuantizacion INT8: permite validar el impacto de la cuantizacion frente al modelo FP32 (7,46% frente a 7,00% de WER) antes de adoptar el despliegue en produccion.

## Benchmarks y rendimiento

Medido en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip de LibriSpeech test-clean `6930-75918-0004` de 11,065 s, y WER de corpus sobre 100 clips test-clean (2.186 palabras).

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion, clip de 11,065 s | 0,359 s (factor de tiempo real 0,0325) |
| Tiempo del encoder | 0,183 s |
| Memoria de dispositivo | 184,8 MB (52 grafos) |
| Tokens en el clip de benchmark | iguales que en PyTorch FP32 |
| WER, 100 clips test-clean | 7,46% (PyTorch FP32: 7,00%) |

El autor remite a BENCHMARKS.md para comparaciones con whisper.cpp y con cifras publicadas por DEEPX.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6) con driver dxm1-open 3.2.2.
- Memoria de dispositivo: 184,8 MB para los 52 grafos DXNN.
- Host Linux con compilador C++20 y OpenMP; en modo `WHISPER_MODE=fast` se reservan unos 43 MiB de memoria del host para DMA, por lo que `ulimit -l` debe permitirlo.
- No cabe en GPU consumer convencional porque el paquete esta compilado para la NPU DX-M1; no se documenta ejecucion en CUDA, ROCm ni CPU.
- Despliegue mediante el runner C++20 de `src/` y la libreria dx-open-runtime; se anuncia un runner en Rust.
- Rendimiento medido: 0,359 s para un clip de 11,065 s (RTF 0,0325) en el host de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-DX-M1 | no disponible (base de Whisper base) | audio de hasta 30 s | WER 7,46% (100 clips test-clean); RTF 0,0325 en DX-M1 | Apache 2.0 | Hugging Face, libreria dxrt |
| openai/whisper-base (FP32) | no disponible | audio de hasta 30 s | WER 7,00% (mismos 100 clips); tokens identicos en el clip de benchmark | Apache 2.0 | Hugging Face |
| whisper.cpp | no disponible | audio de hasta 30 s | no disponible en la informacion proporcionada | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se ha evaluado la transcripcion en ingles sin marcas de tiempo; otros idiomas y la traduccion no fueron evaluados.
- La cuantizacion INT8 introduce una degradacion de calidad: WER del 7,46% frente al 7,00% del modelo FP32 en los 100 clips de test-clean.
- El modelo esta ligado a hardware DEEPX DX-M1 y al driver dxm1-open; no es portable a GPUs o CPUs sin recompilar o reconvertir.
- El runner C++ requiere Linux, C++20 y permisos de memoria bloqueada (`ulimit -l` superior a 43 MiB en modo fast).
- El audio de entrada debe ser mono a 16 kHz y de hasta 30 segundos por segmento.
- Riesgo de alucinacion propio de Whisper en audio con ruido o silencios; no se documentan sesgos especificos.
- El prompt del manifiesto fija transcripcion en ingles sin marcas de tiempo; no se documentan otras configuraciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de openai/whisper-base; consultar NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-base-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-base/tree/e37978b90ca9030d5170a5c07aadb050351a65bb
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md (incluido en el repositorio del modelo)
