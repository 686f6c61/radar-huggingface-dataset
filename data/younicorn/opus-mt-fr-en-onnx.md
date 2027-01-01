# Younicorn/opus-mt-fr-en-ONNX

## Resumen

`Younicorn/opus-mt-fr-en-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-fr-en` (arquitectura Marian, familia OPUS-MT de Helsinki-NLP). Su proposito es ofrecer el mismo traductor frances-ingles en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un unico repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM) pueda cargarlos directamente sin conversion previa.

El modelo resuelve la traduccion de texto de frances a ingles en entornos donde el despliegue ligero es prioritario: navegador, CPU sin GPU, dispositivos con NPU o GPUs de consumo. El autor publica, para cada precision, el tamano del fichero, el backend en el que se ejecuta, la fidelidad respecto al grafo float32 de referencia y, en algunos casos, la calidad medida en WMT frances-ingles (chrF entre 59,69 y 60,39) y la velocidad en una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

Es relevante ahora porque cubre el hueco entre el modelo original de Helsinki-NLP (orientado a PyTorch) y los despliegues en produccion o en cliente que exigen formatos portables y cuantizados: el repositorio agrupa desde fp16 hasta 4 bits (MXFP4 e yd-q4sf16 de 4,5 bits de media) con una metodologia de evaluacion explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (OPUS-MT) |
| Parametros totales | no disponible (el modelo base `Helsinki-NLP/opus-mt-fr-en` no detalla el recuento en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con computo en float16), mxfp4 (4-bit float en bloques de 32, OCP Microscaling) |
| Idiomas soportados | frances (fr) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ficheros `onnx/{componente}_{precision}.onnx` |

Detalle de tamanos por precision segun la model card: fp16 212 MB, fp8 163 MB, int16 165 MB, int8 164 MB, q8 107 MB, yd-q4sf16 157 MB y mxfp4 148 MB. El repositorio completo ocupa 4,1 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian, un transformer encoder-decoder desarrollado dentro del proyecto OPUS-MT de Helsinki-NLP para traduccion automatica neuronal. El repositorio no reentrena el modelo: redistribuye el modelo base `Helsinki-NLP/opus-mt-fr-en` exportado a ONNX en distintas precisiones, manteniendo la fidelidad respecto al grafo float32 de referencia (coseno entre 0,981 y 1,000 segun precision).

No se detallan en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplico RLHF/DPO; esos datos corresponden al modelo base de Helsinki-NLP y no aparecen en esta model card. La innovacion tecnica del repositorio es el empaquetado multi-precision: cada componente (encoder, decoder) se publica como grafo ONNX con pesos externos, incluyendo variantes especificas para aceleradores (TensorRT, CUDA, NPU, WebNN, WebGPU y WASM). Se indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan, y que los grafos float32 de referencia no se publican.

## Capacidades

- Traduccion de texto de frances a ingles (pipeline `translation`).
- Ejecucion en ONNX Runtime desde Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en CPU, GPU (CUDA/TensorRT), NPU y WebNN segun la precision.
- Ejecucion en navegador mediante `onnxruntime-web/webgpu` 1.30 o posterior con `executionProviders: ["webgpu"]`.
- Precisiones de 4 y 8 bits orientadas a dispositivos con memoria limitada (q8 de 107 MB, mxfp4 de 148 MB).
- Soporte de computo en FP4 para GPUs con soporte de MXFP4 (los pesos se almacenan en 4-bit float con bloques de 32 y una escala compartida).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica en navegador: con la variante `q8` (107 MB) o `yd-q4sf16` (157 MB) y `onnxruntime-web` 1.30+, el modelo permite traducir frases o parrafos franceses a ingles integramente en el cliente, sin enviar contenido a un servidor.
- Procesamiento por lotes en servidor sin GPU: la variante `q8` alcanza 38,2 ejecuciones por segundo en CPU (intel i7-8700K, ONNX Runtime 1.29) con chrF 60,39 en WMT fr-en, lo que la hace adecuada para pipelines de traduccion de alto volumen en infraestructura solo-CPU.
- Microservicio de traduccion en GPU de consumo: `fp16` (212 MB, 623 MB de memoria en carga ligera, 37,8 ejecuciones/s en RTX 4070 Ti) produce chrF 60,30 y fidelidad 1,000 respecto a float32, por lo que es la opcion por defecto en entornos con memoria GPU limitada.
- Despliegue en TensorRT con mayor rendimiento por vatio: `fp8` (163 MB, 523 MB de memoria, 37,6 ejecuciones/s estimadas a partir de la ganancia sobre `fp16` en TensorRT) mantiene fidelidad 0,998 y reduce huella de memoria.
- Aplicaciones moviles o de borde con NPU: `int16` (165 MB, fidelidad 1,000) e `int8` (164 MB, fidelidad 0,983) estan pensadas para NPU, WebNN y WASM, utiles en asistentes embebidos o extensiones de navegador.
- Traduccion en tiempo real dentro de un plugin o extension: `yd-q4sf16` (157 MB, chrF 59,69, 36,9 ejecuciones/s en GPU) permite baja latencia en clientes con GPU integrada y funciona tanto en GPU como en CPU, WebGPU y WASM.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicar fidelidad y chrF por precision, el repositorio sirve para estudios internos de compromiso calidad/tamano antes de adoptar una variante en produccion.

## Benchmarks y rendimiento

Calidad de traduccion en WMT frances-ingles (metrica chrF) y fidelidad por coseno respecto al grafo float32, segun la model card:

