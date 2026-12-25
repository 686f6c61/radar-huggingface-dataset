# obuntu-os/obuntu-screen-vision-v2

## Resumen

Obuntu Screen Vision v2 es un paquete de dos modelos ONNX de vision para interfaz de usuario, desarrollado por obuntu-os para su uso dentro del proyecto Obuntu, orientado a tareas de computer-use. El primero es un detector de controles de interfaz (CenterNet-style, 6,2 MB en fp32) que localiza elementos como botones, campos de texto, pestañas o enlaces sobre una captura de pantalla. El segundo es un lector de texto (OCR) basado en CRNN + CTC con 1,44 millones de parametros, cuantizado a int8 de 7 bits y 3,19 MB de peso, que transforma cada recorte en texto ASCII imprimible.

El objetivo del conjunto es ejecutar localizacion y lectura de la interfaz completamente en CPU y de forma local, sin enviar capturas a ningun servidor. El detector logra un F1 de 0,8316 en pantallas reservadas (1.322 pantallas) y el OCR alcanza un 90,16 % de exactitud por palabra y un CER de 1,71 % (CI) en 5.226 recortes de interfaz. El paquete se distribuye bajo licencia MIT, esta etiquetado como experimental y se instala mediante `obuntu-model-fetch vision`.

Su relevancia para desarrolladores de agentes de ordenador radica en que cubre la fase de percepcion de un pipeline computer-use con modelos del orden de megas, ejecutables en equipos sin GPU y con tiempos de decenas de milisegundos por pantalla y de milisegundos por recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector: CenterNet-style con ReLU y cabeza compartida depthwise-separable. OCR: CRNN + CTC. |
| Parametros totales | OCR: 1,44 M. Detector: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision; no manejan contexto textual) |
| Tipos de cuantizacion | Detector en fp32; OCR en int8 (7-bit QDQ) |
| Idiomas soportados | Ingles (ingles britanico y letras acentuadas en OCR) |
| Licencia | MIT |
| Formato de pesos | ONNX (`obuntu-screen-det-v1.onnx`, `obuntu-ocr-rec-v1.onnx`) para onnxruntime |

## Arquitectura y entrenamiento

El detector sigue un diseno tipo CenterNet con activaciones ReLU y una cabeza compartida depthwise-separable, que reduce el coste computacional permitiendo inferencia en CPU. El OCR es una red CRNN con decodificacion CTC (1,44 M de parametros) disenada para leer palabras aisladas y cadenas cortas de interfaz, con soporte para ASCII imprimible, simbolos comunes y letras del ingles britanico y acentuadas.

El entrenamiento del detector se realizo sobre capturas de escritorio en ingles: GroundCUA, OS-Atlas Linux, instantaneas de Ubuntu GNOME estandar y renders sinteticos de interfaz Linux. El OCR v2 se evalua frente a v1 sobre 5.226 recortes reservados de 1.302 pantallas no vistas, con mejoras estadisticamente significativas frente a la version anterior (McNemar p = 9,68e-5 con VNNI y p = 3,60e-7 sin VNNI). Como innovacion tecnica destaca la cuantizacion QDQ de 7 bits que evita el desbordamiento en CPU sin AVX-VNNI: los 5.226 recortes obtienen coincidencia exacta entre ejecucion con VNNI y sin VNNI.

## Capacidades

- Localizacion de controles de interfaz: boton, campo de texto, toggle, elemento de lista, pestana, enlace, icono, texto, imagen y otros.
- Lectura OCR de texto en recortes de interfaz: ASCII imprimible, simbolos comunes, ingles britanico y letras acentuadas.
- Ejecucion 100 % local en CPU sobre capturas de escritorio, sin envio de datos a servicios externos.
- Integracion en pipelines de computer-use para agentes que deban percibir el estado de una aplicacion.
- Compatibilidad con runtimes de onnxruntime y clasificacion de elementos con probabilidades por tipo.
- No incluye: generacion de texto, razonamiento multi-paso, tool calling, vision general fuera de UI, audio ni agentes autonomos.

## Casos de uso

- Agentes de automatizacion de escritorio: el detector localiza botones y campos en la captura y el OCR lee sus etiquetas, permitiendo que un agente compuesto decida el siguiente clic sin GPU ni servicios externos.
- Accesibilidad y lectura de pantalla: convertir una captura en una lista de controles etiquetados para asistentes de lectura o navegacion por teclado, con latencia de aproximadamente 73 ms por pantalla (4 hilos) y 1,65 ms por recorte en CPU.
- Pruebas automatizadas de interfaz: ejecutar suites de QA que localizan elementos visuales por tipo y leen su texto para verificar el estado tras cada interaccion, usando CPU barata en runners de CI.
- Indexacion y busqueda de capturas internas: extraer texto y controles de carpetas de capturas para indexarlas, al mantenerse los datos dentro del equipo.
- Asistentes para usuarios con discapacidad motriz: identificar el control mas cercano al foco y leer su etiqueta para confirmar la accion antes de ejecutarla.
- Filtrado y supervision de sesiones de computer-use: registrar que controles ve el agente y que textos hay en cada paso para depurar y auditar trazas de ejecucion.

