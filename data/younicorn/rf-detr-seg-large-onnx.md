# Younicorn/rf-detr-seg-large-ONNX

## Resumen

`Younicorn/rf-detr-seg-large-ONNX` es un repositorio de grafos ONNX del modelo de segmentacion de instancias `Roboflow/rf-detr-seg-large`, orientado a inferencia en produccion y en entornos heterogeneos (GPU, CPU, NPU y navegador). Lo publica el usuario Younicorn y no es un entrenamiento nuevo, sino una conversion con cuantizacion del modelo base de Roboflow, con licencia Apache 2.0. El pipeline declarado es `image-segmentation` y la libreria, `onnx`.

Su relevancia radica en que empaqueta en un mismo repositorio cinco precisiones (`fp32`, `fp16`, `int16`, `int8` y `q8`), cada una con pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. El peso de cada variante va de 131 MB en `fp32` a 36 MB en `q8`, lo que permite elegir entre fidelidad y recursos segun el destino.

El modelo base pertenece a la familia RF-DETR de Roboflow en su variante de segmentacion y tamano "large". No se dispone de datos publicados sobre numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion y segmentacion (RF-DETR, familia DETR); grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | `fp32` (float32), `fp16` (float16), `int16` (activaciones int16 + pesos int8, A16W8), `int8` (W8A8 estatico), `q8` (int8 dinamico) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer del linaje DETR, y la variante `seg-large` amplia la salida con predicciones de mascaras por instancia, de modo que resuelve deteccion y segmentacion de instancias en una sola pasada. El repositorio no entrena el modelo: toma los pesos del modelo base de Roboflow y los exporta a ONNX en varias precisiones, incluyendo calibracion para las variantes int8 estaticas.

Los detalles de arquitectura interna, presupuesto de parametros, tamano de patch, resolucion de entrada, numero de tokens y datos de entrenamiento (volumen, composicion, uso de RLHF/DPO) no se recogen en la informacion disponible. Tampoco se documentan innovaciones tecnicas de inferencia como decodificacion especulativa.

La aportacion tecnica del repositorio es la ingenieria de conversion y cuantizacion, con metricas de fidelidad medidas frente al grafo float32:

| Precision | Tamano | Plataformas | Fidelidad (similitud coseno) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 131 MB | GPU, CPU, WebGPU, WASM | referencia | 54,6 runs/s (GPU) | 741 MB |
| `fp16` | 66 MB | GPU, CPU, WebGPU, WASM | 0,993 | 56,9 runs/s (GPU) | 457 MB |
| `int16` | 42 MB | NPU, CPU, WebNN, WASM | 0,970 | no medido | no medido |
| `int8` | 42 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,906 | 1,8 runs/s (CPU) | 219 MB |
| `q8` | 36 MB | CPU, WASM | 0,958 | 1,2 runs/s | 251 MB |

Las medidas se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, y en una CPU Intel i7-8700K para las precisiones pensadas para CPU. Una "run" corresponde a una llamada de todos los componentes sobre entradas registradas. La fidelidad es la similitud coseno de las salidas del grafo cuantizado frente a las del float32 sobre entradas reales (1 = identico). La memoria refleja el consumo del proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime la incrementan. Las variantes que perdian calidad o no aportaban nada fueron eliminadas del repositorio.

## Capacidades

- Deteccion de objetos con cajas delimitadoras delimitadas por instancia.
- Segmentacion de instancias (mascaras por objeto), no segmentacion semantica.
- Inferencia en ONNX Runtime desde Python, C++, C# y transformers.js.
- Ejecucion en navegador con onnxruntime-web 1.30 o superior, mediante los proveedores WebGPU y WASM.
- Ejecucion en CPU con las variantes `int8` y `q8`, y en NPU con `int16` e `int8`.
- Soporte de WebNN en las variantes `int16` e `int8`.
- Soporte de TensorRT en la variante `int8`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al tratarse de un modelo de vision.
- No se documentan capacidades de vision-lenguaje (VLM); el modelo no genera texto ni etiquetas en lenguaje natural.

## Casos de uso

