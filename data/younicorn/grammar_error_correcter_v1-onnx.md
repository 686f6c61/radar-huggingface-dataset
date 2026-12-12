# Younicorn/grammar_error_correcter_v1-ONNX

## Resumen

`grammar_error_correcter_v1-ONNX` es una conversión a ONNX del modelo `prithivida/grammar_error_correcter_v1`, un modelo de tipo T5 (encoder-decoder) especializado en corrección gramatical y de errores en inglés. Lo publica el usuario Younicorn como un repositorio que agrupa, en un único lugar, todas las precisiones del grafo ONNX (fp16, fp8, int16, int8, mxfp4, q4, q4f16, q8 y q8f16), de modo que cualquier runtime compatible con ONNX Runtime puede cargar directamente la variante adecuada.

El valor diferencial no está en el modelo en sí, sino en el empaquetado: en lugar de un único checkpoint, el repositorio ofrece grafos ONNX con pesos externos (`*.onnx_data`) para cada precisión, lo que permite desplegar la misma tarea de corrección gramatical en GPU, WebGPU, NPU, TensorRT o CPU sin reconvertir el modelo. El tamaño del repositorio es de 5,9 GB, coherente con la suma de todas las variantes publicadas.

La relevancia actual es práctica: facilita llevar un corrector gramatical a entornos de producción heterogéneos (navegador, edge, servidor) con métricas de calidad declaradas por el autor en el conjunto JFLEG (chrF en torno al 90,5-90,7 % en las precisiones medidas). No se dispone de información sobre el pipeline de Hugging Face ni sobre los idiomas soportados más allá del uso en inglés que se deduce de los benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (bloques de 32), q4, q4f16, q8 (int8 dinamico), q8f16 |
| Idiomas soportados | no disponible (los benchmarks se miden en jfleg-en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `prithivida/grammar_error_correcter_v1`, un T5 orientado a la tarea de corrección gramatical (secuencia de entrada con errores, secuencia de salida corregida). La conversión a ONNX conserva la topología encoder-decoder y genera un grafo por componente y precisión con el patrón `onnx/{component}_{precision}.onnx`, acompañado de los ficheros de pesos externos.

El autor no documenta en esta ficha los datos de entrenamiento del modelo original (número de tokens, composición del corpus, si hubo ajuste fino supervisado o preferencias). Tampoco se describe ninguna innovación de decodificación (decodificación especulativa, atención lineal, etc.). La contribución técnica de este repositorio es la exportación mult precisión: los grafos float32 de referencia no se publican, y las variantes que perdían calidad fueron descartadas en lugar de listarse.

## Capacidades

- Corrección gramatical y ortográfica en inglés: recibe una frase con errores y devuelve la versión corregida.
- Reescritura de frases manteniendo el significado (parafraseo ligero orientado a fluidez gramatical).
- Inferencia en múltiples backends: GPU, WebGPU, NPU, TensorRT, CPU y wasm según la precisión elegida.
- Ejecución multiplataforma mediante ONNX Runtime (Python, C++, C#, transformers.js).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Corrección en el navegador: con las variantes `q4f16` o `q8f16` (470-700 MB) y WebGPU, se puede ejecutar la corrección gramatical en cliente sin enviar el texto a un servidor, útil en editores web y extensiones.
- Preprocesado de textos en pipelines de NLP: normalizar reseñas, formularios o tickets antes de tareas posteriores (clasificación, extracción de entidades) reduce ruido ortográfico.
- Despliegue en CPU sin GPU: las variantes `q4`, `q8` y `q4f16` (641, 660 y 470 MB) permiten servir la corrección en contenedores sin acelerador, con la calidad declarada de chrF 90,68 % en JFLEG.
- Inferencia en NPU: las variantes `int16` e `int8` están pensadas para aceleradores neuronales, lo que encaja en dispositivos de borde con ese hardware.
- Aceleración en TensorRT: `fp8` y `mxfp4` están orientadas a GPUs con soporte FP8/FP4 y compiladores, para maximizar throughput en servidor.
- Herramientas de escritura asistida: integración en correctores de ofimática o editores de código de texto que necesiten sugerencias gramaticales locales y de baja latencia.
- Evaluación de calidad de traducción o generación: como paso de limpieza de hipótesis antes de calcular métricas de solapamiento.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (JFLEG-en, chrF) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 1.473 MB | 90,68 % | 64,8 items/s | 10.285 MB |
| fp8 | 387 MB | fidelidad a float32 0,998 | no disponible | no disponible |
| int16 | 597 MB | fidelidad a float32 1,000 | no disponible | no disponible |
| int8 | 597 MB | fidelidad a float32 0,905 | no disponible | no disponible |
| mxfp4 | 417 MB | 90,52 % | no disponible | no disponible |
| q4 | 641 MB | 90,68 % | no disponible | no disponible |
| q4f16 | 470 MB | 90,68 % | 65,4 items/s | 11.064 MB |
| q8 | 660 MB | 90,68 % | no disponible | no disponible |
| q8f16 | 700 MB | 90,68 % | 66,2 items/s | 10.894 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, salvo las precisiones solo para CPU. La «fidelidad a float32» es la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico). No se publican resultados de MMLU, HumanEval ni GSM8K, ya que no aplican a esta tarea.

## Requisitos de hardware

- VRAM medida en RTX 4070 Ti (12 GB): entre 10.285 MB (`fp16`) y 11.064 MB (`q4f16`), es decir, el modelo ocupa prácticamente toda la memoria de una GPU de 12 GB en las variantes medidas.
- GPU recomendadas: RTX 4070 Ti o superior para las variantes GPU medidas; para `fp8` y `mxfp4` se requiere hardware con soporte FP8/FP4 (TensorRT).
- NPU: `int16` e `int8` están destinadas a aceleradores neuronales.
- CPU: `q4`, `q8` y `q4f16` funcionan en CPU; `q8f16` también en wasm.
- Cabe en GPU consumer: sí, en tarjetas de 12 GB o más según las medidas; las variantes CPU no requieren GPU.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebGPU y wasm.
- Throughput medido: 64,8-66,2 items/s en las tres precisiones con datos de velocidad (`fp16`, `q4f16`, `q8f16`). No hay latencias publicadas para el resto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grammar_error_correcter_v1-ONNX | T5 + ONNX mult precisión | no disponible | chrF 90,68 % en JFLEG (fp16, q4, q4f16, q8, q8f16) | MIT | Hugging Face, ONNX Runtime |
| prithivida/grammar_error_correcter_v1 | T5 (formato transformers) | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| Alternativas de corrección gramatical (GECToR, T5-base ajustados) | varias | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- El modelo está orientado a inglés; no se documentan otros idiomas.
- No se han publicado detalles sobre sesgos del modelo base ni sobre su comportamiento en dominios especializados.
- Riesgo de alucinación: como modelo generativo seq2seq, puede reescribir frases más allá de la corrección gramatical y alterar el significado original.
- La fidelidad a float32 de `int8` es 0,905, inferior a la de `int16` (1,000) y `fp8` (0,998); conviene validar la calidad en el dominio propio antes de usar `int8` en producción.
- El repositorio no incluye los grafos float32 de referencia, por lo que no es posible reproducir la comparación de fidelidad desde este repositorio.
- No se publican velocidades ni VRAM para `fp8`, `int16` y `mxfp4`, lo que dificulta la planificación de capacidad en esos backends.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/grammar_error_correcter_v1-ONNX
- Modelo base: https://huggingface.co/prithivida/grammar_error_correcter_v1
- ONNX Runtime: https://onnxruntime.ai/
- Dataset JFLEG (referencia de la métrica): https://huggingface.co/datasets/jfleg
