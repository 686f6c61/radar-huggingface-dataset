# Xylolabs/Qwen3-Embedding-0.6B-QC

## Resumen

Qwen3-Embedding-0.6B-QC es una cuantizacion del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por Xylolabs, orientada a la aceleracion sobre NPU Hexagon de Qualcomm mediante context binaries de QNN y ONNX Runtime. El modelo base es un encoder denso de texto de 28 capas con aproximadamente 0,6 mil millones de parametros, disenado para extraer representaciones vectoriales (feature extraction) en tareas de recuperacion, similitud semantica y clasificacion.

La relevancia de esta variante radica en que traslada un modelo de embeddings moderno al ecosistema de dispositivos con NPU Qualcomm, permitiendo inferencia local en hardware embebido como el QCS6490 DragonWing. La cuantizacion es W8A16 (pesos de 8 bits, activaciones de 16 bits) y se distribuye en dos shards con una ventana de secuencia de 128 tokens, con una paridad de 0,9375 de similitud coseno frente a FP32 segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso de 28 capas (modelo base Qwen3-Embedding-0.6B) |
| Parametros totales | Aproximadamente 0,6 B (modelo base) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 128 tokens (seq_len configurado en los context binaries QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Context binaries QNN (2 shards, 451,2 MB) para ONNX Runtime QNN; libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del encoder Qwen3-Embedding-0.6B, un transformer denso de 28 capas especializado en generacion de embeddings de texto. La variante QC no reentrena el modelo: convierte los pesos a formato de context binary de QNN para ejecucion en la NPU Hexagon (HTP v68) de Qualcomm, con precision W8A16 y una longitud de secuencia fija de 128 tokens dividida en dos shards.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica de esta ficha es la propia cuantizacion y empaquetado para ONNX Runtime QNN, que permite ejecutar el encoder en hardware Qualcomm con una paridad de 0,9375 de similitud coseno respecto a FP32.

## Capacidades

- Generacion de embeddings de texto (feature extraction) para similitud semantica y recuperacion.
- Soporte multilingue segun los idiomas declarados: ingles, coreano, chino y cobertura multilingue general.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Inferencia local en dispositivos embebidos con QCS6490 DragonWing.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en dispositivos edge: el modelo genera embeddings de consultas y documentos en local sobre NPU Qualcomm, adecuado para asistentes offline con ventana de 128 tokens por fragmento.
- Clasificacion de texto en hardware embebido: se usan los vectores para alimentar clasificadores ligeros en dispositivos con QCS6490, aprovechando la latencia de 161,3 ms por lote de 2 shards.
- Deduplicacion de registros en sistemas industriales: comparacion por similitud coseno de descripciones cortas en ingles, coreano o chino.
- Enrutamiento de intenciones en asistentes de voz: embeddings de utterances cortas (menos de 128 tokens) para seleccionar la accion o el flujo adecuado.
- Recomendacion de contenido en aplicaciones moviles: indexacion vectorial local de titulos y descripciones breves sin depender de la nube.
- Filtrado de spam o toxicidad en dispositivos: representaciones vectoriales para clasificadores binarios en tiempo real con bajo consumo energetico.
- Agrupamiento de tickets de soporte: clustering de mensajes cortos en el dispositivo antes de enviarlos a un backend.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (2 shards) | QCS6490 DragonWing | W8A16 | 451,2 MB | 161,3 ms (6,20 docs/s) | 0,9375 cos vs FP32 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en NPU Hexagon con 451,2 MB de context binaries en dos shards.
- GPU recomendadas: no aplica; el objetivo es la NPU Qualcomm Hexagon HTP v68.
- Cabe en consumer GPU: no se documenta soporte para GPU de consumo; el formato QNN es especifico de Qualcomm.
- Opciones de despliegue: ONNX Runtime con onnxruntime-qnn, script run_qwen3_embed_qc.py incluido en el repositorio.
- Latencia y throughput estimados: 161,3 ms por inferencia y 6,20 documentos por segundo en QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-QC | ~0,6 B | 128 tokens (configurado) | Context binaries QNN / NPU Hexagon | Apache-2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-Embedding-0.6B | ~0,6 B | No disponible en esta ficha | Pesos originales / GPU y CPU | Apache-2.0 | Hugging Face (Qwen) |
| Otros encoders de embeddings de ~0,6 B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La longitud de contexto queda fijada en 128 tokens en los context binaries, muy inferior a la del modelo base; textos mas largos deben fragmentarse.
- La cuantizacion W8A16 introduce una perdida de paridad frente a FP32 (0,9375 de similitud coseno), relevante en tareas sensibles a la precision.
- El formato QNN es especifico de hardware Qualcomm Hexagon; no es portable a GPU o CPU sin reconversion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.
- Riesgo de sesgo y alucinacion heredado del modelo base; no se documentan evaluaciones de sesgo en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Embedding-0.6B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referenciado en la model card, sin URL directa disponible.
