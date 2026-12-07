# VelociQ8/harrier-oss-v1-0.6b-Q8A64-GGUF

## Resumen

harrier-oss-v1 0.6B Q8A64 es una conversión cuantizada del modelo de embeddings de texto `microsoft/harrier-oss-v1-0.6b` de Microsoft, publicada por el usuario VelociQ8. El modelo original es un encoder de texto que transforma frases y documentos en vectores densos de 1024 dimensiones, pensado para tareas de recuperación de información, búsqueda semántica, clustering, clasificación, minería de bitextos y reranking. Esta versión concreta no es un modelo nuevo: es el mismo modelo base reempaquetado en el formato propietario Q8A64 de VelociQ8, un formato de pesos de 8 bits diseñado para inferencia rápida en CPU sobre arquitecturas Arm64 y x86-64.

La relevancia de esta ficha está en el formato, no en el modelo. Q8A64 solo se carga con el runtime VelociQ8 1.1 o superior, un software propietario de uso gratuito construido sobre llama.cpp que replica sus herramientas (`llama-server`, `llama-cli`, `llama-embedding`, `llama-bench`, `llama-quantize`) y su API HTTP compatible con OpenAI. Esto significa que las herramientas estándar de GGUF, incluido llama.cpp estándar, Ollama convencional o los snippets automáticos de Hugging Face, no pueden cargar estos ficheros.

El modelo base tiene 620.823.680 parámetros reales (aproximadamente 0,6 mil millones), un contexto declarado de 32.768 tokens en el modelo original y licencia MIT. El repositorio ocupa 2,1 GB y acumula 65 descargas y 1 like en el momento de la consulta. Es una opción a considerar cuando se necesita un encoder multilingüe de embeddings ejecutándose íntegramente en CPU, especialmente en servidores Arm (Graviton, Ampere Altra) donde el soporte de kernels optimizados es más escaso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer para embeddings de texto (modelo base `microsoft/harrier-oss-v1-0.6b`) |
| Parametros totales | 620.823.680 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (modelo original) |
| Tipos de cuantizacion | Q8A64 (8 bits, formato propietario VelociQ8) |
| Idiomas soportados | Multilingüe |
| Licencia | MIT |
| Formato de pesos | GGUF con cuantización Q8A64 (solo cargable con runtime VelociQ8 1.1+) |
| Dimension de embedding | 1024 |
| Tamano del repositorio | 2,1 GB |
| Pipeline | feature-extraction |
| Runtime requerido | VelociQ8 1.1 o superior (propietario, uso gratuito) |
| Plataformas | Linux arm64, Linux x86-64, Windows x86-64; Docker; Ollama portable incluido |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de tipo BERT-like orientado a la generación de embeddings de frase y documento, con una dimensión de salida de 1024 y una ventana de contexto de 32.768 tokens. La model card de esta conversión no aporta detalles sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron etapas de ajuste como RLHF o DPO; esa información correspondería a la model card del modelo original de Microsoft, que no se incluye en la información proporcionada. Tampoco se documenta ninguna innovación arquitectónica específica más allá de la naturaleza encoder del modelo.