## Benchmarks y rendimiento

| Metrica | Detector 0.2.0 | OCR v1 | OCR v2 (7-bit QDQ) |
|---|---|---|---|
| F1 / exactitud por palabra | F1 0,8316 (1.322 pantallas) | 88,88 % (VNNI) | 90,16 % |
| CER sensible a mayusculas (CS) | — | 6,75 % | 5,93 % |
| CER insensible a mayusculas (CI) | — | 2,12 % | 1,71 % |
| Val. completa 7.434 recortes | — | 64,0 % / 24,8 % CER | 65,77 % / 24,3 % CER |
| Tiempo por unidad | 73 ms/pantalla (4 hilos) | — | 1,65 ms/recorte (VNNI), 2,45 ms/recorte (sin VNNI), 1 hilo |

Mejoras por categoria de OCR v2 (VNNI) frente a v1: `multiword` 82,15 % -> 85,14 %; `punct` 64,97 % -> 69,67 %; `shortcut` 55,56 % -> 66,67 %; `numeric` 98,00 % -> 100,00 %; `word` 96,28 % -> 96,32 %. El tipo de control se acierta en el 71,2 % de las coincidencias del detector.

## Requisitos de hardware

- Inferencia en CPU: disenados explicitamente para CPU; el detector ocupa 6,2 MB en fp32 y el OCR 3,19 MB en int8 de 7 bits.
- VRAM: no aplica ni es necesaria GPU; no se requiere VRAM para ejecucion en CPU.
- GKUs recomendadas: no aplica; cualquier CPU x86-64 con AVX-VNNI accelera el OCR (1,65 ms/recorte frente a 2,45 ms sin VNNI). La velocidad en arm64 no se ha medido.
- Equipos de consumo: cabe en cualquier portatil o mini-PC moderno, sin GPU.
- Despliegue: onnxruntime; instalacion en Obuntu con `obuntu-model-fetch vision` y comprobacion con `obuntu-computer vision status`. No hay despliegue documentado en vLLM, llama.cpp, Ollama ni TGI (son modelos de vision ONNX, no LLM).
- Latencia: ~73 ms por pantalla en el detector (4 hilos) y 1,65-2,45 ms por recorte en el OCR (1 hilo); el throughput depende del numero de recortes por pantalla.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores o modelos OCR de interfaz en la informacion disponible. Las referencias metricas del propio autor son las versiones anteriores (OCR v1 y detector 0.2.0 frente a versiones previas), resumidas en la tabla de benchmarks. Alternativas tipicas de la misma tarea (modelos OCR para interfaz o detectores de UI basados en vision) no estan documentadas con datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: la model card lo etiqueta como experimental; no hay garantia de estabilidad de API ni de metricas en produccion.
- Entrenado solo con capturas de escritorio en ingles (GroundCUA, OS-Atlas Linux, Ubuntu GNOME y renders sinteticos Linux); el rendimiento fuera de ese dominio (Windows, macOS, interfaces hispanohablantes) no esta verificado.
- Posible sobreajuste por solapamiento con datos publicos: el F1 baja a 0,7919 en las 294 pantallas mas limpias del conjunto de prueba, lo que indica que las pantallas reservadas se parecen mucho a las de entrenamiento.
- El conjunto de verificacion OCR de 5.226 recortes solo conserva recortes donde un motor OCR profesor coincidio con la etiqueta; excluye casos dificiles y puede sobreestimar la exactitud real.
- El conjunto de validacion completo (7.434 recortes con etiquetas ruidosas) muestra 65,77 % de exactitud y 24,3 % CER, muy por debajo de las cifras principales: usar con cautela en entornos ruidosos.
- La velocidad en arm64 no se ha medido.
- Licencia MIT: permite uso comercial, pero el proyecto corre dentro del runtime Obuntu y la integracion con otros runtimes no esta documentada.
- Los nombres de archivo conservan el sufijo `-v1` por compatibilidad con el runtime; verificar el JSON asociado para conocer la version real (v2).

## Enlaces

- Hugging Face: https://huggingface.co/obuntu-os/obuntu-screen-vision-v2
- Release GitHub: https://github.com/obuntu-os/obuntu/releases/tag/model-vision-v2
- Repositorio Obuntu: https://github.com/obuntu-os/obuntu
- SHA-256 del archivo `obuntu-model-vision-v2.tar.gz`: 78a3c3c5fb43b4572ea7f7dda06178a4320984fb12d3b6dda6bf4da99a1e5f1b
