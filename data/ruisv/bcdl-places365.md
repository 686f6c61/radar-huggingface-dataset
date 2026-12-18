# ruisv/bcdl-places365

## Resumen

`ruisv/bcdl-places365` es un paquete de modelos compilados en formato `.hbm` (BPU) para las placas D-Robotics RDK S100 y S100P, basado en el clasificador de escenas Places365 con backbone ResNet50 de MIT CSAIL. Resuelve la clasificación de imágenes en 365 categorías de escena (interior o exterior), empaquetando el modelo ya cuantizado a int8 y calibrado, de modo que no hace falta exportar a ONNX, calibrar ni ejecutar `hb_compile` en el dispositivo.

El artefacto principal ocupa 27,0 MB, acepta entradas NV12 de 224x224 y devuelve 365 logits. Según las mediciones del autor en una S100P, alcanza 0,80 ms de latencia y 1240 FPS en el BPU (un hilo, 300 fotogramas), con una precisión top-1 del 54,5 % y top-5 del 84,6 % sobre las 36.380 imágenes de validación de Places365 no usadas en la calibración. Es relevante porque ofrece un modelo de visión listo para producción en hardware de borde con NPU (BPU) propietaria, reproducible mediante la receta pública en `bcdl-model-zoo`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 (Places365-CNN, MIT CSAIL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | int8 (calibrado, empaquetado en `.hbm`); el modelo original en float también se referencia |
| Idiomas soportados | no disponible (clasificación de imágenes, sin texto) |
| Licencia | CC BY (pesos y artefacto compilado); código BCDL Apache-2.0 |
| Formato de pesos | `.hbm` (HBM/BPU compilado para RDK S100/S100P); el original en float no se distribuye en este repo |
| Entrada | NV12, 224x224 (preprocesado: redimensionar a 256x256 y recorte central) |
| Salida | 365 logits (clases de escena) |
| Tamano del artefacto | 27,0 MB |
| Hardware objetivo | D-Robotics RDK S100 / S100P (BPU) |

## Arquitectura y entrenamiento

Se trata de una red convolucional ResNet50 adaptada a clasificación de escenas con el conjunto Places365 (365 clases de escena, cada una etiquetada como interior o exterior). El modelo de este repositorio no se ha entrenado desde cero: es una conversión del Places365-CNN de MIT CSAIL, exportado a ONNX, calibrado y compilado con `hb_compile` para la BPU de las placas RDK S100/S100P. La receta completa (exportación ONNX, calibración, configuración de `hb_compile` y cifras de aceptación) está publicada en `bcdl-model-zoo`.

No se proporcionan detalles sobre el número de tokens o épocas de entrenamiento del modelo original en la información disponible. La innovación técnica destacable es el empaquetado directo en `.hbm` con cuantización int8 y calibración ya realizada, lo que elimina el pipeline de conversión en el dispositivo. El preprocesado debe respetar el entrenamiento original (redimensionar a 256x256 y recorte central a 224x224); usar letterbox penaliza 3,6 puntos de top-1 en float.

## Capacidades

- Clasificación de imágenes en 365 clases de escena (interior/exterior mediante `IO_places365.txt`).
- Inferencia optimizada en BPU de RDK S100/S100P con salida de logits y soporte de top-k y softmax en la API de BCDL.
- Integración con la librería BCDL (C++17 con bindings de Python) para carga directa del `.hbm`.
- No incluye generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificación de escenas en robótica de borde: integrar el `.hbm` en un robot con RDK S100P para etiquetar el entorno (interior/exterior, tipo de sala) a 1240 FPS y 0,80 ms por fotograma en BPU, dejando la CPU libre para el resto del pipeline.
- Moderación o filtrado de imágenes por contexto: usar la etiqueta interior/exterior y la clase de escena para enrutar contenido en plataformas con requisitos de categorización.
- Analítica de vídeo en tiempo real: procesar flujos NV12 directamente desde la cámara con el preprocesado de BCDL y obtener top-5 de escena por fotograma.
- Sistemas de vigilancia y domótica: detectar si una cámara ve un interior o un exterior y clasificar la estancia para activar automatizaciones.
- Indexación y búsqueda de archivos fotográficos: etiquetar automáticamente imágenes por escena (oficina, cocina, montaña) para organizar bibliotecas.
- Vehículos autónomos o AGV en entornos controlados: reconocer el tipo de escena (aparcamiento, túnel, carretera) como señal auxiliar de bajo coste computacional.
- Prototipado y evaluación de despliegues en NPU: usar el modelo como referencia reproducible para validar el rendimiento de BCDL y la BPU antes de portar modelos propios.

## Benchmarks y rendimiento

Mediciones del autor en una RDK S100P (`hrt_model_exec perf`, un hilo, 300 fotogramas, mínimo de tres rondas; tiempo solo de BPU):

| Build | Latencia | Throughput | Top-1 | Top-5 |
|---|---|---|---|---|
| Modelo float | — | — | 54,6 % | 85,0 % |
| Este build (int8 `.hbm`) | 0,80 ms | 1240 FPS | 54,5 % | 84,6 % |
| Este build, escenas de interior | — | — | 55,9 % | 86,1 % |
| Modelo float, escenas de interior | — | — | 55,9 % | 86,5 % |

Precisión medida sobre las 36.380 imágenes de validación de Places365 que no se usan en la calibración. El preprocesado de CPU se suma a la latencia de BPU y está documentado por tarea en `benchmarks/RESULTS.md` de BCDL.

## Requisitos de hardware

- Hardware objetivo: placas D-Robotics RDK S100 y RDK S100P con BPU; el `.hbm` está compilado específicamente para esa arquitectura.
- VRAM/HBM: el artefacto ocupa 27,0 MB; no se especifica el consumo de memoria en ejecución en la información disponible.
- No está pensado para GPU convencional (A100, H100, RTX 4090) ni para ejecución en CPU con llama.cpp, Ollama o vLLM; requiere el runtime de BPU y la librería BCDL.
- Despliegue: BCDL (C++17 con bindings de Python), instalable vía `conda install -c https://mirrors.ruis.ai/conda -c conda-forge bcdl py-opencv`.
- Latencia y throughput medidos: 0,80 ms y 1240 FPS en BPU (S100P, un hilo, 300 fotogramas), sin contar el preprocesado de CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa, el propio modelo float de Places365-CNN (54,6 % top-1 / 85,0 % top-5) es la alternativa directa, pero no está empaquetado para BPU en este repositorio. Otros clasificadores de escenas o de imagen (por ejemplo, variantes de ResNet o modelos de clasificación genéricos) no se comparan en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de ambigüedad en las etiquetas: las 365 clases de escena son intrínsecamente ambiguas (oficina / cubículos / oficina en casa); el autor recomienda leer top-5 en lugar de top-1. Un 8 % de las imágenes cambian su top-1 entre el modelo float y este build sin pérdida de precisión, porque sus dos primeras clases están casi empatadas.
- Preprocesado obligatorio: redimensionar a 256x256 y recorte central a 224x224; usar letterbox cuesta 3,6 puntos de top-1 en float.
- Sin capacidades de texto, razonamiento, código ni multilingües; es exclusivamente un clasificador de imágenes.
- Licencia: los pesos y el artefacto compilado están bajo CC BY, con atribución obligatoria al proyecto Places o al paper de Zhou et al. (TPAMI 2017). Los derechos de autor de las imágenes del dataset pertenecen a sus propietarios y el dataset se distribuye para investigación mediante formulario; nada de eso se incluye aquí. BCDL es Apache-2.0 e independiente de estos términos.
- Dependencia de hardware propietario: el `.hbm` solo se ejecuta en BPU de RDK S100/S100P; no es portable a otras plataformas sin recompilar.
- Sesgos del dataset Places365 no documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es 0,0 GB en los metadatos, lo que puede indicar que los archivos no están subidos o que la información está incompleta; conviene verificar la disponibilidad real de los ficheros antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/bcdl-places365
- Repositorio BCDL: https://github.com/ruisv/bcdl
- Receta de conversión y zoo de modelos: https://github.com/ruisv/bcdl-model-zoo
- Resultados de benchmarks de BCDL: https://github.com/ruisv/bcdl/blob/main/benchmarks/RESULTS.md
- API de Python de BCDL: https://github.com/ruisv/bcdl/blob/main/docs/API.md#classification
- API en chino: https://github.com/ruisv/bcdl/blob/main/docs/API.zh.md
- Upstream Places365-CNN (MIT CSAIL): https://github.com/CSAILVision/places365
- Proyecto Places: http://places2.csail.mit.edu/
- Paper: Zhou et al., *Places: A 10 million Image Database for Scene Recognition*, TPAMI 2017
