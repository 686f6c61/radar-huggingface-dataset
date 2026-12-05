# rfonod/geo-trax

## Resumen

Geo-trax es un detector de objetos basado en YOLOv8s, afinado por rfonod (REAL Lab) para la deteccion de vehiculos en imagenes aereas de dron con vista cenital (bird's-eye view). El modelo resuelve un problema concreto: los detectores genericos fallan al localizar vehiculos pequenos en grabaciones de dron a gran altitud (140-150 m), y Geo-trax esta entrenado especificamente para ese regimen, con resolucion nativa de 1920 x 1920 px. Con 11,1 millones de parametros, es un modelo ligero pensado para integrarse en un pipeline de extraccion de trayectorias georreferenciadas.

El modelo es el detector por defecto del proyecto Geo-trax, una herramienta de codigo abierto (pip install geo-trax) que extrae trayectorias de vehiculos georreferenciadas a partir de video de dron. Geo-trax sustenta los resultados de una publicacion en Transportation Research Part C y genera el conjunto Songdo Traffic, con aproximadamente 700.000 trayectorias de vehiculos. Se distribuye con licencia CC BY 4.0, incluye exportacion a ONNX y esta disponible tanto en Hugging Face como en PyPI.

Su relevancia actual radica en que cubre un nicho poco atendido por los detectores generalistas: la deteccion de vehiculos en imagenes aereas de alta resolucion con objetos de pocos pixeles. Alcanza 0,951 mAP@0.5 en el split de test de Songdo Vision v1, con valores cercanos a la saturacion en coches y autobuses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (HBB, cajas delimitadoras horizontales) |
| Parametros totales | 11.137.922 (11,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 1920 x 1920 px) |
| Tipos de cuantizacion | no disponible (exportacion ONNX incluida; cuantizaciones no documentadas) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Ultralytics (PyTorch) y ONNX |
| Framework | Ultralytics 8.x (Geo-trax requiere >= 8.4.184) |
| Clases | 6 entrenadas (4 principales: Car, Bus, Truck, Motorcycle; 2 auxiliares: Pedestrian, Bicycle) |
| Resolucion de entrada | 1920 x 1920 px |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Geo-trax emplea la arquitectura YOLOv8s con cabecera de cajas delimitadoras horizontales (HBB). Es un detector de una sola etapa, sin mecanismos de atencion especificos ni modulos de decodificacion adicionales documentados en la informacion disponible. La innovacion principal no reside en la arquitectura, sino en el regimen de entrenamiento y la resolucion de entrada: el modelo opera de forma nativa a 1920 x 1920 px para preservar la senal de vehiculos que ocupan pocos pixeles en tomas a 140-150 m de altitud.

El entrenamiento se realizo sobre 19.339 imagenes aereas anotadas, con 679.306 instancias etiquetadas, en un proceso multi-etapa descrito en la publicacion asociada (doi:10.1016/j.trc.2025.105205). Los datasets citados incluyen rfonod/songdo-vision, Voxel51/VisDrone2019-DET y detection-datasets/coco. No se detalla en la informacion disponible el numero exacto de tokens o pasos de entrenamiento, la composicion porcentual del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector de objetos). La validacion se realizo sobre el split de test de Songdo Vision v1 (1.084 imagenes, 55.124 instancias de vehiculos).

## Capacidades

- Deteccion de objetos en imagenes aereas cenitales de dron, con cajas delimitadoras horizontales.
- Deteccion de cuatro clases vehiculares principales: coche (incluye furgonetas), autobus, camion y motocicleta.
- Clases auxiliares de peaton y bicicleta presentes en el modelo, aunque no evaluadas en el test de Songdo Vision.
- Operacion nativa a 1920 x 1920 px, adecuada para objetos pequenos en imagenes de alta resolucion.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- Integracion directa con Ultralytics (carga en tres lineas) y con el paquete geo-trax.
- Base para extraccion de trayectorias georreferenciadas y exportacion a GeoJSON y GeoPackage dentro del pipeline Geo-trax.
- No soporta tool calling, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision.

## Casos de uso

- Extraccion de trayectorias de trafico urbano: el modelo detecta vehiculos frame a frame en video de dron y, combinado con el pipeline Geo-trax, genera trayectorias georreferenciadas exportables a GeoJSON o GeoPackage para analisis de movilidad.
- Monitorizacion de trafico en intersecciones: con 0,992 mAP@0.5 en coches y 0,988 en autobuses, es adecuado para contar y clasificar flujos vehiculares en grabaciones cenitales de alta altitud.
- Analisis de capacidad y congestion viaria: la deteccion fiable de coches, autobuses y camiones permite estimar densidades y velocidades medias por carril en estudios de ingenieria de trafico.
- Generacion de datasets de movilidad: el modelo sustenta la creacion de Songdo Traffic (~700.000 trayectorias) y puede emplearse para anotar automaticamente nuevas grabaciones aereas.
- Investigacion academica en transporte: al estar respaldado por una publicacion revisada por pares y ofrecer resultados reproducibles, sirve como linea base en experimentos de vision aplicada al trafico.
- Despliegue en produccion con ONNX: la exportacion ONNX permite integrar el detector en servicios de inferencia sin dependencia de PyTorch, por ejemplo en un backend que procese lotes de video.
- Benchmarking de seguimiento multiobjeto: el modelo proporciona las mascaras de vehiculos del Stabilo Benchmark, util para evaluar algoritmos de estabilizacion de trayectorias.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de Songdo Vision v1 (1.084 imagenes, 55.124 instancias). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0,951 |
| mAP@0.5:0.95 | 0,711 |
| Precision | 0,911 |
| Recall | 0,935 |

