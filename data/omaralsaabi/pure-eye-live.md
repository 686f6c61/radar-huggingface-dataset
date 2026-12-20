# OmarAlsaabi/pure-eye-live

## Resumen

pure-eye-live es un pipeline de vision por computador publicado por OmarAlsaabi que detecta personas en imagenes y video y asigna a cada una la etiqueta "man" o "woman" segun su presentacion de genero percibida. Combina dos modelos ONNX: un detector D-FINE-S con entrada de 640 px y un clasificador TinyCLIP ViT-39M/16 afinado con una nueva cabeza de clasificacion. El conjunto suma 48,8 millones de parametros y el repositorio ocupa 0,5 GB.

La version "Live" esta optimizada para video en tiempo real en GPU mediante ONNX Runtime Web con WebGPU, a costa de reducir la resolucion de entrada del detector respecto a la version Quality. El modelo esta pensado para filtrado de contenido y preferencias de visualizacion en el dispositivo del propio usuario, no para vigilancia ni control de acceso.

Su relevancia practica es doble: por un lado demuestra un pipeline completo de deteccion mas clasificacion ejecutable en navegador; por otro, plantea de forma explicita los problemas legales y eticos de la categorizacion biometrica por atributos sensibles, que el Reglamento Europeo de IA clasifica como de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector D-FINE-S (entrada 640x640) + clasificador TinyCLIP ViT-39M/16 con cabeza nueva |
| Parametros totales | 48,8 M (conjunto del pipeline) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16 (WebGPU) e INT8 (CPU) para el clasificador; detector solo FP32 |
| Idiomas soportados | No disponible (las etiquetas de salida son "man" y "woman") |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime) y PyTorch (.pt para el clasificador) |

## Arquitectura y entrenamiento

El detector es D-FINE-S con pesos originales de los autores de D-FINE, preentrenados en Objects365 y despues en COCO, convertidos a ONNX sin reentrenamiento. Recibe imagenes RGB float32 en rango 0-1 reescaladas a 640x640 junto con `orig_target_sizes` y devuelve `labels` (0 = persona), `boxes` y `scores`. El clasificador parte de TinyCLIP ViT-39M/16, al que se anade una cabeza nueva y se afinan los ultimos 4 bloques sobre 284.161 recortes de personas de Open Images V7 con etiquetas humanas. La entrada del clasificador es el recorte de la caja de persona con un 10 % de relleno, letterboxed sobre gris (valor 114) a 224x224 y normalizado con estadisticos de ImageNet; la salida es P(woman). La puntuacion final de cada etiqueta es el producto de la puntuacion de persona por la probabilidad de la etiqueta, con umbrales sugeridos en `config.json`.

## Capacidades

- Deteccion de personas en imagenes y video con cajas delimitadoras y puntuaciones de confianza.
- Clasificacion binaria de presentacion de genero percibida ("man" / "woman") por persona detectada.
- Seguimiento de personas en video y suavizado temporal, implementados en el repositorio de GitHub (no en los pesos ONNX).
- Ejecucion en navegador mediante ONNX Runtime Web con WebGPU, y en CPU con el modelo INT8.
- Procesamiento por fotograma de todos los individuos presentes en la escena.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Filtrado de contenido en el dispositivo del usuario: el pipeline detecta personas y aplica preferencias de visualizacion localmente, sin enviar video a un servidor, gracias a su ejecucion en WebGPU dentro del navegador.
- Demos interactivas en navegador: la combinacion de ONNX Runtime Web y WebGPU permite integrar deteccion y clasificacion en una pagina web sin backend, con 11,7 fps en un Apple M4 con una persona en cuadro.
- Analisis de audiencia en video pregrabado: el seguimiento y suavizado del repositorio de GitHub permiten agregar etiquetas por trayectoria en lugar de por fotograma, con AP50 de 70,8 / 65,2 en video completo.
- Prototipado de investigacion sobre sesgos: al estar documentados los fallos por tamano, oclusion y genero, sirve como linea base para medir disparidad de rendimiento entre subgrupos.
- Indexado y busqueda de archivos multimedia locales: el modelo puede etiquetar fotos y clips en un equipo personal para organizar contenido por presencia y atributos percibidos.
- Educacion y auditoria de sistemas de vision: el codigo abierto y los pesos ONNX permiten reproducir el pipeline en aula o en revisiones tecnicas de sistemas de categorizacion biometrica.

