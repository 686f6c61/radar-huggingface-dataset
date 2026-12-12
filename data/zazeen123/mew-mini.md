# zazeen123/Mew-mini

## Resumen

Mew-mini es un modelo de lenguaje de aproximadamente 0,55 mil millones de parámetros (548.444.992 según los pesos en safetensors) desarrollado por el usuario zazeen123 y publicado en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, orientado específicamente a tool calling, pasos de agente y lectura de texto largo, con una ventana de contexto de hasta 16.000 tokens. Está pensado para entornos con recursos limitados: el modelo completo en bf16 ocupa alrededor de 1,05 GB y existe una variante cuantizada Q4_K_M de solo 343 MB para llama.cpp.

El modelo es bilingüe tailandés-inglés y solo procesa texto. Su propuesta de valor es ofrecer capacidades de agente y function calling en un tamaño que cabe en el navegador mediante transformers.js y WebGPU, o en hardware de consumo modesto. La versión del 9 de diciembre de 2026 se entrenó con ventanas de 16.000 tokens y escalado YaRN RoPE, y el autor reporta mejoras medibles frente a la versión anterior sobre el mismo conjunto de 592 elementos (+263 / −25, p < 0,001), concentradas en texto largo y en responder a partir de texto proporcionado sin usar herramientas.

