# Suarify/laya-multilingual-onnx

## Resumen

Laya multilingual ONNX es una conversión a formato ONNX Runtime del modelo convaiinnovations/laya-multilingual, publicada por Suarify. Se trata de un export orientado a ejecución ligera, con grafos ONNX estándar en `onnx/` y grafos específicos para navegador con WebGPU en `onnxruntime/webgpu/`, además de una variante cuantizada en INT8 solo de pesos para CPU y WASM. El grafo emplea tamaño de lote fijo de 1, longitud de secuencia dinámica y número de opciones dinámico, con hasta 24 matrices de encoder cuantizadas a INT8 con bloque de 64.

El paquete incluye un manifest con revisiones fijadas, comprobaciones de integridad y estado de validación, así como artefactos de referencia, cuantización y validación producidos durante la conversión. La licencia es Apache 2.0, heredada del modelo base. El repositorio ocupa 3,2 GB, con 41 descargas y ninguna valoración registrada en el momento de redactar esta ficha. La información disponible no detalla arquitectura interna, número de parámetros, ventana de contexto ni idiomas soportados del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (grafo ONNX con encoder, head de decisión y opciones; batch 1 fijo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencia dinámica por grafo) |
| Tipos de cuantizacion | FP32 estándar; FP32 transformado para WebGPU; INT8 simétrico solo pesos (bloque 64) con almacenamiento FP16 y cálculo FP32; FP16 de cómputo no disponible |
| Idiomas soportados | no disponibles (el nombre del modelo indica multilingüe; la conversión también se validó con texto multilingüe en casos sintéticos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos en la variante INT8); grafos separados para CPU/WASM y WebGPU |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base. Describe la conversión: un grafo ONNX de batch fijo 1, secuencia dinámica y número de opciones dinámico, con encoder y un head de decisión que recibe el número de opciones. La variante INT8 emplea 24 matrices MatMul del encoder en INT8 simétrico con bloque de 64, dejando las primeras y últimas capas del encoder (8 matrices cada una) a mayor precisión; las activaciones y el cálculo del head de decisión permanecen en FP32. Los pesos de embeddings y head exactamente representables se almacenan en FP16 con cálculo FP32.

La conversión introdujo divisiones de grandes tensores de gather para WebGPU en `onnxruntime/webgpu/`. Se realizó una validación de paridad frente al framework original sobre 34 casos sintéticos (paridad de logits con atol/rtol 0,001 en FP32; 100 % de coincidencia de argmax y error máximo de probabilidad de 0,019774 con KL media de 0,000105079 en la variante INT8). La card advierte explícitamente de que estos resultados miden reproducción del framework de origen, no precisión sobre tareas etiquetadas. No se informa de datos de entrenamiento, RLHF, DPO ni número de tokens del modelo base.

## Capacidades

- Respuesta a preguntas de tipo opción múltiple con número de opciones variable, gestionado mediante llamadas de inferencia separadas (batch 1 fijo).
- Manejo de texto multilingüe en los casos sintéticos de validación, aunque la lista oficial de idiomas no está disponible.
- Estado vacío y truncado de entrada contemplados en los casos de prueba.
- Ejecución en navegador mediante WebGPU y en CPU/WASM mediante ONNX Runtime, con la variante INT8 diseñada para CPU/WASM.
- Llamada a herramientas, agentes, razonamiento multi-step, código, matemáticas, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de elección de opciones en navegador: la variante WebGPU permite ejecutar el grafo directamente en el cliente, útil para formularios o asistentes offline que seleccionan opciones sin enviar la conversación a un servidor.
- Despliegue en edge CPU/WASM: la variante INT8 con pesos externos (617,68 MB de grafo más pesos) puede servir modelos de selección en dispositivos sin GPU dedicada usando ONNX Runtime 1.30.0.
- Clasificación multilingüe de intenciones en aplicaciones web: pese a la ausencia de lista de idiomas, los casos de validación incluyen texto multilingüe, por lo que es plausible su uso como cabeza de decisión en flujos cortos; conviene validar idoneidad por idioma.
- Preguntas de opción sobre contexto breve: la secuencia es dinámica, pero el modelo base no publica ventana de contexto; puede usarse con truncado controlado en pipelines de extracción de respuestas.
- Pruebas de integración en CI con paridad frente al framework original: el evaluador incluido (`evaluate.py`) permite verificar que una conversión sigue produciendo logits coherentes con el checkpoint fijado.
- Prototipado de demos locales sin backend: los grafos ONNX estándar y la variante INT8 pueden cargarse en aplicaciones de escritorio de ONNX Runtime para validar el modelo antes de moverlo a navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica disponible es la fidelidad de conversión frente al framework original:

