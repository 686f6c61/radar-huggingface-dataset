# phanlipo/inaturalist-small-onnx

## Resumen

iNaturalist Vision Small 2 – ONNX es una conversión no oficial a ONNX del modelo de clasificación de imágenes de iNaturalist, publicada por el usuario phanlipo bajo licencia MIT. El modelo original procede del release v25.01.15 de iNaturalist y estaba distribuido como fichero TFLite (INatVision_Small_2_fact256_8bit.tflite) junto con una taxonomía en CSV. Esta versión empaqueta los pesos en un único model.onnx con entrada fija de 299x299 píxeles y 507 clases de salida.

El modelo resuelve la tarea de identificación visual de especies naturales a partir de una fotografía, devolviendo una distribución softmax sobre 507 identificadores de clase (leaf_class_id). No ha sido reentrenado ni dispone de modelo de localización: la salida depende exclusivamente de la imagen. Su relevancia radica en que permite ejecutar la clasificación íntegramente en local con ONNX Runtime, sin depender de servicios en la nube, por ejemplo en la aplicación web Naturblick.

El tamaño exacto en parámetros, la arquitectura interna y la longitud de contexto no están documentados en la información proporcionada; el repositorio ocupa 0.0 GB según Hugging Face y el modelo se acompaña de un labels.json que revierte la escala de la aplicación. Es un modelo de reciente publicación (29 de diciembre de 2026) con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de imágenes (detalles internos no disponibles) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, imagen de entrada 299x299) |
| Tipos de cuantización | Pesos cuantizados en 8 bits con DequantizeLinear; operaciones en coma flotante |
| Idiomas soportados | No disponible (modelo de visión, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opsets 17), fichero model.onnx |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna del modelo (capas, tipo de backbone ni número de parámetros). Se conoce únicamente el formato de entrada y salida: entrada 0 de tipo float32 con forma [1, 3, 299, 299], un recorte cuadrado centrado en RGB con valores de píxel entre 0 y 255; y salida 237 como softmax con forma [1, 507], correspondiente a los 507 identificadores leaf_class_id de la taxonomía de iNaturalist. El grafo ONNX utiliza opsets 17, con pesos cuantizados y operaciones de dequantización previas al cálculo en coma flotante.

El modelo es una conversión directa del fichero TFLite INatVision_Small_2_fact256_8bit.tflite del release v25.01.15 del proyecto inaturalist/model-files, sin reentrenamiento posterior. La cuantización original era dinámica en TFLite; la conversión a ONNX puede introducir pequeñas desviaciones numéricas respecto al modelo fuente. No se dispone de información sobre el conjunto de entrenamiento, número de tokens (no aplica) ni uso de RLHF o DPO.

## Capacidades

- Clasificación de imágenes en 507 clases de taxonomía iNaturalist a partir de un recorte cuadrado centrado.
- Ejecución local mediante ONNX Runtime, sin necesidad de conexión a servicios externos.
- Salida probabilística (softmax) sobre 507 clases, utilizable para ranking de candidatos.
- Comportamiento verificado de coherencia: en 11 de 12 imágenes del catálogo de Naturblick la primera sugerencia coincidió entre LiteRT y ONNX Runtime (medida de coincidencia, no de precisión).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades de audio o vídeo.
- Capacidad multilingüe: no aplica; el modelo no procesa texto.

## Casos de uso

- Identificación de especies en aplicaciones web locales: el modelo se integra en el navegador o en un backend con ONNX Runtime para clasificar fotos de plantas y animales sin enviar datos a la nube, como hace Naturblick en su búsqueda por foto.
- Aplicaciones de campo para observación ciudadana: un desarrollador puede embarcar el modelo en una app que permita fotografiar flora y fauna y obtener los candidatos más probables al instante, útil en entornos sin cobertura.
- Clasificación por lotes en pipelines de ciencia ciudadana: procesar automáticamente conjuntos de imágenes recogidas en inventarios para preetiquetarlas antes de revisión humana, aprovechando el formato ONNX y la salida softmax para ordenar candidatos.
- Filtro previo en sistemas de biodiversidad: usar las 507 clases como primera capa de criba para descartar imágenes no relevantes o agrupar observaciones por taxonomía antes de modelos más costosos.
- Educación y divulgación ambiental: integrar el modelo en herramientas didácticas que muestren la especie probable y su probabilidad asociada, con la advertencia de que no sirve para decisiones de consumo.
- Prototipado rápido de clasificadores de naturaleza: servir como línea base para desarrolladores que quieran construir sobre un modelo ya convertido a ONNX y ejecutable en CPU, antes de entrenar un clasificador propio ajustado a su taxonomía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de evaluación del autor es una medida de coincidencia entre LiteRT y ONNX Runtime (11 de 12 imágenes con la misma primera sugerencia), que no constituye una tasa de acierto. También se señala que en un caso concreto (ocho imágenes de haya roja) solo una obtuvo haya roja en el primer puesto, lo que sugiere un rendimiento limitado en clases específicas, aunque no hay cifras globales de precisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un modelo de 507 clases con pesos cuantizados de 8 bits y entrada 299x299, es apto para GPU consumer de gama baja y también para CPU.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para ejecutarse en GPUs integradas.
- Cabe en GPU consumer: sí, presumiblemente en cualquier GPU consumer con soporte de ONNX Runtime; no hay requisitos documentados que impidan su ejecución en iGPU.
- Opciones de despliegue: ONNX Runtime (principal), y a través del fichero TFLite original, LiteRT. No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes ONNX.
- Latencia y throughput estimados: no disponibles; el autor no proporciona tiempos de inferencia ni throughput.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se listan modelos comparables de la misma categoría, tamaño o tarea, por lo que no es posible elaborar una comparativa con datos verificables.

## Limitaciones y advertencias

- No es un modelo reentrenado: es una conversión directa del fichero TFLite de iNaturalist; cualquier limitación del original se mantiene.
- No incorpora modelo de localización geográfica, de modo que la identificación no se beneficia de la ubicación de la observación.
- Puede ofrecer desviaciones numéricas respecto a la cuantización dinámica original de TFLite.
- El modelo devuelve sugerencias incluso para objetos no reconocidos; no indica abstención ante entradas fuera de dominio.
- La clase de jengibre (Zingiber officinale) no está representada, según la model card.
- El rendimiento en clases concretas puede ser bajo (se cita el caso de las imágenes de haya roja), sin cifras de precisión globales publicadas.
- Nunca debe usarse para decisiones de consumo o alimentación, según advierte el autor.
- Licencia MIT con copyright de iNaturalist (2025); se debe conservar el aviso de licencia del proyecto original al redistribuir.
- Es una conversión no oficial, no respaldada por iNaturalist; para uso en producción conviene validar la precisión real en el dominio objetivo.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria ni reportes de uso.

## Enlaces

- Página en Hugging Face: https://huggingface.co/phanlipo/inaturalist-small-onnx
- Pesos ONNX: https://huggingface.co/phanlipo/inaturalist-small-onnx/resolve/main/model.onnx
- Etiquetas: https://huggingface.co/phanlipo/inaturalist-small-onnx/resolve/main/labels.json
- Release original de iNaturalist v25.01.15: https://github.com/inaturalist/model-files/releases/tag/v25.01.15
- Repositorio del proyecto original: https://github.com/inaturalist/model-files
- Aplicación Naturblick: https://phanlipo.github.io/nature-id/
