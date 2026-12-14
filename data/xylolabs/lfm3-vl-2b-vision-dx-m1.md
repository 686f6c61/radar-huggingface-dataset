# Xylolabs/LFM3-VL-2B-Vision-DX-M1

## Resumen

LFM3-VL-2B-Vision-DX-M1 es un paquete de grafos compilados en formato DXNN v9 (INT8) y runtime de host para la torre de visión y el proyector multimodal del modelo LiquidAI/LFM3-VL-2B, orientado a aceleradores NPU DEEPX DX-M1. Lo publica Xylolabs y no es un modelo entrenado desde cero, sino una cuantización y compilación del componente visual del modelo base para ejecución en hardware de borde.

El paquete contiene 59 grafos lineales con batch estático S=16 que cubren la proyección de parches, 14 capas de visión híbridas (9 capas ShortConv con convolución depthwise 3x3 y 5 capas de atención completa) y un proyector pixel-unshuffle de 2 capas con activación GELU. Codifica una imagen de 384x384 (576 parches) en 144 embeddings visuales de 2048 dimensiones que consume el decodificador de texto LFM3-VL-2B.

Su relevancia radica en que demuestra la viabilidad de ejecutar la parte visual de un modelo multimodal de 2B parámetros en una NPU de bajo consumo (tarjeta M.2 DX-M1 con 3,92 GiB de LPDDR5), ocupando solo 0,178 GiB de memoria residente y con una latencia mediana de 879 ms por imagen, lo que abre la puerta a inferencia multimodal en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision transformer hibrida (9 capas ShortConv con convolucion depthwise 3x3 + 5 capas de atencion completa) y proyector multimodal pixel-unshuffle de 2 capas con GELU; grafos DXNN v9 compilados para NPU DEEPX DX-M1 |
| Parametros totales | No disponible (el paquete cubre solo la torre de vision y el proyector del modelo base LFM3-VL-2B de 2B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el componente visual procesa imagenes de 384x384 con 576 parches que se proyectan a 144 tokens visuales de 2048 dimensiones) |
| Tipos de cuantizacion | INT8 con SmoothQuant para escalado de entrada y calibracion GPTQ de pesos; pesos de normalizacion, tablas RoPE 2D, kernels depthwise y sesgos en FP32 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | Grafos DXNN v9 (.dxnn) con batch estatico S=16, E/S FP32; pack de host con ficheros .f32, dims.txt, graphs.txt y configuracion JSON |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: compila y cuantiza a INT8 la torre de visión y el proyector del modelo LiquidAI/LFM3-VL-2B. La torre de visión consta de 14 capas híbridas, de las cuales 9 son capas ShortConv (convolución depthwise 3x3 con atención con compuerta) y 5 son capas de atención completa. El proyector multimodal es una red de 2 capas con activación GELU y operación pixel-unshuffle que reduce 576 parches a 144 tokens visuales de 2048 dimensiones.

La cuantización emplea INT8 en todas las proyecciones densas con escalado de entrada SmoothQuant y calibración de pesos GPTQ, manteniendo en FP32 los pesos de RMSNorm, QK-Norm, tablas coseno/seno de RoPE 2D, kernels de convolución depthwise 3x3, pesos de LayerNorm, sesgos del proyector y escalas SmoothQuant. Los 59 grafos se compilan con dx-com 2.5.1 en particiones únicas NPU 1 / CPU 0 con batch estático S=16, lo que permite ejecutar toda la torre visual en la NPU sin intervención de la CPU.

## Capacidades

- Codificación de imágenes RGB de 384x384 en 144 embeddings visuales de 2048 dimensiones para consumo por el decodificador de texto LFM3-VL-2B.
- Ejecución íntegra de la torre de visión y el proyector en NPU DEEPX DX-M1 (59/59 grafos en NPU 1 / CPU 0).
- Inferencia multimodal en dispositivos de borde con memoria limitada (0,178 GiB de LPDDR5 residente).
- Preprocesado integrado de parches de 16x16 con normalización media 0,5 y desviación 0,5.
- Compatibilidad con el runtime MIT dx-open-runtime y el runner C++20 incluido.
- No se documentan capacidades de generación de texto, tool calling, agentes, matemáticas o código propias de este paquete, ya que corresponden al decodificador de texto del modelo base.

## Casos de uso

