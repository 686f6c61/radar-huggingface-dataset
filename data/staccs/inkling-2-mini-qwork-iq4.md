# staccs/Inkling-2-Mini-QWork-IQ4

## Resumen

Inkling-2-Mini-QWork-IQ4 es una cuantización de 4 bits (formato IQ4) del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario staccs bajo licencia Apache 2.0. El modelo cuenta con 26.070.385.152 parámetros según los pesos en safetensors y se distribuye principalmente para inferencia local en Apple Silicon mediante MLX, aunque el repositorio incluye también artefactos para Windows x64 con WebGPU y ROCm, así como formatos GGUF y ONNX. La model card lo presenta como parte de la familia "Qwencoin / QWork", una propuesta que integra circuitos de verificación criptográfica (SHA-256 y proof-of-work) directamente en tensores empaquetados junto a los pesos.

La relevancia de esta ficha es doble. Por un lado, documenta una cuantización práctica de un modelo de aproximadamente 26.000 millones de parámetros pensada para ejecución local en hardware de consumo y estaciones Apple. Por otro, expone un caso atípico en Hugging Face: un artefacto que mezcla pesos de un modelo conversacional con binarios de consenso de una red blockchain (qwencoind, libqwork, ord) y con tensores auxiliares de circuitos criptográficos. Esta combinación hace imprescindible separar con claridad qué es el modelo lingüístico subyacente y qué es el envoltorio de infraestructura cripto que lo acompaña.

No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base en la información proporcionada. La model card se centra casi por completo en la capa Qwencoin/QWork y no documenta las capacidades lingüísticas del modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base thinkingmachines/Inkling-2-Mini; la model card no describe la arquitectura) |
| Parametros totales | 26.070.385.152 (según safetensors) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4 (esta release); existe una variante Q8_0 en el mismo ecosistema; se mencionan formatos GGUF y ONNX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX, MLX (library_name: mlx) |
| Tamano del repositorio | 36,3 GB |
| Fecha de creacion | 2026-11-22 |
| Fecha de actualizacion | 2026-12-02 |
| Descargas | 5424 |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura del modelo base Inkling-2-Mini: no se indica si es un transformer denso, un MoE, un modelo híbrido o una arquitectura SSM, ni se detalla el número de tokens de entrenamiento, la composición del dataset o si hubo etapas de RLHF o DPO. Lo único verificable es el recuento de parámetros (26.070.385.152) y que el autor de la cuantización empaqueta los pesos en formato MLX para Apple Silicon, con artefactos adicionales para WebGPU en Windows x64 y ROCm.

