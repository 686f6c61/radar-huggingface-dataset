# Younicorn/yolo26s-obb-ONNX

## Resumen

Younicorn/yolo26s-obb-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO26s-OBB, un detector de objetos orientados (oriented bounding boxes, OBB) de la familia Ultralytics YOLO. El autor, Younicorn, publica en un unico repositorio las distintas precisiones del modelo convertidas a formato ONNX, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente sin necesidad de conversion previa. El repositorio incluye tanto los grafos como los pesos externos asociados (`*.onnx_data`).

El modelo resuelve la deteccion de objetos con cajas delimitadoras rotadas, una tarea habitual en imagenes aereas y de satelite, donde los objetos (barcos, aviones, vehiculos, edificios) aparecen con orientaciones arbitrarias y las cajas alineadas a los ejes no son adecuadas. La variante s corresponde a la escala pequena de la familia YOLO26, con un tamano de repositorio de 0,1 GB.

La relevancia actual del repositorio radica en su caracter practico: ofrece el modelo en formato ONNX listo para produccion, con metricas de velocidad y VRAM medidas sobre una NVIDIA RTX 4070 Ti, lo que facilita la evaluacion del despliegue en hardware de consumo. La informacion disponible es limitada en cuanto a arquitectura interna, datos de entrenamiento y benchmarks de precision, que no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s-OBB (detector de objetos orientados de Ultralytics), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16 (variantes con perdida de calidad fueron eliminadas; mxfp4, fp8 e int16 no tienen metricas publicadas) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO26s-OBB, un detector de objetos de la familia YOLO de Ultralytics especializado en cajas delimitadoras orientadas. El repositorio no describe la arquitectura interna (backbone, neck, cabeza de deteccion) ni los datos de entrenamiento empleados para producir el checkpoint original `yolo26s-obb.pt`. Tampoco se detalla si hubo tecnicas de aumento de datos, entrenamiento con datasets aereos especificos (por ejemplo DOTA) o procesos de destilacion.

La innovacion tecnica del repositorio es la exportacion multi-precision a ONNX: se publica el grafo float32 como referencia y, a partir de el, la variante float16, con pesos externos adjuntos. Las variantes que perdian calidad fueron descartadas y no se listan. La model card indica que la calidad de fp16 se mide como fidelidad al grafo float32 (similitud coseno de las salidas sobre entradas reales), alcanzando un 100,00 % en la tarea vision aerial-obb.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) en imagenes, especialmente en escenarios aereos y de satelite.
- Inferencia en CPU, GPU y WebGPU segun la precision: fp32 funciona en CPU, GPU y WebGPU; fp16 en GPU y WebGPU.
- Carga directa desde cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion con pesos externos (`*.onnx_data`) junto al grafo ONNX.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje, por tratarse de un modelo de vision.
- Soporte multilingue: no disponible (no aplica).

## Casos de uso

- Deteccion de barcos y vehiculos en imagenes de satelite: el modelo devuelve cajas orientadas que se ajustan a la orientacion real de los objetos, algo que las cajas alineadas a los ejes no logran en puertos y carreteras.
- Analisis de imagenes aereas con drones: integracion del grafo ONNX en pipelines de fotogrametria para localizar aeronaves, edificios o infraestructuras con orientacion arbitraria.
- Despliegue en aplicaciones web con WebGPU: la variante fp32 puede ejecutarse en el navegador mediante ONNX Runtime Web, habilitando inferencia en cliente sin backend.
- Procesamiento en el borde (edge) con CPU: la variante fp32 permite inferencia en dispositivos sin GPU dedicada, util para estaciones de campo.
- Integracion en aplicaciones de escritorio en C++ o C#: al ser ONNX estandar, se puede enlazar con ONNX Runtime en aplicaciones nativas de inspeccion industrial.
- Prototipado rapido en Python: cargar el grafo fp16 en ONNX Runtime con GPU para evaluar el rendimiento antes de comprometerse con un despliegue mayor.
- Evaluacion comparativa de precisiones: el repositorio permite medir fidelidad y velocidad entre fp32 y fp16 sobre el mismo modelo, facilitando la eleccion de compromiso calidad/rendimiento.

## Benchmarks y rendimiento

La model card proporciona metricas de precision, velocidad y VRAM medidas sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Plataformas | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp32 | 40 MB | CPU, GPU, WebGPU | referencia | no disponible | no disponible |
| fp16 | 20 MB | GPU, WebGPU | fidelidad 100,00 % (vision aerial-obb) | 44,2 items/s | 291 MB |

No se han publicado resultados de benchmarks de precision de deteccion (mAP, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para fp16: 291 MB medidos en RTX 4070 Ti; cabe holgadamente en cualquier GPU de consumo moderna.
- VRAM para fp32: no disponible en la model card, aunque el tamano del grafo (40 MB) sugiere un consumo muy inferior a 1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la medicion de referencia se hizo en RTX 4070 Ti (12 GB). Para fp32 tambien es viable CPU y WebGPU.
- Cabe en GPU de consumo: si, incluidas tarjetas con 4 GB o menos de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU), transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision ONNX).
- Latencia y throughput: 44,2 items/s en fp16 sobre RTX 4070 Ti con ONNX Runtime 1.29. No se publican cifras para fp32 ni para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo26s-obb-ONNX | no disponible | no aplica | 44,2 items/s (fp16, RTX 4070 Ti) | AGPL-3.0 | Hugging Face |
| YOLO26s-OBB (.pt original) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics assets |
| Otras variantes YOLO-OBB de Ultralytics | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks de precision para establecer una comparativa cuantitativa con alternativas; la comparativa se limita al formato de distribucion (ONNX multi-precision frente a checkpoint PyTorch) y a la licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo; al ser un detector entrenado presumiblemente con datasets aereos, puede presentar sesgos hacia las clases y condiciones de iluminacion de dichos datasets.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos; no se publican metricas mAP que permitan acotar el riesgo.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios en red puede obligar a liberar el codigo del servicio; es un caveat importante para produccion.
- Solo se publican las precisiones fp32 y fp16; las variantes con perdida de calidad fueron eliminadas, por lo que no hay opciones cuantizadas de menor tamano verificadas.
- No se documentan los idiomas ni capacidades de lenguaje (no aplica), pero tampoco se detalla el dominio de entrenamiento ni las clases soportadas.
- La informacion sobre arquitectura interna, parametros y datos de entrenamiento es inexistente en la model card; la evaluacion tecnica queda limitada a las metricas de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-obb-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-obb.pt
- Repositorio Ultralytics: https://github.com/ultralytics/assets/releases/latest
