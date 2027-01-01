# Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX

## Resumen

`Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX` es un repositorio de grafos ONNX derivados del modelo `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, un clasificador de tokens basado en XLM-RoBERTa entrenado para restaurar la puntuacion y las mayusculas (truecasing) en texto sin formato, ademas de detectar limites de frase. El autor, Younicorn, publica en un unico repositorio varias precisiones cuantizadas del modelo base (fp16, q8f16, int16, q8, q4f16 y mxfp4) para que cualquier programa de ONNX Runtime pueda cargarlas directamente, tanto en servidor como en navegador (WebGPU/WASM) o en edge.

El modelo resuelve un problema clasico de preprocesado y normalizacion de texto: convertir transcripciones de ASR, mensajes sin puntuar o texto en minusculas en texto legible, segmentado y correctamente capitalizado. Su relevancia practica radica en que ofrece 49 idiomas declarados en la model card con un unico checkpoint multilingue y en que las variantes ONNX miden degradacion de calidad (fidelidad coseno respecto a float32) y velocidad real medida en una RTX 4070 Ti, lo que facilita elegir precision para produccion.

El repositorio pesa 3,3 GB en total porque incluye todos los grafos y sus pesos externos (`*.onnx_data`); el tamano de cada variante individual oscila entre 279 MB (`q8`) y 857 MB (`int16`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo XLM-RoBERTa con cabeza de clasificacion de tokens (token-classification), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (8 bit pesos, computo fp16), int16 (activaciones int16, pesos int8, A16W8), q8 (int8 dinamico), q4f16 (4 bit pesos, computo fp16), mxfp4 (MXFP4 en bloques de 32) |
| Idiomas soportados | 49: af, am, ar, bg, bn, de, el, en, es, et, fa, fi, fr, gu, hi, hr, hu, id, is, it, ja, kk, kn, ko, ky, lt, lv, mk, ml, mr, nl, or, pa, pl, ps, pt, ro, ru, rw, so, sr, sw, ta, te, tr, uk, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un XLM-RoBERTa con cabeza de token classification orientada a tres tareas conjuntas segun los tags del repositorio: puntuacion (`punctuation`), deteccion de final de frase (`sentence-boundary-detection`) y truecasing (`truecasing`, `true-casing`). Las etiquetas de salida son por token (token-level), lo que permite etiquetar cada subword con puntuacion y mayuscula o marcar limites de frase. El repositorio ONNX no documenta detalles de datos de entrenamiento, numero de tokens vistos, ni si hubo RLHF/DPO (no procede en un modelo discriminativo de este tipo); esa informacion corresponde al modelo original `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`.

La innovacion practica del repo es el empaquetado multi-precision: se generan grafos ONNX con pesos externos por precision, y se han eliminado las variantes que perdian calidad o no aportaban mejoras. La model card indica que los grafos float32 de referencia se usaron para construir el resto pero no se publican. Para mxfp4, la calidad se midio decodificando los mismos pesos a float16, ya que ONNX Runtime 1.29 no dispone de kernel de computo FP4 en la maquina de test; la fidelidad coseno respecto a float32 es 0,988.

## Capacidades

- Restauracion de puntuacion en texto plano o transcripciones ASR (comas, puntos, signos de cierre, etc.).
- Deteccion de limites de frase, util para segmentar texto antes de enviarlo a traductores, resumidores o TTS.
- Truecasing: recuperacion de minusculas y mayusculas correctas a partir de texto todo en minusculas.
- Clasificacion a nivel de token via pipeline `token-classification`, apta para llamadas directas con ONNX Runtime en Python, C++, C#, transformers.js o navegador.
- Ejecucion en navegador con `onnxruntime-web` (WebGPU y WASM requieren 1.30 o superior; la importacion plana `onnxruntime-web` conserva el proveedor WebGPU antiguo donde `q8f16` no carga y algunos grafos `fp16` dan salidas incorrectas).
- Soporte de despliegue en CPU, GPU, NPU, WebNN y WASM segun la variante de precision.
- Multilingue con un unico modelo: 49 idiomas declarados en la model card.
- No es un modelo generativo: no tiene tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio.

## Casos de uso

- Normalizacion de transcripciones de ASR: alimentar audio transcrito en minusculas y sin puntuacion al modelo para insertar signos y segmentar en frases; el modelo esta entrenado explicitamente en las tres tareas y funciona en 49 idiomas con un unico checkpoint.
- Preparacion de texto para TTS: insertar comas y puntos correctos tras la conversion speech-to-text mejora la prosodia de sintetizadores de voz, con la variante `q8f16` como candidata para produccion en GPU (731 MB de memoria residente medida).
- Truecasing de corpus en minusculas: recuperar mayusculas en nombres propios y comienzos de frase en datasets scrapeados antes de indexarlos o publicarlos; el tag `truecasing` indica que esta es una capacidad de primera clase.
- Segmentacion de documentos largos antes de chunking para RAG: la deteccion de final de frase permite cortar en limites naturales en lugar de por tamano fijo, mejorando la coherencia de los chunks para embeddings.
- Procesado en navegador: con `onnxruntime-web/webgpu` (1.30+) y la variante `fp16` (556 MB) o `q4f16` (434 MB) se puede puntuar texto del cliente sin enviar datos a un servidor, util para editores o formularios con requisitos de privacidad.
- Ejecucion en CPU/edge: la variante `q8` (279 MB, 44,2 textos/s en un i7-8700K con ONNX Runtime 1.29) y `int16` (857 MB, compatible con NPU/WebNN) permiten puntuar lotes en entornos sin GPU.
- Redaccion automatica de minutas: a partir de notas o transcripciones sin puntuar de reuniones, generar texto legible antes de resumir; el modelo es ligero y determinista, adecuado para un paso de preprocesado de pipeline.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La metrica de calidad es `punct_f1` sobre `fleurs-en` y `fleurs-fr`, y la fidelidad es la similitud coseno respecto a las salidas del grafo float32.

| Precision | Tamano | Ejecucion | fleurs-en punct_f1 | fleurs-fr punct_f1 | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|---|
| fp16 | 556 MB | GPU, CPU, WebGPU, WASM | 83,26 % | 88,87 % | 1,000 | 1877,8 textos/s (GPU) | 837 MB |
| q8f16 | 476 MB | GPU, CPU, WebGPU, WASM | 83,33 % | 88,72 % | 1,000 | 1766,0 textos/s (GPU) | 731 MB |
| int16 | 857 MB | NPU, CPU, WebNN, WASM | 83,62 % | 88,83 % | 1,000 | no disponible | no disponible |
| q8 | 279 MB | CPU, WASM | 82,82 % | 87,77 % | 0,977 | 44,2 textos/s | 341 MB |
| q4f16 | 434 MB | GPU, CPU, WebGPU, WASM | 84,01 % | 86,34 % | 0,979 | 1772,8 textos/s (GPU) | 649 MB |
| mxfp4 | 431 MB | TensorRT, CPU | 82,83 % | 88,29 % | 0,988 | no disponible | no disponible |

Lectura: `q8f16` conserva fidelidad 1,000 frente a float32 con la mitad del peso de `int16` y velocidad GPU muy cercana a `fp16` (1766 vs 1877,8 textos/s). `q4f16` acelera ligeramente en GPU (1772,8 textos/s) a costa de caer hasta el 86,34 % de punct_f1 en frances (frente a 88,87 % en fp16). `q8` es la opcion CPU mas ligera, con una perdida notable en frances (87,77 %) y una velocidad de 44,2 textos/s en el i7-8700K.

## Requisitos de hardware

- VRAM: la model card reporta memoria total del proceso en carga ligera. `fp16` requiere unos 837 MB, `q8f16` unos 731 MB, `q4f16` unos 649 MB en GPU; `q8` usa unos 341 MB en CPU. Batch mayor o pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: la medicion oficial uses una RTX 4070 Ti (12 GB), y cualquiera de las variantes GPU (`fp16`, `q8f16`, `q4f16`) cabe holgadamente en consumer GPU de 8 GB o incluso 6 GB en carga ligera. `mxfp4` esta pensado para GPUs con computo FP4 (p. ej. TensorRT), pero no hay velocidad medida.
- CPU: `q8` es la opcion mas ligera (279 MB, 44,2 textos/s en un i7-8700K); `int16` esta orientado a NPU/CPU/WebNN/WASM.
- Navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o superior; usar `import * as ort from "onnxruntime-web/webgpu"` y `executionProviders: ["webgpu"]`. Con el importe plano `onnxruntime-web`, `q8f16` no carga y algunos grafos `fp16` dan salidas incorrectas.
- Despliegue: ONNX Runtime en Python, C++, C#, transformers.js, onnxruntime-web (navegador), WebNN, NPU; no se menciona compatibilidad explicita con vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: 1877,8 textos/s (fp16 GPU), 1766,0 textos/s (q8f16 GPU), 1772,8 textos/s (q4f16 GPU), 44,2 textos/s (q8 CPU). No se publican latencias individuales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Comentario |
|---|---|---|---|---|---|
| Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX | XLM-RoBERTa truncada a ONNX | no disponible | Apache 2.0 | ONNX + pesos externos | Paquete multi-precision con puntuacion, final de frase y truecasing en 49 idiomas |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | XLM-RoBERTa | no disponible | Apache 2.0 | PyTorch/safetensors (no confirmado) | Modelo base; referencia float32 de este repo |
| Modelos de la familia xlm-roberta-base | XLM-RoBERTa | 512 en la version base original (no confirmado para este modelo) | MIT/Apache segun variante | PyTorch | Uso general multilingue, sin cabeza especifica de puntuacion |
| Modelos de puntuacion multilingues al estilo deepmultilingualpunctuation | XLM-RoBERTa fine-tuned | no disponible | MIT en la variante conocida | PyTorch | Categoria similar (puntuacion multilingue), pero no incluye truecasing ni empaquetado ONNX multi-precision |

La comparacion se limita a estos campos porque la model card no aporta datos de contexto ni de parametros para el modelo base. No se dispone de una comparativa de benchmarks frente a esos modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El soporte de cada precision depende del proveedor: `q8` solo corre en CPU/WASM; `int16` esta orientado a NPU/CPU/WebNN/WASM; `mxfp4` solo en TensorRT/CPU y sin velocidad medida por ausencia de kernel FP4 en ONNX Runtime 1.29.
- En navegador, la importacion plana `onnxruntime-web` no carga `q8f16` y da salidas incorrectas con algunos grafos `fp16`; es obligatorio `onnxruntime-web/webgpu` 1.30+ para WebGPU.
- Riesgo de errores en dominios fuera de distribucion: es un modelo discriminativo entrenado para puntuacion y truecasing; puede insertar puntuacion incorrecta en textos tecnicos, listas, codigo o jerga, y no debe usarse como correccion gramatical general.
- `q4f16` pierde calidad medible en frances (86,34 % vs 88,87 % en `fp16`) y `q8` cae hasta 87,77 % en el mismo idioma; `mxfp4` se evaluo decodificando a float16, no en su kernel real de ejecucion.
- Los grafos float32 de referencia no se publican; si se necesita precisamente esa precision hay que reexportar desde el modelo base.
- No se han documentado sesgos de idioma ni de genero en la model card; dado el entrenamiento multilingue con corpus web (tipo Fleurs/Common Crawl), es esperable un comportamiento desigual en idiomas de bajos recursos.
- El repo ocupa 3,3 GB en total y los `*.onnx_data` son obligatorios junto al `.onnx`: no basta con descargar el grafo.
- Verificar el uso comercial: la licencia Apache 2.0 del repo cubre el empaquetado ONNX, pero el modelo base y el dataset de entrenamiento tienen sus propios terminos.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/xlm-roberta_punctuation_fullstop_truecase-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web / WebGPU: https://onnxruntime.ai/docs/tutorials/web/
- Especificacion OCP Microscaling (MXFP4): https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
