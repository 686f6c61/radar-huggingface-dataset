# Younicorn/punctuation_fullstop_truecase_romance-ONNX

## Resumen

`punctuation_fullstop_truecase_romance-ONNX` es la conversion a formato ONNX del modelo `punctuation_fullstop_truecase_romance` de 1-800-BAD-CODE, una pieza de la libreria PCS (Punctuation, Capitalization and Segmentation) orientada a token-classification para restauracion de mayusculas, puntuacion y puntos finales en lenguas romances. El modelo esta disenado para reconstruir texto sin formato procedente de ASR (reconocimiento automatico del habla) u OCR y devolver una version con puntuacion y capitalizacion correctas.

El repositorio lo publica el usuario Younicorn y ofrece el mismo grafo en seis precisiones distintas (fp32, fp16, fp8, int16, q8 y mxfp4), con pesos externos (`*.onnx_data`) y soporte para cualquier runtime compatible con ONNX, incluidos entornos web con WebGPU y WASM via onnxruntime-web 1.30 o superior. El modelo base cubre espanol, catalan, frances, portugues, italiano y rumano, y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque permite desplegar restauracion de puntuacion y truecasing en produccion, incluso en el navegador, con un coste de memoria tan bajo como 89 MB en `q8` o 291 MB en `fp16`, y con una fidelidad medida respecto al grafo fp32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de token-classification; arquitectura base no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico W8A8), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | es, ca, fr, pt, it, ro |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas con tamano, calidad y velocidad segun la model card:

| precision | tamano | ejecuta en | calidad (punct_f1, fleurs-fr, %) | velocidad | memoria |
|---|---|---|---|---|---|
| fp32 | 144 MB | GPU, CPU, WebGPU, WASM | 81.18 | 2396.8 texts/s (GPU) | 371 MB |
| fp16 | 72 MB | GPU, CPU, WebGPU, WASM | 81.18 | 3112.7 texts/s (GPU) | 291 MB |
| fp8 | 36 MB | TensorRT, CUDA | 81.49 | 3350.4 texts/s | 232 MB |
| int16 | 87 MB | NPU, CPU, WebNN, WASM | 81.20 | no disponible | no disponible |
| q8 | 36 MB | CPU, WASM | 81.65 | 128.9 texts/s | 89 MB |
| mxfp4 | 44 MB | TensorRT, CPU | 83.34 | no disponible | no disponible |

## Arquitectura y entrenamiento

La model card del repositorio ONNX no detalla la arquitectura del modelo base ni su proceso de entrenamiento; indica unicamente que es un modelo de token-classification derivado de `1-800-BAD-CODE/punctuation_fullstop_truecase_romance`, con tareas de punctuacion, puntos finales y capitalizacion. No se documentan numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La contribucion de este repositorio es la exportacion a ONNX en multiples precisiones, convalidacion de fidelidad frente al grafo fp32. Segun la model card, la fidelidad se mide como similitud coseno entre las salidas de cada grafo y las del fp32 sobre entradas reales, y las variantes que perdian calidad o no aportaban nada fueron eliminadas. El grafo fp32 se publica tambien como referencia. Para `mxfp4`, la calidad se midio decodificando los pesos MXFP4 a float16 porque ONNX Runtime 1.29 carece de kernel para FP4 en la maquina de pruebas.

## Capacidades

