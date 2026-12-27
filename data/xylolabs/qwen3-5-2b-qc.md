# Xylolabs/Qwen3.5-2B-QC

## Resumen
Qwen3.5-2B-QC es un paquete de inferencia cuantizado para NPU de Qualcomm derivado de Qwen/Qwen3.5-2B, un modelo de lenguaje causal de 2.000 millones de parametros desarrollado por Alibaba (Qwen Team). Lo publica Xylolabs, un proyecto de la comunidad independiente no afiliado a Qualcomm, y su objetivo no es entrenar un modelo nuevo sino compilar y cuantizar los pesos originales en binarios de contexto QNN para ejecutar el modelo en el Hexagon NPU de plataformas Snapdragon/Dragonwing.

El modelo base emplea una arquitectura hibrida de 24 capas que combina 18 capas de Gated DeltaNet (un mecanismo de estado recurrente) con 6 capas de atencion GQA con Partial-RoPE, con una dimension oculta de 2048 y un vocabulario de 248.320 tokens. La version QC cuantiza esos pesos con GPTQ a formato W4A16 (con proteccion W8 por canal en las proyecciones sensibles), los empaqueta en dos binarios de contexto con pesos compartidos para relación de aspect (AR) 8 y AR=1, y mantiene el cabezal LM en W8A16. El contexto de ejecucion de estos binarios esta limitado a `ctx_len=1024`.

Es relevante ahora porque permite desplegar un LLM de 2B en hardware movil de bajo consumo (QCS6490) sin GPU dedicada, con un modelo de tan solo aproximadamente 1,29 GB de binarios, 521 MB de RSS y 9,34 tok/s en decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 24 capas = 18 Gated DeltaNet + 6 atencion GQA con Partial-RoPE; dimension oculta 2048 |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (el modelo base no se presenta como MoE en la informacion disponible; la model card de Qwen3.5 menciona MoE para la familia) |
| Longitud de contexto | 1024 tokens en los binarios QNN (ctx_len=1024) |
| Tipos de cuantizacion | GPTQ W4A16 con proteccion W8 por canal en proyecciones sensibles; cabezal LM en W8A16; estado recurrente UINT16; cache KV UINT8 |
| Idiomas soportados | Ingles, chino, coreano y multilingue; la model card del modelo base declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime onnxruntime-qnn), repartidos en 2 shards con pesos compartidos AR=8/AR=1 mas un cabezal LM en dos partes; 3 dominios de proteccion FastRPC |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-2B es un modelo de lenguaje causal desarrollado por el equipo Qwen de Alibaba, presentado como parte de la familia Qwen3.5. Su arquitectura es hibrida: 24 capas en las que 18 son Gated DeltaNet y 6 son atencion de tipo GQA (Grouped Query Attention) con Partial-RoPE. El diseno busca combinar la eficiencia en memoria del raciocinio por estados recurrentes con la capacidad de recuperacion de las capas atencionales. El modelo base admite tambien un codificador de vision segun la model card original (tipo: Causal Language Model with Vision Encoder), entrenado con fusion temprana multimodal, aunque la version QC distribuida aqui no incluye pesos de vision.

En cuanto al entrenamiento, la model card del modelo base indica pre-entrenamiento y post-entrenamiento con escalado de reinforcement learning a escala de millones de entornos de agentes, aunque no detalla numero de tokens, composicion del dataset ni si se uso RLHF o DPO especificamente. La innovacion principal de esta version QC no reside en el entrenamiento sino en el pipeline de cuantizacion: GPTQ a W4A16 con proteccion W8 por canal en proyecciones sensibles, estado recurrente UINT16 y cache KV UINT8, lo que permite mantener precision numerica en el estado interno reduciendo el coste en pesos. El paquete se organiza en dos binarios de contexto con pesos compartidos para AR=8 y AR=1, ejecutando la inferencia a traves de ONNX Runtime con el proveedor QNN sobre el Hexagon NPU.

## Capacidades
- Generacion de texto autoregresiva y razonamiento de proposito general.
- Codigo, matematicas y tareas de conocimiento general (evaluadas en la model card mediante sumas, preguntas de conocimiento y copia de lineas).
- Soporte multilingue: ingles, chino y coreano confirmados; el modelo base declara hasta 201 idiomas y dialectos.
- Ejecucion en NPU de Qualcomm (Hexagon HTP v68) mediante onnxruntime-qnn.
- Prefill por lotes con `--use-ar-prefill` (8 tokens a la vez) para aumentar el rendimiento de prefill.
- Soporte de `taskset` para fijar nucleos Cortex-A78 y reducir interferencias.
- Capa de cumplimiento de estructura de inferencia (repetidor de contexto y arnes de pruebas) incluida en el script `run_qwen3_5_qcs6490.py`.
- No se menciona en la informacion disponible soporte de tool calling, function calling, modo thinking ni entrada de audio.

