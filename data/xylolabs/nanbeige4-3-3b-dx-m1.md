# Xylolabs/Nanbeige4.3-3B-DX-M1

## Resumen

Nanbeige4.3-3B-DX-M1 (denominado `Nanbeige4.3-3B-DEEPX` en su model card) es un empaquetado en INT8 de tipo DXNN v9 del modelo base Nanbeige/Nanbeige4.3-3B, publicado por Xylolabs. Su objetivo es ejecutar el modelo íntegramente en NPUs DEEPX DX-M1 mediante el runtime dx-open-runtime. El empaquetado incluye tanto las capas del Transformer como la LM-head repartida en 21 shards sin atar, de forma que toda la inferencia se realiza en el acelerador.

El modelo base emplea una arquitectura de tipo looped transformer: 22 capas únicas que se ejecutan dos veces, lo que da lugar a 44 capas efectivas. El repositorio ocupa 4,7 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo original. No se dispone de información sobre longitud de contexto nativa del modelo base en la documentación consultada; el ejemplo de ejecución del runtime utiliza `--ctx 1024`.

Su relevancia radica en ser una cuantización INT8 orientada específicamente a NPUs de borde (edge NPU), con métricas de fidelidad frente a FP32 publicadas por el autor y soporte de un runtime en C++20 con OpenMP. Es un proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer: 22 capas únicas ejecutadas 2 veces (44 capas efectivas) |
| Parametros totales | No disponible (modelo base de 3B, sin desglose publicado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `--ctx 1024` |
| Tipos de cuantizacion | INT8 (formato DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack y grafos para dx-open-runtime); no safetensors ni GGUF |
| Libreria | dxrt |
| Tamano del repositorio | 4,7 GB |
| Modelo base | Nanbeige/Nanbeige4.3-3B (revision `2840e39d4ab7`) |
| Hardware objetivo | DEEPX DX-M1 (NPU de borde) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de tipo looped transformer del Nanbeige4.3-3B: 22 capas de Transformer únicas que se aplican dos veces en secuencia, lo que produce 44 capas efectivas y, según la model card, 21 shards de LM-head no atados que se ejecutan también en la NPU. Xylolabs no ha publicado información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles en la documentación consultada.

La innovación técnica del pack es la cuantización INT8 en formato DXNN v9, diseñada para ejecutar todos los componentes (capas y LM-head) en el DX-M1. El autor publica métricas de fidelidad frente a FP32: KL de 0,01291 y top-1 del 95,30 % en WikiText-2 (4.088 filas), y KL de 0,00674 y top-1 del 94,94 % en una evaluación de chat de 8 prompts (494 filas). En una prueba de 33 elementos con respuestas greedy y modo thinking activado, el modelo acierta 31/33 frente a 32/33 del BF16. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva sobre el runtime dx-open-runtime.
- Modo thinking: la model card menciona una comprobación con "thinking on", lo que indica soporte de etiquetas think.
- Conversación con plantilla de chat: la model card indica que, para respuestas de chat, debe aplicarse la plantilla de chat del modelo antes de codificar los tokens.
- Ejecución íntegra en NPU DX-M1, incluidas las 44 capas efectivas y la LM-head repartida en 21 shards.
- Tokenización mediante `pack/tokenizer.json`.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni multilingüismo.

## Casos de uso

- Despliegue en dispositivos de borde con NPU DX-M1: el pack está pensado para ejecutar el modelo localmente en hardware DEEPX sin GPU, lo que permite prototipos de inferencia en dispositivos embebidos o appliances con una tarjeta M.2 DX-M1.
- Evaluación de cuantización INT8 frente a FP32: las métricas de KL y top-1 publicadas permiten comparar la fidelidad del pack con el modelo original en tareas de lenguaje y chat, útil para decidir si la pérdida de precisión es aceptable.
- Integración en pipelines C++ propios: el runtime se compila con g++ (C++20, `-march=native`, `-fopenmp`) y se controla por línea de comandos con `--pack`, `--graphs`, `--ctx`, `--max-new` y `--output`, lo que facilita su inclusión en sistemas existentes.
- Generación de texto en modo batch offline: la interfaz basada en ficheros de IDs (`prompt.ids`) y directorio de salida permite procesar prompts por lotes sin servidor HTTP.
- Prototipado de asistentes conversacionales locales: con la plantilla de chat aplicada y modo thinking, el modelo puede sostener conversaciones de una sola pasada en contextos de hasta 1024 tokens (valor del ejemplo de ejecución).
- Investigación en arquitecturas looped transformer: al exponer 44 capas efectivas a partir de 22 capas únicas, el pack sirve como banco de pruebas para estudiar el comportamiento de las capas reutilizadas en hardware de borde.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1_new_rt` sobre `dxm1-open 3.0.0`, prompt de 128 tokens y 128 tokens de salida greedy (mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 3,421 GiB |
| Velocidad de decodificacion (44 capas efectivas) | 4,28 tokens/s (233,49 ms TPOT) |
| WikiText-2 KL / top-1 vs FP32 (4.088 filas) | 0,01291 / 95,30 % |
| Chat de 8 prompts KL / top-1 vs FP32 (494 filas) | 0,00674 / 94,94 % |
| Comprobacion de respuestas greedy (33 items, thinking on) | 31/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria residente en DX-M1: 3,421 GiB según la medición del autor.
- Hardware objetivo: NPU DEEPX DX-M1 en tarjeta M.2 (PCIe Gen3 x4), con firmware 2.7.6 probado.
- Host de prueba: Ryzen 5 9600X.
- GPU: no aplica; el pack está orientado a NPU DX-M1, no a GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible (el formato DXNN v9 y el runtime dx-open-runtime no soportan, según la documentación, ejecución en GPU).
- Opciones de despliegue: runtime propio `dx-open-runtime` (rama `cpp-runtime-3.2.2`) con el ejecutable `dxm1_new_rt` compilado contra `src/dxm1_new_rt.cpp`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 233,49 ms por token (TPOT) y 4,28 tokens/s en decodificación con 44 capas efectivas, medidos con prompt y salida de 128 tokens.
- Dependencias de software: `uv` (0.14.0 en el ejemplo), `huggingface-hub`, `tokenizers<1` y un compilador g++ con OpenMP.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-DX-M1 (este) | 3B base, 44 capas efectivas | Looped transformer, INT8 DXNN v9 | No disponible (ejemplo con 1024) | DXNN v9 | Apache 2.0 | NPU DEEPX DX-M1 |
| Nanbeige/Nanbeige4.3-3B | 3B | Looped transformer (22 capas únicas) | No disponible | Pesos originales del modelo base | Apache 2.0 | GPU/CPU genéricos |
| Cuantizaciones GGUF del modelo base | 3B | Looped transformer | No disponible | GGUF | Apache 2.0 | CPU/GPU con llama.cpp |

Nota: la model card menciona "Full timings, ablations, and GGUF baselines" en BENCHMARKS.md, pero no se han incluido los datos de esas comparaciones en la información disponible.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el pack solo se ejecuta en NPU DEEPX DX-M1 mediante dx-open-runtime; no se documenta soporte para GPU, CPU ni otras NPUs.
- Fidelidad inferior al BF16 en tareas de razonamiento: 31/33 frente a 32/33 en la comprobación greedy con thinking on, lo que indica una pérdida medible aunque pequeña.
- Contexto de ejemplo limitado a 1024 tokens en el comando de arranque; no se especifica la longitud de contexto máxima soportada por el pack.
- Sin información sobre idiomas soportados ni sobre sesgos del modelo base.
- Riesgo de alucinación no evaluado en la documentación consultada; los benchmarks publicados miden fidelidad de cuantización, no calidad intrínseca del modelo.
- Licencia Apache 2.0 heredada del modelo base, con NOTICE adicional; verificar el NOTICE antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; "DEEPX" y "DX-M1" son marcas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa.
- Requiere aplicar la plantilla de chat del modelo para respuestas conversacionales; no hacerlo degrada la calidad de la salida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-DX-M1
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (imágenes de marca): https://github.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