- Inspeccion visual en linea de fabricacion: cargar `int8` o `fp16` en ONNX Runtime sobre GPU o NPU para detectar y segmentar defectos por instancia a 54-56 runs/s en GPU, lo que permite procesar cadenas a alta cadencia sin salir del entorno de ejecucion de produccion.
- Segmentacion en navegador para herramientas de anotacion o edicion: con onnxruntime-web 1.30 y el proveedor WebGPU, el grafo `fp16` (66 MB) o `fp32` (131 MB) corre en cliente sin enviar imagenes al servidor, util para flujos con privacidad.
- Procesamiento de imagenes aereas o de satelite para conteo de objetos y superficies por instancia: la salida de mascaras permite medir areas y contornos en aplicaciones de agricultura y urbanismo cuando el tamano del objeto es relevante, no solo su posicion.
- Pipelines de C++ o C# en sistemas embebidos y de escritorio: el formato ONNX con pesos externos se integra en aplicaciones nativas sin dependencias de Python, y las variantes `int16` e `int8` reducen a 42 MB la huella del modelo.
- Preprocesado en servidores sin GPU: con `int8` a 1,8 runs/s o `q8` a 1,2 runs/s y entre 219 y 251 MB de memoria, es viable un servicio interno de segmentacion de baja concurrencia o por lotes.
- Etiquetado asistido de datasets: generar mascaras iniciales en CPU sobre `q8` para su revision humana posterior, reduciendo el coste frente a anotacion manual desde cero.
- Control de calidad y analisis de imagenes medicas o de laboratorio de bajo riesgo: la segmentacion por instancia permite contar y delimitar celulas o particulas cuando se dispone de datos validados, siempre con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos del repositorio son los de fidelidad, velocidad y memoria de cada precision frente al grafo float32 recogidos en la tabla de especificaciones. No hay valores de mAP, IoU ni comparaciones con modelos de deteccion o segmentacion externos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los casos en las condiciones medidas ligeras; el proceso consume 741 MB con `fp32`, 457 MB con `fp16`, 219 MB con `int8` y 251 MB con `q8`. La memoria real crece con el tamano de lote y con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: las pruebas se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. No se documentan pruebas en A100, H100 ni otras gamas.
- Cabe en GPU de consumo: si, con facilidad; las variantes inferiores a 66 MB y los modelos con menos de 1 GB de consumo de proceso caben en cualquier GPU de consumo con CUDA, y las variantes cuantizadas estan pensadas para CPU y NPU.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; onnxruntime-web 1.30 o superior con proveedores WebGPU y WASM; WebNN en `int16` e `int8`; TensorRT en `int8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput medidos: `fp32` a 54,6 runs/s y `fp16` a 56,9 runs/s en GPU con CUDA; `int8` a 1,8 runs/s y `q8` a 1,2 runs/s en CPU (Intel i7-8700K). No hay medidas para `int16`.
- Requisitos de ejecucion en el grafo: cada componente se exporta como `onnx/{component}_{precision}.onnx` con sus `*.onnx_data` asociados; el decodificador puede cargarse fusionado o como par separado, pero no ambos en el mismo proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-large-ONNX | no disponible | no aplica | fidelidad 0,906-0,993 frente a fp32; 54,6-56,9 runs/s en GPU | Apache 2.0 | Hugging Face, ONNX (cinco precisiones) |
| Roboflow/rf-detr-seg-large | no disponible | no aplica | referencia float32 del modelo anterior | Apache 2.0 | Hugging Face |
| Otras variantes RF-DETR de Roboflow (deteccion) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia RF-DETR; no se dispone de datos de rendimiento ni de especificaciones de modelos de segmentacion de instancias de otras familias para esta ficha.

## Limitaciones y advertencias

- No hay datos de mAP, IoU ni evaluaciones de calidad de segmentacion; la fidelidad coseno solo mide el parecido con el grafo float32, no la precision frente a la verdad de campo.
- La variante `int8` estatica pierde calidad (0,906 de fidelidad) respecto a `fp16` (0,993); conviene validar su impacto en produccion antes de sustituir la referencia.
- En el import `onnxruntime-web` clasico, algunos grafos `fp16` producen salidas incorrectas con el proveedor WebGPU antiguo; es obligatorio importar `onnxruntime-web/webgpu` en la version 1.30 o superior para usar WebGPU.
- El rendimiento en CPU es bajo (1,2 a 1,8 runs/s) y puede no cubrir escenarios de tiempo real; el modelo esta optimizado para GPU, NPU o WASM acotado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero las atribuciones y el aviso de licencia deben conservarse.
- No se documentan sesgos, dominios de entrenamiento ni el comportamiento fuera de la distribucion de datos del modelo base; no se dispone de informacion sobre rendimiento con imagenes de dominios muy distintos.
- Al ser un grafico ONNX con pesos externos, el despliegue exige copiar los ficheros `*.onnx_data` junto a cada `.onnx`; omitirlos rompe la carga.
- No es un modelo de lenguaje: no interpreta instrucciones, no genera texto y no admite interaccion conversacional.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Younicorn/rf-detr-seg-large-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-large
- Perfil del autor: https://huggingface.co/Younicorn
- ONNX Runtime Web (para inferencia en navegador): no disponible en la informacion proporcionada
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada
