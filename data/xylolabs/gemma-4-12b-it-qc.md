# Xylolabs/gemma-4-12B-it-QC

## Resumen

Xylolabs/gemma-4-12B-it-QC es una compilación cuantizada del modelo google/gemma-4-12B-it preparada por Xylolabs para su ejecución en las NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El repositorio no contiene pesos en formato estándar (safetensors o GGUF), sino binarios de contexto QNN ya compilados y particionados para un SoC concreto: el QCS6490 DragonWing con Hexagon HTP v68. El decodificador de 48 capas de Gemma 4 se reparte en 16 binarios de contexto con pesos compartidos (configuraciones AR=64 y AR=1) en precisión W4A16 con caché KV en UINT8, más una cabeza LM W8A16 dividida en tres partes, distribuidos entre cinco dominios de protección FastRPC.

El modelo base, Gemma 4 12B Unified de Google DeepMind, es multimodal sin encoders separados: procesa texto, imagen, vídeo y audio de forma nativa y genera texto, con una ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas. La versión QC hereda esas capacidades lingüísticas del modelo base, aunque la compilación está pensada para inferencia local en dispositivos con NPU Qualcomm y una longitud de contexto efectiva de 1024 tokens.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de 12.000 millones de parámetros en hardware de bajo consumo (un SoC de gama media-alta para dispositivos embebidos), con un consumo de memoria RSS de 627 MB y una temperatura de 49,6 °C, a costa de un throughput de decodificación de 1,16 tokens por segundo. Es un artefacto de nicho para desarrolladores que despliegan IA generativa en dispositivos Qualcomm con soporte QNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4, 48 capas), multimodal unificada sin encoders separados en el modelo base |
| Parametros totales | 12B (heredados del modelo base google/gemma-4-12B-it) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1024 tokens en esta compilación QNN (el modelo base soporta hasta 256K) |
| Tipos de cuantizacion | W4A16 para el decodificador, W8A16 para la cabeza LM, caché KV en UINT8 |
| Idiomas soportados | Inglés (en), coreano (ko) y multilingüe (el modelo base cubre más de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (repo de 9,0 GB); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B Unified, un transformer denso de 48 capas desarrollado por Google DeepMind dentro de la familia Gemma 4, que incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B). Gemma 4 introduce modos de razonamiento configurables (etiquetas think), multimodalidad nativa de texto, imagen, vídeo y audio sin encoders separados en los modelos E2B, E4B y 12B, soporte nativo del rol system y capacidades mejoradas de código y function calling. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La versión QC es una recompilación, no un reentrenamiento. Xylolabs particiona el decodificador de 48 capas en 16 binarios de contexto con pesos compartidos en precisión W4A16 y dos configuraciones de tamaño de bloque (AR=64 y AR=1), más una cabeza LM W8A16 en tres partes, y los distribuye entre cinco dominios de protección FastRPC para ejecutarse sobre el Hexagon HTP v68 del QCS6490. La caché KV se almacena en UINT8. La cuantización y el particionado se realizan presumiblemente con GPTQ u otra técnica de cuantización de enteros (el repositorio de herramientas referenciado se llama tensix-bfp-gptq), aunque la model card no documenta el algoritmo exacto ni los datos de calibración.

## Capacidades

- Generación de texto autoregresiva en inglés, coreano y multilingüe.
- Capacidades multimodales del modelo base: imagen, vídeo y audio como entrada, con soporte de relación de aspecto y resolución variables (la compilación QNN está orientada a generación de texto; no se documenta soporte de entradas multimodales en los binarios QNN).
- Modos de razonamiento configurables del modelo base (etiquetas think), aunque la model card de la compilación no detalla su disponibilidad efectiva.
- Soporte nativo de function calling y capacidades agénticas heredadas de Gemma 4.
- Soporte nativo del rol system en el modelo base.
- Ejecución en NPU Qualcomm Hexagon HTP v68 mediante onnxruntime-qnn, con memoria RSS de 627 MB.
- Carga de modelos con `huggingface-hub` y script de inferencia incluido (`run_gemma4_qcs6490.py`) con conjunto de prompts de verificación (`verify_prompts.json`).

## Casos de uso

