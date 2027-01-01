# Younicorn/yolo26s-pose-ONNX

## Resumen

yolo26s-pose-ONNX es un repositorio de grafos ONNX exportados a partir del modelo yolo26s-pose de Ultralytics, orientado a la deteccion de puntos clave (keypoint detection) sobre personas. Lo publica el usuario Younicorn en Hugging Face y no contiene pesos originales propios, sino conversiones del checkpoint oficial distribuido en los assets de Ultralytics, en dos precisiones (fp32 y fp16) con pesos externos en ficheros `*.onnx_data`.

El modelo resuelve la tarea de estimacion de pose: localiza personas y devuelve sus puntos clave mediante un grafo ONNX cargable directamente desde cualquier runtime compatible (ONNX Runtime en Python, C++, C#, o transformadores.js en navegador). Su relevancia practica esta en la portabilidad: al publicarse en fp32 y fp16 con un tamano de 42 MB y 21 MB respectivamente, permite ejecucion en GPU, CPU, WebGPU y WASM sin depender del framework Python de Ultralytics.

El repositorio tiene un tamano aproximado de 0,1 GB (95 descargas, 0 likes en el momento de la consulta) y se distribuye bajo licencia AGPL-3.0, heredada del modelo original de Ultralytics. La informacion publica no incluye datos de arquitectura interna, parametros ni contexto, y las pruebas de precision y velocidad se limitan a dos precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX exportado del checkpoint yolo26s-pose de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (solo estas dos precisiones publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | agpl-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), rutas `onnx/{component}_{precision}.onnx` |

Tabla de precisiones publicada por el autor:

| Precision | Tamano | Ejecucion | Fidelidad frente a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 42 MB | GPU, CPU, WebGPU, WASM | referencia | 45,4 imagenes/s (GPU) | 391 MB |
| fp16 | 21 MB | GPU, CPU, WebGPU, WASM | 1,000 (99,75 % coco-pose) | 44,3 imagenes/s (GPU) | 305 MB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: se trata de una exportacion a ONNX del checkpoint `yolo26s-pose.pt` publicado por Ultralytics, no de un modelo entrenado por el autor del repositorio. No se documentan en la model card el numero de parametros, el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni si hubo etapas de ajuste fino o refuerzo. Tampoco se documenta la composicion del conjunto de datos de evaluacion mas alla de la referencia al benchmark `coco-pose` en la metrica de fidelidad.

Como innovacion tecnica, la model card incide en la exportacion multi-precision y en la verificacion de fidelidad numerica (coseno entre salidas fp16 y fp32), indicando que se eliminaron las variantes que perdian calidad o no aportaban ganancias. Las variantes se organizan como `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data` al lado, y hay un grafo fp32 de referencia. Para navegador, se requiere `onnxruntime-web` 1.30 o superior con el proveedor `webgpu` (la importacion generica `onnxruntime-web` mantiene un proveedor WebGPU antiguo en el que algunos grafos fp16 dan salidas erroneas); WASM funciona con cualquiera de las dos importaciones.

## Capacidades

- Estimacion de puntos clave sobre personas (`pipeline_tag: keypoint-detection`), el caso de uso natural de un modelo YOLO pose.
- Deteccion de personas y su esqueleto en imagen, orientada a aplicaciones de vision por computador en tiempo real.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, y en navegador via WebGPU o WASM.
- Compatibilidad con dos precisiones segun el presupuesto de memoria y fidelidad deseado.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modo «thinking»: es un modelo de vision puro.
- No se documentan capacidades de seguimiento temporal multiobjeto, vision 3D, audio ni integracion con LLM.

## Casos de uso

- **Analisis biomecanico en rehabilitacion**: el modelo extrae los puntos clave del paciente en cada fotograma para medir rangos de movimiento articular. Su tamano (21 MB en fp16) y su velocidad medida (44,3 imagenes/s en GPU RTX 4070 Ti) permiten procesar video en tiempo real en un equipo de consulta.
- **Control gestual sin envio de video a la nube**: integrado en una aplicacion web con `onnxruntime-web` y WebGPU, el modelo procesa la camara del usuario localmente sin salir del navegador, evitando problemas de privacidad en educacion o accesibilidad.
- **Monitorizacion de ergonomia en puesto de trabajo**: usar la salida de puntos clave para detectar posturas encorvadas o repetitivas a partir de la camara del portatil. El modelo cabe en CPU y GPU integradas, lo que simplifica el despliegue en flotas de portatiles.
- **Analisis deportivo automatizado**: en un pipeline de video con ONNX Runtime en C++, se evalua la tecnica de carrera o de levantamiento de peso, comparando angulos entre articulaciones. La fidelidad del fp16 frente a fp32 (1,000) evita cambios de resultados al reducir memoria.
- **Produccion industrial o seguridad**: contar personas en zonas restringidas o verificar la postura de un operario junto a maquinaria. Se recomienda ejecutar en GPU con fp32 (391 MB de memoria del proceso) para maximizar estabilidad numerica frente a fp16.
- **Prototipado rapido de aplicaciones de vision**: al estar empaquetado como ONNX, se puede cargar en un script sin instalar el framework de Ultralytics, algo util para squads que ya tienen infraestructura de ONNX Runtime en produccion.
- **Integracion en aplicaciones moviles o edge**: con 21 MB en fp16, el grafo cabe en dispositivos embebidos con runtime ONNX, aunque la model card no documenta rendimiento en esas plataformas.

## Benchmarks y rendimiento

La model card publica unicamente dos medidas de rendimiento y una metrica de fidelidad, no resultados de benchmarks estandar (no hay MMLU, HumanEval, GSM8K ni tablas de mAP frente a modelos similares). Los datos disponibles son:

| Modelo / variante | Preprocesador | Precision | Velocidad (GPU) | Memoria | Fidelidad frente a fp32 |
|---|---|---|---|---|---|
| yolo26s-pose-ONNX fp32 | ONNX Runtime 1.29, RTX 4070 Ti (12 GB) | fp32 | 45,4 imagenes/s | 391 MB | referencia |
| yolo26s-pose-ONNX fp16 | ONNX Runtime 1.29, RTX 4070 Ti (12 GB) | fp16 | 44,3 imagenes/s | 305 MB | 1,000 (99,75 % coco-pose) |

No se han publicado resultados de benchmarks estandar de deteccion (mAP) en la informacion disponible. Las cifras de velocidad y memoria se midieron en una RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29; el autor advierte que el uso de lotes mayores o la configuracion por defecto del pool de memoria de ONNX Runtime aumenta el consumo.

## Requisitos de hardware

- Memoria del proceso en inferencia documentada: 391 MB en fp32 y 305 MB en fp16, con una carga ligera en el entorno de medida (RTX 4070 Ti, 12 GB; ONNX Runtime 1.29).
- GPU recomendadas: no hay recomendaciones explicitas del autor; la medicion se hizo sobre NVIDIA RTX 4070 Ti (12 GB) con CUDA. Al ser un modelo pequeno (42 MB en fp32), cualquier GPU con CUDA y runtime ONNX puede ejecutarlo sin problemas de capacidad.
- CPU: la card indica que la precisiones «hechas para CPU» se ejecutaron en un Intel i7-8700K, sin publicar el valor de velocidad concreto para ese caso.
- Cabe holgadamente en GPU de consumo: con 391 MB de proceso en fp32, cualquier GPU moderna de 4 GB o mas, incluidas integradas, deberia ser suficiente, aunque no hay medidas publicadas para estas.
- Opciones de despliegue documentadas: cualquier programa con ONNX Runtime (Python, C++, C#, `transformers.js`). En navegador, WebGPU via `onnxruntime-web/webgpu` 1.30 o superior, o WASM mediante cualquiera de las importaciones. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision ONNX).
- Latencia y throughput estimados: 45,4 imagenes/s (fp32) y 44,3 imagenes/s (fp16) en GPU, lo que equivale a unos 22 ms por imagen en fp32 y 22,6 ms en fp16 en esas condiciones.

## Comparativa con modelos similares

No se publican en la informacion disponible comparativas con otros modelos de estimacion de pose (por ejemplo, otras variantes de YOLO pose o alternativas de keypoint detection de otros autores). La tabla siguiente recoge los datos que si estan disponibles del propio repositorio y marca como no disponible cualquier alternativa comparable:

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-pose-ONNX (este) | no disponible | no aplica | fidelidad 99,75 % coco-pose; 45,4 imag/s en RTX 4070 Ti | AGPL-3.0 | ONNX en Hugging Face, 95 descargas |
| yolo26s-pose original (Ultralytics) | no disponible | no aplica | no documentado en esta ficha | AGPL-3.0 | repositorio de assets de Ultralytics |
| Alternativas externas (otras familias de pose estimation) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia AGPL-3.0**: cualquier uso comercial o distribucion de una aplicacion que incluya el modelo debe cumplir con las obligaciones AGPL (publicacion del codigo fuente del programa que lo integra, entre otras). Es la misma licencia del checkpoint original de Ultralytics y supone un bloqueo para muchos despliegues propietarios.
- **Sin datos de arquitectura ni metadatos**: no se indican parametros, dataset de entrenamiento ni composicion de la evaluacion; no es posible auditar el origen del modelo a traves de la model card.
- **Sin informacion sobre sesgos**: al ser un modelo de vision derivado de Ultralytics no se documentan sesgos de genero, edad, etnia ni posibles fallos en poses atipicas u oclusiones, aunque es una limitacion habitual en estimacion de pose.
- **Riesgo de alucinacion**: no aplica en el sentido de generacion de texto, pero si en detecciones falsas o puntos clave mal colocados en escenas ambiguas; no se reportan tasas de error especificas.
- **Restriccion de WebGPU**: en navegador, las salidas de fp16 pueden ser erroneas si se usa la importacion generica `onnxruntime-web` con su proveedor WebGPU antiguo; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior. Para WASM, cualquiera de las dos importaciones es valida.
- **Memoria dependiente de configuracion**: las cifras de 391 MB / 305 MB corresponden a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- **Precisiones limitadas**: solo se publican fp32 y fp16; variantes con perdida de calidad o sin ganancias fueron eliminadas. No hay cuantizacion a int8 ni grafos optimizados para CPU en la informacion disponible.
- **Uso generico en vision**: no es un modelo de lenguaje, no soporta tool calling, agentes, contexto conversacional ni capacidades multilingues; debe integrarse en un sistema que gestione el preprocesado y el postprocesado de keypoints.

## Enlaces

- [Repositorio en Hugging Face: Younicorn/yolo26s-pose-ONNX](https://huggingface.co/Younicorn/yolo26s-pose-ONNX)
- [Checkpoint original yolo26s-pose.pt en los assets de Ultralytics](https://github.com/ultralytics/assets/releases/latest/download/yolo26s-pose.pt)
