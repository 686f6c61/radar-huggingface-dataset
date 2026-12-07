# VelociQ8/Zhinao-ChineseModernBert-Embedding-Q8A64-GGUF

## Resumen

Zhinao-ChineseModernBert-Embedding en formato Q8A64 es la conversión a 8 bits del modelo de embeddings de Qihoo 360 (equipo Zhinao), empaquetada por VelociQ8 para inferencia en CPU. El modelo original es un encoder basado en ModernBERT que transforma texto en chino, inglés o mixto en vectores densos de 768 dimensiones, pensados para recuperación, similitud semántica, clustering y clasificación. Esta versión Q8A64 mantiene esos usos pero sustituye el runtime habitual por VelociQ8, una implementación propietaria construida sobre llama.cpp y optimizada para CPU en Arm y x86.

El interés de esta ficha está en el formato, no en el modelo base: Q8A64 es un formato de pesos de 8 bits propio de VelociQ8 que solo carga con su runtime (versión 1.1 o superior), y que no es compatible con llama.cpp estándar, Ollama convencional ni las herramientas GGUF al uso. El modelo base declara unos 110 millones de parámetros sin contar los embeddings del tokenizador, aunque el checkpoint en safetensors del repositorio suma 353.193.472 parámetros totales, con una ventana de contexto de 512 tokens en el modelo original.

La relevancia práctica es acotada pero concreta: permite ejecutar un embedder bilingüe chino-inglés en servidores CPU sin GPU, con licencia Apache 2.0 en los pesos, en escenarios de RAG y búsqueda semántica donde el hardware acelerador no está disponible. El repositorio es pequeño (1,5 GB) y tiene un uso muy limitado (86 descargas, 0 likes en el momento de la consulta), lo que conviene tener en cuenta al evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (modelo base qihoo360/Zhinao-ChineseModernBert-Embedding) |
| Parametros totales | 353.193.472 (safetensors del repositorio); el modelo base declara ~110M sin embeddings del tokenizador |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens en el modelo original |
| Tipos de cuantizacion | Q8A64 (8 bits, formato propietario de VelociQ8) |
| Idiomas soportados | Chino (zh) e inglés (en), incluido texto mixto chino-inglés |
| Licencia | Apache 2.0 (pesos); el runtime VelociQ8 es software propietario de uso gratuito |
| Formato de pesos | GGUF con cuantización Q8A64 (solo cargable con VelociQ8 1.1+) |
| Dimension de embeddings | 768 |
| Pipeline | feature-extraction |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT adaptado al chino y al inglés por el equipo Zhinao de Qihoo 360, con salida de embeddings de 768 dimensiones y una ventana de contexto de 512 tokens. La model card de esta conversión no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aquí. El uso previsto es la extracción de características: el texto se codifica en un vector y las consultas incorporan una instrucción de tarea en el lado de la query, práctica habitual en embedders de recuperación.

