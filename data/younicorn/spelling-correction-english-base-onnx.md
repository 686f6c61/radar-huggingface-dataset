# Younicorn/spelling-correction-english-base-ONNX

## Resumen

`Younicorn/spelling-correction-english-base-ONNX` es una publicación de grafos ONNX derivados del modelo `oliverguhr/spelling-correction-english-base`, una variante de BART entrenada para corregir errores ortograficos en texto en ingles. El autor, Younicorn, no entrena un modelo nuevo: empaqueta el modelo base en multiples precisiones cuantizadas dentro de un unico repositorio, con la nomenclatura `onnx/{component}_{precision}.onnx` y pesos externos en ficheros `*.onnx_data`.

La relevancia practica esta en la portabilidad: al ser grafos ONNX, cualquier runtime compatible (Python, C++, C#, transformers.js, onnxruntime-web) puede cargarlos directamente, incluyendo despliegue en navegador con WebGPU o WASM. El repositorio ocupa 3,3 GB e incluye cinco precisiones: `fp16`, `fp8`, `int16`, `q8` y `mxfp4`, con tamanos que van de 218 MB a 703 MB por programa cargado.

El modelo resuelve una tarea acotada, la correccion ortografica en ingles, no la generacion de texto general, pese a que la etiqueta de pipeline sea `text-generation`. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (seq2seq transformer), exportado a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), mxfp4 (float de 4 bits en bloques de 32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 3,3 GB |
| Modelo base | oliverguhr/spelling-correction-english-base |
| Libreria | onnx |
| Runtime probado | ONNX Runtime 1.29; onnxruntime-web 1.30 o superior para WebGPU/WASM |

## Arquitectura y entrenamiento

El modelo subyacente es `oliverguhr/spelling-correction-english-base`, una variante de BART utilizada como modelo seq2seq de correccion ortografica. La model card de esta publicacion no describe el proceso de entrenamiento del modelo base: no se indica el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la longitud de contexto original. Toda esa informacion corresponderia al repositorio de oliverguhr y no esta disponible en la informacion proporcionada.

La innovacion de esta publicacion es el proceso de cuantizacion y exportacion a ONNX. El autor indica que los grafos en `float32` eran la referencia y no se publican. Las variantes que perdian calidad o no aportaban nada fueron eliminadas del repositorio. Se mide la fidelidad como similitud coseno entre las salidas de cada precision y las del grafo `float32` con entradas reales: 1,000 para `fp16` e `int16`, 0,998 para `fp8`, 0,986 para `mxfp4` y 0,966 para `q8`.

## Capacidades

- Generacion de texto orientada a una tarea concreta: correccion ortografica de texto en ingles.
- No hay evidencia en la model card de soporte de tool calling o function calling.
- No hay evidencia de capacidades de agente, razonamiento multi-paso ni thinking mode.
- Capacidad multilingue limitada a ingles (`en`).
- Ejecucion en entornos muy diversos: Python, C++, C#, transformers.js y navegador mediante onnxruntime-web.
- Ejecucion en GPU con CUDA o TensorRT, en CPU, en NPU, en WebNN y en WASM.
- La precision `mxfp4` esta orientada a GPUs con soporte nativo de computo FP4.
- No se declara soporte de vision ni de audio.

## Casos de uso

- Correccion ortografica en servidores de bajo recurso: la precision `q8` ocupa 218 MB y consume 299 MB de memoria en CPU, lo que permite ejecutar la correccion en una maquina sin GPU.
- Integracion en navegador: con `onnxruntime-web` 1.30 o superior y el proveedor WebGPU (o WASM), se puede corregir texto en el cliente sin enviar datos a un servidor.
- Normalizacion de entradas en pipelines de datos: aplicar correccion ortografica en ingesta antes de entrenar o indexar documentos en ingles, aprovechando la precision `fp8` (353 MB, alta fidelidad).
- Edicion interactiva y formularios: integracion mediante el import de `onnxruntime-web/webgpu` para sugerir correcciones mientras el usuario escribe.
- Aplicaciones de escritorio y herramientas ofimaticas: carga directa de los grafos ONNX desde C++ o C# sin dependencias de frameworks de deep learning.
- Despliegue con aceleracion en TensorRT: la precision `fp8` (W8A8) se ejecuto con TensorRT, con ganancia de velocidad respecto a `fp16`.
- Filtrado de calidad en reclamaciones o tickets de soporte en ingles: corregir el texto antes de almacenarlo o clasificarlo en sistemas de atencion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de tarea).

