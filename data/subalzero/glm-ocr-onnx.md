# Subalzero/GLM-OCR-ONNX

## Resumen

GLM-OCR-ONNX es la exportación a formato ONNX del modelo de reconocimiento óptico de caracteres GLM-OCR, desarrollado originalmente por Z.ai (organización zai-org). Esta versión la publica el usuario Subalzero y está pensada para usarse directamente con ONNX Runtime, lo que facilita el despliegue en entornos donde no se quiere depender de PyTorch ni de Transformers en tiempo de inferencia.

El repositorio contiene el modelo descompuesto en varios grafos ONNX: codificador de visión fusionado, capa de embeddings, modelo de prefill y modelo de decode. Esta separación permite ejecutar la fase de procesamiento del prompt y la generación autorregresiva de tokens de forma independiente, lo que resulta útil para optimizar el rendimiento en CPU y CUDA. El pipeline declarado es image-to-text y el modelo soporta ocho idiomas: chino, inglés, francés, español, ruso, alemán, japonés y coreano.

La relevancia de esta versión radica en su portabilidad y su licencia MIT, que permite uso comercial sin restricciones adicionales, además de su compatibilidad con herramientas externas como Flux (OCR basado en Java). El tamaño del repositorio es de 4,1 GB, lo que da una idea del peso de los pesos exportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder + LLM decoder (prefill/decode separados en ONNX); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base está etiquetado como quantized, pero la cuantización concreta no se especifica) |
| Idiomas soportados | zh, en, fr, es, ru, de, ja, ko |
| Licencia | MIT |
| Formato de pesos | ONNX (vision_encoder_fused.onnx, embedding.onnx, llm_prefill.onnx, llm_decode.onnx) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base zai-org/GLM-OCR, un modelo multimodal de imagen a texto. La exportación ONNX divide el grafo en cuatro componentes: el codificador de visión, la capa de embeddings, el modelo de prefill (procesa el prompt completo) y el modelo de decode (genera tokens de forma autorregresiva). Esto permite ejecutar cada etapa con sesiones independientes de ONNX Runtime y aplicar optimizaciones diferentes a cada una.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se empleó RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas del modelo base más allá de lo que implica la separación prefill/decode.

## Capacidades

- Reconocimiento óptico de caracteres en imágenes (pipeline image-to-text).
- Generación de texto a partir de imágenes, orientada a transcripción de documentos.
- Soporte multilingüe en ocho idiomas: chino, inglés, francés, español, ruso, alemán, japonés y coreano.
- Ejecución end-to-end en ONNX Runtime, tanto en CPU como en CUDA, con optimizaciones específicas por dispositivo.
- Integración con el procesador de Transformers (AutoProcessor) para el tokenizado.
- Compatibilidad con Flux, herramienta OCR basada en Java, mencionada por el autor.

## Casos de uso

- Digitalización de documentos en varios idiomas: el modelo puede procesar imágenes de documentos en cualquiera de los ocho idiomas soportados y devolver el texto, lo que resulta útil para archivos y expedientes con mezcla de idiomas.
- Extracción de texto en aplicaciones Java: gracias a Flux, el modelo puede integrarse en pipelines JVM sin necesidad de Python en producción.
- Despliegue ligero en CPU: al usar ONNX Runtime con CPUExecutionProvider y ajuste automático de hilos, el modelo puede ejecutarse en servidores sin GPU para tareas de OCR por lotes.
- Procesamiento en GPU con CUDA: el script de inferencia activa CUDAExecutionProvider con optimizaciones de memoria, adecuado para flujos de OCR de mayor volumen.
- Componente de preprocesado en pipelines documentales: la salida de texto puede alimentar etapas posteriores de extracción de entidades, clasificación o indexación.
- Aplicaciones de accesibilidad: transcripción de textos contenidos en imágenes para lectores de pantalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 4,1 GB, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos ONNX.
- GPU recomendadas: no especificadas. El script de inferencia soporta CUDAExecutionProvider y hace mención a TensorRT como opción futura (deshabilitada temporalmente por requisitos de inferencia de formas).
- CPU: soportada mediante CPUExecutionProvider con paralelismo configurable (intra_op_num_threads según núcleos disponibles).
- Cabe en GPU de consumo: no disponible (no se especifica el tamaño de parámetros ni la cuantización exacta).
- Opciones de despliegue: ONNX Runtime (CPU y CUDA), Transformers para el procesador, y Flux (Java).
- Latencia y throughput: no disponibles. El autor menciona que la versión posterior al 2026-03-07 tiene mejor rendimiento de inferencia, sin cifras.

## Comparativa con modelos similares

No hay información suficiente en la documentación disponible para comparar con alternativas concretas. El único punto de referencia es el modelo base zai-org/GLM-OCR, del que esta versión es una exportación ONNX.

| Modelo | Formato | Licencia | Idiomas | Notas |
|---|---|---|---|---|
| Subalzero/GLM-OCR-ONNX | ONNX | MIT | 8 idiomas | Exportación ONNX, 4,1 GB |
| zai-org/GLM-OCR | no disponible | no disponible | no disponible | Modelo base |

## Limitaciones y advertencias

- No se han documentado sesgos conocidos ni tasas de alucinación.
- No se especifica la longitud de contexto, por lo que el número de tokens de salida por imagen no está acotado en la documentación.
- El modelo está orientado a OCR; no se documentan capacidades de razonamiento, código o matemáticas.
- La calidad de la inferencia depende de la versión descargada: el autor advierte de que las descargas anteriores al 2026-03-07 tienen peor rendimiento y conviene volver a descargar el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- Aunque la licencia es MIT, el modelo base y los términos de zai-org/GLM-OCR no se detallan en la información disponible; conviene revisar la licencia del modelo base antes de un uso comercial.
- El soporte de TensorRT está deshabilitado en el script de inferencia, así que la mejor ruta de aceleración en GPU no está disponible de serie.

## Enlaces

- https://huggingface.co/Subalzero/GLM-OCR-ONNX
- https://huggingface.co/zai-org/GLM-OCR
- https://github.com/ningpp/flux
