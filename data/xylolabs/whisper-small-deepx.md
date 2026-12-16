# Xylolabs/whisper-small-DEEPX

## Resumen

whisper-small-DEEPX es una cuantización en INT8 del modelo de reconocimiento automático de voz openai/whisper-small, empaquetada como grafos DXNN para la NPU DEEPX DX-M1. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se ejecuta mediante el runtime dx-open-runtime sobre un host Linux con el driver dxm1-open cargado.

El modelo resuelve la transcripción de voz en inglés en hardware de borde con aceleración NPU. La NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host calcula los log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El repositorio ocupa 0,5 GB y contiene 106 grafos con un consumo de memoria de dispositivo de 452,0 MB.

Su relevancia radica en que demuestra una degradación mínima de precisión tras la cuantización: sobre 500 clips de LibriSpeech test-clean obtiene un WER del 4,44% frente al 4,39% de PyTorch FP32, con un factor de tiempo real de 0,0895 en un clip de 11,065 s. Está orientado exclusivamente a inglés y a transcripción sin marcas de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) cuantizado a INT8, exportado como grafos DXNN |
| Parametros totales | No disponible en la model card (el modelo base openai/whisper-small tiene 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s a 16 kHz mono; ventana de audio de Whisper |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (solo transcripcion; traduccion y otros idiomas no evaluados) |
| Licencia | Apache 2.0 (heredada de openai/whisper-small) |
| Formato de pesos | Grafos DXNN (106 grafos) para NPU DX-M1, con runner C++20 y runtime dx-open-runtime |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small (commit `973afd24965f`), un transformer encoder-decoder para reconocimiento automático de voz. La cuantización INT8 se aplica y empaqueta en grafos DXNN específicos para la NPU DEEPX DX-M1. El reparto de cómputo es híbrido: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario; el host se encarga del preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy.

No se describe en la model card un proceso de entrenamiento adicional ni fine-tuning: se trata de una cuantización post-entrenamiento del checkpoint original de OpenAI. El prompt incluido en `pack/manifest.txt` configura transcripción en inglés sin marcas de tiempo. El runner de referencia está escrito en C++20 con OpenMP y utiliza una copia del runtime dx-open-runtime incluida en `src/rt/`; se menciona un runner en Rust como trabajo futuro.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés sobre audio de 16 kHz mono de hasta 30 segundos.
- Transcripción sin marcas de tiempo mediante el prompt incluido en el manifiesto.
- Ejecución acelerada en NPU DX-M1 con cuantización INT8 y bajo consumo de memoria de dispositivo (452,0 MB).
- Integración en pipelines de borde mediante un runner C++20 y el runtime dx-open-runtime.
- No soporta traducción ni otros idiomas según la evaluación publicada.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local en dispositivos de borde: el modelo ejecuta el encoder y el decoder en la NPU DX-M1 con 452,0 MB de memoria, lo que permite desplegar ASR en equipos embebidos con Linux y el driver dxm1-open sin depender de la nube.
- Subtitulado y actas de reuniones en inglés: con un factor de tiempo real de 0,0895 sobre clips de hasta 30 s, se puede transcribir audio en tiempo real o por lotes en un host de gama media como un Ryzen 5 9600X.
- Procesamiento por lotes de grabaciones de call center: el runner C++20 con OpenMP y el modo `WHISPER_MODE=fast` permiten encadenar clips de 16 kHz mono y volcar los IDs de token a `out/ids.txt` para su decodificación posterior con el tokenizer de Whisper.
- Integración en pipelines de CI/CD de audio: el binario `whisper_dx` y el formato de salida (`out/ids.txt`, `out/timing.json`) facilitan pruebas automatizadas de regresión de calidad (WER) y de latencia sobre corpus fijos como LibriSpeech test-clean.
- Asistentes de voz embebidos en inglés: al ejecutarse sobre NPU con INT8 y un consumo de dispositivo moderado, es adecuado para dispositivos con restricciones térmicas y de memoria donde no cabe un modelo FP32 en GPU.
- Evaluación y prototipado de hardware NPU: el repositorio incluye benchmarks reproducibles (WER del 4,44% en 500 clips, RTF 0,0895) que sirven para comparar el rendimiento de la DX-M1 frente a whisper.cpp u otras implementaciones.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6), host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, con la media de 4 medianas de 10 ejecuciones cada una, en condiciones de temperatura de dispositivo igual o inferior a 70 °C.

