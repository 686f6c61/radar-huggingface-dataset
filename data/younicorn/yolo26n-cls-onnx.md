# Younicorn/yolo26n-cls-ONNX

## Resumen

yolo26n-cls-ONNX es un repositorio de grafos ONNX exportados del modelo de clasificación de imágenes Ultralytics `yolo26n-cls.pt`, la variante "nano" de la familia YOLO26 para clasificación. Lo publica el usuario Younicorn en Hugging Face bajo licencia AGPL-3.0, con dos precisiones (fp32 y fp16) y pesos externos (`*.onnx_data`) en una estructura `onnx/{component}_{precision}.onnx`.

El modelo resuelve la tarea de clasificación de imágenes (no detección ni segmentación) y su relevancia radica en que los grafos ONNX son portables: cualquier runtime de ONNX (Python, C++, C#, transformers.js, WebGPU o WASM en navegador) puede cargarlos directamente. Esto facilita desplegar clasificación de imágenes en entornos sin PyTorch, incluyendo navegador con ONNX Runtime Web 1.30 o superior.

La ficha se basa en la model card publicada; los datos no presentes en ella se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificación de imágenes (familia YOLO26, variante nano); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | fp32 y fp16 (variantes con pérdida de calidad o sin ganancia fueron eliminadas) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: solo indica que se trata de exportaciones ONNX del archivo `yolo26n-cls.pt` publicado en las releases de Ultralytics, con dos precisiones disponibles (fp32 y fp16). El grafo fp32 se publica como referencia y el fp16 se construye a partir de él; la fidelidad del fp16 frente al fp32 se midió como similitud coseno de las salidas sobre entradas reales, con valor 1.000, y calidad `coco-cls` de fidelidad 100,00 %.

No se incluyen en la información proporcionada datos sobre el conjunto de entrenamiento, número de tokens o imágenes, composición del dataset, técnicas de ajuste (RLHF/DPO) ni innovaciones técnicas específicas. El tamaño de los grafos es de 11 MB (fp32) y 6 MB (fp16) por programa cargado.

## Capacidades

- Clasificación de imágenes: la tarea declarada en la model card (`image-classification`).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C# y transformers.js.
- Ejecución en navegador con WebGPU y WASM mediante `onnxruntime-web` 1.30 o posterior.
- Dos precisiones intercambiables: fp32 (referencia) y fp16 (mayor velocidad y menor huella de memoria).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en aplicaciones de escritorio en C# o C++: cargar directamente el grafo ONNX en un runtime nativo evita dependencias de PyTorch y reduce el tamaño de despliegue (6-11 MB de grafo).
- Inferencia en navegador: usar `onnxruntime-web/webgpu` con la precisión fp16 para clasificar imágenes enviadas desde el cliente sin servidor intermedio; la model card advierte de usar la importación `webgpu` de la versión 1.30 o superior porque la importación antigua produce salidas incorrectas con algunos grafos fp16.
- Servicio de clasificación de alto rendimiento en GPU: la precisión fp16 alcanza 163,0 imágenes/s en una RTX 4070 Ti, adecuada para pipelines de preprocesado o filtrado de imágenes.
- Clasificación en CPU en entornos sin GPU: WASM o el proveedor CPU de ONNX Runtime permiten ejecutar los grafos fp32 en cualquier máquina; no se han publicado cifras de velocidad para CPU.
- Integración en pipelines de visión existentes basados en ONNX: el formato permite encajar el clasificador en cadenas donde ya se usan modelos ONNX (por ejemplo, detección previa seguida de clasificación de recortes).
- Prototipado rápido en Python con ONNX Runtime: el grafo fp32 sirve como referencia de fidelidad para validar cuantizaciones o comparar frente a fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de ejecución y fidelidad:

| Precision | Tamano | Ejecucion | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 11 MB | GPU, CPU, WebGPU, WASM | referencia | 155,5 imagenes/s (GPU) | 251 MB |
| fp16 | 6 MB | GPU, CPU, WebGPU, WASM | 1,000 (calidad coco-cls 100,00 %) | 163,0 imagenes/s (GPU) | 229 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K para CPU, con ONNX Runtime 1.29. La memoria corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- Memoria del proceso en carga ligera: 251 MB (fp32) y 229 MB (fp16), según la model card.
- Velocidad en GPU: 155,5 imágenes/s (fp32) y 163,0 imágenes/s (fp16) en una RTX 4070 Ti (12 GB) con CUDA.
- Cabe en GPU de consumo: sí; la model card reporta mediciones en RTX 4070 Ti y el tamaño del grafo (6-11 MB) permite ejecutarlo en tarjetas de gama mucho más baja, aunque no se han publicado mediciones para otras GPU.
- CPU: ejecución mediante ONNX Runtime en CPU (medido en Intel i7-8700K); no se publican cifras de velocidad en CPU.
- Navegador: WebGPU con `onnxruntime-web` 1.30+ o WASM; la importación `onnxruntime-web/webgpu` es obligatoria para WebGPU.
- Opciones de despliegue: cualquier runtime de ONNX (Python, C++, C#, transformers.js, ONNX Runtime Web). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: solo disponible el throughput en GPU indicado arriba; la latencia no se publica.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Precisiones | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Younicorn/yolo26n-cls-ONNX | Clasificacion de imagenes (ONNX, familia YOLO26 nano) | 6-11 MB | fp32, fp16 | AGPL-3.0 | 155,5-163,0 imagenes/s en RTX 4070 Ti |
| yolo26n-cls.pt (Ultralytics) | Clasificacion de imagenes (pesos PyTorch) | no disponible | no disponible | AGPL-3.0 | no disponible en la informacion |
| Otros modelos de clasificacion de imagenes en ONNX | Clasificacion de imagenes | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original en PyTorch del que derivan los grafos, que comparte licencia y origen; no se dispone de datos sobre alternativas de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre clasificación de imágenes; no realiza detección, segmentación ni generación.
- No dispone de ventana de contexto ni capacidad de procesamiento de texto; los campos de idioma y contexto no son aplicables.
- La licencia AGPL-3.0 impone obligaciones copyleft en caso de distribución o de ofrecer el modelo como servicio en red; si se distribuye u ofrece el modelo a usuarios que interactúan con él a través de una red, debe ofrecerse el código fuente correspondiente de la obra bajo la misma licencia.
- Riesgo de alucinación: no es aplicable en el sentido habitual, pero una clasificación de imágenes siempre puede devolver etiquetas incorrectas con alta confianza; no se publican tasas de error ni benchmarks de exactitud.
- En navegador, la model card advierte explícitamente de que la importación antigua `onnxruntime-web` produce salidas erróneas con algunos grafos fp16; hay que usar la de `onnxruntime-web/webgpu` 1.30 o superior.
- La model card indica que se eliminaron las variantes con pérdida de calidad o sin ganancia, por lo que no existen otras precisiones.
- El modelo se ha evaluado solo en una GPU concreta (RTX 4070 Ti) y un caso de CPU (i7-8700K); el rendimiento en otro hardware debe medirse.
- Las métricas de fidelidad se midieron sobre entradas reales con similitud coseno; no sustituyen a una validación de exactitud frente a un dataset etiquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-cls-ONNX
- Pesos originales de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-cls.pt
