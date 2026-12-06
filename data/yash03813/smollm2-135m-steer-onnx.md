# Yash03813/SmolLM2-135M-Steer-ONNX

## Resumen

SmolLM2-135M-Steer-ONNX es una exportación a formato ONNX del modelo base SmolLM2-135M de HuggingFaceTB, modificada por el usuario Yash03813 para aceptar una máscara de atención aditiva en 4D de tipo float32. El propósito de esta modificación es habilitar el steering de atención (attention steering) directamente en el navegador mediante onnxruntime-web, una técnica que permite sesgar la generación del modelo sumando un valor escalar a los logits pre-softmax de atención sobre determinados tokens clave.

El modelo resuelve un problema concreto: las exportaciones ONNX estándar de modelos causales esperan una máscara de atención 2D int64 con valores binarios 0/1, lo que impide aplicar sesgos continuos en tiempo de inferencia. Esta versión redefine el contrato de entrada para aceptar una matriz de sesgo aditiva, además de exponer los tensores de caché KV de las 30 capas como entradas y salidas planas, lo que facilita la decodificación incremental en entornos web.

Con 135 millones de parámetros, arquitectura transformer con GQA (3 cabezas KV, dimensión de cabeza 64, vocabulario de 49.152 tokens) y licencia Apache 2.0, el modelo está pensado para demos interactivas en dispositivo y exploración investigadora del steering pre-softmax, no para cargas de producción de alta exigencia. El repositorio ocupa 0,9 GB e incluye dos variantes: INT8 dinámica (~250 MB) y FP32 (~653 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (30 capas, 3 cabezas KV, head dim 64) |
| Parametros totales | 135 millones (modelo base SmolLM2-135M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 dinamica (MatMul) y FP32 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp32.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo SmolLM2-135M: un transformer causal con 30 capas, atención con grouped-query attention (3 cabezas KV, dimensión de cabeza 64) y un vocabulario de 49.152 tokens. La modificación introducida por esta exportación no altera los pesos del modelo base, sino el grafo ONNX: la entrada `attention_mask` pasa de ser una máscara binaria 2D int64 a una matriz float32 de forma `[1, 1, q_len, kv_len]` que se suma directamente a los logits de atención antes de la softmax. Los valores permitidos son 0.0 (comportamiento normal), +w (sesgo de steering, con w en el rango [0, 5]) y -1e9 (enmascaramiento causal).

Además, los tensores de caché KV de las 30 capas se exponen como entradas y salidas independientes (`past_key_{0..29}`, `past_value_{0..29}`, `present_key_{0..29}`, `present_value_{0..29}`), con forma `[1, 3, past_len, 64]` en float32. La salida `logits` tiene forma `[1, 1, 49152]`, es decir, solo los logits del último token (`logits_to_keep=1`), lo que reduce el coste de cómputo en decodificación. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si hubo fases de RLHF/DPO; estos datos corresponden al modelo base SmolLM2-135M y no se detallan en la model card de esta exportación.

## Capacidades

- Generación de texto autoregresiva con decodificación incremental mediante caché KV explícita.
- Steering de atención en tiempo de inferencia: permite sesgar la probabilidad de tokens concretos sumando un escalar w a los logits pre-softmax de atención.
- Ejecución en navegador mediante onnxruntime-web (WASM) con la variante INT8.
- Ejecución en escritorio y servidor con onnxruntime (CPUExecutionProvider) con la variante FP32 o INT8.
- Control fino del enmascaramiento causal mediante la matriz aditiva 4D.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.
- Las capacidades lingüísticas heredadas del modelo base no se detallan en la model card.

## Casos de uso

- Demos interactivas en navegador: la variante INT8 (~250 MB) está pensada para ejecutarse con onnxruntime-web en WASM, lo que permite desplegar una demo de generación de texto sin backend ni GPU, directamente en la pestaña del navegador.
- Investigación sobre attention steering: el contrato de entrada 4D permite experimentar con sesgos pre-softmax sobre tokens concretos y medir su efecto en la generación, algo imposible con exportaciones ONNX estándar de máscara binaria.
- Prototipado de control de estilo o contenido: aplicando un sesgo positivo a tokens asociados a un estilo o tema, se puede explorar la modificación del comportamiento generativo sin reentrenar el modelo.
- Educación y divulgación: el tamaño reducido (135M) y la disponibilidad de pesos ONNX permiten ilustrar el funcionamiento interno de la atención y del caché KV en talleres o cursos.
- Pruebas de integración en pipelines ONNX: sirve como banco de pruebas para validar herramientas de despliegue ONNX (onnxruntime, conversores, perfiles de rendimiento) con un modelo pequeño y de licencia permisiva.
- Evaluación comparativa de cuantización: al ofrecer INT8 dinámica y FP32 del mismo grafo, permite medir la degradación de calidad y la ganancia de velocidad entre ambas variantes en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante INT8 ocupa ~250 MB en disco y la FP32 ~653 MB; en memoria, el modelo INT8 requiere del orden de varios cientos de MB y la FP32 en torno a 0,7 GB, sin contar el caché KV (que crece con la longitud de contexto).
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre es suficiente, incluidas GTX 1650, RTX 3050 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider) en escritorio/servidor y onnxruntime-web (WASM) en navegador, que son los entornos para los que se diseñó la exportación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| SmolLM2-135M-Steer-ONNX | 135M | no disponible | ONNX (INT8/FP32) | Apache 2.0 | Steering de atención en navegador |
| SmolLM2-135M (base) | 135M | no disponible | safetensors | Apache 2.0 | Generación de texto estándar |
| Exportaciones ONNX comunitarias de SmolLM2 | 135M | no disponible | ONNX | Apache 2.0 | Máscara de atención binaria 2D, sin steering |

La diferencia principal frente a las exportaciones ONNX convencionales es el contrato de entrada 4D float32 y la exposición explícita del caché KV por capa, que habilitan el steering pre-softmax y la decodificación incremental en web. Frente al modelo base, los pesos son los mismos, pero el grafo está adaptado para inferencia ONNX con sesgos aditivos.

## Limitaciones y advertencias

- Hereda las capacidades y limitaciones del modelo base SmolLM2-135M, incluido su tamaño reducido y su calidad de generación limitada en comparación con modelos mayores.
- Sesgos conocidos: no se documentan en la model card; al ser una exportación del modelo base, cabe esperar los sesgos presentes en los datos de entrenamiento originales, no detallados.
- Riesgo de alucinación: presente, como en cualquier modelo generativo de este tamaño; no se han publicado evaluaciones específicas.
- Fuerzas de sesgo superiores a ~3,5-5,0 degradan típicamente la fluidez de la generación, según advierte el autor.
- No hay información sobre idiomas soportados ni sobre el comportamiento multilingüe.
- La longitud de contexto no se especifica en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El modelo está pensado para demos interactivas en dispositivo e investigación; no se recomienda para cargas de producción de alta exigencia sin una evaluación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación.

## Enlaces

- Hugging Face: https://huggingface.co/Yash03813/SmolLM2-135M-Steer-ONNX
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
