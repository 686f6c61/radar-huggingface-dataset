# xThr45hx/LFM2.5-24B-A2B-Tensor_G6

## Resumen

LFM2.5-24B-A2B-Tensor_G6 es un paquete de programas NPU precompilados y expertos "fríos" cuantizados a 2 bits, publicado por el usuario `xThr45hx`, que permite ejecutar el modelo LFM2.5-24B-A2B de LiquidAI (24.000 millones de parámetros totales, 2.000 millones activos, arquitectura MoE de 40 capas) de forma nativa en la NPU del Google Tensor G6, el SoC de los Pixel 11. No es un modelo entrenado por el autor, sino una conversión y optimización de pesos e instrucciones para hardware móvil.

El paquete ocupa 3,5 GB e incluye los programas de decodificación y prefill para la NPU, expertos MoE cuantizados a 2 bits con entrenamiento específico para las rutas menos usadas, una caché KV rotada de 4 bits (`uint4` para K y V) y el tokenizador y metadatos de arquitectura. Según la model card, alcanza 22,1 tokens por segundo en contexto de 4.000 tokens y entre 15,4 y 11,2 tokens por segundo hasta 59.000 tokens de contexto, sin fallos registrados.

Su relevancia reside en que demuestra inferencia de un MoE de 24.000 millones en un smartphone mediante cuantización agresiva (int4 en los expertos activos, int2 en los fríos) y compilación específica para el acelerador neuronal del Tensor G6, algo poco habitual en el ecosistema abierto de inferencia en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 40 capas (30 de convolución corta y 10 de atención) sobre base LFM2.5-24B-A2B de LiquidAI; programas NPU compilados para Tensor G6 |
| Parametros totales | 24.000 millones (24B) |
| Parametros activos | 2.000 millones (2B) |
| Longitud de contexto | Hasta 59.000 tokens medidos; configuración de lanzamiento con `--ctx 16384`; caché KV rotada `uint4` K + `uint4` V |
| Tipos de cuantizacion | int4 (pesos activos en caliente y embeddings `q6k` heredados del GGUF), int2 entrenado (expertos fríos, 2,1 GB), KV cache uint4 rotada |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | Programas NPU propietarios (`progs24q4m`, `pf24q4`, `progs24LK`, `pf24LK`, `x2h`, `lfm24`), tokenizador `tok.bin`, mapas de empaquetado `map24_i4.g6m` y `map24_i2.g6m`; requiere adicionalmente el GGUF `LFM2.5-24B-A2B-QAD-Q4_0.gguf` de LiquidAI en tiempo de carga |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-24B-A2B de LiquidAI: un transformer con mezcla de expertos (MoE) de 40 capas, de las cuales 30 usan convoluciones cortas y 10 usan atención, con 2.000 millones de parámetros activos de un total de 24.000 millones. Sobre esa arquitectura, este repositorio aporta una compilación para la NPU del Tensor G6 que distingue entre expertos "calientes" (8 por capa, cuantizados a int4 y tomados del GGUF estándar de LiquidAI) y expertos "fríos" cuantizados a 2 bits mediante entrenamiento específico (`x2h`), además de una caché KV rotada de 4 bits que reduce el tamaño de la KV en un 1,9x con un KL de 0,048 frente a int8, según el autor, con precisión equivalente a int8 en pruebas de documentos multi-salto de 19.000 tokens.

El entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no está detallado en la información disponible. El autor tampoco describe el procedimiento de entrenamiento de los expertos fríos a 2 bits, más allá de indicar que están entrenados y que ocupan 2,1 GB. La carga requiere combinación de pesos: los embeddings `q6k` y los expertos calientes int4 provienen del GGUF oficial de LiquidAI, mientras que la NPU ejecuta los programas compilados de decodificación (`progs24q4m`) y prefill (`pf24q4`).

## Capacidades

- Generación de texto y conversación multirronda, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento, generación de código, matemáticas y capacidades multilingües: no disponibles explícitamente en la información proporcionada; se corresponden con las del modelo base LFM2.5-24B-A2B de LiquidAI, que no se documenta en este repositorio.
- Ejecución nativa en dispositivo mediante la NPU del Tensor G6, a través del servidor compatible con la API de OpenAI `lfm_serve` (puerto 8103, alias `lfm24`, plantilla `24b`).
- Soporte de contexto largo con programas específicos (`progs24LK`, `pf24LK`) y caché KV rotada de 4 bits hasta 59.000 tokens medidos.
- Tool calling, function calling y agentes multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en Pixel 11 sin conexión: el modelo se sirve localmente en la NPU a 22,1 tokens/s en contexto de 4.000 tokens, lo que permite mantener un chatbot privado sin enviar datos a la nube.
- Resumen y consulta sobre documentos extensos: con los programas de contexto largo y la caché KV rotada, puede procesar hasta 59.000 tokens, útil para preguntas sobre informes o correos largos íntegramente en el dispositivo.
- Prototipado de aplicaciones móviles con API OpenAI: el servidor `lfm_serve` expone un endpoint compatible en el puerto 8103, de modo que una app Android puede apuntar a `localhost` sin adaptar el código del cliente.
- Investigación sobre cuantización extrema en MoE: el repositorio documenta una estrategia de expertos calientes int4 y fríos int2 con métricas de KL, útil como referencia para quienes estudian compresión de modelos en hardware dedicado.
- Evaluación de aceleradores NPU propietarios: permite medir rendimiento y latencia reales (de 22,1 a 11,2 tokens/s según contexto) sobre Tensor G6 en condiciones controladas.
- Despliegue en entornos de campo o con requisitos de privacidad: en escenarios sin conectividad fiable, la inferencia local evita depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por el autor son mediciones de velocidad en la NPU del Tensor G6 y una comparación de calidad de la caché KV:

