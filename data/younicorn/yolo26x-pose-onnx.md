# Younicorn/yolo26x-pose-ONNX

## Resumen

`yolo26x-pose-ONNX` es un repositorio de grafos ONNX derivados del modelo `yolo26x-pose.pt` de Ultralytics, orientado a la estimacion de poses (keypoints humanos) en imagenes. El autor, Younicorn, publica en un unico repositorio las distintas precisiones del modelo en formato ONNX con pesos externos (`*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente sin depender del ecosistema original de Ultralytics.

El modelo cubre la tarea de deteccion de personas y estimacion de puntos clave corporales, con dos precisiones publicadas: `fp16` (117 MB, pesos y computo en float16) y `fp32` (232 MB, referencia float32). El repositorio ocupa 0,4 GB en total. La relevancia practica reside en la portabilidad: al estar en ONNX, el mismo grafo puede ejecutarse en GPU, CPU, WebGPU y WASM, lo que facilita el despliegue en navegador, en dispositivos sin CUDA o en pipelines heterogeneos.

La licencia es AGPL-3.0, heredada del modelo original de Ultralytics, lo que condiciona el uso comercial y la distribucion. El modelo se publico en diciembre de 2026 y cuenta con 51 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion y estimacion de pose tipo YOLO (familia yolo26x-pose de Ultralytics); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (grafos ONNX; el repo incluye la etiqueta "quantized") |
| Idiomas soportados | no disponible (salida no linguistica: cajas y keypoints) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,4 GB |
| Tamano por grafo | fp16: 117 MB; fp32: 232 MB |
| Libreria | onnx |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de identificar el modelo como `yolo26x-pose` de Ultralytics y publicar sus grafos ONNX. Se trata, por tanto, de un modelo de vision por computador para deteccion de personas y estimacion de keypoints, no de un modelo de lenguaje. El repositorio contiene dos precisiones construidas a partir del mismo grafo float32 de referencia: `fp16` (pesos y computo en float16) y `fp32` (pesos y computo en float32). El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan.

No se proporcionan datos sobre el numero de tokens, composicion del dataset de entrenamiento, ni sobre si hubo etapas de ajuste como RLHF o DPO (no aplicables a un modelo de vision de este tipo). La unica metrica de fidelidad publicada es la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales: el grafo `fp16` alcanza una fidelidad del 100,00 % en la tarea `coco-pose`, y el `fp32` se toma como referencia. Las mediciones se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Capacidades

- Estimacion de pose humana: deteccion de personas y prediccion de keypoints corporales sobre imagenes, segun la tarea `coco-pose` mencionada en la model card.
- Ejecucion multiplataforma via ONNX Runtime: GPU con CUDA, CPU, WebGPU y WASM.
- Integracion en programas en Python, C++, C# y transformers.js, al ser grafos ONNX estandar con pesos externos.
- Dos precisiones seleccionables: `fp16` para menor huella y `fp32` como referencia de maxima fidelidad.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general ni audio; el modelo es especifico de pose estimation.

## Casos de uso

- Analisis de video deportivo: extraer keypoints por fotograma con el grafo `fp16` a unas 34,8 imagenes/s en GPU para calcular angulos articulares, velocidad de movimiento o tecnica de gesto en un pipeline de video.
- Monitorizacion de ergonomia en puestos de trabajo: ejecutar el grafo ONNX en CPU o WebGPU dentro de una aplicacion de escritorio o web para detectar posturas y emitir avisos, sin depender de CUDA.
- Aplicaciones web en el navegador: cargar el grafo `fp16` mediante ONNX Runtime Web o transformers.js y realizar estimacion de pose en cliente, evitando enviar imagenes a un servidor.
- Control por gestos en interfaces: integrar la salida de keypoints en una aplicacion C# o C++ para traducir posiciones de brazos y manos en eventos de interfaz.
- Analisis de aforo y comportamiento en retail: combinar la deteccion de personas con los keypoints para clasificar orientacion y actividad en grabaciones, usando el grafo `fp32` como referencia cuando la precision sea critica.
- Prototipado e investigacion en vision: emplear el grafo `fp32` como linea base reproducible en experimentos de pose estimation, comparando resultados con otras implementaciones gracias a la fidelidad documentada frente al modelo original.
- Despliegue en dispositivos sin GPU dedicada: usar la variante `fp16` en CPU o WASM con un consumo de memoria del proceso de 527 MB en carga ligera, segun las mediciones del autor.

## Benchmarks y rendimiento

La model card no publica metricas de precision del tipo AP o mAP sobre COCO; solo reporta fidelidad frente al grafo float32 y velocidad y memoria medidas en el hardware del autor.

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 117 MB | GPU, CPU, WebGPU, WASM | coco-pose: fidelidad 100,00 % | 34,8 imagenes/s (GPU) | 527 MB |
| fp32 | 232 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 34,3 imagenes/s (GPU) | 817 MB |

Condiciones de medida: NVIDIA RTX 4070 Ti (12 GB) con CUDA e Intel i7-8700K, ONNX Runtime 1.29. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no se publica un dato de VRAM dedicada; el autor reporta memoria del proceso de 527 MB con `fp16` y 817 MB con `fp32` en carga ligera.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti (12 GB); no se documentan requisitos minimos ni pruebas en A100, H100 u otras GPU.
- GPU de consumo: cabe con holgura en tarjetas de consumo como la RTX 4070 Ti citada; no se especifican modelos inferiores probados.
- Ejecucion en CPU, WebGPU y WASM: soportada segun la model card, con velocidades no publicadas para esas condiciones.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision ONNX).
- Latencia y throughput: 34,8 imagenes/s en GPU con `fp16` y 34,3 imagenes/s con `fp32`; sin datos de latencia por imagen ni de throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa se marca como no disponible. Como referencia cualitativa, el propio repositorio se define como una conversion a ONNX del modelo `yolo26x-pose.pt` de Ultralytics, de modo que el modelo original en formato PyTorch seria la alternativa directa; sin embargo, no se han publicado en esta ficha datos de parametros, contexto ni rendimiento de ese original para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26x-pose-ONNX | no disponible | no aplica | 34,8 img/s (fp16, GPU) | AGPL-3.0 | ONNX en Hugging Face |
| yolo26x-pose.pt (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | Release de Ultralytics |
| Otros modelos de pose | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o distribucion debe cumplir las obligaciones de copyleft de la AGPL, incluida la publicacion del codigo fuente modificado en los terminos que establece la licencia; es un caveat relevante para productos propietarios.
- La model card no documenta sesgos del modelo; al ser un estimador de pose entrenado sobre datos de personas, es previsible que herede sesgos de representacion del dataset original, aunque no se cuantifican.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen falsos positivos y keypoints erroneos en oclusiones, poses atipicas o imagenes de baja calidad; no se publican tasas de error.
- La fidelidad del 100,00 % de `fp16` se reporta sobre la tarea `coco-pose` y entradas reales, no como garantia universal en todos los dominios de imagen.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- Las mediciones de velocidad y memoria corresponden a un unico hardware (RTX 4070 Ti e i7-8700K) y a ONNX Runtime 1.29; en otros equipos o versiones del runtime los valores pueden variar.
- El repositorio tiene un historial minimo (51 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no existe validacion comunitaria extensa.
- Los pesos externos (`*.onnx_data`) deben acompanar al grafo ONNX; cargar solo el archivo `.onnx` sin los datos asociados provocara fallos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26x-pose-ONNX
- Modelo original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-pose.pt
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
