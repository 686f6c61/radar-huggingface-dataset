# VelociQ8/Solon-embeddings-large-0.1-Q8A64-GGUF

## Resumen

Solon-embeddings-large-0.1-Q8A64-GGUF es la conversión al formato Q8A64 de VelociQ8 del modelo de embeddings francés Solon-embeddings-large-0.1, desarrollado originalmente por Ordalie Tech. Se trata de un modelo de representación de texto (feature-extraction) que transforma frases y documentos en vectores densos de 1024 dimensiones, pensado para tareas de recuperación de información, búsqueda semántica, reranking y clasificación sobre corpus en francés.

La particularidad de esta ficha es el formato: Q8A64 es un formato propietario de pesos de 8 bits definido por VelociQ8, un runtime derivado de llama.cpp que ejecuta modelos GGUF exclusivamente en CPU (y opcionalmente GPU vía Vulkan o CUDA en las variantes Ollama). Esto significa que el archivo no es cargable por llama.cpp estándar, Ollama convencional ni otras herramientas GGUF habituales; requiere el runtime VelociQ8 1.1 o superior.

El modelo base tiene aproximadamente 833 millones de parámetros según los safetensors del repositorio (la model card original de Ordalie Tech no da cifra y el README de esta conversión menciona "unos 560M", discrepancia que conviene tener en cuenta). La ventana de contexto no está declarada en la card original; el archivo de configuración admite 514 posiciones, es decir, 512 tokens. Es relevante para equipos que despliegan RAG en francés sobre infraestructura sin GPU, especialmente en servidores Arm (Graviton, Ampere Altra) donde el runtime ofrece kernels optimizados con dotprod.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings tipo BERT, derivado de Solon-embeddings-large-0.1) |
| Parametros totales | 833.661.760 (safetensors del repo); el README de la conversión indica "unos 560M" |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (514 posiciones en el archivo de configuración); no declarada en la card original |
| Tipos de cuantizacion | Q8A64 (8 bits, formato propietario de VelociQ8); no compatible con GGUF estándar |
| Idiomas soportados | Francés (fr) |
| Licencia | MIT |
| Formato de pesos | GGUF con cuantización Q8A64 (cargable solo por runtime VelociQ8 1.1+) |
| Dimension de embeddings | 1024 |
| Tamano del repositorio | 2,5 GB |
| Pipeline | feature-extraction / sentence-similarity |
| Modelo base | OrdalieTech/Solon-embeddings-large-0.1 |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de la familia de los modelos de embeddings tipo BERT, con vectores de salida de 1024 dimensiones. Está especializado en francés y se emplea con un prefijo corto en las consultas (query prefix), práctica habitual en modelos de recuperación asimétrica donde la query y el documento se codifican de forma distinta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO; la model card original no los detalla y esta conversión tampoco los aporta.

La innovación técnica de esta ficha no está en el modelo sino en el runtime: VelociQ8 implementa un formato de pesos de 8 bits (Q8A64) con kernels optimizados para CPU, incluyendo rutas específicas para Arm con dotprod (Ampere Altra, AWS Graviton2 y posteriores, Neoverse N1 y posteriores) y para x86-64 con AVX2 y FMA (Haswell, Zen y posteriores). El runtime expone las herramientas habituales de llama.cpp (llama-server, llama-cli, llama-embedding, llama-bench, llama-quantize) con su misma API HTTP, incluidos los endpoints compatibles con OpenAI, y dispone de archivos portables de Ollama con soporte Vulkan y CUDA. La conversión no incluye mediciones propias de calidad; el autor solo verifica que el archivo carga y se ejecuta.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones para frases y documentos en francés.
- Búsqueda semántica y recuperación densa (dense retrieval) sobre corpus franceses.
- Similitud semántica entre pares de textos (sentence-similarity).
- Reranking de resultados de recuperación.
- Clasificación de texto mediante representaciones vectoriales.
- Soporte de prefijo de consulta para codificación asimétrica query/documento.
- Inferencia en CPU en Arm64 (aarch64) y x86-64, con kernels optimizados por arquitectura.
- API HTTP compatible con OpenAI a través del runtime VelociQ8 (llama-server).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de embeddings, no un LLM generativo.

## Casos de uso

