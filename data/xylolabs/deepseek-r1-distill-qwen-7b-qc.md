# Xylolabs/DeepSeek-R1-Distill-Qwen-7B-QC

## Resumen

DeepSeek-R1-Distill-Qwen-7B-QC es una versión cuantizada y empaquetada como binarios de contexto QNN del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicada por Xylolabs para su ejecución en la NPU Hexagon de Qualcomm. El modelo base es un decoder de 28 capas con atención GQA, destilado por DeepSeek a partir de su familia R1, orientado a tareas de razonamiento, matemáticas y generación de código. Esta versión concreta emplea cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) con caché KV en UINT8 y una longitud de contexto configurada de 1024 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 7B parámetros en hardware móvil y de borde basado en SoC Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68), sin GPU dedicada. El formato distribuido son binarios de contexto QNN (no pesos estándar safetensors ni GGUF), lo que implica que la inferencia debe realizarse con el runtime onnxruntime-qnn y el script incluido en el repositorio. El proyecto se declara como una iniciativa comunitaria independiente, no afiliada a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 28 capas con atención GQA (base: DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7B (modelo base); tamaño del repo 8.6 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), caché KV en UINT8 |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU; runtime onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo base DeepSeek-R1-Distill-Qwen-7B es un transformer decoder de 28 capas con atención GQA, obtenido mediante destilación del modelo de razonamiento DeepSeek-R1 sobre la arquitectura Qwen-7B. El autor de esta versión (Xylolabs) no ha publicado detalles propios sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información pertenece al modelo base y no está disponible en la información proporcionada.

La innovación técnica de esta versión es el empaquetado para NPU: los pesos se cuantizan a W4A16 y se compilan a binarios de contexto QNN ejecutables en el Hexagon HTP v68 de Qualcomm, con caché KV en UINT8 y contexto fijo de 1024 tokens. El repositorio incluye un script `run_qnn_llm.py` para inferencia y un `BENCHMARKS.md` con el desglose de precisión. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto autoregresiva en inglés, chino y coreano.
- Razonamiento multi-paso y matemáticas (el modelo base está destilado de R1; la model card cita el ejemplo "What is 23 * 17?").
- Generación de código, heredada del modelo base.
- Soporte de modo de razonamiento con etiquetas think (característica del modelo base R1-Distill; no se detalla en la model card de esta versión cuantizada).
- Ejecución en NPU Hexagon mediante onnxruntime-qnn, sin GPU dedicada.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Asistente de razonamiento en dispositivos de borde: el modelo puede ejecutarse en un SoC Qualcomm (por ejemplo, QCS6490 DragonWing) para responder consultas matemáticas o de lógica localmente, con 1024 tokens de contexto y sin conexión a la nube.
- Automatización industrial en el borde: integración en controladores o gateways con NPU Hexagon para generar resúmenes de logs o diagnósticos en inglés o chino, aprovechando el bajo consumo (RSS de 418 MB y 52 °C medidos en el benchmark del autor).
- Prototipado de asistentes embebidos: el script `run_qnn_llm.py` permite desplegar rápidamente un generador de texto en hardware Qualcomm para validar casos de uso antes de portar a producción.
- Evaluación de cuantización W4A16: investigadores pueden comparar la calidad del modelo cuantizado frente al base en tareas de matemáticas y código, usando el desglose de `BENCHMARKS.md`.
- Generación de código en entornos con recursos limitados: el modelo base tiene capacidades de código; esta versión permite ejecutarlas en dispositivos sin GPU, útil para asistentes de desarrollo en campo o entornos aislados.
- Educación y demostraciones: ejecución local de un modelo de razonamiento de 7B en hardware de bajo consumo para talleres o demos de IA en el borde.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4.03 GB / 3.51 GB | 72.77 | 2.84 | 418 MB / 52.0 °C |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión cuantizada. El autor remite a `BENCHMARKS.md` para el desglose completo de precisión.

## Requisitos de hardware

- VRAM/espacio de binarios: 4.03 GB (AR=1) o 3.51 GB (AR=64) según el binario de contexto QNN; RSS en ejecución de 418 MB.
- GPU recomendadas: no aplica; el modelo está compilado para NPU Hexagon (HTP v68 en el benchmark). No se documenta ejecución en GPU NVIDIA o AMD.
- Cabe en hardware de borde Qualcomm (QCS6490 DragonWing) con NPU Hexagon; no se indica compatibilidad con GPUs de consumo.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: pp128 de 72.77 tokens/s y tg32 de 2.84 tokens/s en QCS6490 DragonWing con contexto de 1024 tokens; temperatura de 52.0 °C.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B-QC (esta ficha) | 7B | 1024 tokens (configurado) | Binarios QNN, NPU Hexagon | MIT | Hugging Face (Xylolabs) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7B | No disponible en esta información | Safetensors, GPU/CPU | MIT | Hugging Face (deepseek-ai) |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 7B | Depende de la configuración | GGUF/AWQ/GPTQ, GPU/CPU | MIT | No disponible en esta información |

La comparativa se limita al modelo base y a formatos alternativos del mismo modelo; no se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en esta configuración QNN, muy inferior al contexto típico del modelo base; inadecuado para tareas que requieran ventanas largas.
- Throughput de generación bajo (2.84 tokens/s en tg32) en el hardware medido; no apto para aplicaciones interactivas de baja latencia.
- Formato propietario de binarios QNN: no es portable a GPU/CPU sin reconversión; requiere runtime onnxruntime-qnn y hardware Hexagon compatible.
- Idiomas limitados a inglés, chino y coreano; no se declara soporte de español.
- Riesgo de alucinación inherente a modelos de 7B destilados; la cuantización W4A16 puede degradar la precisión respecto al base, aunque no se publican métricas comparativas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT heredada del modelo base; el proyecto se declara independiente de Qualcomm y las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-7B-QC
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Aviso legal: NOTICE (en el repositorio de Hugging Face)