La innovación de esta ficha es el formato Q8A64: pesos de 8 bits con kernels específicos para CPU que VelociQ8 selecciona en tiempo de ejecución según la arquitectura (dotprod en Arm, AVX2 y FMA en x86-64). El runtime expone las herramientas habituales de llama.cpp (`llama-server`, `llama-cli`, `llama-embedding`, `llama-bench`, `llama-quantize`) con la misma API HTTP, incluidos endpoints compatibles con OpenAI, y distribuye archivos portables de Ollama con soporte opcional de GPU vía Vulkan o CUDA. No hay datos publicados sobre la metodología de cuantización, el error introducido respecto al modelo original ni el proceso de calibración.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para chino, inglés y texto mixto.
- Similitud semántica entre frases y pares de textos (sentence-similarity).
- Recuperación de información y búsqueda semántica sobre corpus en chino e inglés.
- Soporte de instrucción de tarea en el lado de la consulta para recuperación.
- Clustering y clasificación de textos a partir de los vectores generados.
- Integración en pipelines RAG como codificador de documentos y consultas.
- Inferencia en CPU en Arm (AArch64, con dotprod o multi-kernel) y x86-64 (AVX2 y FMA).
- API HTTP compatible con OpenAI a través de `llama-server`; soporte de GPU opcional vía Vulkan o CUDA en los paquetes de Ollama.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en bases documentales bilingües chino-inglés: se indexan los documentos con el modelo y se codifican las consultas con instrucción de tarea; los 512 tokens de contexto obligan a trocear documentos largos en fragmentos.
- RAG sobre corpus internos en servidores sin GPU: al ejecutarse en CPU con Arm o x86-64, encaja en infraestructura de bajo coste donde no hay aceleradores disponibles.
- Deduplicación y clustering de tickets o artículos: los vectores de 768 dimensiones permiten agrupar textos similares por distancia coseno sin entrenamiento adicional.
- Clasificación de textos por similitud con prototipos: se codifican ejemplos de cada categoría y se asigna la clase del prototipo más cercano, útil para moderación o etiquetado en chino e inglés.
- Motor de recuperación en asistentes de atención al cliente: el modelo actúa como recuperador de respuestas candidatas antes de que un LLM generativo redacte la respuesta final.
- Filtrado semántico previo en pipelines de datos: descarte de documentos duplicados o irrelevantes antes de pasarlos a etapas más costosas.
- Despliegue en entornos Windows o Linux con Ollama portable: los paquetes de VelociQ8 permiten levantar el servicio sin instalar Ollama ni tocar una instalación existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no tiene mediciones propias y que solo se ha verificado que carga y se ejecuta; no hay cifras de MTEB, recuperación ni latencia.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. El repositorio ocupa 1,5 GB y los pesos Q8A64 de 8 bits rondan 1 byte por parámetro más metadatos.
- CPU recomendadas: Arm con dotprod (Ampere Altra, AWS Graviton2 o posterior, Neoverse N1 o posterior); cualquier CPU Arm de 64 bits con el paquete multi-kernel; x86-64 con AVX2 y FMA (Intel Haswell, AMD Zen o posterior).
- GPU opcionales: los paquetes de Ollama para x86-64 usan GPU NVIDIA, AMD o Intel vía Vulkan; los paquetes CUDA requieren GPU NVIDIA Turing o posterior (GeForce RTX 20 en adelante).
- Cabe en cualquier equipo consumer: el modelo es pequeño y no necesita GPU dedicada.
- Despliegue: exclusivamente con el runtime VelociQ8 1.1 o superior (`llama-server`, `llama-cli`, `llama-embedding`, `llama-bench`), imagen Docker `ghcr.io/dhaern/velociq8` o los paquetes portables de Ollama. No funciona con llama.cpp estándar, Ollama convencional ni otras herramientas GGUF.
- Requisitos del sistema: glibc 2.28 o superior en Linux; el runtime no descarga modelos, hay que pasar el archivo con `-m`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Zhinao-ChineseModernBert-Embedding Q8A64 (esta ficha) | 353M en safetensors (~110M sin embeddings) | 512 | 768 | zh, en | Apache 2.0 (pesos) | GGUF Q8A64, solo VelociQ8 |
| qihoo360/Zhinao-ChineseModernBert-Embedding (original) | ~110M sin embeddings | 512 | 768 | zh, en | Apache 2.0 | safetensors, transformers |
| BGE-M3 | no disponible en la informacion proporcionada | no disponible | no disponible | multilingue | no disponible | no disponible |
| Multilingual E5 (base) | no disponible en la informacion proporcionada | no disponible | no disponible | multilingue | no disponible | no disponible |

No hay datos de rendimiento comparado en la información disponible; la comparación se limita a parámetros, contexto, licencia y formato. La diferencia clave frente al modelo original es el runtime: la conversión Q8A64 gana portabilidad en CPU pero pierde compatibilidad con el ecosistema estándar de transformers y llama.cpp.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos Q8A64 solo cargan con VelociQ8 1.1 o superior; los fragmentos de uso automáticos de Hugging Face para llama.cpp y Ollama no funcionan.
- Runtime propietario: VelociQ8 es software propietario de uso gratuito, no open source, lo que condiciona la auditoría y la portabilidad a largo plazo.
- Contexto corto: 512 tokens obligan a trocear documentos largos y limitan la recuperación de pasajes extensos.
- Cobertura lingüística: solo chino e inglés; el rendimiento en castellano u otros idiomas no está documentado y no debería asumirse.
- Sin benchmarks: no hay mediciones de calidad ni de degradación por la cuantización a 8 bits respecto al modelo original.
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de recuperaciones irrelevantes por similitud superficial, especialmente con textos mixtos o jerga.
- Sesgos: no documentados en la información disponible; el modelo base puede heredar sesgos de sus datos de entrenamiento en chino e inglés.
- Licencia: los pesos son Apache 2.0, pero el runtime VelociQ8 tiene su propia licencia propietaria que debe revisarse antes de un despliegue comercial.
- Madurez: 86 descargas y 0 likes en el momento de la consulta; conviene validar el comportamiento en el caso de uso concreto antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VelociQ8/Zhinao-ChineseModernBert-Embedding-Q8A64-GGUF
- Modelo base: https://huggingface.co/qihoo360/Zhinao-ChineseModernBert-Embedding
- Runtime VelociQ8: https://github.com/dhaern/VelociQ8
- Releases del runtime: https://github.com/dhaern/VelociQ8/releases
- Documentación de uso: https://github.com/dhaern/VelociQ8/blob/main/docs/usage.md
- Imagen Docker: https://github.com/dhaern/VelociQ8/pkgs/container/velociq8
- Perfil del autor: https://huggingface.co/VelociQ8
