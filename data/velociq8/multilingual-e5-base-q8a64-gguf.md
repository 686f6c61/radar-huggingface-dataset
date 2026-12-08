# VelociQ8/multilingual-e5-base-Q8A64-GGUF

## Resumen

El modelo `VelociQ8/multilingual-e5-base-Q8A64-GGUF` es una conversión del modelo de embeddings `intfloat/multilingual-e5-base` al formato propietario Q8A64 de VelociQ8, un runtime derivado de llama.cpp orientado a inferencia eficiente en CPU sobre arquitecturas Arm (aarch64) y x86-64. El modelo original, desarrollado por intfloat (Liang Wang y colaboradores), es un encoder transformer de aproximadamente 280 millones de parámetros que genera vectores densos de 768 dimensiones y está diseñado para tareas de recuperación, similitud semántica, clasificación y clustering multilingüe en alrededor de 100 idiomas.

La relevancia de esta conversión radica en que permite ejecutar el modelo de embeddings en CPU sin GPU, con pesos cuantizados a 8 bits, lo que reduce el consumo de memoria y facilita el despliegue de pipelines RAG y búsqueda semántica en servidores sin acelerador dedicado. El modelo base emplea la convención de prefijos `query:` y `passage:` para las entradas, un detalle crítico para obtener resultados correctos en recuperación.

