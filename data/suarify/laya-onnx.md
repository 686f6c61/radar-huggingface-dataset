# Suarify/laya-onnx

## Resumen

Laya ONNX es una conversión a ONNX Runtime del modelo base convaiinnovations/laya, publicada por Suarify bajo licencia Apache 2.0. El repositorio distribuye grafos listos para ejecución en CPU (vía ONNX Runtime y WASM) y una variante transformada para WebGPU orientada a navegador, con el objetivo de permitir inferencia local de un modelo de decisión conversacional sin depender del framework original.

El modelo se exporta con tamaño de lote fijo de 1 y longitud de secuencia y número de opciones dinámicos, lo que lo orienta a tareas de selección entre opciones (por ejemplo, cuestionarios o decisión entre respuestas candidatas) ejecutadas como llamadas de inferencia independientes. El repositorio ocupa 4,2 GB e incluye pesos en FP32 estándar y una variante con cuantización weight-only INT8 en bloques de 64 para CPU/WASM, manteniendo activaciones en FP32.

Su relevancia radica en que demuestra un pipeline reproducible de conversión y validación de fidelidad numérica frente al framework original (paridad de logits, acuerdo de argmax y deriva de probabilidad), con manifiesto de revisiones y checksums. No obstante, la ejecución en navegador (WebGPU y WASM) no está validada según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base convaiinnovations/laya; grafo ONNX con encoder y cabecera de decision) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (secuencia dinamica; casos de prueba incluyen truncamiento) |
| Tipos de cuantizacion | FP32 estandar; INT8 weight-only simetrico en bloques de 64 con activaciones FP32 (encoder MatMul); almacenamiento FP16 con computo FP32 para embeddings/cabecera exactamente representables; FP16-compute no disponible |
| Idiomas soportados | No disponibles (los casos de validacion incluyen texto multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnx/ para estandar; onnxruntime/webgpu/ para grafos WebGPU; onnxruntime/wasm/int8-block-64/model.onnx con datos externos) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base convaiinnovations/laya ni su proceso de entrenamiento (datos, número de tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es la topología del grafo exportado: batch fijo de 1, longitud de secuencia dinámica y número de opciones dinámico, con un encoder cuyas MatMul se cuantizan en la variante INT8 y una cabecera de decisión que produce una distribución sobre opciones.

La innovación técnica destacable es el propio proceso de conversión y validación: se generan grafos estándar FP32, grafos FP32 transformados para WebGPU (con tensores gather grandes divididos) y una variante mixta INT8/FP16-storage con cómputo FP32. En la variante INT8 se cuantizan 16 MatMul del encoder, reteniendo las capas primera y última del encoder a mayor precisión (12 cada una), con un total de 798,90 MB entre grafo y pesos externos. La conversión a FP16-compute se descartó porque producía un grafo inválido.

## Capacidades

- Generación de decisiones sobre un conjunto de opciones (option count dinámico), orientada a tareas de selección de respuesta.
- Procesamiento de texto multilingüe en los casos de validación (no se especifican idiomas concretos).
- Manejo de estado vacío y truncamiento de secuencia en los casos de prueba.
- Ejecución en CPU mediante ONNX Runtime 1.30.0 (ruta validada).
- Ejecución prevista en WASM y WebGPU en navegador (no validada).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de cuestionarios y tests de opción múltiple en local: el grafo acepta un número dinámico de opciones y devuelve una distribución de decisión, adecuado para seleccionar la respuesta más probable sin servidor.
- Inferencia en el navegador (experimental): los grafos en onnxruntime/webgpu/ están pensados para ejecución WebGPU, aunque la model card advierte de que no está validada; sirve para prototipos de demos cliente-side.
- Ejecución en entornos sin GPU: la variante INT8 weight-only en onnxruntime/wasm/int8-block-64/ reduce el tamaño a 798,90 MB y mantiene paridad de argmax del 100 % frente al framework original en CPU.
- Validación de pipelines de conversión: el repositorio incluye evaluate.py, reference.json, validation.json y quantization.json para reproducir comprobaciones de fidelidad numérica en integración continua.
- Comparación de fidelidad entre variantes de pesos: permite medir deriva de probabilidad y KL medio entre FP32 e INT8 para decidir el compromiso precisión/tamaño.
- Investigación sobre cuantización weight-only en modelos de decisión: la receta (bloques de 64, retención de primeras y últimas capas) es reutilizable como referencia técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los únicos datos numéricos son de fidelidad de conversión frente al framework original, no de precisión de tarea:

| Variante de pesos | Backend probado | Casos de referencia | Resultado |
|---|---|---|---|
| FP32 estandar | ONNX Runtime CPU | 34 | Paridad de logits (atol/rtol 0,001); 100,0 % acuerdo de argmax; deriva maxima de probabilidad 2,00273e-06 |
| FP32 transformado WebGPU | Solo ONNX Runtime CPU | 3 | Paridad de logits (atol/rtol 0,001); navegador sin probar |
| INT8 weight-only mixto / almacenamiento FP16, computo FP32 | ONNX Runtime CPU | 34 | 100,0 % acuerdo de argmax; deriva maxima de probabilidad 0,010016; KL medio 1,80036e-05 |

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio completo ocupa 4,2 GB y la variante INT8 con pesos externos pesa 798,90 MB.
- GPU recomendadas: no disponibles; la ruta validada es CPU con ONNX Runtime 1.30.0.
- Compatibilidad con GPU de consumo: no confirmada; la ejecución WebGPU en navegador no está validada.
- Opciones de despliegue: ONNX Runtime (CPU, WASM) y, de forma experimental, WebGPU en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: Python 3.12 para el evaluador, ONNX Runtime 1.30.0 y numpy 2.5.3; cargar el archivo de datos externo junto al grafo.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento de tarea para establecer una comparación.

## Limitaciones y advertencias

- La ejecución en navegador (WebGPU y WASM) no ha sido validada; solo la ruta CPU de ONNX Runtime está comprobada.
- No existen pesos con cómputo FP16: la conversión produjo un grafo inválido.
- Batch fijo de 1: las preguntas múltiples deben ejecutarse como llamadas de inferencia separadas.
- Los 34 casos de paridad son sintéticos, sin etiquetas de verdad; miden reproducción del framework original, no precisión frente a etiquetas humanas.
- La selección del fallback de precisión se hizo sobre el mismo conjunto de prueba, por lo que no se demuestra precisión ni calibración en datos apartados.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, pero la model card declara que el modelo y sus salidas se ofrecen "AS IS", sin garantía ni responsabilidad por parte de Suarify.
- Los casos de prueba incluyen truncamiento de secuencia, lo que indica que entradas largas pueden verse recortadas.
- Uso comercial: la licencia Apache 2.0 lo permite, sujeta a los términos de la licencia y a la cláusula de ausencia de garantía indicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Suarify/laya-onnx
- Modelo base: convaiinnovations/laya (referenciado en la model card; sin URL directa en la informacion)
- Repositorio laya-web: https://github.com/nvkudva/laya-web
- Repositorio laya-webgpu: https://github.com/ti3x/laya-webgpu
- Archivos de validación citados en el repositorio: onnxruntime/wasm/int8-block-64/evaluate.py, reference.json, validation.json, quantization.json, attempts.json, manifest.json
