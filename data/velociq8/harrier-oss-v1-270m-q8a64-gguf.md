# VelociQ8/harrier-oss-v1-270m-Q8A64-GGUF

## Resumen

Harrier-oss-v1-270m-Q8A64-GGUF es la conversión al formato Q8A64 del modelo de embeddings `microsoft/harrier-oss-v1-270m` de Microsoft, publicada por el usuario VelociQ8. No es un modelo generativo: es un encoder de texto que transforma frases y documentos en vectores densos de 640 dimensiones, pensados para recuperación de información, similitud semántica, clustering, clasificación, minería de bitextos y reranking. El checkpoint original declara una arquitectura causal (decoder-only) y una ventana de contexto de 32.768 tokens.

La relevancia de esta ficha no está en el modelo base, sino en el formato: Q8A64 es un esquema de pesos de 8 bits propietario de VelociQ8, un runtime derivado de llama.cpp orientado a inferencia en CPU sobre Arm (aarch64) y x86-64. El archivo solo carga en VelociQ8 1.1 o superior; llama.cpp estándar, Ollama convencional y el resto de herramientas GGUF no pueden leerlo. Esto lo convierte en una pieza de infraestructura muy específica, útil para quien ya haya adoptado ese runtime, y prácticamente inútil fuera de él.

Con 283.168.768 parámetros reales y un repositorio de 1,4 GB, el modelo es pequeño y está pensado para ejecutarse sin GPU. La licencia MIT del checkpoint original se mantiene, aunque el runtime necesario es software propietario de uso gratuito, un matiz importante para despliegues en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) según la configuración del checkpoint original; uso como encoder de embeddings |
| Parámetros totales | 283.168.768 (270M nominales) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo original) |
| Tipos de cuantización | Q8A64 (pesos de 8 bits, formato propietario VelociQ8) |
| Idiomas soportados | Multilingüe |
| Licencia | MIT (pesos); runtime VelociQ8 propietario de uso gratuito |
| Formato de pesos | GGUF con cuantización Q8A64 (solo VelociQ8 1.1+) |
| Dimensión de embeddings | 640 |
| Pipeline | feature-extraction |
| Tamaño del repositorio | 1,4 GB |
| Modelo base | microsoft/harrier-oss-v1-270m |

## Arquitectura y entrenamiento

El checkpoint original de Microsoft declara una arquitectura causal (decoder-only), y la conversión respeta esa declaración, según indica la nota de conversión de la model card. Aunque se trata de un transformer causal, el modelo se emplea como extractor de features: genera un vector de 640 dimensiones por entrada. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste contrastivo; esos datos no están disponibles en la información proporcionada.

La innovación técnica relevante está en el formato de pesos, no en el modelo. Q8A64 cuantiza los pesos a 8 bits y el runtime VelociQ8 (basado en llama.cpp) selecciona kernels optimizados para Arm con dotprod (Ampere Altra, AWS Graviton2 y posteriores, Neoverse N1 y posteriores) o para x86-64 con AVX2 y FMA (Haswell, Zen y posteriores). La variante `arm64-multi` elige los mejores kernels en el arranque para cualquier CPU Arm de 64 bits. El runtime incluye `llama-server`, `llama-cli`, `llama-embedding`, `llama-bench` y `llama-quantize`, con API HTTP compatible con OpenAI, y dispone de imágenes Docker y archivos portables de Ollama con soporte Vulkan y CUDA.

## Capacidades

- Generación de embeddings de texto de 640 dimensiones para similitud semántica y recuperación densa.
- Búsqueda semántica y recuperación para pipelines RAG.
- Clustering de documentos y textos.
- Clasificación de texto por similitud vectorial.
- Minería de bitextos (alineación de pares de frases entre idiomas).
- Reranking de resultados de recuperación.
- Soporte multilingüe declarado, sin lista explícita de idiomas.
- Convención de instrucciones: las consultas llevan una instrucción de tarea de una frase; los documentos no llevan ninguna.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica sobre documentación interna: se indexan los documentos con el modelo (sin instrucción) y se consultan con una instrucción de una frase; los vectores de 640 dimensiones caben holgadamente en índices vectoriales y el contexto de 32.768 tokens permite indexar pasajes largos sin trocear en exceso.
- RAG en entornos sin GPU: al ejecutarse en CPU sobre Arm o x86-64, encaja en servidores de bajo coste o en clústeres de Graviton donde no hay aceleradores disponibles.
- Deduplicación y clustering de corpus: se generan embeddings de un corpus multilingüe y se agrupan por similitud para detectar duplicados o temas, aprovechando el soporte multilingüe declarado.
- Clasificación zero-shot de tickets o correos: se comparan los embeddings de los mensajes con los de descripciones de categorías y se asigna la más cercana, sin entrenamiento adicional.
- Reranking en un pipeline de dos etapas: tras una recuperación léxica o vectorial amplia, se reordenan los candidatos con la similitud del modelo, que es lo bastante pequeño para evaluar decenas de pares por consulta en CPU.
- Minería de bitextos para construir corpus paralelos: se calculan embeddings de frases en dos idiomas y se alinean por similitud, un caso de uso declarado explícitamente por el autor.
- Filtrado semántico en ingesta de datos: se descartan documentos irrelevantes antes de pasarlos a un LLM mayor, reduciendo coste y latencia del pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no tiene mediciones propias y que solo se ha verificado que carga y se ejecuta. No se dispone de datos de MTEB, latencia ni throughput.

