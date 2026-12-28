# Subalzero/GLM-OCR-ONNX

## Resumen

GLM-OCR-ONNX es una conversión a formato ONNX del modelo multimodal GLM-OCR de zai-org, orientado a tareas de image-to-text como el reconocimiento óptico de caracteres (OCR) y la extracción estructurada de contenido desde imágenes. La conversión ha sido realizada por el usuario Subalzero y está alojada en Hugging Face con la librería `onnxruntime`, lo que permite ejecutar la inferencia sin depender de PyTorch en el entorno de despliegue.

El paquete se divide en cuatro grafos ONNX independientes (vision encoder fusionado, capa de embeddings, modelo de prefill y modelo de decode) que cubren el pipeline completo de inferencia autorregresiva. El repositorio ocupa 6,7 GB y declara soporte para ocho idiomas: chino, inglés, francés, español, ruso, alemán, japonés y coreano. Se distribuye bajo licencia MIT y está pensado para escenarios de producción donde se prioriza la portabilidad de ejecución (CPU o CUDA) sobre el acceso al código fuente del modelo original.

Su relevancia actual radica en que facilita el despliegue de OCR multilingüe en entornos sin GPU o con stacks de inferencia basados en ONNX Runtime, un formato más ligero de integrar en aplicaciones C++, .NET o servicios embebidos que un checkpoint completo de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language encoder-decode (vision encoder + decoder de lenguaje autorregresivo), exportada a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El tag `base_model:quantized` indica que la conversión parte de una versión cuantizada del modelo base; el tipo concreto (INT8, INT4, etc.) no está detallado |
| Idiomas soportados | zh, en, fr, es, ru, de, ja, ko |
| Licencia | MIT |
| Formato de pesos | ONNX (ficheros `vision_encoder_fused.onnx`, `embedding.onnx`, `llm_prefill.onnx`, `llm_decode.onnx`) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema típico de un modelo de visión-lenguaje: un vision encoder procesa la imagen de entrada y genera features visuales, una capa de embeddings convierte los IDs de tokens en representaciones vectoriales, y el modelo de lenguaje se divide en dos grafos ONNX separados, uno de prefill (procesamiento del prompt inicial) y otro de decode (generación autorregresiva token a token). Esta separación en cuatro sesiones permite optimizaciones independientes y gestión explícita del estado KV.

No se dispone de información detallada en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovación técnica específica más allá de la exportación a ONNX —menciona TensorRT como opción deshabilitada temporalmente por requisitos de inferencia de formas (shape inference), lo que sugiere que la optimización half-precision en GPU aún no está validada en esta conversión.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) multilingüe en ocho idiomas.
- Conversión de imagen a texto estructurado (image-to-text pipeline).
- Procesamiento de imágenes RGB mediante vision encoder y extracción de features visuales.
- Generación autorregresiva de tokens de texto condicionada a la imagen, con control del número máximo de tokens generados.
- Ejecución en CPU (con paralelización por cores) y en GPU vía `CUDAExecutionProvider`.
- No se documentan capacidades de tool calling, agentes, vision sobre otros dominios, audio ni thinking mode en la información disponible.

## Casos de uso

- Digitalización de documentos multilingües: extracción de texto de facturas, contratos y formularios en los ocho idiomas soportados usando inferencia ONNX en CPU en entornos sin GPU.
- Servicio OCR embebido en aplicaciones .NET o C++: al estar en ONNX Runtime, puede integrarse directamente en stacks nativos sin cargar el stack de PyTorch.
- Pipelines de ingesta documental en producción: el modelo divide prefill y decode en grafos separados, lo que facilita el batching de prompts y la reutilización de sesiones en servidores concurrentes.
- Procesamiento de archivos históricos o digitalizaciones: uso del vision encoder sobre imágenes escaneadas para producir transcripciones indexables.
- Extracción de campos estructurados en sistemas de gestión documental, empleando el modelo como etapa de conversión imagen→texto antes de un postprocesado basado en reglas.
- Automatización de tramitación administrativa: reconocimiento de formularios y documentos oficiales en español, catalán no cubierto, pero sí español, francés y alemán.
- Despliegue en edge computing o dispositivos con CPU limitada: al estar exportado a ONNX, puede ejecutarse con los providers de CPU y regular el número de hilos por operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 6,7 GB en disco; parte del peso corresponde a la versión cuantizada del modelo base, aunque no se detalla el tamaño efectivo por grafo.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del provider y del tipo de cuantización subyacente.
- GPU recomendadas: no se especifican modelos concretos. El script de inferencia contempla `CUDAExecutionProvider`, con TensorRT deshabilitado en la versión actual por requisitos de shape inference.
- Ejecución en CPU: soportada explícitamente con `CPUExecutionProvider` y paralelización `intra_op_num_threads` ajustada al número de cores disponibles.
- Despliegue: ONNX Runtime es la única vía documentada. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos sobre modelos comparables ni resultados de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card es un duplicado literal de `ningpp/GLM-OCR-ONNX`; no aporta detalles sobre el proceso de cuantización, los parámetros exactos ni los datos de entrenamiento del modelo base.
- No se publican benchmarks ni métricas de calidad de OCR, por lo que no es posible validar el impacto de la cuantización sobre la precisión.
- El token máximo de generación por defecto del script de inferencia es 100, adecuado para pruebas pero potencialmente insuficiente para documentos largos.
- El soporte de TensorRT está deshabilitado en el código por requisitos de shape inference, lo que limita el aprovechamiento máximo de GPU.
- Al tratarse de una conversión de terceros y no del modelo oficial, no hay garantía de que la exportación preserve exactamente el comportamiento del checkpoint original.
- Riesgo de alucinación inherente a los modelos generativos: en OCR puede producir texto plausible pero incorrecto en imágenes de baja calidad.
- Sesgos conocidos: no se documentan, pero al derivar de un modelo base multilingüe sin detalles de entrenamiento, no es posible descartar sesgos en los idiomas menos representados (ru, ko, ja).
- Licencia MIT declarada por el autor de la conversión; conviene verificar la licencia del modelo base `zai-org/GLM-OCR` antes de uso comercial, ya que la cadena de licencias no está documentada en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Subalzero/GLM-OCR-ONNX
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Repositorio original duplicado: https://huggingface.co/ningpp/GLM-OCR-ONNX
