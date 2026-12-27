# Younicorn/PII-Tracer-ONNX

## Resumen
PII-Tracer-ONNX es la conversion a ONNX del modelo perplexity-ai/PII-Tracer, una herramienta de token-classification orientada a la deteccion y enmascarado de datos personales identificables (PII). Lo publica el usuario Younicorn y su proposito es ofrecer el modelo base en multiples precisiones cuantizadas (fp16, q8f16, int16, int8, q8 y dos variantes dinamicas q4 personalizadas) dentro de un unico repositorio de 10,8 GB.

El modelo base deriva de la familia Qwen3, procesa texto en ingles y multilingue y se orienta a privacidad: su salida son etiquetas de token para localizar entidades sensibles antes de enmascararlas. La relevancia practica es que permite ejecutar la deteccion de PII tanto en servidor (GPU con CUDA, CPU, TensorRT) como en cliente (WebGPU y WASM en navegador), algo clave para cumplir normativa de proteccion de datos sin enviar contenido sensible a terceros. La licencia MIT del modelo base se mantiene en esta conversion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (token-classification), derivada de Qwen3 segun las etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (8 bits pesos, compute fp16), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4xf16 (5,3 bits medios), yd-q4mf16 (4,85 bits medios) |
| Idiomas soportados | Ingles y multilingue (segun la etiqueta language del repositorio; no se enumeran idiomas concretos) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), archivos `onnx/{componente}_{precision}.onnx` |

## Arquitectura y entrenamiento
La arquitectura de red subyacente corresponde al modelo base perplexity-ai/PII-Tracer, un transformer de token-classification etiquetado con el tag qwen3. La publicacion no detalla el numero de capas, dimension de embeddings ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion principal de esta conversion es el empaquetado multi-precision en ONNX: cada componente se ofrece en varios niveles de cuantizacion para distintos backends. Las variantes `yd-q4xf16` y `yd-q4mf16` son cuantizaciones dinamicas propias ("Youni Dynamic") que promedian 5,3 y 4,85 bits respectivamente manteniendo compute en fp16. Segun el autor, las variantes que perdian calidad o no aportaban ventaja fueron eliminadas, y los grafos fp32 de referencia no se publican. Se documentan valores de fidelidad (similitud coseno frente a fp32) de 1,000 para fp16, q8f16 e int16; 0,955 para yd-q4xf16; 0,944 para q8; 0,913 para yd-q4mf16 y 0,910 para int8.

## Capacidades
- Token-classification para deteccion de PII: identifica y clasifica por token entidades sensibles para su enmascarado.
- Pipeline de enmascarado de datos personales (pii_masking) como uso principal.
- Ejecucion multibackend: GPU CUDA, CPU, NPU, TensorRT, WebNN, WebGPU y WASM.
- Inferencia en navegador mediante onnxruntime-web 1.30 o superior (import `onnxruntime-web/webgpu`).
- Integracion directa via ONNX Runtime desde Python, C++, C# y transformers.js.
- Soporte linguistico en ingles y multilingue segun las etiquetas del repositorio.
- Se desconoce si el modelo base soporta tool calling, modo razonamiento o vision; no hay datos al respecto.

## Casos de uso
- Saneado previo de logs y telemetria: el modelo etiqueta entidades PII en cada linea o bloque antes de almacenarse, y las variantes int8/q8 permiten ejecutarlo en CPU de bajo coste con fidelidad superior a 0,9.
- Enmascarado en formularios web sin servidor: cargando fp16, q8f16 o yd-q4xf16 con WebGPU o WASM, la deteccion se hace en el cliente y los datos sensibles no salen del navegador.
- Redaccion de documentos para conjuntos de datos de investigacion: se procesan corpus en multilingue y se sustituyen nombres, direcciones o identificadores antes de compartirlos.
- Cumplimiento RGPD en pipelines ETL: integrando el modelo en el preprocesado de ingesta para anonimizar registros antes de persistirlos o exportarlos.
- Despliegue en dispositivos sin GPU: las variantes int16, int8 y q8 estan pensadas para NPU/CPU y WASM, con 474 MB de memoria para int8 y 459 MB para q8.
- Servicio de inferencia con alto throughput en GPU: con fp16 o q8f16 en CUDA y lotes ajustados, el autor mide hasta 43,3 runs/s (fp16) y 39,1 runs/s (q8f16) en una RTX 4070 Ti.
- Preprocesado de conversaciones para analitica: se aplica sobre transcripciones en ingles y otros idiomas para limpiar el texto antes de enviarlo a modelos aguas abajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta metricas internas de fidelidad y velocidad en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Backends | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.546 MB | GPU, CPU, WebGPU, WASM | 1,000 | 43,3 runs/s (GPU) | 1.523 MB |
| q8f16 | 792 MB | GPU, CPU, WebGPU, WASM | 1,000 | 39,1 runs/s (GPU) | 1.069 MB |
| int16 | 1.067 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| int8 | 1.067 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,910 | 5,2 runs/s (CPU) | 474 MB |
| q8 | 598 MB | CPU, WASM | 0,944 | 2,9 runs/s | 459 MB |
| yd-q4xf16 | 523 MB | GPU, CPU, WebGPU, WASM | 0,955 | 37,8 runs/s (GPU) | 745 MB |
| yd-q4mf16 | 488 MB | GPU, CPU, WebGPU, WASM | 0,913 | 38,4 runs/s (GPU) | 709 MB |