Como alternativa, las mediciones internas de precision y velocidad del autor son las siguientes:

| Precision | Tamano | Plataformas | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 434 MB | GPU, CPU, WebGPU, WASM | 1,000 | 37,1 ejecuciones/s (GPU) | 803 MB |
| `fp8` | 353 MB | TensorRT, CUDA | 0,998 | 39,7 ejecuciones/s | 653 MB |
| `int16` | 703 MB | NPU, CPU, WebNN, WASM | 1,000 | No medido | No medido |
| `q8` | 218 MB | CPU, WASM | 0,966 | 27,7 ejecuciones/s | 299 MB |
| `mxfp4` | 232 MB | TensorRT, CPU | 0,986 | No medido | No medido |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Segun el autor, "una ejecucion" corresponde a una llamada de todos los componentes sobre entradas grabadas. Los datos de velocidad y memoria de `fp8` son su ganancia respecto a `fp16` en TensorRT, aplicada a la fila de `fp16`. La calidad de `mxfp4` se midio con sus mismos pesos decodificados a float16, dado que ONNX Runtime 1.29 no tiene kernel para calcular float de 4 bits en la maquina de prueba.

## Requisitos de hardware

- Memoria en GPU segun el autor: 803 MB con `fp16` y 653 MB con `fp8` (cifra heredada de la fila `fp16`, medida como ganancia en TensorRT). Estas cifras corresponden a una carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- Memoria en CPU: 299 MB con `q8`.
- GPU probadas por el autor: NVIDIA RTX 4070 Ti (12 GB). No se documentan pruebas en A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo sin dificultad: con `fp16`, el proceso consume menos de 1 GB en la medicion del autor.
- Precisiones orientadas a NPU y WebNN: `int16`.
- Precisiones para TensorRT: `fp8` y `mxfp4`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web con WebGPU o WASM, TensorRT y WebNN.
- No se documentan estimaciones de latencia ni throughput para `int16` y `mxfp4`.
- Velocidad publicada: 37,1 ejecuciones/s en GPU (`fp16`), 39,7 ejecuciones/s (`fp8` en TensorRT) y 27,7 ejecuciones/s en CPU (`q8`).

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Se incluye la comparacion interna entre precisiones publicadas por el autor, dado que no hay referencias externas.

| Precision | Tamano | Fidelidad | Velocidad (ejecuciones/s) | Memoria | Plataformas |
|---|---|---|---|---|---|
| `fp16` | 434 MB | 1,000 | 37,1 (GPU) | 803 MB | GPU, CPU, WebGPU, WASM |
| `fp8` | 353 MB | 0,998 | 39,7 | 653 MB | TensorRT, CUDA |
| `int16` | 703 MB | 1,000 | No medido | No medido | NPU, CPU, WebNN, WASM |
| `q8` | 218 MB | 0,966 | 27,7 (CPU) | 299 MB | CPU, WASM |
| `mxfp4` | 232 MB | 0,986 | No medido | No medido | TensorRT, CPU |

No se dispone de datos de modelos alternativos de correccion ortografica en ONNX dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La tarea real es correccion ortografica en ingles, pese a que la etiqueta de pipeline sea `text-generation`; no debe emplearse como modelo generativo general.
- Solo soporta ingles (`en`). No se documenta soporte de otros idiomas.
- No se documenta la longitud de contexto del modelo base; textos largos pueden truncarse o degradar.
- No se han publicado sesgos conocidos del modelo base en la informacion disponible.
- Existe riesgo de alucinacion o de reescritura incorrecta: la fidelidad de `q8` frente a `float32` es de 0,966, la mas baja del conjunto, por lo que su uso en produccion deberia evaluarse frente a `fp16` o `fp8`.
- En navegador, el import por defecto `onnxruntime-web` usa el proveedor WebGPU antiguo y puede dar salidas incorrectas con algunos grafos `fp16`; es necesario `onnxruntime-web` 1.30 o superior importando `onnxruntime-web/webgpu`.
- `mxfp4` no tiene kernel de computo en ONNX Runtime 1.29 en la maquina de prueba; sin GPU con soporte FP4 no hay medida de velocidad ni memoria.
- Los grafos `float32` no se publican, por lo que no hay referencia exacta para comparar.
- Licencia MIT, heredada del modelo base; no constan restricciones adicionales de uso comercial.
- Repositorio creado el 12 de diciembre de 2026 y con 127 descargas; no hay evidencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/spelling-correction-english-base-ONNX
- Modelo base: https://huggingface.co/oliverguhr/spelling-correction-english-base
- No se aportan otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