- Asistencia visual en dispositivos de borde: el paquete ejecuta la torre de visión en una NPU DX-M1 de 3,92 GiB, permitiendo clasificación, descripción o VQA local sin GPU dedicada, con 0,178 GiB de memoria residente y latencia cercana a 0,88 s por imagen.
- Sistemas de inspección industrial embebidos: con 879 ms de latencia mediana por imagen de 384x384 y batch S=16, se puede procesar una secuencia de imágenes en una cadena de producción donde la NPU comparte placa con el decodificador de texto.
- Kioscos interactivos con entrada de cámara: el modelo base LFM3-VL-2B puede recibir los 144 tokens visuales producidos por este paquete para responder preguntas sobre lo que ve la cámara, con toda la parte visual descargada a la NPU.
- Robots móviles de bajo consumo: la combinación de torre visual en NPU y decodificador de texto en CPU/GPU permite dotar de percepción visual a plataformas con restricciones térmicas y de batería.
- Prototipado de pipelines multimodales en hardware DEEPX: el paquete incluye runner C++20, manifiesto de grafos y recibos de paridad coseno (0,9966 medio) que permiten validar despliegues antes de integrar el decodificador.
- Evaluación de cuantización INT8 para visión: los grafos y el fichero silicon-eval.json documentan paridad FP32 frente a INT8, útil para investigar pérdida de precisión en torres visuales cuantizadas.
- Procesamiento por lotes en servidor con NPU: el batch estático S=16 permite agrupar hasta 16 imágenes por pasada, adecuado para tareas de etiquetado o indexación visual en entornos con varias tarjetas DX-M1.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5) con dx-open-runtime sobre el driver dxm1-open 3.0.0, sobre 4 imágenes de validación COCO de 384x384 y 10 ejecuciones cronometradas tras 1 calentamiento:

| Metrica | Valor |
|---|---|
| Grafos compilados | 59 DXNN v9 (M1A_4K, 59/59 NPU 1 / CPU 0, S=16, dx-com 2.5.1) |
| Memoria residente en DX-M1 | 191.598.592 bytes (0,178 GiB, 4,5 % de 3,92 GiB LPDDR5) |
| Tiempo de carga del modelo | 111,4 ms |
| Latencia de codificacion de imagen (384x384, mediana de 10 ejecuciones) | 879,238 ms wall (186,726 ms firmware NPU, 667,689 ms despacho del runtime) |
| Paridad coseno FP32 en 4 imagenes (576 tokens) | 0,996611 media (0,995032-0,997674 por imagen) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5).
- Memoria residente en dispositivo: 0,178 GiB (191.598.592 bytes), dejando más de 3,7 GiB de DRAM para el decodificador de texto LFM3-VL-2B.
- Driver y runtime: kernel dxm1-open 3.0.0 (exec_abi=3) y dx-open-runtime (MIT), con compilador dx-com 2.5.1 para regenerar grafos.
- Entorno de compilación del runner: g++ con C++20, OpenMP y enlazado contra dx_open_rt.cpp.
- No cabe en GPU consumer (RTX 4090, etc.) porque los grafos DXNN v9 son específicos de la NPU DX-M1; para ejecutar el modelo base LFM3-VL-2B en GPU sería necesario usar los pesos originales de LiquidAI.
- Opciones de despliegue: dx-open-runtime con el runner lfm3vl_vit incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este paquete.
- Latencia medida: 879,238 ms wall por imagen de 384x384 (mediana de 10 ejecuciones), con 186,726 ms de firmware NPU y 667,689 ms de despacho del runtime. Throughput estimado en batch S=16: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Vision-DX-M1 (este) | Torre visual del LFM3-VL-2B (2B en el modelo base) | No disponible (144 tokens visuales por imagen 384x384) | 879 ms por imagen en DX-M1, paridad coseno 0,9966 | LFM Open License v1.0 | Hugging Face, runtime dx-open-runtime |
| LiquidAI/LFM3-VL-2B (modelo base) | 2B | No disponible | No disponible en la informacion proporcionada | LFM Open License v1.0 | Hugging Face |
| Otras cuantizaciones del LFM3-VL-2B para GPU (GGUF, AWQ, etc.) | 2B | No disponible | No disponible | LFM Open License v1.0 | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de benchmarks de tareas frente a alternativas de la misma categoría (torres visuales cuantizadas para NPU de borde) en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo cubre la torre de visión y el proyector: no incluye el decodificador de texto LFM3-VL-2B, por lo que no puede generar respuestas por sí solo.
- Los grafos DXNN v9 son específicos de la NPU DEEPX DX-M1 con firmware 2.7.6 y driver dxm1-open 3.0.0; no son portables a otras NPU ni a GPU sin recompilación.
- El batch es estático S=16, lo que impone un tamaño fijo de lote y puede desperdiciar cómputo en inferencias de una sola imagen.
- La cuantización INT8 introduce una pérdida de paridad frente a FP32 (coseno medio 0,9966, mínimo 0,9950), que puede acumularse en tareas visuales sensibles.
- La resolución de entrada está fijada a 384x384 con parches de 16x16 y normalización media 0,5 / desviación 0,5; no se documenta soporte para resoluciones variables.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE antes de desplegar en producción.
- No se documentan idiomas soportados ni sesgos conocidos en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado el 2026-12-14, por lo que carece de validación comunitaria.
- El proyecto depende de dx-open-runtime y del compilador dx-com 2.5.1; la cadena de herramientas es mantenida por Xylolabs y su continuidad no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Runtime y herramientas de compilación: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks del paquete: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DX-M1/blob/main/BENCHMARKS.md
- Manifiesto: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DX-M1/blob/main/MANIFEST
- Datos comparativos entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de tensix-bfp-gptq (assets e identidad visual): https://github.com/XylolabsInc/tensix-bfp-gptq