- RAG sobre documentación en francés: indexar el corpus con embeddings de 1024 dimensiones y recuperar los fragmentos relevantes para un LLM generativo; el modelo es adecuado porque está entrenado específicamente para francés y su tamaño permite indexar grandes volúmenes en CPU.
- Búsqueda semántica en bases de conocimiento internas: sustituir búsqueda por palabras clave en portales corporativos franceses, aprovechando la similitud densa para consultas parafraseadas.
- Reranking en pipelines de recuperación: reordenar los top-k resultados de un retriever inicial con la similitud del modelo, mejorando la precisión sin necesidad de GPU.
- Clasificación y enrutamiento de tickets de soporte: generar embeddings de las incidencias y entrenar un clasificador ligero encima para asignar categorías o equipos, con la ventaja de que la inferencia corre en CPU en servidores Arm económicos.
- Deduplicación y agrupación de documentos: calcular similitudes entre documentos para detectar duplicados o agrupar contenido temáticamente en corpus franceses.
- Despliegue en edge o servidores sin GPU: en entornos con AWS Graviton o Ampere Altra, el runtime VelociQ8 con kernels dotprod permite servir el modelo sin acelerador, algo que los formatos GGUF estándar no ofrecen con este rendimiento en Arm.
- Filtrado previo en pipelines de moderación o compliance: comparar textos contra un conjunto de referencia de políticas en francés mediante similitud semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión indica explícitamente que no incluye mediciones propias más allá de verificar que el archivo carga y se ejecuta. Tampoco se aportan cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo principal, que es CPU. El repositorio ocupa 2,5 GB, coherente con pesos de 8 bits de un modelo de ~833M de parámetros más metadatos.
- GPU recomendadas: no requeridas. Las variantes Ollama para x86-64 pueden usar GPU NVIDIA, AMD o Intel vía Vulkan; las variantes CUDA requieren GPU NVIDIA Turing o posterior (RTX 20 en adelante) con driver actualizado.
- Cabe en CPU consumer: sí, en cualquier x86-64 con AVX2 y FMA (Haswell, Zen o posterior) o en Arm64 de 64 bits; los kernels optimizados requieren dotprod en Arm (Graviton2+, Neoverse N1+).
- Opciones de despliegue: runtime VelociQ8 1.5 (llama-server, llama-cli, llama-embedding, llama-bench), archivos portables de Ollama 0.40.13 con VelociQ8 integrado, imagen Docker ghcr.io/dhaern/velociq8, y binarios para Linux Arm64, Linux x64 y Windows x64. No es compatible con llama.cpp estándar, Ollama convencional ni otras herramientas GGUF.
- Requisitos de sistema: glibc 2.28 o superior en Linux.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Solon-embeddings-large-0.1-Q8A64-GGUF (esta ficha) | ~833M (safetensors); ~560M según README | 512 tokens | fr | MIT | GGUF Q8A64, solo runtime VelociQ8 |
| OrdalieTech/Solon-embeddings-large-0.1 (base) | ~833M (safetensors) | 512 tokens | fr | MIT | safetensors, transformers / sentence-transformers |
| Otros modelos de embeddings multilingües de tamano similar | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo base sin cuantizar: misma licencia y mismas capacidades, pero el original se ejecuta con transformers o sentence-transformers en GPU o CPU, mientras que esta conversión exige el runtime propietario VelociQ8 y está orientada a CPU. No se dispone de datos de benchmarks para comparar la pérdida de calidad por la cuantización a 8 bits.

## Limitaciones y advertencias

- El archivo solo carga en VelociQ8 1.1 o superior; los snippets automáticos de Hugging Face para llama.cpp, Ollama y herramientas similares no funcionan con él.
- VelociQ8 es software propietario de uso gratuito, no open source; introduce una dependencia de un runtime de un solo proveedor.
- Contexto limitado a 512 tokens: no apto para documentos largos sin troceado previo.
- Solo francés: el rendimiento en otros idiomas no está garantizado ni documentado.
- Discrepancia en el número de parámetros entre el README (~560M) y los safetensors del repo (833.661.760); conviene verificar el consumo real de memoria en el despliegue.
- No hay benchmarks publicados: no se puede cuantificar la degradación por la cuantización Q8A64 frente al modelo base.
- Riesgo de alucinación no aplica en sentido generativo, pero la recuperación puede devolver fragmentos irrelevantes si el corpus no está bien troceado o si las consultas no usan el prefijo recomendado.
- Sesgos: no documentados en la información disponible; al estar entrenado en francés, puede reflejar sesgos del corpus francófono original.
- Licencia MIT en los pesos, lo que permite uso comercial; las condiciones del runtime VelociQ8 son independientes y deben revisarse aparte.
- El repositorio tiene 56 descargas y 0 likes, con lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VelociQ8/Solon-embeddings-large-0.1-Q8A64-GGUF
- Modelo base: https://huggingface.co/OrdalieTech/Solon-embeddings-large-0.1
- Runtime VelociQ8 (GitHub): https://github.com/dhaern/VelociQ8
- Releases del runtime: https://github.com/dhaern/VelociQ8/releases
- Documentación de uso: https://github.com/dhaern/VelociQ8/blob/main/docs/usage.md
- Imagen Docker: https://github.com/dhaern/VelociQ8/pkgs/container/velociq8
- Perfil del autor: https://huggingface.co/VelociQ8
- Carpeta del runtime en el repo: https://huggingface.co/VelociQ8/Solon-embeddings-large-0.1-Q8A64-GGUF/tree/main/runtime
