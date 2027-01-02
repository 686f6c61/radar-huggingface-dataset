# RabiatS/edgetam-web

## Resumen

EdgeTAM-web es un repositorio derivado de EdgeTAM (Tracking Anything Model for the Edge), un modelo de segmentacion y generacion de mascaras (mask-generation) desarrollado por Chong Zhou y su equipo en Meta Reality Labs y la Nanyang Technological University (NTU). El modelo original, `facebook/EdgeTAM`, es un modelo de segmentacion de video/imagenes basado en SAM 2 optimizado para ejecutarse en dispositivos con recursos limitados (edge devices).

Este repositorio concreto, publicado por el usuario RabiatS, no entrena pesos nuevos: es una copia recortada del repositorio `onnx-community/EdgeTAM-ONNX` (en el commit `9c77c7bff7fd0f3079585fa17af7f730ddc531ed`), convertida a ONNX y adaptada para su carga en el navegador mediante `transformers.js`. El autor lo mantiene alojado para que su demo web (`rabiatsadiq.com/lab/edgetam`) no dependa de cambios o desapariciones del repositorio original.

Por su tamano (el repositorio ocupa 0,1 GB) y su enfoque en ejecucion web, la ficha se orienta a evaluar su uso en segmentacion interactiva de imagenes dentro de aplicaciones de navegador, sin requerir GPU en servidor ni infraestructura de inferencia dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: EdgeTAM, derivado de SAM 2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de segmentacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo base ONNX puede incluir variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (repo de 0,1 GB, cargable con `transformers.js`) |

## Arquitectura y entrenamiento

EdgeTAM hereda la arquitectura de la familia SAM 2 (Segment Anything Model 2), que combina un encoder de imagen con un decoder de mascaras y mecanismos de memoria para seguimiento de objetos. La variante EdgeTAM esta disenada por Meta Reality Labs y NTU para reducir el coste computacional respecto a SAM 2, de modo que pueda ejecutarse en dispositivos edge (moviles, navegadores, hardware embebido). El modelo base `facebook/EdgeTAM` esta publicado por Meta en GitHub y Hugging Face.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si el modelo paso por etapas de RLHF o DPO. Para este repositorio derivado tampoco se documenta cuantizacion especifica aplicada a los pesos: la model card explica que los pesos son los mismos que los originales y que solo se recortaron los archivos cargados en la demo web.

## Capacidades

- Generacion de mascaras (mask-generation) sobre imagenes, tarea principal del pipeline declarado.
- Segmentacion de objetos guiada por prompts visuales (puntos, cajas como en SAM/SAM 2), segun la arquitectura del modelo base.
- Seguimiento de objetos en video (capacidad heredada de SAM 2 en el modelo base `facebook/EdgeTAM`; la disponibilidad en la variante ONNX/transformers.js no esta confirmada en la informacion proporcionada).
- Ejecucion en navegador mediante `transformers.js` (WebGPU/ONNX Runtime Web), sin servidor de inferencia.
- Soporte de tool calling: no disponible (modelo visual).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo visual).
- Capacidades multilingues: no aplica (modelo visual).
- Capacidades especiales: despliegue ligero orientado a edge y web; el modelo base destaca por su eficiencia computational en comparacion con SAM 2.

## Casos de uso

