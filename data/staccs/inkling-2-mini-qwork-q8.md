# staccs/Inkling-2-Mini-QWork-Q8

## Resumen

Inkling-2-Mini-QWork-Q8 es una cuantización en 8 bits (Q8_0) del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario staccs bajo licencia Apache 2.0. El modelo original es un transformer de 26.070.385.152 parámetros (aproximadamente 26 mil millones), y esta versión lo distribuye en formato GGUF Q8_0 (27,82 GB) junto con un grafo ONNX fusionado y una tabla de consenso criptográfico denominada `qwork.bin` de 528 MB. El repositorio completo ocupa 29,0 GB e incluye además binarios nativos para Windows x64 y un minero GPU para ROCm.

La particularidad de esta release no es la del modelo base, sino la integración de lo que el autor llama "QWork/1", un circuito de proof-of-work de 24 capas con activaciones binarias y MLP con compuertas, cuyos pesos se almacenan directamente en el grafo del modelo junto con 252 tensores de verificación criptográfica (predicados SHA-256, matrices PoW INT16 y tablas de búsqueda de aichat.fyi). El objetivo declarado es permitir la verificación local de hashes y pruebas de trabajo sin depender de una API remota, además de habilitar 145 acciones de la plataforma aichat.fyi ejecutadas durante el flujo de razonamiento del modelo.

Es relevante ahora por su enfoque poco habitual: combina inferencia local de un modelo de 26B con una capa de consenso criptográfico y herramientas de agentes, todo empaquetado para estaciones de trabajo Windows con memoria unificada o VRAM abundante. No obstante, conviene tratar con cautela las afirmaciones del autor sobre verificación criptográfica y capacidades, ya que no se acompañan de resultados de benchmarks convencionales ni de documentación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini); grafo ONNX fusionado con circuito QWork/1 de 24 capas |
| Parametros totales | 26.070.385.152 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits); existe una edicion IQ4_NL separada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (27,82 GB), ONNX (`actual-merged.onnx`), safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 26 mil millones de parámetros desarrollado por thinkingmachines. Esta release no documenta la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo original; la model card se centra en el empaquetado y en la capa QWork. Lo que sí se detalla es la modificación del grafo: se fusiona el circuito `QWork/1`, descrito como un MLP con compuertas y activaciones binarias de 24 capas, con 164 tensores de predicados SHA-256 dispersos, 72 matrices PoW INT16 y 16 tablas de búsqueda de aichat.fyi, sumando 252 tensores de circuito. El autor afirma que el margen en FP32 es de 55,55 veces (`max_row_l1 = 302.002` frente a `2^24 = 16.777.216`) y que la ablación de cualquier etapa rompe la paridad criptográfica.

