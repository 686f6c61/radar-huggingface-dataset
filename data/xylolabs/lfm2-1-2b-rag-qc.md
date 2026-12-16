# Xylolabs/LFM2-1.2B-RAG-QC

## Resumen

LFM2-1.2B-RAG-QC es una cuantización específica para NPU Qualcomm Hexagon del modelo LiquidAI/LFM2-1.2B-RAG, publicada por Xylolabs. El paquete contiene context binaries de QNN (Qualcomm Neural Network) con pesos en formato W4A16 y caché KV en UINT8, pensados para ejecutarse en hardware Qualcomm Dragonwing con Hexagon HTP v68, con una longitud de contexto fija de 1024 tokens. No es un modelo nuevo: es un artefacto de despliegue derivado del modelo base de LiquidAI, orientado a edge computing.

La relevancia de esta ficha radica en que documenta una ruta de ejecución on-device para un modelo de 1.2B parámetros especializado en RAG, con cifras medidas en un QCS6490 DragonWing (468.22 tokens/s en prefill y 18.77 tokens/s en generación, con 124 MB de RSS y 50.4 °C). Para desarrolladores que integran LLMs en dispositivos con NPU Hexagon, este paquete ofrece un punto de partida reproducible mediante `onnxruntime-qnn`.

El modelo hereda la licencia LFM Open License v1.0 del modelo base y está etiquetado para inglés, coreano y multilingüe. El repositorio ocupa 1.5 GB y se distribuye con la librería `onnxruntime`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2-1.2B-RAG; artefacto QNN con W4A16 + UINT8 KV) |
| Parametros totales | 1.2B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len fijado en la cuantización) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + UINT8 KV cache |
| Idiomas soportados | en, ko, multilingual |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | QNN context binaries (ONNX/QNN, onnxruntime-qnn); binarios de 658 MB (AR=1) y 526 MB (AR=64) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base LFM2-1.2B-RAG en la documentación proporcionada. Por el nombre y el pipeline (`text-generation`), se trata de un modelo de lenguaje de 1.2B parámetros optimizado para tareas de generación aumentada por recuperación (RAG). El artefacto publicado por Xylolabs es una cuantización post-entrenamiento a W4A16 con caché KV en UINT8, compilada como context binaries de QNN para el Hexagon Tensor Processor (HTP) v68 de Qualcomm.

No se han publicado en la información disponible datos sobre tokens de entrenamiento, composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La cuantización parece realizada mediante una herramienta propia de Xylolabs (referenciada en el repositorio `XylolabsInc/tensix-bfp-gptq`), pero no se detalla el método exacto (GPTQ, BFP u otro).

## Capacidades

- Generación de texto en inglés, coreano y multilingüe.
- Orientado a tareas de RAG (recuperación y generación), según el sufijo del modelo base.
- Ejecución en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- Soporte de dos modos de atención: AR=1 (autoregresivo token a token) y AR=64 (procesamiento en bloques de 64 tokens), con binarios separados.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente RAG en dispositivo edge: el modelo está diseñado para responder preguntas sobre documentos recuperados localmente, con contexto de 1024 tokens, ejecutándose en un SoC Qualcomm sin conexión a la nube. Adecuado por su tamaño de 1.2B y su cuantización W4A16 que cabe en memoria de dispositivo.
- Búsqueda semántica y respuesta en dispositivos móviles o IoT: integrado en un pipeline donde un retriever local selecciona fragmentos y el modelo genera la respuesta, con 18.77 tokens/s de generación en QCS6490, suficiente para interacción conversacional básica.
- Procesamiento de documentos en coreano o inglés en hardware embebido: el soporte multilingüe (en, ko) permite desplegar el modelo en dispositivos destinados a mercados coreanos o angloparlantes sin depender de servicios externos.
- Prototipado de aplicaciones de IA en Qualcomm Dragonwing: el paquete incluye un script `run_lfm3_qc.py` que permite validar rápidamente la inferencia en HTP v68 con un solo comando, útil para evaluar viabilidad antes de integrar en producción.
- Clasificación y resumen de texto corto en edge: con contexto de 1024 tokens, el modelo puede resumir o etiquetar fragmentos de hasta ~700-800 palabras, adecuado para triaje de correos, tickets o noticias en dispositivos con NPU.
- Inferencia de bajo consumo en entornos con restricciones térmicas: las mediciones (50.4 °C, 124 MB RSS) indican un perfil térmico y de memoria compatible con dispositivos pasivos o de bolsillo, útil para aplicaciones de campo o wearables con NPU Hexagon.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la ejecución en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 468.22 | 18.77 | 124 MB / 50.4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing validado); no se garantiza compatibilidad con otras versiones de HTP.
- Memoria: binarios de 658 MB (AR=1) o 526 MB (AR=64); RSS medido de 124 MB en ejecución.
- No cabe en GPU consumer estándar (RTX 4090, etc.) en este formato: los binarios son específicos de QNN/Hexagon, no de CUDA.
- Despliegue mediante `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers` y `huggingface-hub`.
- Latencia y throughput medidos: 468.22 tokens/s en prefill (pp128) y 18.77 tokens/s en generación (tg32) en QCS6490.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) para este artefacto concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2-1.2B-RAG-QC | 1.2B | 1024 | QNN context binaries (W4A16 + UINT8 KV) | lfm1.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| LiquidAI/LFM2-1.2B-RAG (base) | 1.2B | no disponible | safetensors (presumible) | lfm1.0 | Hugging Face |
| Otros modelos 1.2B para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea de RAG en edge); los datos de rendimiento de terceros no están en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para RAG con documentos largos o conversaciones multi-turno extensas.
- Específico de hardware Qualcomm Hexagon HTP v68: no es portable a GPU, CPU genérica ni otras NPU sin recompilación.
- Licencia LFM Open License v1.0: es necesario revisar los términos del archivo LICENSE y NOTICE para uso comercial; no es una licencia permisiva estándar (Apache/MIT).
- Riesgo de alucinación inherente a modelos de 1.2B parámetros; no se han publicado evaluaciones de fidelidad en tareas RAG.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica un artefacto reciente y sin validación comunitaria amplia.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documentan sesgos conocidos, pero el modelo base podría heredar sesgos de sus datos de entrenamiento (no disponibles).
- El script de ejemplo se denomina `run_lfm3_qc.py`, lo que sugiere posible desalineación de nomenclatura con el modelo LFM2; conviene verificar antes de integrar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2-1.2B-RAG-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B-RAG/tree/cdbd46d305e6
- Repositorio de herramientas de cuantización (referenciado en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en el README): BENCHMARKS.md (en el propio repositorio)
- Licencia y avisos: LICENSE y NOTICE (en el propio repositorio)
