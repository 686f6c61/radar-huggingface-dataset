# yieldspace/chibi-asr-v2-kiri

## Resumen
`chibi-asr-v2-kiri` es un paquete de reconocimiento automático del habla (ASR) en japonés para streaming, publicado por `yieldspace` y derivado del modelo base `simulacra-inc/chibi-asr-v2`. Se distribuye como un bundle Graph IR v2 de 15,75 MB optimizado para `kiri-runtime`, con pesos cuantizados w4_obq (INT4 con calibración de activaciones en el encoder y INT8 en la cabeza joiner) y licencia Apache-2.0. La arquitectura del modelo base es Zipformer2 con predictor convolucional sin estado y joiner transducer, con 25,0 millones de parámetros según la model card y 13.533.257 parámetros de pesos completos según los metadatos del Hub.

El modelo está pensado para inferencia de baja latencia y bajo consumo de memoria en CPU, Metal, CUDA, WASM32+SIMD128 y WebGPU en navegador, con una ventana de activación estática de 3,87 MB y cero asignaciones en tiempo de ejecución. Incluye un vocabulario de 4.935 tokens y decodificación en trozos de 320 ms. Ahora mismo es relevante para despliegues de ASR en el borde y en navegador sin infraestructura GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 + predictor convolucional sin estado + joiner transducer |
| Parámetros totales | 25,0 M (según model card); 13.533.257 parámetros de pesos completos (metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; decodificación en streaming con trozos de 320 ms |
| Tipos de cuantización | w4_obq (INT4 en encoder y embeddings, INT8 en joiner) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Graph IR v2 JSON (`kiri_graph.json`) y `model.safetensors` empaquetado (15.747.468 bytes) |

## Arquitectura y entrenamiento
El componente de reconocimiento sigue el esquema Zipformer2 para el encoder, con un predictor convolucional sin estado y un joiner de tipo transducer. La model card describe la inferencia como streaming a 320 ms por trozo, con `beam=8` en las evaluaciones. El paquete KIRI convierte el modelo en un grafo multi-función (`encoder_chunk`, `predictor`, `joiner`) con optimización `O3` en C++23 y front-end embebido (`frontend_mean`, `frontend_std`, `silence_frame` y `config`). La función `encoder_chunk` permite backend automático (WebGPU, Metal o CUDA con fallback a CPU/WASM), mientras que `predictor` y `joiner` están fijados a CPU para evitar sincronizaciones GPU por fotograma.

La cuantización aplicada es `w4_obq`, una cuantización INT4 calibrada por activaciones mediante OBQ en las capas lineales y embeddings del encoder, que se combina con una cabeza joiner en INT8. El paquete ocupa 15,75 MB, lo que supone una reducción de 6,35× respecto a los 100,06 MB en FP32 y un 15,8% less que el GGUF int4 oficial de 18,7 MB. No se proporcionan detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si se usó RLHF o DPO.

## Capacidades
- Reconocimiento de voz en japonés en modo streaming, con decodificación en trozos de 320 ms.
- Inferencia de bajo consumo de memoria con un arena de activaciones estática de 3,87 MB y cero asignaciones en tiempo de ejecución.
- Ejecución multiplataforma en CPU, Metal, CUDA, WASM32+SIMD128 y WebGPU en navegador.
- Vocabulario de 4.935 tokens con gestión de fillers incluida en la configuración del grafo.
- Decodificación con búsqueda por haz (`beam=8` en los benchmarks publicados).
- No se indica soporte de tool calling, capacidades de agente, visión ni audio adicional.

## Casos de uso
- Subtitulado en directo en navegador: el bundle se ejecuta con WebGPU o WASM y decodifica en trozos de 320 ms, lo que permite transcribir audio de micrófono o de una llamada web sin servidor de inferencia.
- Dictado en aplicaciones de escritorio para japonés: la integración con `kiri-runtime` permite incrustar el reconocedor en Electron o apps nativas usando Metal o CUDA como backend del encoder.
- Transcripción en dispositivos de borde sin GPU dedicada: con 15,75 MB de pesos y un arena de 3,87 MB, cabe en dispositivos con memoria muy limitada y sin asignaciones dinámicas.
- Anotación y búsqueda de archivos de audio en japonés: el streaming por chunks permite procesar ficheros largos de forma incremental y generar transcripciones alineadas con marcas temporales.
- Atención al cliente con voz en japonés: el modelo puede alimentar un pipeline de ASR en tiempo real que entregue texto a un sistema de respuesta o a un agente conversacional.
- Prototipado de aplicaciones de voz en CI o entornos de pruebas: la API de `kiri-runtime` y el bundle autocontenido permiten ejecutar pruebas de transcripción en contenedores sin GPU.

## Benchmarks y rendimiento
Evaluado sobre JSUT (48 utt) y ReazonSpeech (48 utt), con chunks de streaming de 320 ms y `beam=8`:

| Variante | Tamaño (`safetensors`) | vs GGUF int4 oficial | CER macro (stream) | CER JSUT | CER Reazon | RTFx encoder |
|---|---:|---:|---:|---:|---:|---:|
| FP32 oficial (`safetensors`) | 100,06 MB | — | — | — | — | — |
| GGUF int8 oficial | 29,30 MB | — | — | — | — | — |
| GGUF int4 oficial | 18,70 MB | 0,0% | — | — | — | — |
| `fp32_O3` (KIRI Graph IR) | 99,16 MB | +430,3% | 0,15365 | 0,0819 | 0,2254 | 6,37× |
| `w8_obq` | 27,18 MB | +45,4% (frente a int8, −7,2%) | 0,15201 | 0,0778 | 0,2262 | 6,20× |
| **`w4_obq` (este repo)** | **15,75 MB** | **−15,8%** | **0,15272** | **0,0809** | **0,2246** | **5,44×** |

El CER macro de `w4_obq` (0,15272) es prácticamente idéntico al de `fp32_O3` (0,15365) y ligeramente inferior al de `w8_obq` (0,15201), con un tamaño un 84% menor que la versión FP32.

## Requisitos de hardware
- VRAM/RAM estimada: pesos de 15,75 MB más un arena de activaciones estática de 3,87 MB; en la práctica, la huella de memoria del modelo es inferior a 25 MB, sin contabilizar el runtime.
- GPU recomendadas: cualquier GPU con soporte de Metal, CUDA o WebGPU; no se publican requisitos mínimos concretos. Para CPU y WASM se usa el backend de respaldo.
- Compatibilidad con GPU de consumo: sí, cabe ampliamente en cualquier GPU de consumo con soporte de WebGPU o CUDA, así como en CPU.
- Opciones de despliegue: `kiri-runtime` (Python), WASM32+SIMD128 y WebGPU en navegador; el paquete no incluye pesos en GGUF ni safetensors estándar para vLLM, Ollama o TGI.
- Latencia y throughput: no se publican valores absolutos, solo el RTFx del encoder (5,44× para `w4_obq`, 6,37× para `fp32_O3`) medido en el entorno de evaluación del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / stream | CER macro (stream) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yieldspace/chibi-asr-v2-kiri` (`w4_obq`) | 25,0 M (card) / 13,53 M (metadatos) | chunks de 320 ms | 0,15272 | Apache-2.0 | Hugging Face, kiri-runtime |
| `simulacra-inc/chibi-asr-v2` (GGUF int4 oficial) | 25,0 M | no disponible | no disponible en la información | Apache-2.0 | Hugging Face |
| `simulacra-inc/chibi-asr-v2` (FP32 oficial) | 25,0 M | no disponible | no disponible en la información | Apache-2.0 | Hugging Face |
| `w8_obq` del mismo bundle | 25,0 M | chunks de 320 ms | 0,15201 | Apache-2.0 | dentro del repo KIRI |

No se dispone de información sobre otros modelos ASR japoneses comparables en la documentación proporcionada.

## Limitaciones y advertencias
- Solo soporta japonés; no se han documentado capacidades multilingües.
- Los benchmarks de CER cubren únicamente 48 utt de JSUT y 48 utt de ReazonSpeech, una muestra pequeña que no garantiza el rendimiento en dominios acústicos distintos.
- No se detallan sesgos del modelo ni el dataset de entrenamiento, lo que dificulta evaluar su comportamiento en acentos, ruido o jerga.
- El riesgo de alucinación en ASR se manifiesta como inserciones de texto en tramos de silencio o ruido; el paquete incluye un parámetro `silence_frame`, pero no se documenta su eficacia.
- El despliegue está ligado a `kiri-runtime` y al formato Graph IR v2; no hay ficheros GGUF ni safetensors estándar listados en el repositorio.
- Los metadatos del Hub (13.533.257 parámetros de pesos) no coinciden con los 25,0 M declarados en la model card; conviene verificar el recuento real antes de planificar presupuestos de memoria.
- No hay información sobre latencia absoluta ni throughput en hardware concreto, por lo que las cifras de RTFx son relativas al entorno del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yieldspace/chibi-asr-v2-kiri
- Modelo base: https://huggingface.co/simulacra-inc/chibi-asr-v2
- Demo en navegador (WebGPU + WASM): https://huggingface.co/spaces/yieldspace/chibi-asr-v2-kiri-demo
- Optimizador KIRI: https://github.com/yieldspace/kiri
- Runtime KIRI: https://github.com/yieldspace/kiri-runtime