| Variante de pesos | Backend probado | Casos de referencia | Resultado |
|---|---|---:|---|
| FP32 estándar | ONNX Runtime CPU | 34 | Paridad de logits (atol/rtol 0,001); 100,0 % coincidencia de argmax; deriva máxima de probabilidad 1,90215e-06 |
| FP32 transformado para WebGPU | ONNX Runtime CPU solo | 3 | Paridad de logits (atol/rtol 0,001); navegador sin probar |
| INT8 solo pesos / FP16 almacenamiento, cómputo FP32 | ONNX Runtime CPU | 34 | 100,0 % coincidencia de argmax; deriva máxima de probabilidad 0,019774; KL media 0,000105079 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 3,2 GB; la variante INT8 pesa 617,68 MB de grafo más archivo de pesos externo.
- GPU recomendadas: no disponibles. La ejecución WebGPU de navegador no ha sido validada.
- GPU de consumo: la variante INT8 está pensada para CPU/WASM y la card indica que no es para WebGPU; no hay datos sobre qué GPU de consumo soporta las demás variantes.
- Opciones de despliegue: ONNX Runtime (versión probada 1.30.0 para la ruta CPU de la variante INT8), con carga del archivo de datos externo junto al grafo; ONNX Runtime para navegador con WebGPU para los grafos de `onnxruntime/webgpu/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparación fiables en la información proporcionada. La única referencia directa es el modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Suarify/laya-multilingual-onnx | no disponible | dinámico por grafo, sin ventana publicada | Apache 2.0 | ONNX (CPU/WASM/WebGPU) |
| convaiinnovations/laya-multilingual | no disponible | no disponible | no disponible en la información proporcionada | framework original |

Otros modelos comparables de la misma categoría: no disponibles.

## Limitaciones y advertencias

- La ejecución en navegador con WebGPU no ha sido validada; solo existe paridad en CPU con 3 casos de prueba para los grafos transformados.
- La ejecución en WASM del navegador tampoco ha sido validada; la ruta probada es ONNX Runtime CPU 1.30.0.
- Los resultados de fidelidad de conversión no son una medida de precisión: los 34 casos son sintéticos, sin etiquetas de referencia, y el fallback de precisión se eligió sobre ese mismo conjunto, por lo que no establecen calidad en datos no vistos ni calibración.
- La variante INT8 no está destinada a WebGPU.
- No hay pesos FP16 de cómputo disponibles: la conversión produjo un grafo inválido.
- El batch está fijado a 1; no se pueden procesar varias preguntas en una sola llamada.
- La model card declara ausencia de garantías sobre el modelo y sus salidas, así como la ausencia de cobertura de responsabilidad por parte de Suarify.
- Sesgos, riesgo de alucinación, idiomas efectivamente soportados y calidad del modelo base no están documentados en la información disponible; deben evaluarse con datos propios antes de un uso en producción.
- La licencia Apache 2.0 facilita uso comercial del paquete ONNX, pero no se documenta la licencia del modelo base ni posibles términos adicionales del autor original.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/laya-multilingual-onnx
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Referencia de receta de cuantización (laya-web): https://github.com/nvkudva/laya-web
- Herramienta de conversión original (laya-webgpu): https://github.com/ti3x/laya-webgpu
