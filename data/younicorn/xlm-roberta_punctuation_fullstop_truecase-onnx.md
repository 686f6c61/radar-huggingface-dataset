# Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX

## Resumen

`xlm-roberta_punctuation_fullstop_truecase-ONNX` es la exportación a formato ONNX del modelo `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, una variante de XLM-RoBERTa orientada a tres tareas concretas de procesamiento de texto: restauración de puntuación, detección de límites de oración y truecasing (recuperar mayúsculas y minúsculas correctas a partir de texto sin distinguirlas). Lo publica el usuario Younicorn, no el autor original del modelo base, y su aportación principal es ofrecer todos los grafos ONNX en un único repositorio con múltiples precisiones (fp16, q8f16, int16, q8, q4f16 y mxfp4) listas para cargar en cualquier runtime compatible con ONNX.

El modelo resuelve un problema clásico de los pipelines de ASR y de transcripción: el texto que sale de un reconocedor de voz no tiene puntuación ni mayúsculas, lo que dificulta la lectura y el procesamiento posterior. XLM-RoBERTa cubre 48 idiomas, lo que lo hace útil en entornos multilingües. Al estar cuantizado y exportado a ONNX, puede ejecutarse en CPU, GPU, WebGPU y WASM, incluyendo navegador, lo que reduce la barrera de despliegue.

La relevancia actual reside en la combinación de cobertura multilingüe amplia, licencia Apache 2.0 permisiva y un abanico de precisiones con métricas de fidelidad y rendimiento publicadas por el autor, lo que facilita elegir el equilibrio entre tamaño, velocidad y calidad según el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, int16 (A16W8), q8 (int8 dinamico), q4f16, mxfp4 |
| Idiomas soportados | 48: af, am, ar, bg, bn, de, el, en, es, et, fa, fi, fr, gu, hi, hr, hu, id, is, it, ja, kk, kn, ko, ky, lt, lv, mk, ml, mr, nl, or, pa, pl, ps, pt, ro, ru, rw, so, sr, sw, ta, te, tr, uk, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es una variante de XLM-RoBERTa, un transformer encoder multilingüe preentrenado con enmascaramiento de tokens sobre corpus en 100 idiomas y afinado posteriormente para las tareas de puntuación, detección de fin de oración y truecasing. La model card del repositorio ONNX no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La aportación técnica de esta ficha es la exportación a ONNX con múltiples precisiones. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen el resto y que no se publican. Las variantes que perdían calidad o no aportaban nada fueron eliminadas. Para `mxfp4` (pesos de 4 bits en bloques de 32 con una escala compartida, OCP Microscaling), el autor advierte que ONNX Runtime 1.29 no dispone de kernel para computar 4 bits en la máquina de pruebas, por lo que la calidad se midió decodificando los mismos pesos a float16 y no se reportan velocidad ni memoria; está pensado para GPUs que computan FP4.

## Capacidades

- Restauración de puntuación en texto sin signos (comas, puntos, signos de interrogación y exclamación, etc.).
- Detección de límites de oración (sentence boundary detection).
- Truecasing: recuperar mayúsculas y minúsculas correctas a partir de texto en minúsculas o sin distinción de caja.
- Cobertura multilingüe en 48 idiomas, incluyendo español, inglés, francés, alemán, árabe, chino, hindi, ruso, portugués, entre otros.
- Ejecución en múltiples backends ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Postprocesado de transcripciones ASR: el modelo recibe el texto en minúsculas y sin puntuación que produce un reconocedor de voz y devuelve el texto con puntuación, mayúsculas y límites de oración, mejorando la legibilidad y la segmentación para subtítulos o actas.
- Segmentación de documentos para pipelines de NLP: detectar límites de oración permite dividir textos largos antes de pasarlos a modelos de resumen, traducción o extracción de información, evitando cortes en mitad de una frase.
- Normalización de texto en buscadores y motores de indexación: aplicar truecasing antes de indexar mejora la coincidencia de consultas y la presentación de resultados en interfaces de búsqueda.
- Procesamiento en el navegador con WebGPU o WASM: al ser ONNX, puede cargarse en una aplicación web con onnxruntime-web (versión 1.30 o superior para WebGPU) para puntuar y truecasear texto localmente sin enviar datos a un servidor, útil en editores o herramientas de accesibilidad.
- Limpieza de corpus multilingües: en la preparación de datasets para entrenamiento, el modelo restaura puntuación y mayúsculas en textos que las han perdido por procesos de normalización previos, en cualquiera de los 48 idiomas soportados.
- Despliegue en dispositivos con recursos limitados: la variante `q8` (279 MB, 341 MB de memoria en carga ligera) permite ejecutar el modelo en CPU y WASM en entornos donde no hay GPU, con una pérdida de calidad moderada (punct_f1 82,82 % en fleurs-en frente a 83,26 % de fp16).
- Servicio de alto rendimiento en GPU: las variantes `fp16`, `q8f16` y `q4f16` alcanzan entre 1766 y 1877 textos por segundo en una RTX 4070 Ti, adecuadas para procesar grandes volúmenes de transcripciones en lote.

## Benchmarks y rendimiento

El autor publica métricas de calidad (punct_f1 en fleurs-en y fleurs-fr) y de rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se define como la similitud coseno de las salidas respecto al grafo float32 en entradas reales (1 = idéntico). La memoria es la que ocupa el proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más.

| Precision | Tamano | Ejecuta en | Calidad (punct_f1 fleurs-en) | Calidad (punct_f1 fleurs-fr) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 556 MB | GPU, CPU, WebGPU, WASM | 83,26 % | 88,87 % | 1877,8 textos/s (GPU) | 837 MB |
| q8f16 | 476 MB | GPU, CPU, WebGPU, WASM | 83,33 % | 88,72 % | 1766,0 textos/s (GPU) | 731 MB |
| int16 | 857 MB | NPU, CPU, WebNN, WASM | 83,62 % | 88,83 % | no disponible | no disponible |
| q8 | 279 MB | CPU, WASM | 82,82 % | 87,77 % | 44,2 textos/s | 341 MB |
| q4f16 | 434 MB | GPU, CPU, WebGPU, WASM | 84,01 % | 86,34 % | 1772,8 textos/s (GPU) | 649 MB |
| mxfp4 | 431 MB | TensorRT, CPU | 82,83 % | 88,29 % | no disponible | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 341 MB (q8 en carga ligera) y 837 MB (fp16 en carga ligera) según la precisión; el tamaño del archivo de pesos oscila entre 279 MB (q8) y 857 MB (int16).
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; cualquier GPU con soporte CUDA puede ejecutar las variantes `fp16`, `q8f16` y `q4f16`. `mxfp4` está pensado para GPUs que computan FP4 (TensorRT).
- Cabe en GPU de consumo: sí, con amplio margen; incluso la variante más grande (int16, 857 MB) ocupa menos de 1 GB en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, WebNN), TensorRT para `mxfp4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 1877,8 textos/s en GPU para `fp16`, 1766,0 textos/s para `q8f16`, 1772,8 textos/s para `q4f16` y 44,2 textos/s en CPU para `q8`.
- Nota sobre navegador: WebGPU requiere onnxruntime-web 1.30 o superior con `executionProviders: ["webgpu"]`; la importación simple `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` dan salidas incorrectas. WASM funciona con cualquiera de las dos importaciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita a señalar el modelo base del que deriva esta exportación.

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX | no disponible | no disponible | punct_f1 83,26 % (fleurs-en, fp16) | apache-2.0 | ONNX, 6 precisiones |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | no disponible | no disponible | no disponible | apache-2.0 | modelo base original |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de XLM-RoBERTa, hereda las limitaciones del preentrenamiento multilingüe del modelo base.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero el modelo puede insertar puntuación o mayúsculas incorrectas en textos ambiguos o con dominios alejados de los datos de entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; la cobertura es de 48 idiomas, por lo que idiomas fuera de esa lista no están soportados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; se mantiene la licencia del modelo base.
- Caveats para producción: la variante `mxfp4` no tiene kernel de cómputo en ONNX Runtime 1.29 en la máquina de pruebas, por lo que su velocidad y memoria no están medidas y solo es adecuada en GPUs con soporte FP4. En navegador, WebGPU exige onnxruntime-web 1.30 o superior; con la importación antigua, `q8f16` no carga y algunos grafos `fp16` producen salidas incorrectas. Las métricas de memoria corresponden a carga ligera; batches mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Los grafos float32 de referencia no se publican.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
