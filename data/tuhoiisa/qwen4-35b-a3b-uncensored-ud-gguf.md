# tuhoiisa/Qwen4-35B-A3B-Uncensored-UD-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-UD-GGUF es una suite de cuantizaciones GGUF de precisión mixta del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante con los filtros de rechazo eliminados ("uncensored") del Qwen4-35B-A3B de Alibaba Cloud. El modelo usa una arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que reduce mucho el coste de inferencia frente a un modelo denso del mismo tamaño.

La relevancia de esta publicación está en el formato: no es un entrenamiento nuevo, sino una conversión a GGUF mediante perfiles dinámicos de Unsloth Dynamic v3.1 e importance matrix (imatrix) del repositorio unsloth/Qwen4-35B-A3B-GGUF. Esto permite ejecutar el modelo en llama.cpp, LM Studio, Ollama y Strata, tanto en local como en servidores, con opciones desde 26,76 GiB (UD-IQ3_XXS) hasta 48,63 GiB (UD-Q6_K_XL).

Se distribuye además un proyector de visión opcional (mmproj en BF16, 861 MiB) que habilita el modo multimodal imagen-texto-a-texto. Los metadatos del Hub declaran 56.376.690.560 parámetros de pesos completos y un tamaño de repositorio de 226,4 GB, lo que refleja la suma de todas las variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE (Mixture of Experts) |
| Parametros totales | 35.000 millones (denominacion del modelo); 56.376.690.560 segun metadatos del Hub |
| Parametros activos | 3.000 millones (denominacion A3B; no se detalla el desglose en la model card) |
| Longitud de contexto | no disponible en los metadatos; los ejemplos de la model card arrancan llama-server con --ctx-size 32768 |
| Tipos de cuantizacion | UD-IQ3_XXS, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL (Unsloth Dynamic v3.1) + proyector de vision BF16 |
| Idiomas soportados | ingles y multilingue (etiqueta generica "multilingual") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); Q6_K_XL dividido en 3 shards |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B de Alibaba Cloud, un transformer con mezcla de expertos: 35.000 millones de parámetros totales de los que se activan 3.000 millones por token, lo que se traduce en un coste computacional y de memoria proporcionalmente menor que el de un modelo denso equivalente. La variante OpenUncensored aplica un proceso de desalineación de seguridad (ablación o fine-tuning para eliminar los rechazos), el conocido enfoque "uncensored".

Esta publicación concreta no entrena el modelo, sino que aplica los perfiles de tensor de precisión mixta de Unsloth Dynamic v3.1 junto con la imatrix de unsloth/Qwen4-35B-A3B-GGUF. La cuantización dinámica asigna bits distintos por tensor (más precisión a capas sensibles, como las densas o las compartidas, y menos a las redundantes), con resultado aproximado de 4 bits en las variantes XS y 5 bits en las XL. Todos los archivos usan el formato GGUF de llama.cpp y son compatibles con llama.cpp, LM Studio, Ollama y Strata v0.2.35+. No se detallan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional, en un solo turno y multi-turno.
- Razonamiento (etiqueta "reasoning" en los tags del modelo).
- Generación de código (etiqueta "coding").
- Capacidades de agente y razonamiento multi-paso (etiqueta "agentic").
- Multimodalidad imagen-texto-a-texto mediante el proyector de visión opcional mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf.
- Soporte de tool calling y function calling mediante llama-server con --jinja (la plantilla de chat Jinja se aplica en el servidor; no se detalla una API de herramientas específica).
- Idiomas: inglés y multilingüe (sin enumeración de idiomas en la model card).
- Funcionamiento sin filtros de rechazo ("uncensored"), útil para casos que requieren respuestas sin bloqueos de seguridad.

## Casos de uso