## Casos de uso
- Asistentes embebidos en dispositivos moviles: ejecutar un LLM de 2B directamente en la NPU de una plataforma QCS6490 permite respuestas locales sin conexion a la nube, con 9,34 tok/s en decodificacion y una huella de memoria de unos 521 MB de RSS.
- Aplicaciones de toma de notas y resumenes cortos: la ventana de 1024 tokens permite resumir parrafos, transcribir y reorganizar notas breves en ingles, chino o coreano.
- Automatizacion en robótica y dispositivos industriales: el modelo cabe en memoria de un SoC de bajo consumo, lo que lo hace adecuado para enviar comandos cortos y generar respuestas de estado en paneles de control interactivos.
- Prototipado de aplicaciones agenticas en edge: la velocidad de prefill de 55,26 tok/s (AR=8) y 12,77 tok/s (token a token) permite construir demos en las que un agente local genera cadenas de acciones breves sobre configuraciones de dispositivos.
- Evaluacion comparativa de calidad de cuantizacion: el paquete incluye un arnes de precision (`--bench`) y una evaluacion de 96 preguntas que permite a desarrolladores medir perdida frente al modelo BF16 y decidir si la calidad es aceptable para su caso.
- Despliegue de chatbots multilingues de baja latencia en entornos sin GPU: permite atender consultas en ingles, chino y coreano en moviles con tiempo de permanencia en dispositivo y sin coste de servidor.
- Sistemas de autocompletado y traduccion de fragmentos cortos en aplicaciones de comunides: la pareja de idiomas en/ko soportada y el formato W4A16 permiten integrarlo en areas de texto con tiempo de respuesta bajo.

## Benchmarks y rendimiento
La model card publica mediciones en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, un nucleo Cortex-A78 fijado con `taskset -c 4`, `pp128`/`tg32`, `ctx_len=1024`, 3-PD):

| Hardware | Precision | Binarios (shards+cabezal) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 head | 1.285,3 MB | 12,77 / 55,26 tok/s | 9,34 tok/s | 521 MB / 58,3 °C |

Los dos valores de prefill corresponden a la ejecucion token a token (por defecto) y con `--use-ar-prefill` (8 tokens a la vez).

Prueba de precision con 96 preguntas cortas en ingles y coreano (sumas, conocimiento general y copia de una linea), decodificacion greedy:

| Modelo | Aciertos | Mismo texto que el original |
|---|---|---|
| Qwen/Qwen3.5-2B (BF16) | 85 de 96 | — |
| Este paquete en QCS6490 DragonWing | 79 de 96 | 67 |
| Este paquete con `--use-ar-prefill` | 76 de 96 | 68 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM/DRAM estimada: los binarios shards y cabezal ocupan 1.285,3 MB; el proceso completo requiere unos 521 MB de RSS en la configuracion de prueba.
- GPU recomendadas: no aplica; el paquete esta compilado para NPU de Qualcomm. Dispositivos objetivo compatibles con QNN y Hexagon HTP v68 (QCS6490 DragonWing). No se mencionan otras plataformas compatibles en la informacion disponible.
- No cabe en GPU de consumidor en este formato: los archivos son binarios QNN, no pesos estandar (safetensors ni GGUF); para GPU haria falta el modelo base o una conversion propia.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`), mediante el script `run_qwen3_5_qcs6490.py` incluido en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta version.
- Latencia y throughput: prefill de hasta 55,26 tok/s con `--use-ar-prefill` y 12,77 tok/s sin ella; decodificacion de 9,34 tok/s; temperatura medida de 58,3 °C.
- Limitacion de memoria de contexto: `ctx_len=1024`, lo que acota tanto el coste de la cache KV como la longitud de las peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-QC (este) | 2B | 1024 | W4A16 + W8 head | NPU Qualcomm (Hexagon HTP v68) | Apache 2.0 | Hugging Face (Xylolabs/Qwen3.5-2B-QC) |
| Qwen/Qwen3.5-2B (BF16) | 2B | no disponible en la informacion; con binarios de la familia se opera hasta 1024 en QC | BF16 | GPU o CPU (Transformers, vLLM, SGLang, KTransformers) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B con cuantizacion GGUF W4 | 2B | no disponible | W4A16 (GGUF) | CPU y GPU de consumo (llama.cpp) | Apache 2.0 | Depende de terceros; no disponible en esta informacion |

Las diferencias clave son el formato (binarios QNN frente a safetensors o GGUF), el contexto acotado a 1024 tokens en el paquete QC y la perdida de exactitud medida (85 de 96 en BF16 frente a 79 de 96 en QC).

## Limitaciones y advertencias
- Riesgo de alucinacion: en la prueba de 96 preguntas, el modelo cuantizado baja de 85 a 79 aciertos respecto al BF16, y solo 67 respuestas reproducen exactamente el texto original; conviene validar en tareas sensibles.
- Contexto limitado a 1024 tokens: no es adecuado para conversaciones largas, resumenes extensos ni documentos largos.
- Exclusivo de NPU Qualcomm: el formato QNN no es portable a GPU ni a CPU sin reconvertir; no funciona en vLLM, llama.cpp ni Ollama.
- Idioma: aunque la model card declara multilingue y el modelo base 201 idiomas, la evaluacion publicada solo cubre ingles y coreano.
- Licencia Apache 2.0 permitida para uso comercial segun la model card, heredada de Qwen/Qwen3.5-2B; no hay restricciones adicionales declaradas.
- Uso previsto: la model card del base indica que, por su escala, esta pensado para prototipado, ajuste fino especifico y propositos de investigacion o desarrollo; no se recomienda como modelo de produccion de alta demanda.
- Compatibilidad: el paquete se ha validado sobre QCS6490 DragonWing; otros SoCs con Hexagon pueden no estar soportados o no estar verificados.
- Cambios de pesos: la model card indica que el 2026-12-27 se reemplazaron los archivos tras una nueva calibracion; hay que descargar de nuevo si se tiene una version anterior.
- Marcas: proyecto independiente no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-QC
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B (revision `15852e8c1636`: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c1636)
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-5-2b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Benchmarks detallados: `BENCHMARKS.md` del repositorio de Hugging Face (https://huggingface.co/Xylolabs/Qwen3.5-2B-QC/blob/main/BENCHMARKS.md)
- Repositorio de herramientas GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