- Asistentes embebidos en dispositivos Qualcomm: el modelo se ejecuta íntegramente en la NPU Hexagon del QCS6490 con 627 MB de RSS, lo que permite asistentes de texto sin conexión a la nube en equipos de bajo consumo.
- Prototipado de IA generativa en hardware DragonWing: el repositorio incluye script de inferencia y prompts de verificación, útil para validar cadenas de compilación QNN y medir latencia real antes de llevar un modelo a producción en borde.
- Investigación sobre cuantización W4A16 con pesos compartidos: el particionado en 16 binarios AR=64/AR=1 y 5 dominios FastRPC sirve como referencia para estudiar técnicas de memoria compartida en NPU.
- Procesamiento de texto en coreano en dispositivos locales: es una de las pocas compilaciones QNN de un modelo de 12B con soporte documentado de coreano, útil para aplicaciones en mercados donde el coreano es idioma principal.
- Evaluación comparativa de backends: el repositorio XylolabsInc/npu-benchmarks publica resultados de prefill (31,06 tok/s en pp128) y decode (1,16 tok/s en tg32) que permiten comparar QNN con otras rutas de despliegue en el mismo hardware.
- Integración en pipelines multimodales con el modelo base: al estar cuantizada desde google/gemma-4-12B-it, la ficha sirve de referencia para equipos que ya despliegan la versión original y quieren una alternativa para hardware Qualcomm.

## Benchmarks y rendimiento

La model card publica una única medición medida en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128` / `tg32`, `ctx_len=1024`, 5 dominios de protección con radios AR=64/AR=1):

| Hardware | Precisión | Binarios (AR1+cabeza) | Prefill (pp128) | Decode (tg32) | RSS / Temperatura |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W4A16 + cabeza W8 | 6.899,2 MB | 31,06 tok/s | 1,16 tok/s | 627 MB / 49,6 °C |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta compilación cuantizada ni para el modelo base google/gemma-4-12B-it.

## Requisitos de hardware

- Hardware objetivo específico: SoC Qualcomm QCS6490 DragonWing con NPU Hexagon HTP v68; la compilación QNN no es portable a GPU ni CPU genéricas.
- Memoria: 6.899,2 MB para los binarios (AR=1 más cabeza LM) y 627 MB de RSS en ejecución, con temperatura sostenida de 49,6 °C en el test de la model card.
- No cabe en GPU de consumo ni en servidores estándar: los binarios QNN no se ejecutan en CUDA, ROCm ni Metal.
- Opciones de despliegue: onnxruntime-qnn con el runtime QNN de Qualcomm; el repositorio incluye el script `run_gemma4_qcs6490.py` y la guía del Model Zoo de Xylolabs. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: prefill de 31,06 tok/s para 128 tokens y decode de 1,16 tok/s para 32 tokens generados con `ctx_len=1024` en modo `burst`.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-QC | 12B denso (base) | 1024 en esta compilación | Binarios QNN para Hexagon NPU | Apache 2.0 | 31,06 tok/s prefill; 1,16 tok/s decode en QCS6490 |
| google/gemma-4-12B-it | 12B denso | hasta 256K | Pesos estándar (no detallado en la información) | Apache 2.0 | No disponible en la información |
| Otras compilaciones QNN de modelos ~12B | No disponible | No disponible | Binarios QNN | Variable | No disponible |

No hay datos suficientes en la información proporcionada para comparar esta compilación con alternativas concretas de la misma categoría (compilaciones QNN de modelos de tamaño similar). La única comparación directa posible es con el modelo base google/gemma-4-12B-it, del cual hereda arquitectura, parámetros y licencia, pero del que se diferencia por la cuantización a W4A16/W8A16 y la ventana de contexto reducida a 1024 tokens.

## Limitaciones y advertencias

- La compilación está acoplada al QCS6490 con Hexagon HTP v68; no se garantiza su funcionamiento en otros SoC Qualcomm ni en otras versiones del runtime QNN.
- La ventana de contexto efectiva es de 1024 tokens, frente a los 256K del modelo base, lo que limita conversaciones largas y documentos extensos.
- El throughput de decodificación de 1,16 tok/s es muy bajo para uso interactivo en tiempo real; el prefill de 31,06 tok/s es aceptable solo para prompts cortos.
- Aunque la model card incluye una nota de Gemma 4 sobre multimodalidad (texto, imagen, vídeo y audio), los binarios QNN están descritos como texto a texto y no documentan soporte de entradas multimodales.
- La cuantización W4A16 con pesos compartidos puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones de calidad (MMLU, HumanEval ni similares) para esta compilación.
- No se documenta el conjunto de calibración ni el algoritmo de cuantización exacto, lo que dificulta reproducir la compilación.
- El modelo base tiene riesgo de alucinación propio de un modelo de 12B; la cuantización adicional puede incrementarlo.
- Licencia Apache 2.0 según la model card; no se detallan restricciones adicionales del modelo base Gemma 4 en la información sin procesar.
- Aviso legal: proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, por lo que no hay evidencia de adopción ni de validación por parte de terceros.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
