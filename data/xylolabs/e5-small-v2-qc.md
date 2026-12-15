# Xylolabs/e5-small-v2-QC

## Resumen

`Xylolabs/e5-small-v2-QC` es una versión cuantizada del modelo de embeddings de texto `intfloat/e5-small-v2`, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un encoder transformer de 12 capas con dimensión oculta de 384 y ventana de secuencia de 256 tokens, orientado a extracción de características y generación de embeddings en inglés. Esta variante aplica cuantización W8A16 (pesos en 8 bits, activaciones en 16 bits) y se distribuye en formato ONNX Runtime con el proveedor de ejecución `onnxruntime-qnn`, con un tamaño de repositorio de aproximadamente 0,1 GB y un binario de encoder de 40,9 MB.

El problema que resuelve es la ejecución eficiente de un modelo de embeddings en hardware móvil y de borde con aceleración NPU, evitando la dependencia de GPU o CPU para tareas de búsqueda semántica, recuperación aumentada y clasificación en dispositivo. Es relevante porque los embeddings son la base de pipelines RAG y de búsqueda vectorial, y llevar estas operaciones a la NPU reduce consumo energético y latencia en dispositivos con SoC Qualcomm.

El autor es Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm Incorporated. La licencia es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (12 capas, hidden=384, seq_len=256, mean pooling) |
| Parametros totales | no disponible (modelo base e5-small-v2; no se indica cifra en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con dimensión oculta de 384, derivado de `intfloat/e5-small-v2` (commit `ffb93f3bd404`). La salida se obtiene mediante mean pooling sobre la secuencia, con longitud máxima de 256 tokens. Esta variante no reentrena el modelo: parte de los pesos del modelo base y los convierte a binarios de contexto QNN para la NPU Hexagon (HTP v68) mediante cuantización W8A16.

No se proporciona información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo etapas de ajuste con RLHF o DPO. El modelo base e5-small-v2 es conocido por entrenarse con objetivos de contraste para recuperación, pero esos detalles no aparecen en la información disponible de esta ficha.

La innovación técnica destacable es el empaquetado específico para `onnxruntime-qnn` con binarios de contexto QNN, que permite ejecutar el encoder en la NPU Hexagon de Qualcomm en modo `burst`. La paridad medida frente a FP32 es de 0,9892 de similitud coseno.

## Capacidades

- Generación de embeddings de texto en inglés para extracción de características.
- Recuperación semántica y búsqueda vectorial (pipeline `feature-extraction`).
- Codificación de consultas y documentos para pipelines RAG.
- Similitud semántica y clustering de textos.
- Ejecución acelerada en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Búsqueda semántica en dispositivo: el encoder genera embeddings de consultas y documentos en la NPU Hexagon con 40 ms por secuencia de 256 tokens, adecuado para búsqueda local en aplicaciones móviles sin conexión a servidor.
- Pipeline RAG en edge: integración en sistemas de recuperación aumentada que corren en SoC Qualcomm, donde el modelo indexa y recupera fragmentos de hasta 256 tokens en inglés.
- Clasificación y clustering de textos en tiempo real: uso de los embeddings para agrupar tickets, reseñas o mensajes en aplicaciones de campo con latencia de 40 ms por embedding.
- Deduplicación y similitud documental: comparación de documentos cortos mediante similitud coseno, aprovechando la paridad de 0,9892 frente a FP32 para mantener la calidad de recuperación.
- Filtrado previo en sistemas de recomendación: generación de representaciones vectoriales de ítems textuales en el dispositivo para candidatos iniciales antes de un reranking en servidor.
- Procesamiento por lotes en borde: con 25,02 embeddings por segundo en QCS6490, es viable indexar corpus pequeños (miles de documentos) en un dispositivo DragonWing en minutos.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precisión | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (seq=256) | QCS6490 DragonWing | W8A16 | 40,9 MB | 40,0 ms (25,02 emb/s) | 0,9892 cos vs FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el binario del encoder ocupa 40,9 MB; el repositorio completo, aproximadamente 0,1 GB. No se indica requisito de VRAM porque el destino es NPU Hexagon.
- GPU recomendadas: no aplica; el modelo está orientado a NPU Qualcomm Hexagon (HTP v68), con QCS6490 DragonWing como plataforma de referencia.
- Compatibilidad con GPU de consumo: no disponible; el formato QNN no está pensado para RTX 4090 ni GPUs convencionales.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn` (proveedor QNN), junto con `numpy`, `tokenizers` y `huggingface-hub`. El script incluido `run_e5_qc.py --bench` ejecuta la medición.
- Latencia y throughput: 40,0 ms por secuencia de 256 tokens y 25,02 embeddings por segundo en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/e5-small-v2-QC | no disponible (base e5-small-v2) | 256 tokens | ONNX / QNN | MIT | Hugging Face |
| intfloat/e5-small-v2 | no disponible en la información | no disponible en la información | safetensors (modelo base) | MIT | Hugging Face |
| Alternativas de embeddings en inglés de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base `intfloat/e5-small-v2`, del que esta variante es una cuantización W8A16 para NPU. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Longitud de contexto: 256 tokens, insuficiente para documentos largos sin troceado previo.
- Paridad numérica: la similitud coseno de 0,9892 frente a FP32 implica una pérdida pequeña pero no nula en la calidad de los embeddings; conviene validar en el pipeline concreto.
- Hardware: los binarios QNN están orientados a NPU Hexagon (HTP v68); no son portables a GPU o CPU sin conversión adicional.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar del modelo base en inglés, es esperable el sesgo típico de corpus anglófonos.
- Alucinación: no aplica como modelo generativo, pero los embeddings pueden producir recuperaciones erróneas en dominios fuera de distribución.
- Licencia: MIT, permisiva para uso comercial, con la obligación de conservar el aviso de copyright y la nota de licencia.
- Marcas: proyecto comunitario independiente; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated y no hay afiliación ni respaldo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/e5-small-v2-QC
- Modelo base: https://huggingface.co/intfloat/e5-small-v2/tree/ffb93f3bd4047442299a41ebb6fa998a38507c52
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
- Aviso de licencia: NOTICE (incluido en el repositorio de Hugging Face)