Rendimiento por clase en el mismo split:

| Clase | Instancias | Precision | Recall | mAP@0.5 | mAP@0.5:0.95 |
|---|---:|---|---|---|---|
| Car | 49.508 | 0,979 | 0,981 | 0,992 | 0,835 |
| Bus | 1.759 | 0,952 | 0,977 | 0,988 | 0,826 |
| Truck | 3.052 | 0,887 | 0,916 | 0,935 | 0,722 |
| Motorcycle | 805 | 0,827 | 0,866 | 0,888 | 0,463 |
| Pedestrian | no evaluado | n/a | n/a | n/a | n/a |
| Bicycle | no evaluado | n/a | n/a | n/a | n/a |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 11,1 M de parametros, el modelo es muy ligero; a 1920 x 1920 px el cuello de botella es la memoria de activaciones, no los pesos.
- GPU recomendadas: no disponibles en la informacion. Por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) deberia poder ejecutarlo; una RTX 4090 o A100 ofreceria mayor throughput en procesamiento por lotes.
- Cabe en GPU consumer: si, por el reducido numero de parametros; la resolucion de entrada de 1920 px condiciona el consumo de memoria.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, y el paquete geo-trax (pip install geo-trax). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de resultados comparativos directos con otros detectores en la informacion proporcionada. Como referencia cualitativa:

| Modelo | Parametros | Entrada nativa | Enfoque | Licencia |
|---|---|---|---|---|
| Geo-trax (YOLOv8s) | 11,1 M | 1920 x 1920 px | Deteccion aerea cenital de vehiculos | CC BY 4.0 |
| YOLOv8s generico | ~11,1 M | 640 x 640 px | Deteccion generalista COCO | AGPL-3.0 (Ultralytics) |
| Detectores aereos tipo VisDrone | no disponible | variable | Deteccion aerea de objetos pequenos | variable |

La diferencia clave frente a un YOLOv8s generico es el regimen de entrenamiento y la resolucion de entrada, orientados a objetos pequenos en vista cenital. No se han publicado en la informacion disponible comparaciones numericas con alternativas en el mismo benchmark.

## Limitaciones y advertencias

- Entrenado exclusivamente para imagenes aereas cenitales de dron a 140-150 m de altitud; su rendimiento fuera de ese regimen (vista oblicua, camaras terrestres, otras altitudes) no esta garantizado.
- Las clases Peaton y Bicicleta estan presentes en el modelo pero no fueron evaluadas en el test de Songdo Vision, por lo que su fiabilidad es desconocida.
- Rendimiento notablemente inferior en motocicletas (mAP@0.5:0.95 de 0,463) y camiones (0,722) frente a coches y autobuses; las motos son pequenas y escasas en el test (805 instancias).
- Los resultados de benchmark son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- Riesgo de falsos negativos en vehiculos parcialmente ocluidos o en condiciones de iluminacion adversas no documentadas.
- La licencia CC BY 4.0 permite uso comercial con atribucion; debe citarse al autor y la publicacion asociada. El modelo base Ultralytics YOLOv8 tiene su propia licencia (AGPL-3.0), cuya interaccion con el uso comercial conviene revisar.
- El modelo solo procesa imagenes; no genera texto ni admite interaccion conversacional.
- Idioma de las etiquetas de clase: ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rfonod/geo-trax
- Repositorio GitHub: https://github.com/rfonod/geo-trax
- Paquete PyPI: https://pypi.org/project/geo-trax/
- Documentacion: https://rfonod.github.io/geo-trax/
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/rfonod/geo-trax
- Publicacion (Transportation Research Part C): https://doi.org/10.1016/j.trc.2025.105205
- arXiv: https://arxiv.org/abs/2411.02136
- Dataset Songdo Vision: https://huggingface.co/datasets/rfonod/songdo-vision
- Dataset Songdo Traffic: https://huggingface.co/datasets/rfonod/songdo-traffic
- Dataset Stabilo Benchmark: https://huggingface.co/datasets/rfonod/stabilo-benchmark
- Coleccion Trajectory Extraction & Stabilization: https://huggingface.co/collections/rfonod/trajectory-extraction-and-stabilization-68aa0f4c5372ae5a8edf22ce
- Web del proyecto (REAL Lab): https://www.real-lab.ch/geo-trax
- Video demostracion en YouTube: https://youtu.be/gOGivL9FFLk
- Guia de exportacion geoespacial: https://rfonod.github.io/geo-trax/guides/export/
- DOI del modelo: https://doi.org/10.57967/hf/9296
