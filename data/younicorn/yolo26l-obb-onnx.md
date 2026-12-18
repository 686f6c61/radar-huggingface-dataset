# Younicorn/yolo26l-obb-ONNX

## Resumen

yolo26l-obb-ONNX es un paquete de grafos ONNX exportados a partir del modelo YOLO26l-OBB de Ultralytics, una red de deteccion de objetos orientados (oriented bounding boxes, OBB) pensada para localizar objetos con cajas rotadas en lugar de cajas alineadas a los ejes. El repositorio, publicado por el usuario Younicorn, agrupa en un unico lugar varias precisiones del mismo modelo (`fp32` y `fp16`), cada una en un fichero `onnx/{component}_{precision}.onnx` con sus pesos externos (`*.onnx_data`).

El interes practico del paquete es la portabilidad: al estar en formato ONNX, cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlo directamente, incluido el navegador mediante WebGPU o WASM. El modelo resuelve la deteccion de objetos orientados, una tarea relevante en imagenes aereas, satelitales o de escenas donde los objetos aparecen rotados (barcos, vehiculos, edificios).

El repositorio ocupa 0,2 GB y la model card reporta mediciones de velocidad, memoria y fidelidad en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de objetos YOLO (variante OBB, cajas orientadas); exportada a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de una red YOLO de la familia Ultralytics en su variante OBB (oriented bounding boxes), que predice cajas delimitadoras rotadas en lugar de rectangulos alineados a los ejes. El paquete no contiene el modelo original entrenado, sino sus grafos ONNX exportados a partir de `yolo26l-obb.pt`, publicado en los assets de releases de Ultralytics. El repositorio incluye dos precisiones: `fp32` (pesos y computo en float32, 103 MB) y `fp16` (pesos y computo en float16, 52 MB), ambas con pesos externos en ficheros `*.onnx_data` adyacentes.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas de entrenamiento en la informacion proporcionada. La model card indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan, y que el grafo float32 se publica como referencia a partir del cual se construyen las demas precisiones.

## Capacidades

- Deteccion de objetos orientados (OBB) en imagenes.
- Inferencia en GPU, CPU, WebGPU y WASM segun la precision.
- Carga directa desde cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion en navegador con onnxruntime-web 1.30 o posterior; WebGPU requiere importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`.
- Soporte de precision fp32 y fp16 con fidelidad medida frente al grafo float32.
- No disponible: generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues, vision multimodal o modo de razonamiento.

## Casos de uso

- Deteccion de objetos en imagenes aereas o satelitales: las cajas orientadas permiten localizar barcos, vehiculos o edificios con rotacion arbitraria, algo que las cajas alineadas a los ejes no representan bien.
- Analisis de escenas con objetos rotados en produccion: el modelo puede integrarse en un pipeline de vision por computador que consuma los grafos ONNX con ONNX Runtime en Python o C++.
- Aplicaciones web en el navegador: con onnxruntime-web 1.30 o posterior y el proveedor WebGPU, el modelo puede ejecutarse en cliente sin servidor, usando la precision fp16 (52 MB) para reducir la carga de descarga.
- Procesamiento en CPU sin GPU: las precisiones fp32 y fp16 pueden ejecutarse en CPU con ONNX Runtime, util para entornos sin acelerador dedicado.
- Despliegue en dispositivos con memoria limitada: la variante fp16 ocupa 52 MB de pesos y 383 MB de memoria de proceso en carga ligera, adecuada para entornos con restricciones.
- Integracion en aplicaciones .NET o C#: al ser ONNX, puede cargarse desde C# mediante ONNX Runtime sin depender de Python.
- Prototipado y evaluacion rapida: el grafo fp32 sirve como referencia de fidelidad para comparar otras precisiones o implementaciones.

## Benchmarks y rendimiento

La model card reporta mediciones de precision, velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 103 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 38,8 imagenes/s (GPU) | 537 MB |
| `fp16` | 52 MB | GPU, CPU, WebGPU, WASM | vision aerial-obb: fidelidad 100,00 % | 35,5 imagenes/s (GPU) | 383 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). La memoria corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. No se han publicado resultados de benchmarks estandar (mAP, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la memoria de proceso medida es de 537 MB (fp32) y 383 MB (fp16) en carga ligera.
- GPU recomendadas: la model card mide en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: si, la RTX 4070 Ti es una GPU de consumo y las precisiones medidas ocupan menos de 600 MB de memoria de proceso.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30 o posterior con WebGPU o WASM en navegador.
- Latencia y throughput: 38,8 imagenes/s (fp32) y 35,5 imagenes/s (fp16) en GPU RTX 4070 Ti; no se reportan cifras para CPU ni para WebGPU/WASM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El paquete corresponde a la variante OBB de YOLO26l de Ultralytics; no se incluyen metricas de otros modelos de deteccion orientada para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26l-obb-ONNX | no disponible | no disponible | 38,8 img/s (fp32, GPU); 35,5 img/s (fp16, GPU) | AGPL-3.0 | ONNX en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software que use el modelo; conviene revisar las implicaciones para uso comercial y distribucion.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la deteccion puede producir falsos positivos o cajas imprecisas segun la escena.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision, sin capacidades de lenguaje.
- La model card advierte que el import plano de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde algunos grafos `fp16` dan salidas incorrectas; para WebGPU hay que importar `onnxruntime-web/webgpu` (1.30 o posterior).
- Las mediciones de velocidad y memoria son de un entorno concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas memoria.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni metricas de precision (mAP) del modelo.
- El repositorio tiene 83 descargas y 0 likes en el momento de la consulta; es un paquete de terceros, no una publicacion oficial de Ultralytics.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-obb-ONNX
- Modelo original (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-obb.pt
- Repositorio de Ultralytics: https://github.com/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
