# Xylolabs/ko-reranker-QC

## Resumen

ko-reranker-QC es una versión cuantizada y compilada para NPU de Qualcomm del modelo Dongjin-kr/ko-reranker, un cross-encoder basado en XLM-RoBERTa de 24 capas orientado a la reordenación (reranking) de resultados de búsqueda en coreano y contextos multilingües. El modelo lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y se distribuye en forma de binarios de contexto QNN para la NPU Hexagon. El objetivo es permitir la inferencia de un reranker de calidad en hardware Qualcomm de bajo consumo, como el SoC QCS6490 DragonWing, sin depender de GPU ni de servidores en la nube.

La relevancia de esta ficha radica en que el reranking es una pieza clave en pipelines RAG y motores de búsqueda: un cross-encoder puntúa pares consulta-documento con mucha más precisión que un bi-encoder, pero su coste computacional es mayor. Esta variante compilada en W8A16 y dividida en dos shards reduce el peso binario a 373,9 MB y mantiene una paridad de logits con MAE de 0,08 respecto al modelo original, lo que la hace viable en dispositivos embebidos con NPU Hexagon.

El contexto de entrada está fijado en 256 tokens (`seq_len=256`), lo que condiciona su uso a documentos y consultas cortas. La licencia es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa cross-encoder, 24 capas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantización | W8A16 (activaciones de 8 bits, pesos de 16 bits) |
| Idiomas soportados | coreano (ko), inglés (en), multilingüe |
| Licencia | MIT |
| Formato de pesos | binarios de contexto QNN (ONNX Runtime QNN), 2 shards, 373,9 MB en total |
| Librería | onnxruntime / onnxruntime-qnn |
| Modelo base | Dongjin-kr/ko-reranker (commit 8c2ab1a83373) |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68 en QCS6490) |
| Tamaño del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa de 24 capas que recibe un par (consulta, documento) y produce una puntuación de relevancia. Al ser un cross-encoder, la atención se calcula conjuntamente sobre ambos textos, lo que permite capturar interacciones finas entre consulta y pasaje a costa de no poder precomputar representaciones de documentos.

Sobre el modelo base Dongjin-kr/ko-reranker no se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. La contribución de Xylolabs es la cuantización a W8A16 y la compilación a binarios de contexto QNN para la NPU Hexagon, dividida en dos shards para ajustarse a las restricciones de memoria del dispositivo. La paridad medida frente al modelo original es de MAE 0,08 en logits, lo que indica una degradación numérica pequeña en la puntuación final.

## Capacidades

- Reranking de pares consulta-documento mediante cross-encoder, con puntuación escalar de relevancia.
- Soporte multilingüe con foco en coreano e inglés, heredado de XLM-RoBERTa.
- Ejecución en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Inferencia en modo `burst` sobre HTP v68.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de ranking.

## Casos de uso

- Búsqueda y RAG en coreano: reordenar los top-k candidatos devueltos por un retriever bi-encoder antes de pasarlos al generador, mejorando la precisión del contexto recuperado gracias a la interacción conjunta consulta-documento del cross-encoder.
- Búsqueda en dispositivos embebidos con NPU Qualcomm: desplegar el reranker en equipos con QCS6490 DragonWing para aplicaciones offline o de borde, con 226,74 ms por par a `seq=256`.
- Atención al cliente con base de conocimiento: puntuar respuestas candidatas de una FAQ o base documental para seleccionar la más relevante antes de mostrarla al usuario.
- Filtrado de resultados en motores de búsqueda internos: reordenar resultados de búsqueda empresarial en coreano e inglés con un coste de 4,41 pares por segundo en el hardware de referencia.
- Deduplicación y selección de pasajes: puntuar múltiples fragmentos de un mismo documento para elegir el más informativo para una consulta dada.
- Evaluación de calidad de recuperación: usar las puntuaciones del modelo como métrica automática para comparar retrievers o ajustar pipelines RAG en entornos con recursos limitados.

## Benchmarks y rendimiento

| Componente | Hardware | Precisión | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Reranker (`seq=256`, 2 shards) | QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) | W8A16 | 373,9 MB | 226,74 ms (4,41 pares/s) | MAE de logits 0,08 |

No se han publicado resultados de benchmarks de calidad (como MMLU, HumanEval o métricas de recuperación tipo NDCG/MRR) en la información disponible. Los únicos datos son los de latencia y paridad numérica frente al modelo original en el hardware de referencia.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, probado en QCS6490 DragonWing con HTP v68 en modo `burst`.
- Huella del modelo: 373,9 MB en dos shards (W8A16), dentro de un repo de 0,9 GB.
- No está pensado para GPU convencional: los binarios son contextos QNN específicos de Hexagon, no pesos estándar de PyTorch ni GGUF.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con `numpy`, `tokenizers` y `huggingface-hub` para la descarga.
- Latencia medida: 226,74 ms por par a `seq=256`, equivalente a 4,41 pares por segundo.
- No se dispone de datos de VRAM ni de rendimiento en A100, H100 o RTX 4090, ya que el formato no es portable a esas plataformas sin reconversión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ko-reranker-QC | no disponible (base XLM-RoBERTa 24 capas) | 256 tokens | QNN (Hexagon NPU) | MIT | Hugging Face, 0 descargas |
| Dongjin-kr/ko-reranker | no disponible | no disponible | pesos del modelo base | MIT | Hugging Face |
| BGE-reranker (familia) | no disponible | no disponible | safetensors / ONNX | MIT en variantes abiertas | Hugging Face |

La comparativa se limita a señalar que ko-reranker-QC es una variante cuantizada y compilada del modelo base Dongjin-kr/ko-reranker; no se dispone en la información proporcionada de métricas de calidad que permitan comparar su rendimiento de ranking con alternativas como la familia BGE-reranker.

## Limitaciones y advertencias

- Ventana de contexto fija de 256 tokens: consultas o documentos más largos se truncan, lo que puede degradar la precisión en pasajes extensos.
- Específico de hardware: los binarios QNN solo se ejecutan en NPU Qualcomm Hexagon; no son portables a GPU, CPU genérica ni a otras plataformas sin reconversión.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.
- Paridad numérica no nula: MAE de logits de 0,08 frente al modelo original, aceptable pero no idéntica.
- Riesgo de sesgo heredado del modelo base y de los datos de entrenamiento de XLM-RoBERTa, no documentado en la información disponible.
- Licencia MIT heredada del modelo base; se recomienda revisar el archivo NOTICE del repositorio para condiciones adicionales.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ko-reranker-QC
- Modelo base: https://huggingface.co/Dongjin-kr/ko-reranker
- Commit del modelo base: https://huggingface.co/Dongjin-kr/ko-reranker/tree/8c2ab1a83373
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, ruta relativa al repositorio)
- Aviso de licencia: NOTICE (referenciado en la model card, ruta relativa al repositorio)