- Restauracion de puntuacion en texto sin formato, incluyendo puntos finales.
- Truecasing: capitalizacion correcta de oraciones y nombres propios.
- Token classification sobre seis lenguas romances (es, ca, fr, pt, it, ro).
- Ejecucion en GPU, CPU, WebGPU y WASM mediante ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web).
- Soporte de multiples precisiones para balancear calidad, latencia y memoria.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Post-procesado de transcripciones ASR: el modelo anade puntuacion y mayusculas al texto bruto de un motor de voz, mejorando la legibilidad de subtitulos y actas sin depender de un LLM.
- Correccion de texto procedente de OCR: reconstruye puntos y capitalizacion en documentos escaneados antes de indexarlos en un buscador o un RAG.
- Normalizacion de texto en preprocesado para NLP: genera entradas limpias para resumen automático, traduccion o clasificacion, en cualquiera de los seis idiomas cubiertos.
- Despliegue en navegador: con onnxruntime-web 1.30 o superior y el proveedor WebGPU, se puede integrar en editores de texto o formularios web para corregir puntuacion en tiempo real en cliente.
- Pipelines ligeros en CPU: con la precision `q8` (36 MB y 89 MB de memoria), puede ejecutarse en servidores sin GPU con 128.9 textos/s, adecuado para tareas de alto volumen como normalizacion batch.
- Sistemas embarcados o NPU: la variante `int16` esta pensada para NPU, CPU, WebNN y WASM, util en dispositivos sin acceso a CUDA.
- Segmentacion de texto para traduccion automatica: insertar puntos finales permite dividir correctamente oraciones antes de alimentar un traductor neuronal.

## Benchmarks y rendimiento

La unica metrica de calidad publicada es la puntuacion `punct_f1` sobre el conjunto `fleurs-fr`, comparando cada precision con el grafo de referencia fp32. No se han publicado resultados de benchmarks estandar como MMLU o HumanEval (no aplican a esta tarea) ni comparativas frente a modelos externos.

| precision | punct_f1 (fleurs-fr, %) | fidelidad al fp32 |
|---|---|---|
| fp32 | 81.18 | referencia |
| fp16 | 81.18 | no disponible numericamente |
| fp8 | 81.49 | no disponible numericamente |
| int16 | 81.20 | no disponible numericamente |
| q8 | 81.65 | no disponible numericamente |
| mxfp4 | 83.34 | medida con pesos decodificados a fp16 |

## Requisitos de hardware

- Memoria por proceso (carga ligera): 371 MB en fp32, 291 MB en fp16, 232 MB en fp8 y 89 MB en q8. mxfp4 e int16 no reportan memoria.
- GPU recomendadas: la medicion se realizo en una NVIDIA RTX 4070 Ti de 12 GB; fp8 requiere TensorRT o CUDA y mxfp4 esta pensado para GPUs que calculen FP4 en hardware.
- Cabe sobradamente en cualquier GPU de consumo, incluso integradas, y funciona en CPU sin GPU segun la tabla de precisiones.
- Opciones de despliegue: cualquier runtime ONNX (Python, C++, C#, transformers.js), onnxruntime-web 1.30 o superior para WebGPU/WASM (importar `onnxruntime-web/webgpu`), TensorRT para fp8/mxfp4, WebNN para int16.
- Throughput medido: 2396.8 texts/s en fp32 GPU, 3112.7 texts/s en fp16 GPU, 3350.4 texts/s en fp8 GPU y 128.9 texts/s en q8 CPU. La latencia individual no se documenta.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia del mismo ecosistema, la model card enlaza al modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_romance`, del que este es su export ONNX.

| Modelo | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (ONNX) | Punctuacion + truecase | es, ca, fr, pt, it, ro | apache-2.0 | Hugging Face (0.6 GB) |
| 1-800-BAD-CODE/punctuation_fullstop_truecase_romance | Punctuacion + truecase | mismos | apache-2.0 | Hugging Face |
| Otros modelos de punctuacion para romances | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni datos demograficos del entrenamiento.
- Como cualquier modelo de token-classification, puede cometer errores de puntuacion en textos muy ruidosos o dominios alejados del entrenamiento; las cifras publicadas (~81%) implican una tasa de error considerable en frances.
- La cobertura linguistica se limita a es, ca, fr, pt, it, ro; otros idiomas o dialectos no estan soportados.
- La longitud de contexto no esta documentada; no se recomienda asumir ventanas largas sin validar.
- `mxfp4` no ha sido ejecutado con un kernel FP4 real en las pruebas; su velocidad y memoria no estan verificadas y su uso requiere hardware compatible.
- En navegador, usar `onnxruntime-web` sin el import `webgpu` (1.30 o superior) puede producir salidas incorrectas en algunos grafos fp16.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; conservar aviso de licencia y cumplir las condiciones de la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/punctuation_fullstop_truecase_romance-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_romance
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la busqueda web.