La contribución técnica de esta publicación es el formato Q8A64: una cuantización de pesos a 8 bits con kernels optimizados para CPU. El runtime VelociQ8 distribuye binarios con detección de instrucciones (dotprod en Arm, AVX2 y FMA en x86-64), una variante multi-kernel para Arm que selecciona los mejores kernels en el arranque, y archivos portables de Ollama 0.40.13 que incluyen VelociQ8 internamente. En x86-64 los archivos de Ollama pueden usar GPU NVIDIA, AMD o Intel a través de Vulkan, y existen además variantes con CUDA para GPUs Turing o posteriores. Los binarios Linux requieren glibc 2.28 o superior.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones para frases, párrafos y documentos.
- Búsqueda semántica y recuperación de información sobre corpus multilingües.
- Similitud semántica entre pares de textos (sentence-similarity).
- Clustering de documentos y agrupación temática.
- Clasificación de texto mediante representaciones vectoriales.
- Minería de bitextos para corpus paralelos.
- Reranking de resultados de recuperación.
- Soporte multilingüe declarado por el autor.
- Modo de instrucción de tarea: las consultas (queries) aceptan una instrucción de una frase; los documentos no la llevan.
- Inferencia en CPU sobre Arm64 (aarch64) y x86-64, sin necesidad de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Búsqueda semántica en documentación interna: indexar manuales, wikis y PDFs como vectores de 1024 dimensiones y recuperar por similitud coseno; el contexto de 32.768 tokens del modelo base permite vectorizar documentos largos sin trocear en exceso.
- RAG sobre corpus multilingües: usar el modelo como retriever en pipelines de generación aumentada, con instrucciones de tarea en las queries para mejorar la precisión de recuperación en varios idiomas.
- Deduplicación y clustering de catálogos: agrupar registros de producto, tickets o artículos por similitud vectorial para consolidar duplicados y detectar temas recurrentes.
- Clasificación de tickets de soporte: generar embeddings de cada ticket y entrenar un clasificador ligero encima para enrutar a departamentos, ejecutándose íntegramente en CPU en servidores Arm (Graviton, Ampere Altra) sin coste de GPU.
- Minería de bitextos: alinear oraciones entre corpus paralelos para construir datasets de traducción, aprovechando la capacidad multilingüe del encoder.
- Reranking en motores de búsqueda: reordenar los resultados de un retriever léxico o vectorial previo usando la similitud del modelo, con latencia baja gracias a los kernels de 8 bits en CPU.
- Despliegue en edge o entornos sin GPU: servir el endpoint compatible con OpenAI de VelociQ8 (`llama-server`) en máquinas modestas x86-64 o Arm, con la variante portable de Ollama si se prefiere ese flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el autor no aporta mediciones propias y que la única verificación realizada es que el fichero carga y se ejecuta correctamente. No se dispone de cifras de MTEB, MMLU, HumanEval ni de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo principal, que es CPU. El repositorio ocupa 2,1 GB en disco; la huella en memoria para inferencia en CPU es del orden del tamaño del fichero más overhead del runtime.
- GPU recomendadas: opcionales. En x86-64, las variantes de Ollama de VelociQ8 pueden usar GPU NVIDIA, AMD o Intel vía Vulkan; existen archivos con CUDA para GPUs NVIDIA Turing o posteriores (RTX 20 series en adelante) con driver actualizado.
- Cabe en CPU consumer: sí, es el caso de uso principal. Funciona en cualquier CPU x86-64 con AVX2 y FMA (Intel Haswell, AMD Zen o posteriores) y en CPU Arm64 de 64 bits, con kernels optimizados para Arm con dotprod (Ampere Altra, AWS Graviton2 y posteriores, Neoverse N1 y posteriores).
- Opciones de despliegue: exclusivamente el runtime VelociQ8 1.1 o superior, que incluye `llama-server` (API HTTP compatible con OpenAI), `llama-cli`, `llama-embedding`, `llama-bench` y `llama-quantize`. Hay archivos para Linux arm64, Linux x86-64, Windows x86-64, Ollama portable 0.40.13 (Linux y Windows) y una imagen Docker `ghcr.io/dhaern/velociq8`. No funciona con llama.cpp estándar, Ollama convencional ni los snippets de Hugging Face.
- Latencia y throughput: no disponibles. No se han publicado mediciones en la información proporcionada.
- Requisito de sistema: glibc 2.28 o superior en Linux. El runtime no descarga modelos; hay que bajar el fichero del repositorio y pasarlo con `-m`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Formato | Licencia | Runtime |
|---|---|---|---|---|---|---|
| VelociQ8 harrier-oss-v1-0.6b Q8A64 | 620,8 M | 32.768 | 1024 | GGUF Q8A64 | MIT | VelociQ8 1.1+ (propietario, gratuito) |
| microsoft/harrier-oss-v1-0.6b (original) | 620,8 M | 32.768 | 1024 | safetensors | MIT | Transformers, sentence-transformers, TEI |
| Alternativas de embeddings de ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más útil es contra el modelo original de Microsoft: misma arquitectura, mismos parámetros y misma licencia, pero el original se ejecuta con el stack estándar de Hugging Face y el cuantizado exige el runtime propietario de VelociQ8. No se dispone de datos de rendimiento para comparar la calidad de los embeddings entre ambos, ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los ficheros Q8A64 solo cargan con VelociQ8 1.1 o superior. llama.cpp estándar, Ollama convencional y los snippets automáticos de Hugging Face no funcionan con este repositorio.
- Sin benchmarks propios: el autor no publica mediciones de calidad de embeddings ni de latencia; solo confirma que el modelo carga y se ejecuta.
- Es un encoder, no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso; no debe evaluarse como un LLM.
- Riesgo de sesgo y alucinación: no documentado en la información disponible. Como modelo de embeddings, los sesgos se manifestarían en la recuperación (falsos negativos o positivos por sesgo semántico) y no en texto generado.
- Cobertura idiomática: el autor declara soporte multilingüe, pero no se detalla la lista de idiomas ni su calidad relativa; conviene validar en el idioma objetivo antes de producción.
- Licencia MIT en los pesos, pero el runtime VelociQ8 es software propietario de uso gratuito: revisar los términos del runtime si el despliegue es comercial, ya que la licencia MIT cubre los pesos, no necesariamente el binario de ejecución.
- Instrucciones de tarea: las queries requieren una instrucción de una frase y los documentos no; usar el formato incorrecto degrada la calidad de recuperación.
- Madurez y adopción: 65 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy baja y poca validación comunitaria.
- Fecha del repositorio: creado en octubre de 2026 según los metadatos, un dato que conviene contrastar antes de tomar decisiones de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VelociQ8/harrier-oss-v1-0.6b-Q8A64-GGUF
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Runtime VelociQ8 (GitHub): https://github.com/dhaern/VelociQ8
- Releases del runtime: https://github.com/dhaern/VelociQ8/releases
- Documentación de uso: https://github.com/dhaern/VelociQ8/blob/main/docs/usage.md
- Imagen Docker: https://github.com/dhaern/VelociQ8/pkgs/container/velociq8
- Perfil del autor: https://huggingface.co/VelociQ8
- Pestaña de comunidad del repositorio: https://huggingface.co/VelociQ8/harrier-oss-v1-0.6b-Q8A64-GGUF/discussions
- Carpeta de runtime en el repositorio: https://huggingface.co/VelociQ8/harrier-oss-v1-0.6b-Q8A64-GGUF/tree/main/runtime