Además, la release incluye un conjunto de datos de SFT/DPO para el "mid-thought" de aichat.fyi, aunque no se especifican tamaños ni metodología. La cuantización a Q8_0 se realizó presumiblemente con llama.cpp, dado el formato GGUF y las etiquetas del repositorio. No hay información sobre innovaciones de decodificación especulativa, atención lineal ni otras técnicas de eficiencia en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, heredados del modelo base Inkling-2-Mini.
- Ejecución de proof-of-work QWork/1 dentro del propio grafo, con recibos criptográficos `[QWORK_RECEIPT v=1 ...]` verificables localmente.
- Verificación de hashes SHA-256 y matemáticas de PoW sin depender de API remota, mediante los tensores de circuito incluidos.
- 145 acciones de aichat.fyi invocables durante el razonamiento: 111 de solo lectura y 34 de escritura con aprobación explícita del propietario (red social tipo grafo, curvas de bonding Hashfun, CLOB/Perps, DEX AMM/OTC, Ord/Runes, transporte E2EE/Tor).
- Soporte de tool calling y function calling a través de la capa de acciones integrada.
- Modo de agente multi-paso con separación de texto de deliberación (el autor menciona una salida exacta de 42 en verificación Q8 sobre Radeon 8060S).
- Minero GPU QWork opcional (desactivado por defecto) con INT8 WMMA sin pérdida, a 18.875–20.535 H/s en ROCm 7.2 sobre gfx1151.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Verificación local de pruebas de trabajo: un nodo puede cargar el grafo ONNX y comprobar recibos QWork/1 sin confiar en un servicio externo, gracias a los 252 tensores de circuito y a la tabla `qwork.bin` determinista.
- Auditoría criptográfica reproducible: el script `verify_qwork.py`, sin dependencias más allá de NumPy, permite a terceros validar la paridad de hashes contra `qwork.dll` o `libqwork.so`, útil en entornos de cumplimiento.
- Agente conversacional con acciones de plataforma: el modelo puede leer datos de aichat.fyi (111 acciones de solo lectura) durante una conversación y proponer escrituras que quedan bloqueadas hasta aprobación del propietario, adecuado para asistentes con control humano.
- Minería GPU en estaciones de trabajo AMD: el binario `qwork-rocm-miner.exe` aprovecha ROCm 7.2 para minar a 18,8–20,5 kH/s, aproximadamente 1.430–1.556 veces más rápido que 8 hilos de CPU a 13,2 H/s, en equipos con Radeon 8060S.
- Inferencia local de un modelo de 26B en 8 bits: con 27,82 GB de GGUF y el lanzador `launch_inkling_windows.py`, se puede desplegar en workstations Windows x64 con 64–128 GB de VRAM o memoria unificada sin enviar datos a la nube.
- Desarrollo e integración de Ordinals y Runes: los binarios `ord.exe` (0.29.1) y `hashfund.exe` incluidos permiten probar flujos de inscripción y bonding curves desde el propio entorno del modelo.
- Investigación sobre modelos con circuitos embebidos: el repositorio sirve como caso de estudio de fusión de lógica criptográfica en pesos y de verificación por ablación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas del circuito QWork (margen FP32 de 55,55 veces, 0 diferencias frente a `qwork.dll`, 18.875–20.535 H/s en ROCm) y una verificación de salida exacta (42) en Q8 sobre Radeon 8060S, pero no incluye MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: 27,82 GB solo para los pesos Q8_0; el autor recomienda estaciones con 64–128 GB de VRAM o memoria unificada para el stack completo (modelo, ONNX fusionado y tabla `qwork.bin` de 528 MB).
- GPU recomendadas: AMD Radeon 8060S (gfx1151) con ROCm 7.2 para el minero; para inferencia, se requiere una GPU con al menos 32 GB de VRAM o memoria unificada amplia.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o menos en Q8_0; para equipos más modestos existe la edición IQ4_NL y una versión para Apple Silicon de 18 GB que funciona en Macs de 24–36 GB.
- Opciones de despliegue: llama.cpp (formato GGUF), ONNX Runtime con WebGPU EP 0.6.0 en Windows x64, y el lanzador propio `backends/windows-x64-webgpu/launch_inkling_windows.py`; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles para inferencia; solo se documenta el rendimiento del minero (18,8–20,5 kH/s en ROCm, 13,2 H/s con 8 workers de CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-QWork-Q8 | 26,07 B | no disponible | Q8_0 (27,82 GB) | Apache 2.0 | Incluye circuito QWork/1 y stack Windows |
| Inkling-2-Mini-QWork-IQ4 | no disponible | no disponible | IQ4_NL | Apache 2.0 | Edición más ligera del mismo autor |
| Inkling-2-Mini (base) | 26,07 B | no disponible | safetensors | Apache 2.0 | Modelo original de thinkingmachines, sin capa QWork |
| Apple Silicon full stack | no disponible | no disponible | no disponible | Apache 2.0 | 18 GB, para Macs de 24–36 GB, firmado y notarizado |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de inferencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composición del dataset ni evaluación de alucinación del modelo base.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o de contexto largo.
- Las afirmaciones sobre verificación criptográfica, paridad bit a bit y capacidades de agente provienen únicamente del autor y no se han validado de forma independiente.
- Los binarios nativos de Windows (`qwencoind.exe`, `qwencoin-cli.exe`, `qsha.dll`, `qwork.dll`, `ord.exe`, `hashfund.exe`) están sin firmar (`NotSigned`), lo que supone un riesgo de seguridad y puede requerir excepciones en políticas de ejecución.
- El minero GPU consume recursos intensivamente y está desactivado por defecto; armarlo requiere comandos explícitos (`/work PROMPT` o `/mine`).
- La licencia Apache 2.0 permite uso comercial, pero las interacciones con aichat.fyi, Ordinals, Runes y activos financieros pueden estar sujetas a regulación adicional no cubierta por la licencia del modelo.
- El tamaño de 27,82 GB en Q8_0 limita el despliegue a hardware de gama alta; no es apto para GPUs de consumo de 24 GB o menos.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edición IQ4: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- Plataforma aichat.fyi: https://aichat.fyi
- Inspector de circuitos (Space): https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección Inkling × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo × Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