## Requisitos de hardware

- VRAM: no requiere GPU; el archivo pesa 1,4 GB y está diseñado para inferencia en CPU.
- CPU recomendadas: Arm con dotprod (Ampere Altra, AWS Graviton2 o posterior, Neoverse N1 o posterior); cualquier Arm de 64 bits con la variante `arm64-multi`; x86-64 con AVX2 y FMA (Intel Haswell, AMD Zen o posterior).
- GPU: opcional. Las variantes de Ollama para x86-64 pueden usar GPU NVIDIA, AMD o Intel mediante Vulkan; las variantes CUDA requieren GPU NVIDIA Turing (RTX 20) o posterior.
- Cabe en cualquier equipo consumer: el requisito real es el sistema operativo y la CPU, no la memoria gráfica.
- Despliegue: exclusivamente mediante el runtime VelociQ8 (archivos Linux arm64, arm64-multi, x64, Windows x64, Ollama portable y Docker `ghcr.io/dhaern/velociq8`). No funciona con llama.cpp estándar, Ollama convencional ni otras herramientas GGUF.
- Requisito de sistema: glibc 2.28 o superior en Linux. El runtime no descarga modelos; hay que pasar el archivo con `-m`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión | Licencia | Formato |
|---|---|---|---|---|---|
| harrier-oss-v1-270m-Q8A64 (esta ficha) | 283M | 32.768 | 640 | MIT (runtime propietario) | Q8A64, solo VelociQ8 |
| microsoft/harrier-oss-v1-270m (original) | 270M | 32.768 | 640 | MIT | safetensors, transformers |
| Alternativas de embeddings multilingües de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el checkpoint original de Microsoft: mismas capacidades y misma licencia de pesos, pero el original se ejecuta en el ecosistema estándar (transformers, sentence-transformers) y esta conversión queda atada al runtime VelociQ8. No se dispone de datos de benchmarks para comparar el rendimiento frente a otras familias de embeddings.

## Limitaciones y advertencias

- Dependencia total del runtime: el archivo solo carga en VelociQ8 1.1 o superior. Los fragmentos automáticos de "Use this model" de Hugging Face (llama.cpp, Ollama y similares) no funcionan con estos archivos.
- El runtime es software propietario de uso gratuito, no open source, aunque los pesos sean MIT. Conviene revisar los términos antes de integrarlo en producción.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; usarlo para esas tareas es un error de categoría.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud vectorial puede producir recuperaciones irrelevantes si no se respeta la convención de instrucción en consultas y ausencia de instrucción en documentos.
- Sesgos: no disponibles en la información proporcionada; el modelo base no documenta evaluaciones de sesgo en esta ficha.
- Idiomas: se declara multilingüe sin lista explícita; el rendimiento por idioma no está documentado.
- Contexto: los 32.768 tokens corresponden al modelo original; no se confirma que la conversión Q8A64 preserve exactamente esa ventana.
- Sin mediciones de calidad: no hay benchmarks propios ni comparativas publicadas, por lo que la calidad de los embeddings en un dominio concreto debe validarse empíricamente antes de desplegar.
- Adopción muy baja: 67 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VelociQ8/harrier-oss-v1-270m-Q8A64-GGUF
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Runtime VelociQ8 (GitHub): https://github.com/dhaern/VelociQ8
- Releases del runtime: https://github.com/dhaern/VelociQ8/releases
- Documentación de uso: https://github.com/dhaern/VelociQ8/blob/main/docs/usage.md
- Imagen Docker: https://github.com/dhaern/VelociQ8/pkgs/container/velociq8
- Otros modelos del autor: https://huggingface.co/VelociQ8
- Licencia MIT: https://opensource.org/license/mit
