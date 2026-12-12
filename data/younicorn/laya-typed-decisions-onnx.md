# Younicorn/laya-typed-decisions-ONNX

## Resumen

laya-typed-decisions-ONNX es una distribucion en formato ONNX del modelo convaiinnovations/laya-typed-decisions, publicada por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de una conversion a grafos ONNX del modelo base, empaquetada con multiples precisiones en un unico repositorio bajo la convencion de nombres `onnx/{componente}_{precision}.onnx`, con los pesos externos almacenados en ficheros `*.onnx_data` adyacentes. El objetivo es permitir que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) cargue el modelo directamente sin necesidad de conversion previa.

La relevancia de esta publicacion reside en la bateria de precisiones disponibles: desde fp16 completo hasta variantes de cuantizacion dinamica propietarias denominadas "Youni Dynamic" (yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16), que ofrecen tamanos entre 302 MB y 847 MB con distintos niveles de fidelidad respecto al grafo float32 de referencia. Esto permite desplegar el modelo en entornos muy diversos, desde GPU de consumo hasta CPU y WebAssembly.

La informacion disponible sobre el modelo subyacente es escasa: la model card no detalla la arquitectura, el numero de parametros, la longitud de contexto ni los idiomas soportados. El tag `modernbert` sugiere que el modelo base emplea la arquitectura ModernBERT, pero este dato no se confirma de forma explicita en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `modernbert` sugiere ModernBERT, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, yd-q4mf16 (4,85 bits), yd-q4sf16 (4,5 bits), yd-q4xf16 (5,3 bits), yd-q8mf16 (8,4 bits), yd-q8xf16 (9,0 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base convaiinnovations/laya-typed-decisions. El tag `modernbert` asociado a esta distribucion apunta a la familia ModernBERT, un transformer encoder con attention lineal y RoPE, pero la model card no lo confirma ni aporta detalles sobre capas, dimensiones ocultas o mecanismo de atencion. Tampoco se documentan los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion "Youni Dynamic", que asigna precision de forma dinamica por grafo alcanzando medias de 4,5 a 9,0 bits, y la organizacion del repositorio en multiples grafos ONNX con pesos externos. Los grafos float32 de referencia no se publican; las variantes que perdian calidad fueron eliminadas y no aparecen listadas. Las precisiones mxfp4, fp8 e int16 se mencionan como no medidas en sus condiciones propias (hardware FP4/FP8, NPU), por lo que no figuran en la tabla de precisiones.

## Capacidades

- No se documentan capacidades especificas del modelo en la informacion disponible.
- El nombre "typed-decisions" sugiere una funcion de clasificacion o decision estructurada, pero no se confirma en la model card.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan modos especiales (thinking, vision, audio).
- La distribucion ONNX garantiza portabilidad de ejecucion via ONNX Runtime en Python, C++, C# y transformers.js.

## Casos de uso

- Despliegue en navegador: las variantes de cuantizacion de 302 a 506 MB pueden ejecutarse en WebAssembly o WebGPU mediante transformers.js, lo que permite integrar el modelo en aplicaciones web sin backend dedicado.
- Inferencia en CPU sin GPU: las variantes yd-q4sf16 y yd-q4mf16, de 302 y 320 MB respectivamente, estan disenadas para ejecutarse en CPU, lo que facilita el despliegue en servidores sin acelerador hardware.
- Integracion en aplicaciones .NET o C++: al distribuirse como grafos ONNX con pesos externos, cualquier programa con ONNX Runtime puede cargarlos directamente, lo que simplifica la integracion en entornos empresariales no basados en Python.
- Prototipado rapido con GPU de consumo: la variante fp16 de 847 MB cabe holgadamente en una RTX 4070 Ti de 12 GB y permite validar el comportamiento del modelo antes de optar por cuantizaciones mas agresivas.
- Evaluacion comparativa de precisiones: el repositorio permite medir la fidelidad de cada cuantizacion respecto a float32 (cosine similarity de 0,919 a 1,000) y elegir el equilibrio adecuado entre tamano y calidad para un caso concreto.
- Distribucion de modelos en entornos con ancho de banda limitado: las variantes de menor tamano (302-343 MB) reducen el coste de descarga y almacenamiento frente a los 847 MB de fp16.

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad respecto al grafo float32 (cosine similarity sobre entradas reales) y tamanos, pero no proporciona cifras de velocidad ni de VRAM para ninguna precision, pese a mencionar que se midieron en una RTX 4070 Ti con ONNX Runtime 1.29 y CUDA.

| Precision | Tamano | Fidelidad a float32 | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 847 MB | 1,000 | no disponible | no disponible |
| q8f16 | 506 MB | 1,000 | no disponible | no disponible |
| yd-q4mf16 | 320 MB | 0,942 | no disponible | no disponible |
| yd-q4sf16 | 302 MB | 0,919 | no disponible | no disponible |
| yd-q4xf16 | 343 MB | 0,951 | no disponible | no disponible |
| yd-q8mf16 | 477 MB | 1,000 | no disponible | no disponible |
| yd-q8xf16 | 506 MB | 1,000 | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de pesos, fp16 (847 MB) requiere al menos ~1 GB de VRAM, y las variantes q4 (302-343 MB) caben en menos de 1 GB.
- GPU recomendadas: la model card cita mediciones en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: si, todas las precisiones caben en cualquier GPU de consumo con 4 GB o mas de VRAM; las variantes q4 y q8 estan disenadas tambien para CPU y WebAssembly.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js); compatible con WebGPU y wasm segun la tabla de precisiones.
- Latencia y throughput: no disponibles; la model card menciona que se midieron pero no incluye las cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de arquitectura, parametros ni rendimiento del modelo base ni de alternativas comparables, por lo que no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base.
- No se dispone de informacion sobre el riesgo de alucinacion, al no conocerse la tarea ni el dominio de entrenamiento.
- Se desconocen las limitaciones de contexto e idioma.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se detallan restricciones adicionales.
- Los grafos float32 de referencia no se publican, lo que impide verificar de forma independiente la fidelidad declarada de las cuantizaciones.
- Las variantes mxfp4, fp8 e int16 se mencionan pero no se incluyen en la tabla de precisiones ni se miden en sus condiciones propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se confirma la arquitectura ni el proposito del modelo base; el uso en produccion requeriria validacion adicional contra la model card original de convaiinnovations/laya-typed-decisions.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/laya-typed-decisions-ONNX
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