| Metrica | Valor |
|---|---|
| Velocidad en contexto de 4.000 tokens | 22,1 tokens/s |
| Velocidad hasta 59.000 tokens de contexto | 15,4 a 11,2 tokens/s |
| Crashes registrados en esas pruebas | 0 |
| Divergencia KL de la KV uint4 rotada frente a int8 | 0,048 |
| Reducción del tamaño de la caché KV | 1,9x |
| Pruebas de documentos multi-salto | 19.000 tokens, precisión equivalente a int8 según el autor |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Dispositivo obligatorio: Pixel 11 con 16 GB de RAM (Pro XL o Fold), con aproximadamente 7 a 8 GB de RAM libre en el momento de la carga.
- Root obligatorio: sin root, el modelo pasa por el servicio NPU de Google, que mantiene su propia copia de los pesos y con 16 GB de RAM no se completa la carga (según el autor, probado el 2026-12-27).
- Almacenamiento: 3,5 GB para este repositorio más el GGUF `LFM2.5-24B-A2B-QAD-Q4_0.gguf` de LiquidAI, que debe colocarse en el mismo directorio.
- Entorno de ejecución: Termux en el dispositivo, compilando `lfm_serve` desde el repositorio `xThr45hx-npu/pixel-tensor-npu` (directorio `models/lfm2_onecall`).
- Variables de entorno necesarias en el lanzamiento: `LD_LIBRARY_PATH=/system/lib64:/vendor/lib64:/data/data/com.termux/files/usr/lib`, `G6_MPS=6`, `G6_WL_TPU=6`, `G6_WL_MEM=6`, `LFM_HOTFILE=assets24/hot0.txt`, `LFM_X2DIR=x2h`.
- Opciones de despliegue: únicamente el servidor `lfm_serve` incluido en el proyecto del autor, compatible con la API de OpenAI; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores.
- GPU de escritorio: no aplica; el paquete no incluye pesos en formato estándar para CUDA. Para ese caso habría que usar el repositorio original de LiquidAI.
- Latencia y throughput: 22,1 tokens/s a 4.000 tokens de contexto y entre 15,4 y 11,2 tokens/s hasta 59.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-Tensor_G6 (este repo) | 24B / 2B | Hasta 59k medidos; 16k configurado | 22,1 tok/s a 4k; 11,2-15,4 tok/s hasta 59k en NPU Tensor G6 | other | Hugging Face, 25 descargas |
| LFM2.5-24B-A2B (LiquidAI, GGUF QAD-Q4_0) | 24B / 2B | No disponible | No disponible | No disponible | Hugging Face (requerido por este paquete) |
| Otros paquetes NPU para móviles de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos MoE de ~24B ejecutables en dispositivo); los únicos datos numéricos son los del propio repositorio.

## Limitaciones y advertencias

- Requiere root en un Pixel 11 con 16 GB de RAM; sin root la carga falla por falta de memoria según el autor.
- El paquete no es autónomo: depende del GGUF `LFM2.5-24B-A2B-QAD-Q4_0.gguf` de LiquidAI para los embeddings `q6k` y los expertos calientes int4.
- Hardware extremadamente restringido: solo Tensor G6; no hay rutas para CUDA, otras GPU o Apple Silicon.
- Cuantización agresiva (int2 en expertos fríos, KV uint4): el autor reporta KL 0,048 frente a int8 y precisión equivalente en pruebas de 19k tokens, pero no hay evaluaciones independientes ni benchmarks estándar que lo confirmen.
- Riesgo de alucinación: no documentado en la información disponible; debe asumirse el habitual en modelos de lenguaje sin datos de evaluación pública.
- Idiomas soportados: no disponibles; no se confirma el soporte de español ni de otros idiomas.
- Sesgos conocidos: no documentados.
- Licencia: "other", sin texto de licencia incluido en la información; es necesario revisar los términos antes de cualquier uso comercial o redistribución. El modelo base de LiquidAI tiene sus propias condiciones, no detalladas aquí.
- Repositorio con 25 descargas y 0 likes, creado el 2026-12-27: código y programas NPU de un único autor, sin validación comunitaria ni pruebas de terceros.
- La plantilla de conversación empleada es `24b` (`--template 24b`), específica del servidor del autor; cualquier cliente debe respetar ese formato.
- No se ofrecen detalles sobre el entrenamiento de los expertos fríos a 2 bits ni sobre la calidad resultante fuera de las pruebas citadas.
- En producción, el autor advierte de que la vía sin root (servicio NPU de Google) no es viable en 16 GB de RAM.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/LFM2.5-24B-A2B-Tensor_G6
- Repositorio del servidor NPU: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Modelo base citado (GGUF requerido): `LFM2.5-24B-A2B-QAD-Q4_0.gguf` de LiquidAI, referenciado en la model card sin enlace directo
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