Nota: un "run" es una llamada a todos los componentes sobre entradas grabadas.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,5 GB para fp16, 1,07 GB para q8f16 e int16, 0,75 GB para yd-q4xf16 y 0,71 GB para yd-q4mf16 (medido como memoria de proceso con carga ligera).
- Memoria en CPU: 474 MB para int8, 459 MB para q8 y valores similares al tamano de fichero en el resto.
- Cabe en GPU de consumo: el autor lo midio en una NVIDIA RTX 4070 Ti de 12 GB; por el uso de memoria, cabria tambien en GPUs de 4-6 GB en las variantes fp16/q8f16.
- GPU recomendadas: RTX 4070 Ti (medida por el autor) o superiores; en servidor A100/H100 no hay mediciones publicadas.
- CPU: probado con un Intel i7-8700K; int8 a 5,2 runs/s y q8 a 2,9 runs/s.
- Despliegue: ONNX Runtime (Python, C++, C#, TensorRT, WebNN), onnxruntime-web (WebGPU y WASM, version 1.30 o posterior para WebGPU) y transformers.js.
- Latencia y throughput: valores recogidos en la tabla anterior; en GPU con fp16 o q8f16 se situa en torno a 39-43 runs/s.

## Comparativa con modelos similares
No se dispone de datos comparativos de otros modelos de deteccion de PII dentro de la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Distribucion | Notas |
|---|---|---|---|---|---|
| PII-Tracer-ONNX | no disponible | no disponible | MIT | ONNX multi-precision | Conversion a ONNX de perplexity-ai/PII-Tracer |
| perplexity-ai/PII-Tracer | no disponible | no disponible | MIT | Pesos originales | Modelo base de esta conversion |
| presidio (Microsoft) | no disponible | no disponible | MIT | Reglas y modelos | Reglas y modelos | Alternativa no disponible en el material |

## Limitaciones y advertencias
- El modelo base no aparece descrito en detalle en el repositorio; no se conocen sesgos, composicion del entrenamiento ni rendimiento real en PII por tipo de entidad.
- Fidelidad inferior a fp16 en las variantes int8, q8, yd-q4xf16 y yd-q4mf16 (entre 0,910 y 0,955), con riesgo de perdida de deteccion de entidades poco frecuentes.
- Los grafos fp32 de referencia no se publican, por lo que no se puede validar la fidelidad contra la implementacion original.
- En navegador, la importacion estandar `onnxruntime-web` no carga bien las capas de 8 bits ni algunos grafos fp16; hay que usar `onnxruntime-web/webgpu` 1.30 o superior y obtener salidas correctas en fp16.
- No se documenta explicitamente el tipo de entidades PII reconocidas, la ventana de contexto ni el regimen de entrenamiento, lo que limita la evaluacion de riesgos de produccion.
- Solo se indica ingles y multilingue de forma generica; la precision en idiomas concretos no esta verificada.
- Licencia MIT: permite uso comercial y redistribucion, pero deben conservarse avisos de copyright y la limitacion de responsabilidad.
- Riesgo de alucinacion o falsos positivos no cuantificado en la informacion disponible.

## Enlaces
- Repositorio ONNX: https://huggingface.co/Younicorn/PII-Tracer-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/PII-Tracer
- ONNX Runtime Web (documentacion oficial): https://onnxruntime.ai/docs/tutorials/web/
- Documentacion de ONNX Runtime: https://onnxruntime.ai/docs/
