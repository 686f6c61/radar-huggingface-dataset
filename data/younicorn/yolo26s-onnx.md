# Younicorn/yolo26s-ONNX

## Resumen

yolo26s-ONNX es un repositorio de grafos ONNX del modelo de deteccion de objetos yolo26s, publicado por el usuario Younicorn. No se trata de un modelo de lenguaje, sino de una exportacion de un modelo de vision por computador de la familia YOLO (Ultralytics) a formato ONNX, con dos precisiones disponibles: fp16 y fp32. El repositorio agrupa todos los grafos en un unico lugar con pesos externos (`.onnx_data`), de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo resuelve la tarea de deteccion de objetos sobre imagenes, con un tamano de repositorio de 0,1 GB y pesos que van de 20 MB (fp16) a 39 MB (fp32). Su relevancia radica en la portabilidad: al estar exportado a ONNX, puede ejecutarse en GPU, CPU, WebGPU y WASM sin depender del ecosistema PyTorch, lo que facilita el despliegue en entornos de produccion y en el navegador.

La licencia es AGPL-3.0, heredada del modelo original de Ultralytics, lo que condiciona su uso en productos propietarios. El modelo fue creado el 12 de diciembre de 2026 y actualizado el 14 de diciembre de 2026, con 54 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (red neuronal convolucional de deteccion de objetos, familia yolo26s de Ultralytics); no disponible el detalle interno exacto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (variantes que perdian calidad o no aportaban se eliminaron) |
| Idiomas soportados | no disponible (modelo de vision, sin idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a yolo26s, un detector de objetos de la familia YOLO distribuido por Ultralytics. El repositorio no describe la arquitectura interna ni los datos de entrenamiento; se limita a publicar los grafos ONNX derivados del modelo original `yolo26s.pt`. No se dispone de informacion sobre el numero de tokens, composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO (no aplicables a un detector de vision).

La innovacion tecnica destacable es la exportacion a ONNX con pesos externos y la inclusion de dos precisiones (fp16 y fp32) en un mismo repositorio, con mediciones de fidelidad (similitud coseno respecto al grafo fp32) y rendimiento en un entorno concreto (NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El grafo fp32 se publica como referencia de la que se construyen los demas.

## Capacidades

- Deteccion de objetos sobre imagenes (tarea principal del modelo, evaluada en coco-val).
- Ejecucion en GPU, CPU, WebGPU y WASM mediante ONNX Runtime.
- Carga directa desde Python, C++, C#, transformers.js y cualquier programa compatible con ONNX Runtime.
- Precision fp16 (pesos y computo en float16) y fp32 (pesos y computo en float32).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Deteccion de objetos en aplicaciones web: los grafos ONNX pueden cargarse con transformers.js o WebGPU directamente en el navegador, lo que permite ejecutar deteccion en el cliente sin backend, con un peso de 20 MB en fp16.
- Despliegue en produccion con ONNX Runtime: al no depender de PyTorch, el modelo se integra en servicios C++, C# o Python con una huella de memoria de 295 MB (fp16) o 381 MB (fp32) en carga ligera, adecuado para contenedores y entornos embebidos.
- Procesamiento de video en tiempo real en GPU: con 36,7 imagenes/s en fp16 sobre una RTX 4070 Ti, es viable para pipelines de analisis de video con deteccion por fotograma.
- Analisis de imagenes en CPU: la precision fp32 alcanza 49,0 imagenes/s en el entorno medido, lo que permite deteccion en servidores sin GPU.
- Integracion en aplicaciones de escritorio: al cargarse desde C# o C++, encaja en herramientas de escritorio que necesitan deteccion local sin servicios en la nube.
- Prototipado rapido de pipelines de vision: el repositorio incluye el grafo fp32 de referencia y el fp16, lo que facilita comparar fidelidad y rendimiento antes de elegir una precision para produccion.
- Sistemas de conteo o localizacion de objetos en entornos con recursos limitados: el tamano de 20 MB en fp16 y la ejecucion en WASM permiten desplegar en dispositivos con poca memoria.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones propias del autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas respecto al grafo fp32 sobre entradas reales (1 = identico). El tamano es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos). La memoria es la que ocupa el proceso en carga ligera.

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 20 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 71,28 % · detection coco-val-agreement: agreement 90,70 % | 36,7 imagenes/s (GPU) | 295 MB |
| fp32 | 39 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 69,26 % | 49,0 imagenes/s (GPU) | 381 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica VRAM especifica; la memoria del proceso en carga ligera es de 295 MB (fp16) y 381 MB (fp32), que es una cota inferior, ya que un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: si, con 295-381 MB de memoria de proceso es compatible con practicamente cualquier GPU consumer; el autor lo valido en una RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU y WASM; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 36,7 imagenes/s en fp16 (GPU) y 49,0 imagenes/s en fp32 (GPU) en el entorno medido; no se publican latencias por imagen ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia, el propio repositorio compara sus dos precisiones:

| Modelo | Precision | Tamano | Calidad (coco-val f1) | Velocidad (GPU) | Memoria | Licencia |
|---|---|---|---|---|---|---|
| yolo26s-ONNX | fp16 | 20 MB | 71,28 % | 36,7 imagenes/s | 295 MB | AGPL-3.0 |
| yolo26s-ONNX | fp32 | 39 MB | 69,26 % | 49,0 imagenes/s | 381 MB | AGPL-3.0 |

No se conocen en la informacion disponible alternativas como yolo11, yolo12 u otros detectores exportados a ONNX con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un detector entrenado sobre coco-val, su rendimiento fuera de las clases de COCO no esta documentado.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, con un f1 de 71,28 % en fp16 y 69,26 % en fp32 sobre coco-val.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no se documentan limitaciones de resolucion de entrada ni de dominio.
- Restricciones de licencia: AGPL-3.0, heredada de Ultralytics; el uso comercial en productos propietarios requiere cumplir con las obligaciones de la AGPL (distribucion del codigo fuente bajo la misma licencia), lo que puede ser un caveat importante para produccion.
- Caveats para produccion: las mediciones de velocidad y memoria se hicieron en un unico entorno (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo. Las variantes que perdian calidad o no aportaban se eliminaron, por lo que solo existen fp16 y fp32.
- El repositorio no documenta la arquitectura interna, el numero de parametros ni el proceso de entrenamiento, lo que limita la evaluacion tecnica en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-ONNX
- Modelo original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26s.pt
