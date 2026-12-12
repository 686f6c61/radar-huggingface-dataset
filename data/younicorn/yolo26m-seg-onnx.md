# Younicorn/yolo26m-seg-ONNX

## Resumen

yolo26m-seg-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentacion de instancias yolo26m-seg, publicado por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de una conversion a formato ONNX del checkpoint oficial distribuido por Ultralytics, orientada a su despliegue en entornos de inferencia multiplataforma mediante ONNX Runtime. El repositorio empaqueta las distintas precisiones disponibles en una misma estructura de rutas (`onnx/{component}_{precision}.onnx`), con los pesos externos almacenados en ficheros adyacentes `*.onnx_data`.

La relevancia practica del artefacto esta en la portabilidad: al estar en ONNX, cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js, etc.) puede cargar los grafos sin depender del ecosistema PyTorch ni de las dependencias de Ultralytics. La model card documenta una unica precision publicada, `fp16`, con un tamano de 48 MB, ejecutable en GPU y WebGPU, y una fidelidad del 99,78 % respecto al grafo float32 de referencia sobre el conjunto coco-seg.

El modelo subyacente es un segmentador de instancias de la familia YOLO (tamano "m" segun la nomenclatura de Ultralytics), pero la informacion disponible no detalla la arquitectura interna, el numero de parametros ni el contexto de entrenamiento. La ficha se limita, por tanto, a lo que la model card y los metadatos del repositorio permiten afirmar, marcando como "no disponible" todo aquello que no se explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion de instancias de la familia YOLO, tamano "m") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 (unica precision publicada); el grafo float32 de referencia no se publica |
| Idiomas soportados | no disponible (modelo de vision, sin capacidad linguistica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base yolo26m-seg. Por la nomenclatura de Ultralytics y por la tarea declarada (segmentacion de instancias), se trata de un detector de objetos con rama de segmentacion, pero no se detallan el backbone, la cabeza, el numero de parametros ni la resolucion de entrada. El repositorio no aporta datos sobre el entrenamiento del modelo original: no se indica el numero de tokens o imagenes, la composicion del dataset, ni si hubo etapas de ajuste fino o alineamiento.

Lo que si documenta la model card es el proceso de conversion: se generan grafos ONNX por componente y precision, con pesos externos, y se conserva un grafo float32 de referencia del que derivan las demas precisiones. La unica variante publicada es `fp16`, con pesos y computo en float16, validada por fidelidad coseno frente al float32 sobre entradas reales (99,78 % en coco-seg). Las variantes que perdian calidad fueron descartadas y no se listan.

## Capacidades

- Segmentacion de instancias sobre imagenes: el modelo produce mascaras por instancia ademas de las detecciones, segun la tarea declarada por el nombre del checkpoint (`-seg`).
- Inferencia en GPU y WebGPU: la precision `fp16` esta pensada para ejecutarse tanto en GPU nativa como en navegador mediante WebGPU.
- Carga directa desde ONNX Runtime en multiples lenguajes: Python, C++, C#, transformers.js y cualquier runtime compatible con ONNX.
- Pesos externos empaquetados: los ficheros `*.onnx_data` acompanan a cada grafo, lo que facilita el transporte del artefacto completo.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y la informacion disponible no menciona ninguna de estas funciones.

## Casos de uso

- Segmentacion de instancias en produccion sobre GPU: el grafo `fp16` de 48 MB se carga con ONNX Runtime y consume 470 MB de VRAM, lo que permite ejecutarlo en tarjetas de gama media con margen para otros procesos. Es adecuado cuando se quiere evitar la dependencia de PyTorch en el servidor de inferencia.
- Procesamiento de imagen en el navegador: al soportar WebGPU, el grafo puede desplegarse en aplicaciones web cliente mediante transformers.js u ONNX Runtime Web, sin enviar las imagenes a un servidor. Util para herramientas de anotacion o edicion de imagen que requieren privacidad.
- Integracion en pipelines en C++ o C#: el formato ONNX con pesos externos se carga directamente desde aplicaciones de escritorio o servicios nativos, lo que encaja en entornos industriales o de vision por computador donde el stack es .NET o C++.
- Preprocesado para analisis de imagenes medicas o de satelite: la segmentacion por instancia permite separar objetos de interes antes de etapas posteriores de clasificacion o medicion, siempre que el dominio se ajuste a lo que el modelo base haya aprendido.
- Prototipado rapido de sistemas de conteo y seguimiento: combinado con un tracker externo, el modelo aporta las mascaras por instancia necesarias para contar objetos o seguir su trayectoria en secuencias de video.
- Despliegue en dispositivos con recursos limitados: con 48 MB de pesos y 470 MB de VRAM en `fp16`, cabe en GPUs de consumo y en entornos edge con aceleracion, lo que permite embeber la segmentacion en aplicaciones locales.

## Benchmarks y rendimiento

La model card solo publica una medida de calidad y rendimiento para la precision `fp16`, sobre el conjunto coco-seg:

| Metrica | Valor |
|---|---|
| Precision | fp16 |
| Tamano | 48 MB |
| Calidad (fidelidad coseno a float32 en coco-seg) | 99,78 % |
| Velocidad | 20,8 items/s |
| VRAM | 470 MB |
| Hardware de medida | NVIDIA RTX 4070 Ti (12 GB) |
| Runtime | ONNX Runtime 1.29, CUDA |

No se han publicado resultados de benchmarks estandar (mAP, mascaras AP) en la informacion disponible, ni comparaciones con otros modelos. La metrica de fidelidad mide la similitud de las salidas respecto al grafo float32, no la calidad absoluta de la segmentacion.

## Requisitos de hardware

- VRAM estimada: 470 MB para la precision `fp16`, medidos en una RTX 4070 Ti con ONNX Runtime 1.29 y CUDA.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la medida de referencia se tomo en una RTX 4070 Ti de 12 GB, pero el consumo real de 470 MB deja mucho margen en tarjetas de gama media y baja.
- Cabe en GPU de consumo: si, con amplio margen, dado el reducido consumo de VRAM y el tamano de 48 MB de pesos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), ONNX Runtime Web con WebGPU, transformers.js y cualquier runtime compatible con el formato ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: 20,8 items/s medidos en la RTX 4070 Ti con ONNX Runtime 1.29 y CUDA para la precision `fp16`. No se aportan datos de latencia por item ni de otras GPU.