- Segmentacion interactiva en herramientas de edicion de imagen en navegador: el usuario hace clic sobre un objeto y el modelo devuelve la mascara en cliente, sin subir la imagen a un servidor. Es adecuado porque EdgeTAM-web esta empaquetado en ONNX y cargado por `transformers.js`.
- Recorte automatico de productos en e-commerce: generacion de fondos transparentes o mascaras de producto sin infraestructura GPU; el modelo corre en el propio navegador del usuario o en un dispositivo edge.
- Anotacion asistida de datasets de vision: uso como preanotador de mascaras en pipelines de etiquetado, con revision humana posterior, gracias a la capacidad de segmentacion guiada por prompt del modelo base.
- Seguimiento de objetos en video en tiempo real en aplicaciones de camara: el modelo base EdgeTAM esta orientado a edge, por lo que se puede integrar en apps moviles o web para resaltar objetos detectados en video.
- Automatizacion de tareas en el navegador como recortes de captura de pantalla, fondos virtuales en videollamadas o eliminacion de elementos no deseados, aprovechando el formato ONNX y la carga en cliente.
- Analisis de imagen en privacidad-sensible (medico, documental): como la inferencia puede ejecutarse en el cliente, la imagen no necesita salir del dispositivo, lo que reduce requisitos normativos de transmision de datos personales.
- Demos y prototipos de investigacion en segmentacion: util como referencia reproducible del checkpoint ONNX y del commit fijado, evitando dependencias de repositorios en movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,1 GB, por lo que los pesos ONNX son muy ligeros; la VRAM necesaria depende del modelo EdgeTAM base y de la resolucion de la imagen de entrada.
- GPU recomendadas: no disponible en la informacion proporcionada. Al ser un modelo edge, esta disenado para hardware modesto, pero no se documentan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0,1 GB del repositorio y el enfoque edge del modelo base, aunque no hay confirmacion en los datos proporcionados.
- Opciones de despliegue: `transformers.js` (libreria declarada), con runtime ONNX (ONNX Runtime Web). Otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un modelo de segmentacion visual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano repo / parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RabiatS/edgetam-web | ONNX para transformers.js, mask-generation | 0,1 GB (repo) | no disponible | Apache 2.0 | Hugging Face |
| facebook/EdgeTAM | Modelo base, mask-generation edge | no disponible en la info | no disponible | no disponible en la info | Hugging Face |
| onnx-community/EdgeTAM-ONNX | ONNX, base del repo recortado | no disponible en la info | no disponible | no disponible en la info | Hugging Face |
| SAM 2 (Meta) | Segmentacion y mascaras | no disponible en la info | no disponible | no disponible en la info | no disponible en la info |

La comparativa es limitada porque la informacion proporcionada no incluye fichas ni parametros de los modelos alternativos. La diferencia principal de este repositorio frente a `facebook/EdgeTAM` u `onnx-community/EdgeTAM-ONNX` es operativa: es un recorte fijado a un commit concreto, pensado para una demo web especifica.

## Limitaciones y advertencias

- Repositorio derivado y recortado: no es un lanzamiento oficial de Meta; su mantenimiento depende del autor individual (RabiatS) y puede no actualizarse si cambia `facebook/EdgeTAM`.
- El recorte de archivos puede excluir variantes o ficheros necesarios para otros casos de uso distintos al de la demo `rabiatsadiq.com/lab/edgetam`.
- Licencia Apache 2.0 en el repo, pero no hay confirmacion en la informacion proporcionada de la licencia del modelo base `facebook/EdgeTAM` para uso comercial; conviene verificarla en el repositorio oficial antes de desplegar en produccion.
- Modelo visual: no procesa lenguaje, por lo que no aplica sesgos linguisticos, pero si puede heredar sesgos de los datasets de segmentacion del modelo base (no documentados en la info disponible).
- Riesgo de mascaras imprecisas en objetos con oclusiones, bordes difusos o categorias poco representadas en el entrenamiento del modelo base; no hay datos de evaluacion en la info disponible.
- Al ejecutarse en navegador, la latencia y el soporte dependen del soporte WebGPU/ONNX Runtime del navegador del usuario; comportamiento no documentado en la informacion proporcionada.
- El modelo base esta orientado a edge; para segmentaciones de alta precision o video de larga duracion puede ser preferible SAM 2 completo (advertencia general, no confirmada con datos de benchmark).
- No aparecen datos de cuantizacion: no se puede garantizar la precision numerica de los pesos ONNX respecto a los originales.

## Enlaces

- Repositorio del modelo: https://huggingface.co/RabiatS/edgetam-web
- Repositorio ONNX base: https://huggingface.co/onnx-community/EdgeTAM-ONNX
- Modelo base oficial: https://huggingface.co/facebook/EdgeTAM
- Codigo oficial EdgeTAM: https://github.com/facebookresearch/EdgeTAM
- Demo web del autor: https://www.rabiatsadiq.com/lab/edgetam/