| Precision | Tamano | Calidad (WMT fr-en, chrF) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 212 MB | 60,30 | 1,000 | 37,8 runs/s (GPU) | 623 MB |
| fp8 | 163 MB | no disponible | 0,998 | 37,6 runs/s (estimado sobre fp16 en TensorRT) | 523 MB |
| int16 | 165 MB | no disponible | 1,000 | no disponible | no disponible |
| int8 | 164 MB | no disponible | 0,983 | 38,2 runs/s (CPU) | 686 MB |
| q8 | 107 MB | 60,39 | 0,992 | 16,3 runs/s | 324 MB |
| yd-q4sf16 | 157 MB | 59,69 | 0,993 | 36,9 runs/s (GPU) | 515 MB |
| mxfp4 | 148 MB | 59,82 | 0,981 | no disponible | no disponible |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29 (GPU para CUDA, CPU para las precisiones orientadas a CPU). Una "run" es una llamada de todos los componentes con entradas grabadas. La calidad de `mxfp4` se midio decodificando los mismos pesos a float16, porque ONNX Runtime 1.29 no dispone de kernel FP4 en la maquina de prueba. No se publican resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de traduccion.

## Requisitos de hardware

- VRAM y memoria: entre 324 MB (`q8`) y 686 MB (`int8`) en carga ligera con ONNX Runtime; los procesos con lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: RTX 4070 Ti (medida por el autor) para `fp16`, `fp8`, `yd-q4sf16`; GPUs con soporte de computo FP4 para `mxfp4`; `fp8` esta orientada a TensorRT y CUDA.
- Cabe en GPU de consumo: si, todas las variantes caben con holgura en cualquier GPU con 1 GB o mas de VRAM, por el tamano del modelo (107-212 MB).
- CPU: `q8` (16,3 runs/s en i7-8700K) e `int8` (38,2 runs/s en CPU segun la tabla) son las variantes orientadas a CPU; tambien funcionan `int16` y `fp16`.
- Navegador: `onnxruntime-web` 1.30 o posterior. La importacion `onnxruntime-web/webgpu` es obligatoria para WebGPU; la importacion `onnxruntime-web` simple mantiene el proveedor WebGPU antiguo, en el que las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` producen salidas incorrectas. WASM funciona desde cualquiera de las dos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), ONNX Runtime Web (WebGPU y WASM), TensorRT, WebNN y NPU via las precisiones correspondientes.
- Latencia y throughput: 37,8 runs/s (`fp16` en GPU), 38,2 runs/s (`int8` en CPU), 36,9 runs/s (`yd-q4sf16` en GPU) y 16,3 runs/s (`q8`). No se detalla la longitud media de las secuencias evaluadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `Younicorn/opus-mt-fr-en-ONNX` | no disponible (base Marian) | no disponible | fr, en | Apache 2.0 | ONNX multi-precision | Hugging Face, 125 descargas |
| `Helsinki-NLP/opus-mt-fr-en` | no disponible | no disponible | fr, en | Apache 2.0 | PyTorch (pesos originales) | Hugging Face |
| `Helsinki-NLP/opus-mt-en-fr` | no disponible | no disponible | en, fr | Apache 2.0 | PyTorch | Hugging Face |
| Otros modelos Marian OPUS-MT (por par de idiomas) | no disponible | no disponible | segun par | Apache 2.0 o CC-BY-4.0 | PyTorch, a veces ONNX | Hugging Face |

La ventaja especifica de este repositorio frente al modelo base es la disponibilidad de grafos ONNX ya cuantizados y evaluados en fidelidad, lo que evita realizar la exportacion y la cuantizacion en el proyecto del usuario. El modelo base de Helsinki-NLP no publica en la informacion disponible los mismos datos de tamano por precision ni de fidelidad.

## Limitaciones y advertencias

- Es un traductor frances-ingles unidireccional: no traduce a otras lenguas ni en sentido inverso (para ello existe otro modelo en la familia).
- No se documentan sesgos especificos, pero el modelo hereda los del corpus OPUS-MT utilizado por Helsinki-NLP.
- Riesgo de alucinacion y errores en textos tecnicos, nombres propios o jargon no presentes en el corpus de entrenamiento, como en cualquier modelo de traduccion neuronal.
- La longitud de contexto no esta publicada; no debe asumirse una ventana amplia para documentos largos.
- `mxfp4` requiere GPUs con capacidad de computo FP4; en ONNX Runtime 1.29 no existe kernel que calcule 4-bit float en la maquina de prueba, por lo que no hay datos de velocidad ni memoria.
- La variante `fp8` se limita a TensorRT y CUDA; no funciona en CPU, NPU ni WASM.
- En navegador es imprescindible `onnxruntime-web/webgpu` 1.30 o posterior para usar WebGPU con las capas de 8 bits; con la importacion antigua `yd-q4sf16` no carga y `fp16` puede dar salidas incorrectas.
- `int8` presenta la fidelidad mas baja (0,983) despues de `mxfp4` (0,981), por lo que conviene validar la calidad en el dominio concreto antes de adoptarlo en produccion.
- El autor indica que las variantes descartadas tenian perdida de calidad o no aportaban mejora y fueron eliminadas; si se necesita una precision no listada, no es reproducible desde este repositorio.
- La licencia Apache 2.0 corresponde al modelo base y permite uso comercial, pero las obligaciones de atribucion de Apache 2.0 siguen aplicando.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Proyecto OPUS-MT (Helsinki-NLP): no disponible en la informacion proporcionada
- Paper de Marian: no disponible en la informacion proporcionada
- Demos o documentacion adicional: no disponible en la informacion proporcionada