| Metrica | Valor |
|---|---|
| Tiempo de transcripcion, clip de 11,065 s | 0,990 s (factor de tiempo real 0,0895) |
| Tiempo del encoder | 0,542 s |
| Memoria de dispositivo | 452,0 MB (106 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER en 500 clips test-clean | 4,44% (PyTorch FP32: 4,39%) |

El clip de referencia es `6930-75918-0004` de LibriSpeech test-clean, y el WER se calcula sobre 500 clips adicionales (10.027 palabras). La model card remite a BENCHMARKS.md para comparaciones con whisper.cpp y con las cifras publicadas por DEEPX.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open` 3.2.2 cargado en un host Linux.
- Memoria de dispositivo: 452,0 MB para los 106 grafos DXNN.
- Memoria de host: el modo `WHISPER_MODE=fast` reserva aproximadamente 116 MiB para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad.
- Host de referencia: Ryzen 5 9600X con 6 hilos OpenMP (`OMP_NUM_THREADS=6`).
- No cabe en GPU consumer convencional porque el formato de pesos son grafos DXNN específicos de la NPU DX-M1; no se distribuyen pesos en safetensors ni GGUF.
- Opciones de despliegue: runner C++20 (`whisper_dx`) con dx-open-runtime; se menciona un runner en Rust como trabajo futuro. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,990 s para un clip de 11,065 s (RTF 0,0895) y 0,542 s para el encoder en el host de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-DEEPX | No disponible (base: 244 M) | Hasta 30 s, 16 kHz mono | WER 4,44% en 500 clips test-clean; RTF 0,0895 en DX-M1 | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| openai/whisper-small (FP32) | 244 M | Hasta 30 s, 16 kHz mono | WER 4,39% en 500 clips test-clean (referencia de la model card) | Apache 2.0 | Hugging Face, PyTorch |
| whisper.cpp | No disponible | Hasta 30 s, 16 kHz mono | La model card remite a BENCHMARKS.md para la comparacion | MIT (proyecto whisper.cpp) | GitHub, CPU/GPU consumer |

La comparativa con whisper.cpp y con las cifras publicadas por DEEPX no se incluye en la información proporcionada; solo se indica que está detallada en BENCHMARKS.md.

## Limitaciones y advertencias

- Solo se ha evaluado transcripción en inglés; otros idiomas y la traducción no fueron evaluados y el prompt del manifiesto está fijado a inglés sin marcas de tiempo.
- El modelo requiere hardware específico (NPU DEEPX DX-M1) y el driver `dxm1-open` en Linux; no es ejecutable en GPU ni CPU convencionales con los pesos distribuidos.
- El modo `WHISPER_MODE=fast` necesita permisos de bloqueo de memoria (`ulimit -l`) superiores a 116 MiB.
- La cuantización INT8 introduce una degradación mínima pero medible: WER del 4,44% frente al 4,39% en FP32 sobre 500 clips test-clean.
- Los benchmarks se midieron en condiciones concretas (firmware 2.7.6, driver 3.2.2, temperatura de dispositivo igual o inferior a 70 °C); el rendimiento puede variar con otras versiones o condiciones térmicas.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- La licencia Apache 2.0 se hereda de openai/whisper-small; deben respetarse las obligaciones de NOTICE y atribución.
- Como todo modelo ASR, existe riesgo de errores de transcripción en audio con ruido, acentos marcados o vocabulario especializado; no se documentan sesgos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-small-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio del modelo)
