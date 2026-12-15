# Xylolabs/whisper-large-v3-turbo-DX-M1

## Resumen

whisper-large-v3-turbo-DX-M1 es una cuantización a INT8 en formato DXNN de openai/whisper-large-v3-turbo, publicada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El objetivo es desplegar reconocimiento automático del habla (ASR) en hardware de borde con aceleración NPU, reduciendo el coste computacional frente a la inferencia en FP32 sobre CPU o GPU.

El paquete contiene 94 grafos DXNN que ocupan 1113,7 MB de memoria del dispositivo. La NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario; el host se encarga del cálculo log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El modelo base es Whisper large-v3-turbo, de arquitectura transformer encoder-decoder para voz, y esta variante está orientada exclusivamente a transcripción en inglés sin marcas de tiempo.

Su relevancia radica en que demuestra una ruta práctica para llevar un modelo ASR de gran tamaño a una NPU de bajo consumo con pérdida mínima de precisión: en 100 clips de LibriSpeech test-clean obtiene un WER del 3,16 %, frente al 3,52 % del modelo original en PyTorch FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) cuantizado a INT8 en grafos DXNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de hasta 30 s a 16 kHz mono) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | en (solo inglés; otros idiomas y traducción no evaluados) |
| Licencia | MIT |
| Formato de pesos | Grafos DXNN (94 grafos) empaquetados con el runner C++ de dx-open-runtime |

## Arquitectura y entrenamiento

Se trata de una cuantización post-entrenamiento del modelo openai/whisper-large-v3-turbo (commit 41f01f3fe87f), que mantiene la arquitectura transformer encoder-decoder original de Whisper. La partición de cómputo es híbrida: la NPU DX-M1 ejecuta el encoder completo, las proyecciones del decoder y la cabeza de vocabulario, mientras que la CPU host realiza el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy.

No se dispone de información sobre el proceso de cuantización más allá de que produce grafos INT8 para el runtime dx-open-runtime y el driver dxm1-open. El modelo base fue entrenado por OpenAI; esta variante no aporta datos de entrenamiento propios ni información sobre RLHF o DPO. El prompt incluido en el manifiesto corresponde a transcripción en inglés sin marcas de tiempo.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de 16 kHz mono de hasta 30 segundos.
- Transcripción sin marcas de tiempo (el prompt del paquete está fijado a ese modo).
- Ejecución acelerada en NPU DEEPX DX-M1 con cuantización INT8.
- Decodificación greedy en el host a partir de los tokens generados por la NPU.
- No se ha evaluado soporte multilingüe ni traducción de voz.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Transcripción local en dispositivos de borde: el modelo cabe en una NPU DX-M1 con 1113,7 MB de memoria de dispositivo, lo que permite ASR en equipos embebidos sin GPU dedicada.
- Procesado de audio en tiempo casi real: con un factor de tiempo real de 0,2641 sobre un clip de 11,065 s, es adecuado para transcripción de flujos de voz en aplicaciones de interacción por voz.
- Subtitulado y actas de reuniones en inglés: la ventana de 30 s por segmento permite trocear grabaciones largas y transcribirlas por bloques.
- Integración en pipelines de voz a texto en servidores con NPU: el runner C++ se compila en Linux y produce `ids.txt` y `timing.json`, facilitando su encadenado con otros servicios.
- Evaluación y prototipado de hardware DEEPX: sirve como referencia de rendimiento ASR para comparar con whisper.cpp o con las cifras publicadas por DEEPX.
- Aplicaciones de accesibilidad en inglés: transcripción de voz para personas con discapacidad auditiva en entornos con recursos limitados.

## Benchmarks y rendimiento

Mediciones realizadas en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver dxm1-open 3.2.2. Mediana de 10 ejecuciones sobre el clip `6930-75918-0004` de LibriSpeech test-clean (11,065 s) y WER sobre 100 clips adicionales (2.186 palabras).

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion (clip de 11,065 s) | 2,922 s (RTF 0,2641) |
| Tiempo del encoder | 2,640 s |
| Memoria de dispositivo | 1113,7 MB (94 grafos) |
| Tokens en el clip de benchmark | igual que PyTorch FP32 |
| WER en 100 clips test-clean | 3,16 % (PyTorch FP32: 3,52 %) |

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver dxm1-open 3.2.2.
- Memoria de dispositivo: 1113,7 MB para los 94 grafos DXNN.
- Host Linux con compilador C++20 y OpenMP; el runner se compila con `g++ -O3 -std=c++20 -march=native -fopenmp`.
- En modo `WHISPER_MODE=fast` se reservan unos 75 MiB de memoria del host para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad.
- No se ejecuta en GPU consumer ni en CPU sin NPU DX-M1; el despliegue depende de dx-open-runtime.
- No se dispone de datos de latencia o throughput más allá del benchmark indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-DX-M1 | no disponible | audio de hasta 30 s | WER 3,16 % en 100 clips test-clean (DX-M1) | MIT | Hugging Face (Xylolabs) |
| openai/whisper-large-v3-turbo | no disponible | audio de hasta 30 s | WER 3,52 % en los mismos 100 clips (PyTorch FP32) | MIT | Hugging Face (OpenAI) |
| whisper.cpp | no disponible | audio de hasta 30 s | no disponible en la información proporcionada | MIT | GitHub |

La comparación con whisper.cpp y con las cifras publicadas por DEEPX se remite a BENCHMARKS.md del repositorio, no incluido en la información disponible.

## Limitaciones y advertencias

- Solo se ha evaluado transcripción en inglés sin marcas de tiempo; otros idiomas y la traducción no están verificados.
- El prompt está fijado en `pack/manifest.txt`; cambiar de tarea requiere ajustar el paquete.
- El modelo depende de hardware y software específicos (NPU DX-M1, dx-open-runtime, driver dxm1-open); no es portable a otras plataformas sin reconversión.
- Los grafos ocupan 1113,7 MB de memoria de dispositivo, lo que limita su uso en variantes de NPU con menos memoria.
- El runner C++ es una copia del runtime con el que se midió; un runner en Rust está planificado pero no disponible.
- Riesgo de alucinación propio de los modelos Whisper en audio con ruido o silencios largos; no se documentan mitigaciones específicas.
- La licencia MIT proviene del modelo base; deben revisarse NOTICE y LICENSE del repositorio para obligaciones de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio del modelo)
