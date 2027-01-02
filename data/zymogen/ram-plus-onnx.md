# zymogen/ram-plus-onnx

## Resumen

RAM++ (Recognize Anything Plus, version ONNX) es un modelo de etiquetado y clasificacion de imagenes de proposito general, exportado a formato ONNX en dos variantes: fp32 (1,86 GB) e int8 (873 MB). El modelo original fue desarrollado por xinyu1205 dentro del proyecto recognize-anything, exportado a ONNX por CannotFindObject y cuantizado a int8 por anakhiu; el repositorio zymogen/ram-plus-onnx es una copia sin modificaciones mantenida por Zymogen Studio para garantizar disponibilidad estable de descarga.

Resuelve la tarea de image tagging (generacion de etiquetas semantica para imagenes) con un vocabulario extenso definido en `ram_tag_list.txt` y umbrales por etiqueta en `ram_tag_list_threshold.txt`. Es relevante porque ofrece una alternativa ligera, ejecutable con ONNX Runtime en CPU o GPU, con una variante int8 de menos de 900 MB, adecuada para pipelines de indexado y clasificacion masiva sin depender de modelos multimodales de gran tamano.

La model card no detalla arquitectura interna, numero de parametros ni longitud de contexto; los datos tecnicos disponibles se limitan al formato ONNX, el tamano de los ficheros y la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para clasificacion de imagenes, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada de imagen) |
| Tipos de cuantizacion | fp32 y int8 |
| Idiomas soportados | no disponible (etiquetas en ingles segun `ram_tag_list.txt`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`ram_plus.onnx`, `ram_plus_int8.onnx`) |

Ficheros incluidos en el repositorio:

| Fichero | Tamano | SHA-256 |
|---|---|---|
| `ram_plus.onnx` | 1.859.243.322 bytes | `4197a2cd19b6623e1286e9feda991e793fed7749ed9cee9793b174fee0eb844f` |
| `ram_plus_int8.onnx` | 872.789.856 bytes | `44836da6724dcbdd7446632599c190426af96bd47d4457d47d876b019e10f8bd` |
| `ram_tag_list.txt` | 41.904 bytes | `5d96d2f7225527480ad773aaac76b6e5c08a18adf6eae9ca7d2ab923d5e7bd8b` |
| `ram_tag_list_threshold.txt` | 22.016 bytes | `b6f81d0de1bc7f9c251af512c413eae976c77dbfbadf700d4e3d90510f4c6447` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo, los datos de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La unica informacion tecnica proporcionada es que RAM++ (Recognize Anything Plus) procede del proyecto recognize-anything (xinyu1205), ha sido exportado a ONNX por CannotFindObject y cuantizado a int8 por anakhiu.

El repositorio zymogen/ram-plus-onnx es una copia integra de esos artefactos, con los hashes SHA-256 verificados para cada fichero. La innovacion practica destacable de esta distribucion es la doble disponibilidad de pesos fp32 e int8, lo que permite reducir aproximadamente a la mitad el peso en disco y memoria (de 1,86 GB a 873 MB) a cambio de la perdida de precision inherente a la cuantizacion.

## Capacidades

- Clasificacion y etiquetado de imagenes (image tagging) con un vocabulario amplio de etiquetas definido en `ram_tag_list.txt`.
- Salida de probabilidades por etiqueta con umbrales predefinidos en `ram_tag_list_threshold.txt`.
- Ejecucion mediante ONNX Runtime en CPU o GPU, sin dependencias de frameworks como PyTorch para la inferencia.
- Variante int8 optimizada para entornos con memoria reducida.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematica, vision generativa, tool calling, agentes ni audio.
- No se documentan capacidades multilingues especificas; las etiquetas estan en ingles.

## Casos de uso

- Indexado de bibliotecas de imagenes: el modelo genera etiquetas para cada imagen, que se almacenan en una base de datos de busqueda para recuperacion por palabras clave.
- Moderacion y filtrado de contenido: clasificar imagenes subidas por usuarios y aplicar politicas segun las etiquetas detectadas.
- Organizacion automatica de fototecas: agrupar imagenes por categorias (objetos, escenas, actividades) a partir de las etiquetas devueltas.
- Enriquecimiento de catalogos de e-commerce: asignar atributos y etiquetas visuales a productos a partir de sus fotos antes de revision humana.
- Anotacion previa para datasets de vision: generar etiquetas iniciales masivamente para acelerar el etiquetado manual posterior.
- Clasificacion en entornos sin GPU: la variante int8 de 873 MB puede ejecutarse en CPU con ONNX Runtime, lo que permite desplegar el etiquetado en servidores modestos o en el borde.
- Pipeline de accesibilidad: generar descripciones basadas en etiquetas para imagenes sin texto alternativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 2 GB para `ram_plus.onnx` (fp32) y alrededor de 1 GB para `ram_plus_int8.onnx` (int8), considerando el tamano de los pesos mas overhead de ONNX Runtime.
- GPU recomendadas: no se especifican; cualquiera compatible con ONNX Runtime (CUDA o TensorRT) sirve, incluidas GPUs de gama media.
- Compatibilidad con GPU de consumo: si, la variante int8 cabe con holgura en GPUs de 4 GB o superiores (RTX 3050, RTX 4060, etc.) y la fp32 en GPUs de 6 GB o superiores.
- Despliegue: ONNX Runtime (CPU o GPU), TensorRT y cualquier runtime que cargue modelos ONNX; no esta preparado como GGUF ni para llama.cpp/Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas que permitan comparar de forma rigurosa con alternativas; no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al tratarse de un clasificador de imagenes entrenado con datos de origen no especificado cabe esperar sesgos de representacion en las etiquetas.
- Riesgo de alucinacion: el modelo puede asignar etiquetas incorrectas o con exceso de confianza; se recomienda aplicar los umbrales de `ram_tag_list_threshold.txt` y revision humana en casos criticos.
- Las etiquetas estan en ingles; no se documenta soporte para otros idiomas.
- No se dispone de informacion sobre la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de uso en dominios sensibles.
- La licencia Apache-2.0 permite uso comercial con atribucion; el repositorio original pide citar a los autores originales y no a este mirror.
- Este repositorio es una copia sin cambios: cualquier problema de seguridad o calidad procede de los artefactos originales.

## Enlaces

- Hugging Face: https://huggingface.co/zymogen/ram-plus-onnx
- Proyecto original RAM++: https://github.com/xinyu1205/recognize-anything
- Exportacion ONNX: https://huggingface.co/CannotFindObject/RAM_ONNX
- Cuantizacion int8: https://huggingface.co/anakhiu/ram-plus-onnx-int8
- Organizacion Zymogen Studio: https://huggingface.co/zymogen
