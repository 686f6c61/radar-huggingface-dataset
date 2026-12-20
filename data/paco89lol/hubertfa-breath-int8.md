# paco89lol/hubertfa-breath-int8

## Resumen

HubertFA Breath Detector (Pruned + Dynamic INT8) es una exportación a ONNX del modelo HubertFA, un detector de respiraciones en voz cantada derivado de la arquitectura HuBERT. Lo publica el usuario paco89lol en Hugging Face como una versión podada y cuantizada dinámicamente en INT8 del proyecto upstream wolfgitpr/HubertFA (versión v0.0.7, checkpoint 1218_hfa_model_new_dict), bajo licencia Apache 2.0.

El modelo resuelve una tarea concreta de procesamiento de audio: clasificar cada fragmento de una señal de voz cantada en tres clases no léxicas (None, AP y EP, correspondientes a ausencia de respiración, inspiración y espiración). Para ello recibe un waveform mono a 44,1 kHz en float32 y devuelve los logits de la cabeza cvnt_logits. El autor ha eliminado las cabezas de alineamiento forzado del modelo original (ph_frame_logits, ph_edge_logits y ctc_logits) para reducir el grafo a la tarea de detección de respiración.

Su relevancia práctica es el tamaño y la fidelidad: el archivo pesa 126,0 MB frente a los 396,0 MB del ONNX FP32 original, manteniendo un F1 medio por segmento del 98,3 % respecto al modelo FP32 en 7 stems vocales, con un MAE de probabilidad por frame de 0,0035. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a pipelines de análisis vocal y edición de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT (Transformer) con extractor CNN de waveform; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: waveform mono a 44,1 kHz, float32) |
| Tipos de cuantizacion | INT8 dinamico (QUInt8) en pesos MatMul/Gemm; Conv del extractor CNN en FP32 |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.int8.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura HuBERT: un extractor de características convolucional sobre la señal de audio seguido de un codificador Transformer. En esta exportación, el autor ha aplicado dos transformaciones sobre el modelo upstream. Primero, una poda de grafo que conserva únicamente la cabeza cvnt_logits (clases None, AP y EP) y elimina las cabezas de alineamiento forzado ph_frame_logits, ph_edge_logits y ctc_logits. Segundo, una cuantización dinámica INT8 mediante onnxruntime.quantization.quantize_dynamic, aplicada solo a las capas lineales del Transformer (operadores MatMul y Gemm) en QUInt8, mientras que el extractor CNN (operadores Conv) se mantiene en FP32 para preservar la sensibilidad a inspiraciones suaves.

No se dispone de información sobre el número de tokens de audio, la composición del dataset de entrenamiento ni si el modelo upstream empleó técnicas de ajuste fino supervisado o preferencias. El checkpoint de origen es 1218_hfa_model_new_dict de la versión v0.0.7 del repositorio wolfgitpr/HubertFA. La fidelidad de la cuantización se reporta como un F1 medio por segmento del 98,3 % frente al FP32 en 7 stems vocales, con un MAE de probabilidad por frame de 0,0035. El hash SHA-256 del archivo model.int8.onnx es 44e3a0fd1604ef0e3b284ac64b6080426bed939b1c0d73f0ade28e75f1a8c904.

## Capacidades

- Detección de eventos no léxicos de respiración en voz cantada, con tres clases: None (sin respiración), AP (inspiración) y EP (espiración).
- Clasificación por frame sobre audio mono a 44,1 kHz en float32 mediante la salida cvnt_logits.
- Inferencia en ONNX Runtime, con cuantización dinámica INT8 en las capas lineales del Transformer.
- Sensibilidad a inspiraciones suaves gracias a mantener el extractor CNN en FP32.
- No incluye capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo; es un modelo específico de clasificación de audio.
- No dispone de modo de pensamiento ni de otras capacidades especiales más allá de la detección de respiración.

## Casos de uso

- Análisis de interpretación vocal: detectar automáticamente inspiraciones y espiraciones en grabaciones de canto para estudiar la técnica respiratoria del intérprete, usando la salida por frame de cvnt_logits sobre audio a 44,1 kHz.
- Edición y limpieza de pistas vocales: localizar respiraciones en stems vocales para atenuarlas, eliminarlas o procesarlas por separado en un DAW o en un pipeline de postproducción.
- Preprocesado para síntesis de voz cantada: extraer las posiciones de respiración de una grabación de referencia para alinear o condicionar un sistema de conversión de voz cantada.
- Segmentación de frases en coros y grabaciones multipista: usar las marcas de inspiración y espiración como indicadores de frontera entre frases para dividir automáticamente el audio.
- Control de calidad en pipelines de doblaje o locución cantada: detectar respiraciones no deseadas o fuera de tempo en tomas antes de la mezcla final.
- Investigación en procesamiento de audio: servir como componente ligero (126 MB) y desplegable en ONNX Runtime para experimentos de detección de eventos no léxicos sin necesidad de cargar el modelo FP32 completo de 396 MB.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de fidelidad de la cuantización frente al modelo FP32:

| Metrica | Valor |
|---|---|
| F1 medio por segmento vs. FP32 (7 stems vocales) | 98,3 % |
| MAE de probabilidad por frame vs. FP32 | 0,0035 |
| Tamano del archivo model.int8.onnx | 126,0 MB |
| Tamano del ONNX FP32 de referencia | 396,0 MB |

No se han publicado resultados de benchmarks estandar (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, ya que el modelo no es de texto sino de clasificación de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX INT8 ocupa 126,0 MB, por lo que el modelo cabe holgadamente en cualquier GPU con unos pocos cientos de MB libres, además de la memoria para activaciones y buffers de audio.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de 126 MB, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente para la inferencia.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del archivo.
- Opciones de despliegue: ONNX Runtime (ejecución en CPU o GPU), con soporte de cuantización dinámica INT8; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paco89lol/hubertfa-breath-int8 | no disponible | waveform mono 44,1 kHz float32 | F1 98,3 % vs. FP32 (7 stems) | Apache 2.0 | Hugging Face (ONNX, 126 MB) |
| wolfgitpr/HubertFA (upstream, FP32) | no disponible | waveform mono 44,1 kHz float32 | referencia FP32 | Apache 2.0 | GitHub (ONNX FP32, 396 MB) |
| Otros detectores de respiración basados en HuBERT | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream del que deriva esta exportación; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.
- Solo detecta tres clases no léxicas (None, AP, EP); no realiza alineamiento forzado ni transcripción, ya que esas cabezas fueron eliminadas en la poda.
- La cuantización dinámica INT8 introduce una pequeña degradación frente al FP32 (F1 del 98,3 % y MAE de 0,0035), aceptable para la mayoría de usos pero no idéntica al modelo original.
- La entrada debe ser waveform mono a 44,1 kHz en float32; no se documenta el preprocesado exacto ni el rango de duración admitido.
- No se dispone de información sobre sesgos, idiomas ni dominios de entrenamiento; el modelo está orientado a voz cantada y su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de falsos positivos o negativos en la detección de respiraciones según la calidad de la señal.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribución al proyecto upstream wolfgitpr/HubertFA.
- El repositorio tiene un tamaño de 0,1 GB y fue creado y actualizado el 20 de diciembre de 2026; no hay historial de mantenimiento ni issues documentados.

## Enlaces

- Hugging Face: https://huggingface.co/paco89lol/hubertfa-breath-int8
- Repositorio upstream HubertFA: https://github.com/wolfgitpr/HubertFA
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
