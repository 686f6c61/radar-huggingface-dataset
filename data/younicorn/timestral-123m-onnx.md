# Younicorn/timestral-123m-ONNX

## Resumen

timestral-123m-ONNX es la distribucion en formato ONNX del modelo de series temporales mistralai/Timestral-123M, publicado por el usuario Younicorn. Se trata de un modelo fundacional de prediccion de series temporales (time-series forecasting) de 123 millones de parametros, convertido a grafos ONNX con dos precisiones seleccionadas: fp16 y una cuantizacion dinamica propietaria denominada yd-q8mbf16 (8,4 bits de media con computo en bfloat16). El repositorio empaqueta todos los grafos y sus pesos externos (*.onnx_data) en un unico lugar para que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) los cargue directamente, incluido el navegador mediante WebGPU o WASM.

La relevancia de esta distribucion radica en que elimina la dependencia del framework original y facilita el despliegue en entornos heterogeneos: desde servidores con CUDA hasta navegadores web, pasando por CPU sin aceleracion. El autor reporta mediciones propias de fidelidad, velocidad y memoria sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29, lo que permite estimar el coste de despliegue con datos concretos. El modelo hereda la licencia mistral-modified-mit del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de series temporales mistralai/Timestral-123M) |
| Parametros totales | 123 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (float16) y yd-q8mbf16 (Youni Dynamic, 8,4 bits de media, computo bfloat16) |
| Idiomas soportados | no disponible (tarea numerica de series temporales, no de texto) |
| Licencia | mistral-modified-mit (licencia "other" en Hugging Face) |
| Formato de pesos | ONNX con pesos externos (*.onnx_data); grafo fp32 de referencia no publicado |
| Tamano del repositorio | 1,0 GB |
| Libreria | onnx |
| Pipeline | time-series-forecasting |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mistralai/Timestral-123M ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de conversion y optimizacion realizado por el autor de esta distribucion: se parte de los grafos float32 de referencia (no publicados) y se generan variantes en fp16 y en yd-q8mbf16. Segun la model card, las variantes que perdian calidad o no aportaban ganancias fueron eliminadas y no se listan.

La cuantizacion yd-q8mbf16 ("Youni Dynamic") emplea 8,4 bits en promedio con computo en bfloat16, lo que reduce el tamano del modelo de 246 MB (fp16) a 137 MB manteniendo una fidelidad alta frente al grafo float32: la similitud coseno de las salidas se situa en torno a 0,66-0,67 de MASE en m4-hourly y 1,33 en tourism-monthly, practicamente identicas a las de fp16. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de series temporales (forecasting) como tarea principal, con evaluacion en los conjuntos m4-hourly y tourism-monthly.
- Ejecucion en multiples entornos mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de aceleracion en GPU (CUDA), CPU y navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior).
- Dos niveles de precision seleccionables: fp16 (mayor fidelidad, mayor tamano) y yd-q8mbf16 (menor tamano y memoria, solo CUDA).
- No consta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues, dado que el modelo opera sobre datos numericos de series temporales y no sobre texto.

## Casos de uso

- Prediccion de demanda en retail: el modelo puede generar pronosticos de series horarias o mensuales (como las del conjunto m4-hourly) para planificacion de inventario, con un throughput de 445,9 series/s en GPU en fp16, lo que permite procesar catalogos completos en minutos.
- Planificacion turistica y estacional: el rendimiento medido en tourism-monthly (MASE 1,33) lo hace adecuado para pronosticar llegadas de visitantes o ingresos por temporada en destinos con patrones estacionales.
- Despliegue en navegador para herramientas de analisis: mediante onnxruntime-web con WebGPU o WASM, una aplicacion web puede ejecutar pronosticos localmente sin enviar datos sensibles al servidor, usando el grafo fp16 de 246 MB.
- Integracion en pipelines de datos en C++ o C#: los grafos ONNX con pesos externos se cargan directamente en aplicaciones de escritorio o servicios backend sin dependencias de Python, util en entornos industriales con requisitos de latencia estrictos.
- Pronostico en dispositivos con recursos limitados: la variante yd-q8mbf16 (137 MB, 387 MB de memoria en carga ligera) permite ejecutar el modelo en GPUs de gama media o entornos con restricciones de memoria, manteniendo un MASE de 0,67 en m4-hourly.
- Monitorizacion de metricas operativas: con 509,4 series/s en GPU en la variante cuantizada, el modelo puede pronosticar metricas de infraestructura (trafico, consumo, latencia) en tiempo casi real para sistemas de alerta temprana.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 (1 = identico) y el MASE (menor es mejor).

| Precision | Tamano | Ejecucion | MASE m4-hourly | MASE tourism-monthly | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 246 MB | GPU, CPU, WebGPU, WASM | 0,66 | 1,33 | 445,9 series/s (GPU) | 561 MB |
| yd-q8mbf16 | 137 MB | CUDA | 0,67 | 1,33 | 509,4 series/s | 387 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 561 MB de memoria de proceso en carga ligera para fp16 y 387 MB para yd-q8mbf16; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midio sobre una RTX 4070 Ti (12 GB), pero el consumo de memoria permite GPUs consumer de gama media y baja; yd-q8mbf16 requiere CUDA.
- Cabe en GPU consumer: si, con margen amplio en cualquier GPU con al menos 1 GB de VRAM libre para fp16; fp16 tambien ejecuta en CPU, WebGPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o superior para navegador (importar onnxruntime-web/webgpu con executionProviders: ["webgpu"]; el import plano de onnxruntime-web usa un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16), transformers.js.
- Latencia y throughput: 445,9 series/s en GPU con fp16 y 509,4 series/s con yd-q8mbf16, medidos en una RTX 4070 Ti; no se reportan datos de latencia por serie ni de rendimiento en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia interna, las dos variantes publicadas se comparan entre si:

| Variante | Tamano | Precision | MASE m4-hourly | Velocidad | Memoria | Plataformas |
|---|---|---|---|---|---|---|
| fp16 | 246 MB | float16 | 0,66 | 445,9 series/s | 561 MB | GPU, CPU, WebGPU, WASM |
| yd-q8mbf16 | 137 MB | 8,4 bits media, computo bfloat16 | 0,67 | 509,4 series/s | 387 MB | CUDA |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero los pronosticos pueden degradarse fuera de la distribucion de los datos de entrenamiento del modelo base, que no se documenta.
- Limitaciones de contexto o idioma: no se especifica ventana de contexto ni idiomas; la tarea es numerica y los conjuntos de evaluacion son m4-hourly y tourism-monthly, por lo que el rendimiento en otras frecuencias o dominios no esta garantizado.
- Restricciones de licencia: mistral-modified-mit, la licencia del modelo base; es necesario revisar sus terminos en el enlace del modelo base antes de un uso comercial.
- Caveats para produccion: los grafos float32 de referencia no se publican, por lo que la fidelidad solo puede verificarse frente a las metricas reportadas por el autor; yd-q8mbf16 solo ejecuta en CUDA; en navegador, versiones de onnxruntime-web anteriores a 1.30 o el import plano de WebGPU pueden producir salidas incorrectas con algunos grafos fp16; las mediciones de velocidad y memoria se tomaron en un unico equipo (RTX 4070 Ti e i7-8700K) y pueden variar en otro hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/timestral-123m-ONNX
- Modelo base: https://huggingface.co/mistralai/Timestral-123M
- Licencia (enlace indicado en la model card): https://huggingface.co/mistralai/Timestral-123M
