# Xylolabs/Nanbeige4.3-3B-QCS6490

## Resumen

Nanbeige4.3-3B-QCS6490 (denominado Nanbeige4.3-3B-QC en la model card) es una redistribución cuantizada del modelo Nanbeige/Nanbeige4.3-3B preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm, en concreto en el SoC QCS6490 DragonWing con HTP v68. No es un modelo nuevo: es un paquete de binarios de contexto QNN (formato ONNX/ONNX Runtime con el execution provider `onnxruntime-qnn`) que reutiliza un único conjunto de pesos de 22 capas en dos bucles (44 capas efectivas) en precisión W4A16, con cabeza LM de 8 bits y caché KV de 8 bits y longitud de contexto de 1024 tokens.

Su relevancia no está en la calidad del modelo base, sino en el objetivo de despliegue: llevar un modelo de unos 3.000 millones de parámetros a hardware embebido de Qualcomm con requisitos muy bajos de memoria (unos 426 MB de RSS según la medición del autor) y sin GPU convencional. El resultado son tasas de generación muy reducidas (2,84 tokens/s en `tg32` y 58,38 tokens/s en prefill `pp128`), lo que lo sitúa en un nicho de inferencia local en dispositivo.

El modelo soporta inglés, chino y coreano según las etiquetas declaradas, y se distribuye con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base de tipo transformer con pesos reutilizados en dos bucles; se indica `custom_code` en la model card del base) |
| Parametros totales | Modelo base Nanbeige4.3-3B (del orden de 3B según el nombre; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 en pesos, cabeza LM en 8 bits (W8), caché KV en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN sobre ONNX Runtime (`onnxruntime-qnn`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización, no a un entrenamiento nuevo. El autor declara que se reutiliza un único conjunto de pesos de 22 capas a lo largo de dos bucles, lo que produce 44 capas efectivas en ejecución, en un esquema híbrido de precisión W4A16 (pesos de 4 bits con activaciones de 16 bits) complementado con una cabeza LM de 8 bits y una caché KV de 8 bits con ventana de 1024 tokens. Los binarios están compilados como contexto QNN para el DSP Hexagon HTP v68 de Qualcomm y se ejecutan bajo el execution provider `onnxruntime-qnn`.

No se documentan en la información disponible los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas del modelo original; la única especificidad destacable de esta redistribución es el esquema de reutilización de pesos por bucle y la integración nativa con la NPU Hexagon, con despliegue mediante un script propio (`run_qnn_llm.py`) y el modo `burst` del HTP.

## Capacidades

- Generación de texto conversacional en inglés, chino y coreano.
- Razonamiento básico y respuesta a preguntas; la model card incluye un ejemplo de aritmética ("What is 23 * 17?").
- Ejecución en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el plugin `onnxruntime-qnn`.
- Inferencia local en dispositivo con memoria muy contenida (426 MB de RSS medidos).
- Modo de prompt processing (`pp128`) y generación (`tg32`) medidos de forma separada en los benchmarks del autor.
- Soporte de tool calling, function calling, capacidades de agente, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales embebidos en dispositivos con QCS6490: el paquete está compilado para el HTP v68 del SoC y funciona con el execution provider QNN, por lo que un terminal o panel industrial con ese chip puede alojar un modelo de unos 3B con unos 426 MB de RSS.
- Automatización de tareas de texto en el borde (edge): generación de respuestas cortas y resúmenes en un dispositivo sin GPU, aprovechando la ventana de 1024 tokens para instrucciones y contexto reducido.
- Procesamiento de documentos breves en inglés y chino para entornos industriales o de retail con hardware Qualcomm, por ejemplo clasificación o extracción guiada por prompt.
- Prototipos de IA local en dispositivo para desarrolladores que quieran validar ONNX Runtime con `onnxruntime-qnn` antes de pasar a SoCs más capaces, usando el `run_qnn_llm.py` incluido.
- Evaluación de cuantización W4A16 sobre NPU: este paquete sirve como referencia reproducible en el repositorio `XylolabsInc/npu-benchmarks` para comparar throughput de prefill (58,38 tokens/s en `pp128`) y decode (2,84 tokens/s en `tg32`).
- Aplicaciones multilingües limitadas a inglés, chino y coreano en entornos con restricciones térmicas (58,3 °C medidos en burst), como terminales de campo o kioscos.
- Uso educativo para estudiar el esquema de reutilización de pesos por bucles (22 capas reutilizadas, 44 efectivas) en modelos compactos sobre NPU.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing con Hexagon HTP v68, modo `burst` y `ctx_len=1024`:

| Hardware | Precisión | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 2.097 MB / 1.598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u similares) en la información disponible. La model card remite a `BENCHMARKS.md` para el desglose completo, pero su contenido no está incluido en los datos proporcionados.

## Requisitos de hardware

- Hardware objetivo: QCS6490 DragonWing con Hexagon HTP v68; los binarios QNN no son portables a otros chips sin recompilación.
- Memoria del binario: 2.097 MB con `AR=1` y 1.598 MB con `AR=64`.
- Memoria residente en ejecución: 426 MB de RSS medidos.
- No cabe en GPU de consumo: el paquete está compilado como contexto QNN para NPU, no como pesos utilizables en CUDA o ROCm.
- Despliegue: ONNX Runtime con `onnxruntime-qnn` y Python; dependencias `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`. No hay indicios de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 58,38 tokens/s en prefill de 128 tokens y 2,84 tokens/s en generación de 32 tokens en el modo medido; temperatura de 58,3 °C en `burst`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución |
|---|---|---:|---|---|
| Xylolabs/Nanbeige4.3-3B-QCS6490 | ~3B (base) | 1024 | Apache-2.0 | QNN / Hexagon HTP v68 |
| Nanbeige/Nanbeige4.3-3B (base) | ~3B | No disponible | Apache-2.0 | Pesos del modelo original, no QNN |
| Otros paquetes QNN para QCS6490 | No disponible | No disponible | No disponible | QNN / Hexagon HTP v68 |

Solo se dispone de datos del modelo base y de esta cuantización; no hay información en la búsqueda sobre alternativas cuantizadas para el mismo SoC, por lo que la comparativa con terceros queda sin datos. La diferencia principal frente al base es que aquí el contexto se limita a 1024 tokens y los pesos se cuantizan a W4A16, pero a cambio se ejecuta en NPU con 426 MB de RSS.

## Limitaciones y advertencias

- La ventana de contexto es de solo 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- La generación de 2,84 tokens/s en `tg32` limita el uso a respuestas breves; la latencia por token es alta.
- Idiomas soportados declarados: inglés, chino y coreano. No se garantiza buen comportamiento en castellano.
- Es una cuantización W4A16 con caché KV de 8 bits; se degrada la calidad frente al modelo base y no hay benchmarks de calidad publicados para acotarlo.
- Los binarios QNN están compilados para QCS6490/HTP v68; no son portables a otras NPU de Qualcomm sin recompilación.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe asumirse que estén disponibles.
- Riesgo de alucinación propio de un modelo de ~3B: requiere validación en producción.
- Licencia Apache-2.0 heredada del modelo base; el uso comercial está permitido según dicha licencia, pero conviene revisar `NOTICE`.
- El proyecto es independiente y no está afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene 4,9 GB y reclama `tokenizers<1` como dependencia; hay que verificar compatibilidad con el resto del entorno antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QCS6490
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks citada en la model card: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
