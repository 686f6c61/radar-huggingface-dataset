# Younicorn/bart-large-xsum-ONNX

## Resumen

Younicorn/bart-large-xsum-ONNX es una conversión a formato ONNX del modelo facebook/bart-large-xsum, un transformer encoder-decoder de tipo BART especializado en resumen abstractivo de documentos. El autor, Younicorn, publica en un único repositorio los grafos ONNX del modelo base en varias precisiones (fp16, fp8, int16, q4f16 y q8f16), con los pesos externos almacenados junto a cada grafo. El modelo base original fue desarrollado por Facebook AI (Meta AI) y está afinado sobre el dataset XSum para generar resúmenes de una sola frase a partir de artículos de la BBC.

La relevancia de esta ficha no está en el modelo lingüístico en sí, sino en el empaquetado: permite ejecutar un BART-large de resumen en entornos muy diversos (Python, C++, C#, transformers.js, WebGPU, wasm, NPU) sin depender de PyTorch, con opciones de cuantización que reducen el peso desde 1.885 MB en fp16 hasta 724 MB en fp8. El repositorio ocupa 6,0 GB en total porque agrupa todas las precisiones.

Se trata de un modelo de 406 millones de parámetros (BART-large), con una ventana de contexto de 1024 tokens, licencia MIT y orientación clara a tareas de summarization. No incorpora capacidades de tool calling, agentes ni visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART, variante large) |
| Parametros totales | 406 millones (BART-large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (posición máxima de BART) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | ingles (modelo base afinado en XSum, corpus en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 6,0 GB |
| Tamano por precision | fp16 1.885 MB, fp8 724 MB, int16 1.166 MB, q4f16 893 MB, q8f16 1.310 MB |
| Libreria | onnx |
| Modelo base | facebook/bart-large-xsum |

## Arquitectura y entrenamiento

El modelo subyacente es BART-large, un transformer encoder-decoder con 12 capas en el encoder y 12 en el decoder, activación GeLU, normalización tipo LayerNorm y atención completa bidireccional en el encoder y causal en el decoder. BART se preentrena con una tarea de denoising (corrupción de texto y reconstrucción) y posteriormente se afina para resumen. La variante xsum está afinada específicamente sobre el dataset XSum, compuesto por artículos de la BBC y resúmenes de una sola frase, lo que la orienta a resúmenes altamente abstractivos y concisos.

Sobre el entrenamiento original no se aportan en la información disponible detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF o DPO. La innovación técnica de esta publicación no está en el entrenamiento, sino en la exportación: el autor genera grafos ONNX por componente y precisión (`onnx/{component}_{precision}.onnx`), con pesos externos, y descarta las variantes que perdían calidad. Los grafos float32 sirven de referencia pero no se publican.

## Capacidades

- Generación de resumen abstractivo de documentos en inglés (tarea principal, afinada en XSum).
- Generación de texto condicionada por entrada (encoder-decoder).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm y NPU.
- Cuantización selectiva: fp16 y q8f16 con calidad prácticamente idéntica al float32 (rougeL 23,41 % y 23,40 % respectivamente en cnn-dailymail).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.
- Capacidades multilingües: limitadas al inglés por el corpus de afinamiento.

## Casos de uso

- Resumen automático de noticias: el modelo genera resúmenes de una frase a partir de artículos, su tarea nativa; adecuado para agregadores y boletines en inglés.
- Resumen de actas o documentos corporativos en inglés: con contexto de 1024 tokens, procesa documentos cortos y devuelve síntesis concisas; útil en pipelines de gestión documental.
- Despliegue en navegador con transformers.js: la variante q4f16 (893 MB) o q8f16 permite ejecutar resumen en cliente vía WebGPU/wasm sin backend.
- Inferencia en NPU: la variante int16 (A16W8) está pensada para aceleradores neuronales, útil en dispositivos de borde con restricciones de consumo.
- Servicio de resumen de bajo coste en GPU consumer: fp16 ocupa 1.777 MB de VRAM y corre a 3,4 items/s en una RTX 4070 Ti, viable en estaciones de trabajo modestas.
- Integración en aplicaciones C++/C#: al ser ONNX puro, se enlaza en aplicaciones de escritorio o servicios nativos sin dependencia de PyTorch.
- Preprocesado de corpus: resumir grandes volúmenes de texto en inglés antes de indexación o análisis posterior.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Calidad | Velocidad | VRAM |
|---|---|---|---|
| fp16 | rougeL 23,41 % (cnn-dailymail) | 3,4 items/s | 1.777 MB |
| fp8 | fidelidad a float32 0,993 | no disponible | no disponible |
| int16 | fidelidad a float32 0,998 | no disponible | no disponible |
| q4f16 | rougeL 22,50 % (cnn-dailymail) | 3,3 items/s | 1.312 MB |
| q8f16 | rougeL 23,40 % (cnn-dailymail) | 3,5 items/s | 1.385 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: 1.777 MB en fp16, 1.385 MB en q8f16, 1.312 MB en q4f16 (medidos en RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM para fp16; RTX 4070 Ti validada por el autor. Para WebGPU, GPU integradas o dedicadas con soporte de navegador.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, NPU con la variante int16, TensorRT para fp8.
- Latencia y throughput: 3,3–3,5 items/s en RTX 4070 Ti según precisión; no se aportan cifras para CPU, NPU ni WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/bart-large-xsum-ONNX | 406 M | 1024 | Resumen (XSum) | MIT | ONNX |
| facebook/bart-large-xsum | 406 M | 1024 | Resumen (XSum) | MIT | safetensors/PyTorch |
| facebook/bart-large-cnn | 406 M | 1024 | Resumen (CNN/DailyMail) | MIT | safetensors/PyTorch |
| google/pegasus-xsum | ~568 M | 512 | Resumen (XSum) | Apache 2.0 | safetensors/PyTorch |

La ventaja de esta publicación frente a los originales en PyTorch es la portabilidad ONNX y las cuantizaciones listas para usar; en calidad, el rendimiento es el del modelo base BART-large-xsum.

## Limitaciones y advertencias

- Solo inglés: el afinamiento en XSum y el corpus del modelo base limitan su uso a texto en inglés.
- Contexto de 1024 tokens: no admite documentos largos sin truncado o segmentación.
- Riesgo de alucinación: como todo modelo generativo abstractivo, puede introducir hechos no presentes en el texto fuente.
- Sesgos: hereda los sesgos del corpus de preentrenamiento y de XSum (noticias de la BBC), con posible sobrerrepresentación de ciertos temas y perspectivas.
- Uso comercial: permitido por licencia MIT, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- Calidad en q4f16: la rougeL cae a 22,50 % frente a 23,41 % en fp16; para producción sensible a calidad, preferir fp16 o q8f16.
- Sin datos de rendimiento para fp8, int16 ni CPU: las cifras de velocidad solo están validadas en GPU con las precisiones medidas.
- Repositorio de 6,0 GB: descargar solo los ficheros de la precisión necesaria para evitar transferencias innecesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/bart-large-xsum-ONNX
- Modelo base: https://huggingface.co/facebook/bart-large-xsum
- Paper de BART: https://arxiv.org/abs/1910.13461
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