Un aspecto fundamental a tener en cuenta es que el archivo solo carga en VelociQ8 1.1 o superior; las herramientas GGUF estándar, incluido llama.cpp convencional, no pueden leer el formato Q8A64. Los fragmentos de código que Hugging Face muestra automáticamente para llama.cpp u Ollama no funcionan con estos pesos. La licencia de los pesos es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings de frases) |
| Parametros totales | 480.486.112 (safetensors); la model card cita ~280M, discrepancia no aclarada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el modelo original |
| Tipos de cuantizacion | Q8A64 (8 bits, formato propietario VelociQ8) |
| Idiomas soportados | Multilingüe (~100 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF con cuantización Q8A64 |
| Dimension de los embeddings | 768 |
| Pipeline | feature-extraction |
| Tamano del repositorio | 1,8 GB |
| Modelo base | intfloat/multilingual-e5-base |
| Runtime requerido | VelociQ8 1.1 o superior |

## Arquitectura y entrenamiento

El modelo base `multilingual-e5-base` es un transformer encoder derivado de la familia E5, entrenada con objetivos de aprendizaje contrastivo sobre pares de texto para producir embeddings de frase comparables mediante similitud coseno. La model card de esta conversión no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la documentación del modelo original de intfloat, no a esta ficha.

La innovación técnica de esta versión no reside en el entrenamiento, sino en el formato de pesos: Q8A64 es una cuantización a 8 bits diseñada para el runtime VelociQ8, que incluye kernels optimizados para Arm con dotprod (Ampere Altra, AWS Graviton2 y posteriores, Neoverse N1 y posteriores) y para x86-64 con AVX2 y FMA (Intel Haswell, AMD Zen y posteriores). El runtime expone las herramientas habituales de llama.cpp (`llama-server`, `llama-cli`, `llama-embedding`, `llama-bench`, `llama-quantize`) con API HTTP compatible con OpenAI, y distribuye archivos portables de Ollama 0.40.13, incluidos binarios con soporte CUDA y Vulkan para GPU.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para similitud semántica y recuperación densa.
- Recuperación de información multilingüe en aproximadamente 100 idiomas con un único modelo.
- Búsqueda semántica sobre pasajes y consultas mediante los prefijos `query:` y `passage:`.
- Clasificación de texto y clustering por similitud de vectores.
- Extracción de características (`feature-extraction`) para pipelines RAG.
- Ejecución en CPU sin GPU, con soporte de Arm y x86-64.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en bases documentales: indexar pasajes con el prefijo `passage:` y consultar con `query:` para recuperar los fragmentos más relevantes por similitud coseno, sin necesidad de GPU.
- Pipelines RAG en producción: como recuperador en un sistema de generación aumentada, el modelo convierte documentos y preguntas en vectores de 768 dimensiones que alimentan una base vectorial; su ejecución en CPU abarata el componente de recuperación.
- Atención al cliente multilingüe: enrutar tickets hacia el departamento correcto comparando el embedding del mensaje con embeddings de referencia de cada categoría, con cobertura de decenas de idiomas sin modelos separados.
- Deduplicación y clustering de contenido: agrupar noticias, reseñas o incidencias similares calculando distancias entre embeddings, útil para moderación y análisis de corpus.
- Búsqueda interna en intranets corporativas: desplegar un motor de búsqueda semántica sobre documentación interna en servidores Arm (por ejemplo, AWS Graviton) sin aceleradores.
- Sistemas de recomendación por contenido: representar ítems y preferencias de usuario como vectores y ordenar candidatos por similitud semántica.
- Filtrado previo en pipelines de moderación: clasificar textos por proximidad a prototipos de categorías sensibles antes de un análisis más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el archivo no incluye mediciones propias más allá de la verificación de que carga y se ejecuta correctamente.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que el modelo está pensado para CPU; con pesos de 8 bits el consumo de memoria ronda los cientos de MB, aunque la model card no publica cifras exactas.
- CPU recomendadas: Arm con dotprod (Ampere Altra, AWS Graviton2 y posteriores, Neoverse N1 y posteriores) o x86-64 con AVX2 y FMA (Intel Haswell, AMD Zen y posteriores).
- GPU opcionales: los archivos portables de Ollama para x86-64 usan GPU NVIDIA, AMD o Intel mediante Vulkan; los binarios CUDA requieren GPU NVIDIA Turing o posterior (GeForce RTX 20 en adelante).
- Cabe en hardware de consumo: sí, al ejecutarse en CPU; en Windows se ha probado sobre Windows 11.
- Opciones de despliegue: exclusivamente el runtime VelociQ8 (versión 1.1 o superior), con `llama-server`, `llama-cli`, `llama-embedding`, `llama-bench` y `llama-quantize`; también hay imagen Docker `ghcr.io/dhaern/velociq8` y archivos portables de Ollama 0.40.13. No es compatible con llama.cpp estándar, Ollama convencional ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito de sistema: los archivos Linux necesitan glibc 2.28 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| VelociQ8/multilingual-e5-base-Q8A64-GGUF | ~480M (safetensors) / ~280M según model card | 512 tokens | 768 | MIT | GGUF Q8A64, solo runtime VelociQ8 |
| intfloat/multilingual-e5-base | ~280M según model card | 512 tokens | 768 | MIT | safetensors/PyTorch, ecosistema Hugging Face estándar |
| Otros modelos de embeddings multilingües de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas adicionales no está disponible en la información proporcionada. El principal diferenciador frente al modelo base es el formato cuantizado para CPU; el principal inconveniente es la dependencia de un runtime propietario.

## Limitaciones y advertencias

- El archivo solo carga en VelociQ8 1.1 o superior; llama.cpp estándar y otras herramientas GGUF no pueden leerlo.
- Los fragmentos de uso automáticos de Hugging Face para llama.cpp, Ollama y similares no funcionan con este archivo.
- VelociQ8 es software propietario de uso gratuito construido sobre llama.cpp; conviene revisar sus términos antes de integrarlo en producción.
- El contexto está limitado a 512 tokens, insuficiente para documentos largos sin troceado previo.
- Es un modelo de embeddings, no generativo: no responde preguntas ni produce texto.
- Omitir los prefijos `query:` y `passage:` degrada la calidad de la recuperación.
- Existe una discrepancia entre el número de parámetros del safetensors (480M) y el de la model card (~280M) que no está aclarada.
- No se han publicado benchmarks propios, por lo que el impacto de la cuantización Q8A64 en la calidad de los embeddings no está cuantificado.
- Riesgo de sesgos y alucinaciones semánticas heredado del modelo base, no evaluado en esta conversión.
- El modelo tiene 47 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VelociQ8/multilingual-e5-base-Q8A64-GGUF
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Runtime VelociQ8: https://github.com/dhaern/VelociQ8
- Releases del runtime: https://github.com/dhaern/VelociQ8/releases
- Documentación de uso: https://github.com/dhaern/VelociQ8/blob/main/docs/usage.md
- Imagen Docker: https://github.com/dhaern/VelociQ8/pkgs/container/velociq8
- Organización VelociQ8 en Hugging Face: https://huggingface.co/VelociQ8
- Foro de la comunidad del modelo: https://huggingface.co/VelociQ8/multilingual-e5-base-Q8A64-GGUF/discussions
- Paper de referencia (arXiv:2402.05672): https://arxiv.org/abs/2402.05672
