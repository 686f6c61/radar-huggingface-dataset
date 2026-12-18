# Younicorn/grammar_error_correcter_v1-ONNX

## Resumen

`grammar_error_correcter_v1-ONNX` es la conversión a formato ONNX del modelo `prithivida/grammar_error_correcter_v1`, un modelo seq2seq basado en T5 especializado en corrección gramatical de texto en inglés. Lo publica el usuario Younicorn y su propósito principal es ofrecer los grafos ONNX del modelo original en múltiples precisiones (fp16, fp8, int16, int8, q8, q4f16, q4, mxfp4) para su despliegue en entornos muy diversos: GPU, CPU, NPU, WebGPU y WASM.

La relevancia de esta versión radica en la portabilidad: al estar exportado a ONNX con cuantizaciones desde 205 MB (mxfp4) hasta 722 MB (fp16), puede ejecutarse en navegador con `onnxruntime-web`, en servidores con TensorRT o CUDA, y en CPU sin necesidad de un framework de deep learning completo. El modelo base es un T5 de tamaño no especificado en la información disponible, entrenado para la tarea text2text de corrección de errores gramaticales.

El repositorio ocupa 6,3 GB e incluye todos los grafos y sus pesos externos (`*.onnx_data`). La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder, seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatica), q8 (int8 dinamica), q4f16, q4, mxfp4 |
| Idiomas soportados | no disponible en la metadata; el benchmark de calidad es en ingles (`jfleg-en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |
| Tamano por precision | fp16: 722 MB; fp8: 387 MB; int16: 597 MB; int8: 597 MB; q8: 348 MB; q4f16: 216 MB; q4: 304 MB; mxfp4: 205 MB |
| Libreria | onnx |
| Pipeline | text2text-generation (etiquetado como text-generation en la ficha HF) |

## Arquitectura y entrenamiento

El modelo base `prithivida/grammar_error_correcter_v1` es un T5 (Text-to-Text Transfer Transformer), una arquitectura encoder-decoder con atención completa. La tarea es text2text-generation: recibe una frase con errores gramaticales y devuelve la versión corregida. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica de esta versión ONNX es la exportación multi-precisión con grafos separados por componente (`onnx/{component}_{precision}.onnx`) y pesos externos. El autor documenta fidelidad frente al grafo float32 de referencia (no publicado) mediante similitud coseno: int16 alcanza 1.000, fp8 0.998 e int8 0.905. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Para mxfp4 (floats de 4 bits en bloques de 32 con escala compartida, OCP Microscaling), ONNX Runtime 1.29 no dispone de kernel para computar FP4 en la máquina de pruebas, por lo que su calidad se midió decodificando los pesos a float16; está pensado para GPUs que computan FP4.

## Capacidades

- Corrección de errores gramaticales en inglés (tarea principal, text2text).
- Generación de texto condicionada a una entrada (seq2seq encoder-decoder).
- Ejecución en múltiples backends: CUDA, TensorRT, CPU, NPU, WebGPU y WASM.
- Despliegue en navegador mediante `onnxruntime-web` 1.30 o superior (WebGPU y WASM).
- Inferencia cuantizada con fidelidad documentada frente a float32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Corrección gramatical en formularios web: el modelo puede integrarse en el navegador vía `onnxruntime-web` (WebGPU o WASM) para corregir el texto introducido por el usuario antes de enviarlo, usando la variante q4f16 (216 MB) o q8 (348 MB) para minimizar la descarga.
- Procesamiento por lotes en servidor CPU: con la variante q8 (348 MB, 11,3 runs/s en CPU) o int8 (9,4 runs/s en CPU) se pueden corregir grandes volúmenes de textos en pipelines de datos sin GPU.
- Servicio de baja latencia en GPU: la variante fp16 (722 MB, 24,3 runs/s en GPU) o fp8 en TensorRT (22,5 runs/s) permite atender peticiones de corrección en tiempo real con una RTX 4070 Ti.
- Integración en editores de texto o extensiones de navegador: al ser ONNX con pesos externos y tamaños de 205-722 MB, puede empaquetarse en una extensión y ejecutarse localmente sin enviar texto a servidores externos.
- Limpieza de corpus y preprocesado de datos: corrección automática de errores gramaticales en datasets de entrenamiento o en textos extraídos de fuentes ruidosas antes de usarlos en otros modelos.
- Despliegue en dispositivos edge con NPU: las variantes int16 e int8 están orientadas a NPU, WebNN y WASM, lo que permite ejecutar la corrección en hardware de bajo consumo.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia para medir el impacto de cada precisión (fidelidad coseno, velocidad, memoria) en un modelo T5 real.

## Benchmarks y rendimiento

El autor publica métricas de calidad (chrF en `jfleg-en`) y de rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 722 MB | chrF 90,68 % (jfleg-en) | 24,3 runs/s (GPU) | 1.139 MB |
| fp8 | 387 MB | fidelidad a float32: 0,998 | 22,5 runs/s | 679 MB |
| int16 | 597 MB | fidelidad a float32: 1,000 | no disponible | no disponible |
| int8 | 597 MB | fidelidad a float32: 0,905 | 9,4 runs/s (CPU) | 1.135 MB |
| q8 | 348 MB | chrF 90,68 % (jfleg-en) | 11,3 runs/s | 528 MB |
| q4f16 | 216 MB | chrF 90,68 % (jfleg-en) | 22,7 runs/s (GPU) | 631 MB |
| q4 | 304 MB | chrF 90,68 % (jfleg-en) | 6,9 runs/s | 625 MB |
| mxfp4 | 205 MB | chrF 90,52 % (jfleg-en) | no disponible | no disponible |

Notas del autor: una ejecución ("run") es una llamada de cada componente sobre entradas grabadas. La velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila fp16. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 528 MB (q8) y 1.139 MB (fp16) según la precisión, medidos en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB). fp16 y q4f16 corren en GPU con CUDA; fp8 requiere TensorRT o CUDA; mxfp4 está pensado para GPUs que computan FP4.
- Cabe en cualquier GPU consumer moderna: los requisitos de memoria son inferiores a 1,2 GB en todas las precisiones medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, `onnxruntime-web` 1.30+ con WebGPU o WASM, WebNN y NPU.
- Latencia y throughput: 24,3 runs/s en GPU (fp16), 22,7 runs/s en GPU (q4f16), 11,3 runs/s (q8), 9,4 runs/s en CPU (int8), 6,9 runs/s (q4). No se dispone de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grammar_error_correcter_v1-ONNX | no disponible | no disponible | chrF 90,68 % (jfleg-en, fp16/q8/q4f16/q4) | MIT | ONNX multi-precision |
| prithivida/grammar_error_correcter_v1 | no disponible | no disponible | no disponible en esta ficha | MIT | PyTorch (modelo base) |
| Otros correctores gramaticales T5 | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de modelos comparables de la misma categoría, por lo que la comparativa se limita al modelo base y a la versión ONNX.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un modelo seq2seq de corrección, puede introducir cambios no deseados en el texto.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el único benchmark de calidad es en inglés (`jfleg-en`); no hay datos de soporte multilingüe.
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantías.
- Caveats de producción: los grafos float32 de referencia no se publican; int8 pierde fidelidad (coseno 0,905 frente a float32); mxfp4 no tiene velocidad ni memoria medidas porque ONNX Runtime 1.29 no computa FP4 en la máquina de pruebas; en navegador, la importación simple `onnxruntime-web` usa un proveedor WebGPU antiguo que da salidas incorrectas con algunos grafos fp16, por lo que es obligatorio `onnxruntime-web/webgpu` 1.30+.
- El repositorio ocupa 6,3 GB por incluir todas las precisiones; en producción conviene descargar solo la variante necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/grammar_error_correcter_v1-ONNX
- Modelo base: https://huggingface.co/prithivida/grammar_error_correcter_v1
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