## Benchmarks y rendimiento

| Metrica | Man | Woman |
|---|---|---|
| AP50 en video, solo fotogramas pasados (modo live) | 69,3 | 63,5 |
| AP50 en video, video completo | 70,8 | 65,2 |
| AP50 en imagenes fijas | 82,8 | 78,9 |

- Video: 18 videos de prueba de PersonPath22 con seguimiento y suavizado del repositorio de GitHub. Las etiquetas de genero de esos videos fueron generadas por modelos de IA (Qwen3-VL-2B y MiVOLO v2, con desacuerdos revisados por Claude) y no han sido verificadas por una persona.
- Imagenes fijas: 2.610 imagenes de prueba de Open Images V7.
- Velocidad: 11,7 / 6,0 / 3,8 fotogramas por segundo con 1 / 5 / 10 personas en cuadro (Apple M4, ONNX Runtime Web, WebGPU, FP32, solo modelos, clasificando a todas las personas en cada fotograma).
- El modelo INT8 desplaza P(woman) hasta 0,24 respecto a FP32 en una comprobacion pequena.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos suman unos 42 MB (detector FP32) mas 155 MB (clasificador FP32), 77 MB (FP16) o 39 MB (INT8), por lo que el uso de memoria es bajo para modelos de vision.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta pruebas en Apple M4 con WebGPU.
- Compatibilidad con GPU de consumo: si, el tamano reducido permite ejecucion en GPU integradas y tarjetas de gama media, aunque no hay mediciones publicadas para RTX 4090 u otras.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU via ONNX Runtime Web); el clasificador tambien se distribuye en PyTorch (.pt).
- Latencia y throughput: 11,7 / 6,0 / 3,8 fps con 1 / 5 / 10 personas en Apple M4, WebGPU, FP32. No hay datos de latencia por fotograma ni de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pure-eye-live | 48,8 M (pipeline) | No aplica | Deteccion de personas + genero percibido | Apache-2.0 | Hugging Face (ONNX) |
| pure-eye-quality | No disponible | No aplica | Igual, con detector de mayor entrada | Apache-2.0 | Hugging Face |
| pure-eye-lite | No disponible | No aplica | Igual, detector entrenado solo en COCO | Apache-2.0 | Hugging Face |
| D-FINE-S original | No disponible | No aplica | Deteccion de objetos COCO | Apache-2.0 | GitHub / Hugging Face |

No se dispone de datos comparativos frente a otros clasificadores de genero percibido como MiVOLO v2, citado en la model card como fuente de etiquetas de video.

## Limitaciones y advertencias

- Solo emite dos etiquetas ("man" / "woman"), por lo que no representa a todas las personas y comete errores; las etiquetas describen presentacion percibida, no identidad de genero.
- Menor precision en personas pequenas, lejanas o mayoritariamente ocultas; en video el rendimiento es mejor en hombres que en mujeres.
- No se ha medido la precision por tono de piel, edad o cultura; a los ninos se les asignan las etiquetas de adulto.
- El Reglamento Europeo de IA incluye la categorizacion biometrica por atributos sensibles entre los usos de alto riesgo; el autor recomienda asesoramiento legal antes de distribuirlo en la UE.
- Uso previsto restringido por el autor a filtrado de contenido y preferencias en el dispositivo del usuario; no para vigilancia, identificacion, control de acceso ni decisiones sobre personas.
- Los pesos del detector D-FINE-S se preentrenaron en Objects365, cuyo sitio describe el dataset como disponible solo para fines academicos; para evitar esa dependencia el autor remite a la version Lite, entrenada solo en COCO.
- La cuantizacion INT8 introduce desviaciones de hasta 0,24 en P(woman) frente a FP32.

## Enlaces

- Hugging Face: https://huggingface.co/OmarAlsaabi/pure-eye-live
- Version Quality: https://huggingface.co/OmarAlsaabi/pure-eye-quality
- Version Lite: https://huggingface.co/OmarAlsaabi/pure-eye-lite
- Repositorio GitHub (codigo, seguimiento de video y demo en navegador): https://github.com/Omaralsaabi/pure_eye
- D-FINE: https://github.com/Peterande/D-FINE
- TinyCLIP: https://github.com/wkcn/TinyCLIP
- Descarga de Objects365: https://www.objects365.org/download.html