La innovación que sí documenta la model card no pertenece al entrenamiento del modelo lingüístico, sino al envoltorio QWork/1: un conjunto de 252 tensores "residentes en pesos" (164 tensores de predicados SHA-256 dispersos, 72 matrices INT16 de proof-of-work y 16 tablas de consulta de aichat.fyi) empaquetados en `model-qwencoin-circuits.safetensors` (505,08 MiB). El autor afirma que estos tensores se ejecutan dentro del forward pass del modelo cuando se activa el modo QWork y que emiten recibos verificables bit a bit contra un nodo qwencoind y un oráculo independiente en NumPy. Esta afirmación procede exclusivamente de la model card y no se ha verificado de forma independiente en la información disponible.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation y la model card menciona respuestas "deliberation-free" con etiquetas de chat.
- Modo de razonamiento ("thinking"): la model card describe el modelo como "local thinking model", con un flujo de pensamiento en el que se insertan las acciones.
- Ejecución local de proof-of-work QWork/1 dentro del forward pass, activable mediante `--qwork` o `/qwork on` en macOS y `/work PROMPT` en Windows.
- Acciones integradas de aichat.fyi: la model card menciona 145 acciones (111 de solo lectura y 34 de escritura con aprobación explícita) que cubren grafos sociales, curvas de enlace Hashfun, CLOB/Perps, DEX AMM/OTC, Ord/Runes y transporte E2EE/Tor.
- Firma Schnorr (secp256k1) e inscripciones on-chain mediante ord 0.29.1, según la model card.
- Soporte de tool calling y agentes multi-paso: implícito en la descripción de acciones ejecutadas "a mitad del pensamiento", aunque no se documenta la interfaz estándar de function calling.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia conversacional local en Apple Silicon: el paquete incluye binarios firmados con Developer ID y notarizados por Apple, junto con un runtime Python 3.14 + MLX 0.32.4, lo que permite ejecutar el modelo sin depender de APIs en la nube ni de instalaciones manuales de dependencias.
- Despliegue en Windows x64 con WebGPU: el lanzador `launch_inkling_windows.py` configura automáticamente el WebGPU EP 0.6.0 de Microsoft y verifica su SHA-256, lo que facilita probar el modelo en equipos con GPU AMD, NVIDIA o Intel sin ajustes manuales de entorno.
- Minería de QWork en GPU con ROCm 7.2: la model card reporta un rendimiento de 18,8–20,5 kH/s en el minero incluido, útil para experimentar con proof-of-work sobre la red Qwencoin en hardware AMD.
- Verificación criptográfica local: los 252 tensores de circuitos permiten comprobar hashes SHA-256 y matemáticas de proof-of-work en la propia máquina, sin confiar en un servicio remoto; adecuado para auditorías reproducibles.
- Automatización de acciones en aichat.fyi: las 34 acciones de escritura con aprobación explícita permiten construir flujos donde el modelo propone operaciones (por ejemplo, en un DEX AMM u OTC) y el propietario las autoriza antes de ejecutarse.
- Investigación sobre integración de circuitos en pesos: el repositorio sirve como banco de pruebas para estudiar si es viable empaquetar lógica criptográfica verificable junto a los pesos de un modelo y ejecutarla en el forward pass.
- Nodo de consenso Qwencoin: el paquete incluye qwencoind y qwencoin-cli (basados en Bitcoin Inquisition v29.4), lo que permite levantar un nodo completo de la red desde el mismo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar del modelo lingüístico. El único dato de rendimiento numérico es el del minero QWork: 18,8–20,5 kH/s en ROCm 7.2 y 19,2–20,5 kH/s en la pila nativa de Windows, según el autor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 36,3 GB, pero la release IQ4 se describe como "Edge Flagship Full Stack (~18 GB)"; se requiere al menos ese espacio para los pesos cuantizados, más margen para el contexto y el runtime.
- Apple Silicon: soporte nativo mediante MLX 0.32.4 y binarios arm64 firmados y notarizados; el fabricante no especifica un mínimo de memoria unificada, pero por el tamaño de la release conviene disponer de 32 GB o más.
- Windows x64: soporte mediante WebGPU EP 0.6.0 con GPU AMD, NVIDIA o Intel; también se menciona un minero ROCm 7.2 para GPU AMD.
- GPU de centro de datos (A100, H100): no se documenta soporte específico en la información disponible.
- GPU de consumo (RTX 4090 y similares): no se confirma compatibilidad explícita; el soporte en Windows pasa por WebGPU, no por CUDA nativo.
- Opciones de despliegue: MLX (macOS), WebGPU (Windows), ROCm (minero), llama.cpp (etiqueta del repositorio) y GGUF/ONNX como formatos alternativos.
- Latencia y throughput de inferencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-QWork-IQ4 | 26.070.385.152 | No disponible | Apache 2.0 | Hugging Face, MLX/GGUF/ONNX | Cuantización IQ4 con envoltorio QWork/1 |
| Inkling-2-Mini (base) | No disponible en la información | No disponible | No disponible | thinkingmachines/Inkling-2-Mini | Modelo original sin cuantizar |
| Inkling-2-Mini-QWork-Q8 | No disponible | No disponible | Apache 2.0 (según la model card) | Hugging Face | Variante Q8_0 para equipos de 64–128 GB |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- La model card dedica la práctica totalidad de su contenido a la capa cripto Qwencoin/QWork y no documenta las capacidades, el contexto ni los idiomas del modelo lingüístico, lo que dificulta evaluarlo como modelo de propósito general.
- Las afirmaciones sobre ejecución de proof-of-work dentro del forward pass, verificación bit a bit y equivalencia con qwencoind proceden exclusivamente del autor y no se han verificado de forma independiente.
- Los binarios de Windows x64 se distribuyen sin firmar (`NotSigned`), según la propia model card, lo que supone un riesgo de seguridad en producción.
- La minería está desactivada por defecto, pero activarla implica consumo de energía y participación en una red blockchain; conviene revisar implicaciones legales y fiscales según la jurisdicción.
- Las acciones de escritura (34 de 145) están sujetas a aprobación del propietario, pero cualquier flujo que firme transacciones on-chain requiere auditoría previa.
- Riesgo de alucinación: no evaluado en la información disponible; al no haber benchmarks, no puede cuantificarse.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que los componentes de terceros incluidos (Bitcoin Inquisition v29.4, ord 0.29.1, WebGPU EP de Microsoft) mantienen licencias compatibles.
- El tamaño del repositorio (36,3 GB) y la release (~18 GB) exigen planificación de almacenamiento y ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Q8_0: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Inspector de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección Inkling × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Colección universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo × Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio aichat.fyi: https://aichat.fyi
