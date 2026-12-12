# Younicorn/parakeet-tdt-0.6b-v3-ONNX

## Resumen

Younicorn/parakeet-tdt-0.6b-v3-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) nvidia/parakeet-tdt-0.6b-v3, publicado por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion y cuantizacion del checkpoint original de NVIDIA a grafos ONNX ejecutables por cualquier runtime compatible (Python, C++, C#, transformers.js). El repositorio empaqueta once variantes de precision en un unico lugar, con nombres del tipo `onnx/{componente}_{precision}.onnx` y pesos externos en ficheros `*.onnx_data`.

El modelo base es un sistema ASR de la familia Parakeet con arquitectura TDT (Token-and-Duration Transducer) y aproximadamente 0,6 mil millones de parametros. La tarea es transcripcion de voz a texto, no generacion de lenguaje general: el modelo consume audio y produce texto transcrito. La relevancia de esta publicacion radica en que ofrece alternativas cuantizadas (desde 488 MB hasta 1.255 MB) que reducen considerablemente el peso frente a un checkpoint en punto flotante, con niveles de fidelidad respecto al grafo float32 documentados por el autor.

El repositorio tiene 7,2 GB de tamano total, licencia cc-by-4.0 (heredada del modelo base) y fue creado y actualizado en diciembre de 2026. No registra descargas ni likes en el momento de la consulta. La informacion disponible no incluye detalles sobre el entrenamiento original, los idiomas soportados ni resultados de benchmarks en tareas ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), segun el nombre del modelo base |
| Parametros totales | aproximadamente 0,6 mil millones (0.6b, segun el identificador) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4, q4f16, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (grafos con pesos externos en `*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base nvidia/parakeet-tdt-0.6b-v3, un transductor TDT para reconocimiento del habla. La model card de esta distribucion no aporta detalles sobre el entrenamiento original: no se indica el numero de horas de audio, la composicion del dataset, ni si hubo etapas de ajuste fino o RLHF. Tampoco se documentan innovaciones de decodificacion mas alla de lo que implica el esquema transducer.

La aportacion tecnica de este repositorio es la conversion a ONNX y la cuantizacion en multiples precisiones. El autor publica once variantes construidas a partir de un grafo float32 de referencia que no se distribuye. Incluye cuantizaciones estaticas (int8 W8A8, int16 A16W8), de punto flotante reducido (fp16, q4, q4f16, q8f16) y una familia propia denominada "Youni Dynamic" con precisiones medias variables: yd-q4mf16 (4,85 bits), yd-q4sf16 (4,5 bits), yd-q4xf16 (5,3 bits), yd-q8mf16 (8,4 bits) y yd-q8xf16 (9,0 bits), todas con computo en float16. La calidad se mide como fidelidad al float32 mediante similitud coseno de las salidas sobre entradas reales.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) mediante arquitectura transducer TDT.
- Ejecucion en multiples backends ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU (CUDA), WebGPU, NPU, TensorRT, CPU y wasm segun la precision elegida.
- Variantes CPU-only (q4) y variantes para NPU (int16, int8).
- Variantes ligeras para navegador (q4f16, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo especializado en ASR.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio en texto y las variantes q4f16 (488 MB) o q8f16 (755 MB) permiten ejecutarlo en GPU de consumo o en el navegador via WebGPU, sin depender de servicios en la nube.
- Subtitulado de video en pipelines de produccion: la variante fp16 (1.255 MB) ofrece fidelidad 1.000 respecto al float32 y puede integrarse en flujos con ONNX Runtime y CUDA para generar subtitulos con la menor perdida de calidad posible.
- Procesamiento por lotes en servidores CPU: la variante q4 (657 MB) esta pensada para CPU y reduce requisitos de memoria, adecuada para transcripcion masiva de archivos de audio en infraestructura sin GPU.
- Despliegue en dispositivos con NPU: las variantes int16 e int8 (895 MB) estan orientadas a aceleradores neuronales y a TensorRT, utiles en equipos de borde con aceleracion dedicada.
- Aplicaciones web de dictado o busqueda por voz: las variantes wasm-compatibles (q8f16, yd-q8mf16, yd-q8xf16) permiten ejecutar la transcripcion en el cliente sin enviar audio a un servidor.
- Integracion en aplicaciones de escritorio o moviles con C# o C++: al ser grafos ONNX estandar con pesos externos, cualquier programa con ONNX Runtime puede cargarlos directamente, lo que facilita incrustar ASR en productos nativos.
- Prototipado rapido en Python: transformers.js y ONNX Runtime en Python permiten cargar el grafo y validar la transcripcion antes de elegir la precision definitiva para produccion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks ASR (WER, MASE u otras metricas de tarea) sobre datasets. Solo documenta la fidelidad de cada variante cuantizada respecto al grafo float32, medida como similitud coseno de las salidas sobre entradas reales, y el tamano de cada grafo. Las columnas de velocidad y VRAM aparecen vacias en la tabla proporcionada.

| Precision | Tamano | Plataformas | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 1.255 MB | GPU, WebGPU | 1.000 |
| int16 | 895 MB | NPU | 0.998 |
| int8 | 895 MB | NPU, TensorRT, CPU | 0.975 |
| q4 | 657 MB | CPU | 0.950 |
| q4f16 | 488 MB | GPU, WebGPU | 0.964 |
| q8f16 | 755 MB | GPU, wasm | 0.999 |
| yd-q4mf16 | 526 MB | GPU, CPU, wasm | 0.972 |
| yd-q4sf16 | 503 MB | GPU, CPU, wasm | 0.969 |
| yd-q4xf16 | 557 MB | GPU, CPU, wasm | 0.983 |
| yd-q8mf16 | 764 MB | GPU, CPU, wasm | 0.999 |
| yd-q8xf16 | 801 MB | GPU, CPU, wasm | 0.999 |

El autor indica que las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU. No se han publicado resultados de benchmarks de tarea (WER) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la tabla de la model card deja vacias las columnas de VRAM y velocidad. Como referencia de orden de magnitud, el grafo mayor (fp16, 1.255 MB) requiere al menos esa cantidad de memoria para los pesos, mas el espacio de activaciones y el audio de entrada.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB); las variantes fp16, q4f16, q8f16 y la familia yd-*f16 estan pensadas para GPU con CUDA o WebGPU.
- Cabe en GPU de consumo: si, las variantes de 488 a 801 MB son aptas para GPUs de consumo con suficiente memoria libre; la variante q4 (657 MB) esta orientada a CPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; soporte de CUDA, TensorRT, WebGPU, NPU, wasm y CPU segun la precision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/parakeet-tdt-0.6b-v3-ONNX | ~0,6 B | no disponible | ONNX (11 precisiones) | cc-by-4.0 | Distribucion cuantizada del modelo de NVIDIA |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | checkpoint original (no detallado) | cc-by-4.0 | Modelo base; esta distribucion deriva de el |
| Otras alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento ASR del modelo ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base ni del proceso de cuantizacion; no hay informacion sobre sesgos de acento, genero o dialecto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en ASR, los errores se manifiestan como sustituciones, omisiones o inserciones de palabras, cuyo impacto no se cuantifica aqui.
- La fidelidad de las variantes agresivas es limitada: q4 alcanza 0,950 y q4f16 0,964 respecto al float32, lo que implica degradacion medible en la salida.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir la fidelidad declarada sin el.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia cc-by-4.0: permite uso comercial con atribucion; conviene verificar las condiciones del modelo base de NVIDIA antes de desplegar.
- El repositorio no registra descargas ni likes, y el autor no es el desarrollador original del modelo; la trazabilidad de la conversion no esta documentada mas alla de la model card.
- Algunas variantes (mxfp4, fp8, int16) no incluyen mediciones de velocidad ni VRAM, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/parakeet-tdt-0.6b-v3-ONNX
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
