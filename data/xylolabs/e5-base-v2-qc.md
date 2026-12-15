# Xylolabs/e5-base-v2-QC

## Resumen

e5-base-v2-QC es una versión cuantizada en binarios de contexto QNN del modelo de embeddings de texto `intfloat/e5-base-v2`, preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm. Se trata de un encoder de 12 capas con dimensión oculta de 768, ventana de secuencia de 256 tokens y pooling por media, orientado a la extracción de características (embeddings de texto en inglés).

El modelo resuelve el problema de ejecutar un encoder de embeddings de calidad probada en hardware de borde con aceleración NPU, en lugar de en CPU o GPU. La cuantización W8A16 reduce el binario del encoder a 126,6 MB, con una latencia medida de 70,4 ms por secuencia de 256 tokens (14,20 embeddings por segundo) en un QCS6490 DragonWing y una paridad de 0,9854 de similitud coseno frente a FP32.

Es relevante ahora porque permite desplegar búsqueda semántica, deduplicación y recuperación en dispositivos con SoC Qualcomm sin depender de la nube, manteniendo la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-style), 12 capas, hidden=768 |
| Parametros totales | no disponible (modelo base e5-base-v2; el binario cuantizado ocupa 126,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (seq_len del binario QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con dimensión oculta de 768, derivado de `intfloat/e5-base-v2` en el commit `f52bf8ec8c71`. La salida se obtiene mediante mean pooling sobre la secuencia, con una longitud máxima de 256 tokens. La cuantización aplicada es W8A16: pesos en 8 bits y activaciones en 16 bits, empaquetada como binarios de contexto QNN para la NPU Hexagon (HTP v68).

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original de e5-base-v2, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta versión es la compilación a binarios QNN ejecutables en Hexagon con paridad coseno de 0,9854 frente a FP32.

## Capacidades

- Generación de embeddings de texto en inglés para tareas de similitud semántica y recuperación.
- Extracción de características (`feature-extraction`) con pooling por media.
- Ejecución acelerada en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Soporte de secuencias de hasta 256 tokens.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un encoder de embeddings).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica en dispositivo: el encoder genera embeddings de consultas y documentos en local, permitiendo recuperación por similitud coseno sin conexión a la nube, adecuado por su latencia de 70,4 ms en QCS6490.
- Deduplicación de contenido en el borde: comparar embeddings de registros o mensajes para detectar duplicados antes de transmitirlos, aprovechando el binario de 126,6 MB que cabe en memoria de dispositivo.
- Clasificación de texto por similitud: asignar etiquetas comparando el embedding de la entrada con embeddings de referencia de cada clase.
- RAG en dispositivos embebidos: indexar fragmentos de hasta 256 tokens y recuperar los más relevantes para un LLM local en hardware Qualcomm.
- Filtrado de spam o abuso: calcular similitud frente a prototipos de contenido no deseado en tiempo real en el dispositivo.
- Agrupamiento de documentos: generar embeddings por lotes (14,20 emb/s en QCS6490) para clustering offline en equipos de borde.
- Detección de similitud en pipelines de moderación: comparar mensajes entrantes con patrones conocidos con paridad coseno de 0,9854 frente a FP32.

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 | 126,6 MB | 70,4 ms (14,20 emb/s) | 0,9854 cos vs FP32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el binario del encoder ocupa 126,6 MB en W8A16; el repo completo pesa 0,2 GB.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing, modo burst). No se especifican requisitos para GPU.
- Cabe en hardware de borde con SoC Qualcomm; no se indica compatibilidad con GPU consumer.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`), junto con `numpy`, `tokenizers` y `huggingface-hub`. El script de ejemplo es `run_e5_qc.py --bench`.
- Latencia y throughput: 70,4 ms por secuencia de 256 tokens y 14,20 embeddings por segundo en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e5-base-v2-QC | no disponible (binario 126,6 MB, W8A16) | 256 tokens | 0,9854 cos vs FP32; 70,4 ms en QCS6490 | MIT | Hugging Face (ONNX Runtime QNN) |
| intfloat/e5-base-v2 | no disponible | 512 tokens (modelo base) | referencia FP32 | MIT | Hugging Face |
| Alternativas cuantizadas para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Ventana de contexto limitada a 256 tokens, inferior a la del modelo base original.
- Es un encoder de embeddings: no genera texto ni soporta razonamiento, tool calling o agentes.
- La cuantización W8A16 introduce una pérdida de paridad de aproximadamente 0,9854 de similitud coseno frente a FP32; puede afectar a tareas sensibles a la precisión.
- El rendimiento medido corresponde únicamente a QCS6490 DragonWing con Hexagon HTP v68; no hay datos para otros SoC o modos.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Licencia MIT heredada de `intfloat/e5-base-v2`; revisar el archivo NOTICE para condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/e5-base-v2-QC
- Modelo base: https://huggingface.co/intfloat/e5-base-v2/tree/f52bf8ec8c7124536f0efb74aca902b2995e5bcd
- BENCHMARKS.md: https://huggingface.co/Xylolabs/e5-base-v2-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/e5-base-v2-QC/blob/main/NOTICE
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