El repositorio incluye además una variante reducida denominada Mew-mini-L0 (12 capas, unos 0,3B parámetros), destilada por logits del modelo de 24 capas y pensada para ejecución en navegador con pesos ONNX q4f16 de 211 MB. Existe también una variante experimental L1 que ejecuta el bloque de bucle dos veces (16 capas) compartiendo el mismo archivo de pesos, aunque el autor advierte que rinde peor que L0 porque los pesos se entrenaron para una sola pasada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tag `qwen3_5_text`); variante L0 con estructura 4 capas + bloque de bucle de 4 capas + 4 capas |
| Parámetros totales | 548.444.992 (modelo completo); L0: ≈0,3B (12 de 24 capas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.000 tokens |
| Tipos de cuantización | bf16 (safetensors), Q4_K_M con imatrix (GGUF), ONNX fp16, ONNX q4, ONNX q4f16 |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5, y se ajusta para tareas de agente. La versión publicada el 9 de diciembre de 2026 se entrenó sobre ventanas de 16.000 tokens e incorpora escalado YaRN RoPE para extender el contexto. El modelo completo tiene 24 capas, de las cuales 6 son de atención completa según se deduce de las notas sobre L0. La información disponible no detalla el número total de tokens de entrenamiento del modelo de 24 capas ni la composición exacta del dataset, ni si se emplearon RLHF o DPO.

La variante L0 se construyó eliminando 12 de las 24 capas intermedias y reentrenándola como modelo de 12 capas mediante destilación por logits desde el Mew-mini de 24 capas como profesor, sobre aproximadamente 25 millones de tokens. Los datos de destilación cubren lectura de texto largo, chats multi-turno, elección de herramienta a partir de la lista proporcionada, petición de argumentos faltantes y control de un escritorio Windows mediante herramientas estilo computer-mcp (`see` / `do` / `read`). Posteriormente se añadieron rondas adicionales: una de datos de escritorio, dos rondas cortas de elección de herramienta y petición de valores faltantes, una hora de destilación sobre todo lo anterior (~21M tokens) y, el 10 de diciembre, 120 pasos más (~16M tokens) con unas 1.800 conversaciones generadas por un modelo profesor mayor, incluyendo chats cotidianos, resúmenes, preguntas sobre texto pegado, razonamiento y llamadas a herramienta, con la regla de que todo cálculo pasa por una herramienta `calculator`.

La innovación técnica destacable es la estructura de bucle de L0 (`4 capas | bloque de bucle de 4 capas | 4 capas`), que permite compartir un único archivo de pesos entre dos grafos ONNX: uno de 12 capas (L0) y otro que ejecuta el bloque de bucle dos veces (16 capas, L1). El campo `mew_loop` de `config.json` indica qué grafo y lista de capas usa cada variante.

## Capacidades

- Generación de texto conversacional en tailandés e inglés, con soporte de conversaciones multi-turno.
- Tool calling y function calling: selecciona la herramienta a partir de la lista proporcionada, no solo de nombres vistos en entrenamiento, y copia códigos de forma exacta.
- Petición de argumentos faltantes: solicita un código de pedido o plataforma ausente en lugar de inventarlo.
- Pasos de agente y razonamiento multi-paso, incluyendo control de escritorio Windows mediante herramientas `see` / `do` / `read` (por ejemplo, abrir el Bloc de notas y escribir texto en tailandés e inglés).
- Lectura de texto largo: manejo de documentos de hasta 16.000 tokens y respuesta a preguntas sobre texto proporcionado (en el modelo completo).
- Uso de herramienta `calculator` para cálculos cuando está listada.
- Ejecución en navegador mediante transformers.js y WebGPU (variante L0 con ONNX q4f16).
- No dispone de capacidades de visión ni audio: es un modelo solo de texto.

## Casos de uso

- Asistentes de agente en el navegador: la variante L0 con pesos ONNX q4f16 de 211 MB permite ejecutar un agente ligero directamente en una página web con WebGPU, sin backend, útil para demos interactivas o asistentes integrados en aplicaciones web.
- Automatización de escritorio: el modelo L0 se entrenó para abrir aplicaciones y escribir texto mediante herramientas estilo computer-mcp (`do({"steps": [{"open": "notepad", "new": true}, {"type": "..."}]})`), lo que lo hace adecuado para prototipos de automatización de tareas en Windows.
- Enrutamiento de herramientas en pipelines: con solo 343 MB en Q4_K_M, puede desplegarse con llama.cpp o LM Studio como clasificador de intención y selector de herramienta en un sistema mayor, decidiendo qué función invocar a partir de una lista.
- Lectura y resumen de documentos largos: el modelo completo de 24 capas, con 16.000 tokens de contexto, sirve para responder preguntas sobre textos extensos pegados en la conversación, una de las áreas donde el autor reporta mayores mejoras.
- Asistencia conversacional bilingüe tailandés-inglés: chats multi-turno con seguimiento de contexto para atención al usuario en ambos idiomas, aprovechando que el modelo responde a cada turno de forma independiente.
- Prototipado rápido en hardware de consumo: el tamaño reducido y los formatos GGUF/ONNX permiten experimentar con agentes y tool calling en portátiles sin GPU dedicada o con GPU de gama baja.
- Educación e investigación sobre destilación: la estructura L0/L1 y la documentación de rondas de destilación con métricas por elemento sirven como caso de estudio de reducción de capas y compartición de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona evaluaciones internas comparativas por elemento con el comando `ms_eval_gen` (greedy, thinking off) entre versiones sucesivas:

| Comparación | Resultado | Conjunto |
|---|---|---|
| Mew-mini 9 dic vs versión anterior | +263 / −25 (p < 0,001) | 592 elementos |
| L0 ronda 2 vs primera destilación de 12 capas | +119 / −36 | 416 elementos |
| L0 + datos de escritorio vs ronda 2 | +66 / −25 (tailandés +46 / −9; inglés +20 / −16) | 442 elementos |
| L0 tras rondas cortas y destilación vs ronda de escritorio | +58 / −27 (inglés +22 / −8; tailandés +36 / −19) | 442 elementos |
| L0 10 dic vs L0 9 dic | +88 / −28 (tailandés +37 / −12; inglés +51 / −16) | 560 elementos |

Movimientos destacados reportados en L0: comportamiento del 69% al 84%, lectura en tailandés de 1k tokens del 70% al 94%, llamadas a herramienta nuevas del 61% al 74%. En el conjunto de chat de 118 elementos (listas, escritura, traducción, resúmenes, razonamiento, uso de calculadora, preguntas de vuelta) la puntuación pasó del 37% al 58% (+27 / −3), con resúmenes 9/10 y llamadas a calculadora 8/12. No se ofrecen cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para el modelo completo: alrededor de 1,05 GB en bf16 para los pesos; con overhead de contexto de 16k tokens, se recomienda al menos 2-3 GB de VRAM.
- VRAM estimada para L0: 211 MB en ONNX q4f16; el GGUF Q4_K_M del modelo completo ocupa 343 MB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante de navegador; para el modelo completo en bf16 basta una GPU de consumo con 4 GB o más (por ejemplo, RTX 3050 o superior). No se requieren A100 ni H100.
- Cabe en GPU de consumo y en CPU: el tamaño reducido permite inferencia en portátiles, e incluso en el navegador con WebGPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp y LM Studio (GGUF Q4_K_M), transformers.js y onnxruntime (ONNX fp16, q4, q4f16).
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la variante L1 es aproximadamente 1,3 veces más lenta que L0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mew-mini | 548M (L0: ≈0,3B) | 16k | th, en | Apache 2.0 | Hugging Face (safetensors, GGUF, ONNX) |
| Qwen/Qwen3.5-0.8B (modelo base) | ≈0,8B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoría, por lo que no es posible establecer una comparación cuantitativa más allá del modelo base del que deriva.

## Limitaciones y advertencias

- La variante L0 es peor que el modelo completo de 24 capas en todas las tareas (tiene 3 capas de atención completa en lugar de 6); el autor recomienda usar el modelo de 24 capas cuando la calidad prime sobre el tamaño.
- L0 a veces inventa un nombre de herramienta cuando ninguna de las disponibles encaja, en lugar de responder directamente.
- L0 no responde de forma fiable a preguntas sobre un documento pegado en el chat.
- L0 no hace cálculos por sí mismo: llama a una herramienta `calculator` cuando está listada, pero a menudo no lo indica cuando no lo está.
- Traducción, fechas en argumentos de herramienta y código son puntos débiles en L0.
- L0 no rechaza de forma fiable peticiones dañinas.
- La variante L1 es experimental y responde peor que L0, porque los pesos se entrenaron para una sola pasada; debe usarse L0 hasta que se entrene y mida una ronda con una o dos pasadas aleatorias.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan sesgos específicos en la información disponible.
- Solo soporta tailandés e inglés; no hay soporte multilingüe amplio.
- Solo texto: sin visión ni audio.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-0.8B.
- Las evaluaciones reportadas son internas, por elemento y comparativas entre versiones; no sustituyen a benchmarks estándar independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zazeen123/Mew-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- onnxruntime: https://onnxruntime.ai