- Servidor de inferencia local para desarrolladores: desplegando llama-server con un cuant UD-Q4_K_XL (33,75 GiB) se obtiene una API OpenAI-compatible en hardware de una o dos GPUs, suficiente para desarrollo y experimentos sin depender de la nube.
- Asistentes de programación con herramientas: los tags "coding" y "agentic" indican soporte de razonamiento multi-paso, y llama-server con --jinja puede integrarse en pipelines de desarrollo para aplicar cambios de código o consultar repositorios.
- Análisis de imágenes en backends privados: el proyector BF16 (861 MiB) junto con el modelo en GGUF permite procesar capturas, documentos o diagramas sin enviar datos a un servicio externo.
- Evaluación de técnicas de desalineación: el modelo uncensored es útil para investigar hasta qué punto la cuantización GGUF afecta al comportamiento respecto al modelo original en BF16/FP8, comparando variantes IQ3 vs Q6.
- Despliegue en estaciones de trabajo con VRAM limitada: la variante UD-IQ3_XXS (26,76 GiB) permite ejecutar el modelo en una GPU de 32 GB o 48 GB, con contexto de 32K (ajustando la ventana según el presupuesto de memoria).
- Investigación en agentes sobre un único servidor: por los 3.000 millones de parámetros activos y el soporte de contextos largos, el modelo MoE puede servir peticiones concurrentes de agentes con coste de cómputo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (tamaño del archivo GGUF + overhead de contexto y KV cache):
  - UD-IQ3_XXS: 26,76 GiB (28,7 GB) — cabe en GPU de 32 GB o 48 GB con contexto moderado.
  - UD-IQ4_XS: 29,84 GiB (32,0 GB) — cabe en GPU de 32 GB ajustando el contexto, mejor en 48 GB.
  - UD-IQ4_NL: 30,83 GiB (33,1 GB) — idem anterior.
  - UD-Q4_K_XL: 33,75 GiB (36,2 GB) — requiere 48 GB o descarga parcial en RAM.
  - UD-Q5_K_XL: 40,23 GiB (43,2 GB) — requiere 48 GB o más.
  - UD-Q6_K_XL: 48,63 GiB (52,2 GB) — requiere 64 GB o más.
  - Proyector de visión BF16: 861 MiB (903 MB) adicionales si se usa multimodalidad.
- GPUs recomendadas: NVIDIA A100 40/80 GB, H100 80 GB, RTX A6000/6000 Ada (48 GB) para los cuants Q4/Q5; RTX 3090/4090 (24 GB) solo pueden ejecutar las variantes pequeñas descargando a RAM o con sharding por capas.
- CPU/Apple Silicon: llama.cpp permite descargar capas a RAM; en ese caso el rendimiento depende del ancho de banda de memoria.
- Despliegue: llama.cpp (llama-server, con --mmproj y --jinja), LM Studio, Ollama, Strata v0.2.35+ (importación directa GGUF). vLLM y TGI no son compatibles con la distribución GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (Alibaba) | 35B MoE (3B activos) | no disponible | Apache 2.0 (segun ficha) | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE (3B activos) | no disponible | Apache 2.0 | Hugging Face |
| tuhoiisa/Qwen4-35B-A3B-Uncensored-UD-GGUF | 35B MoE (3B activos), 56.376.690.560 parametros de pesos | 32.768 (ejemplo de la model card) | Apache 2.0 | Hugging Face (GGUF) |

Compara: la diferencia entre las tres es el formato y el proceso de desalineación. El modelo de Alibaba es la base; la variante OpenUncensored elimina los filtros de rechazo; esta publicación lo empaqueta en GGUF con perfiles Unsloth Dynamic v3.1 e imatrix. No se dispone de información sobre modelos alternativos de la misma categoría (mismo tamaño MoE con licencia comercial permisiva) en el material proporcionado.

## Limitaciones y advertencias

- Modelo "uncensored": los filtros de rechazo han sido eliminados o reducidos, por lo que puede producir contenido dañino, ofensivo o ilegal. Es responsabilidad del operador aplicar moderación externa si va a producción.
- Riesgo de alucinación: no se han publicado benchmarks de precisión ni de fidelidad factual; no hay evaluación de seguridad disponible.
- Idiomas: la model card declara "multilingual" pero no enumera los idiomas soportados; el comportamiento fuera del inglés no está verificado.
- La cuantización GGUF, especialmente en IQ3 e IQ4, introduce pérdida de precisión frente al modelo original en BF16; el impacto en calidad no está cuantificado.
- Compatibilidad: los archivos GGUF no son cargables por vLLM ni TGI; el despliegue se limita a llama.cpp y derivados (LM Studio, Ollama, Strata).
- Licencia Apache 2.0: permite uso comercial, pero la derivación "uncensored" puede acarrear obligaciones adicionales según la normativa aplicable (p. ej. políticas de contenido).
- El modelo base de Alibaba (Qwen4-35B-A3B) podría tener su propia licencia o política de uso; la model card de esta conversión solo cita Apache 2.0 para el paquete GGUF. Verificar la licencia del modelo origen antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-UD-GGUF
- Modelo base (Uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Arquitectura base (Alibaba Cloud): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfiles Dynamic v3.1 e imatrix: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