## Comparativa con modelos similares

La informacion disponible no incluye comparaciones con otros modelos ni datos de parametros, contexto o rendimiento de alternativas. No es posible construir una comparativa fiable sin inventar cifras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26m-seg-ONNX (fp16) | no disponible | no aplica | 20,8 items/s, 470 MB VRAM (RTX 4070 Ti) | AGPL-3.0 | ONNX en Hugging Face |
| Alternativas de segmentacion de instancias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al ser un modelo visual, hereda los sesgos del dataset de entrenamiento del modelo base, que no se documenta.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos y mascaras imprecisas en dominios alejados de los datos de entrenamiento del modelo original.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje natural; cualquier caso de uso linguistico queda fuera de su alcance.
- Restricciones de licencia: AGPL-3.0, la misma del checkpoint original de Ultralytics. Es una licencia copyleft fuerte que impone obligaciones de liberacion del codigo fuente en determinados escenarios de uso en red, lo que puede ser incompatible con productos comerciales cerrados. Conviene revisar las condiciones antes de un despliegue en produccion.
- Precision unica: solo se publica `fp16`; no hay variantes int8 ni float32 en el repositorio, y las variantes que perdian calidad fueron eliminadas. Esto limita el ajuste fino entre velocidad y calidad.
- Artefacto derivado: no es un modelo entrenado por el autor del repositorio, sino una conversion del checkpoint oficial. La responsabilidad sobre el comportamiento del modelo recae en el modelo base de Ultralytics.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas documentados; conviene validar el artefacto antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26m-seg-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-seg.pt
- Repositorio de Ultralytics: https://github.com/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
