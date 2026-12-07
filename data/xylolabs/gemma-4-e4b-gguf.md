# Xylolabs/gemma-4-E4B-GGUF

## Resumen

Gemma 4 E4B es un modelo de lenguaje multimodal desarrollado por Google DeepMind, cuarto miembro de la familia Gemma de pesos abiertos. Esta ficha describe la versión GGUF publicada por Xylolabs, una conversión a formato llama.cpp del modelo base `google/gemma-4-E4B` en la que se han omitido las torres de visión y audio, dejando únicamente los pesos de texto. El resultado son dos ficheros cuantizados en Q4_K_M (5,126 GB y 5,349 GB) pensados para inferencia local en GPU de consumo y estaciones de trabajo.

El modelo original forma parte de una familia de cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B) que combina arquitecturas densas y Mixture-of-Experts, con ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas. E4B se sitúa en el tramo pequeño de la familia, con 7.518.069.290 parámetros totales según los pesos safetensors del modelo base, y está diseñado como razonador con modos de pensamiento configurables.

La relevancia de esta publicación concreta es práctica: ofrece pesos en GGUF con licencia Apache 2.0, compatibles con llama.cpp y con endpoints, y con métricas de fidelidad frente a BF16 publicadas por el cuantizador. Para equipos que necesitan desplegar un modelo de 7,5B en una sola RTX 4090 con contexto de 128K, es una opción directa sin necesidad de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; densa y MoE según tamaño, E4B no especificado en la información disponible) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens en el modelo original; 128K declarados en la tabla de hardware de esta conversión |
| Tipos de cuantizacion | Q4_K_M y Q4_K_M-proj8 (imatrix incluida) |
| Idiomas soportados | en, ko (etiquetas del repo); el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts según el tamaño. E4B se distribuye en variantes preentrenada e instruida, con modos de pensamiento configurables y capacidad multimodal de entrada (texto, imagen con relación de aspecto variable y audio en E2B, E4B y 12B). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos figuran en el informe técnico referenciado (arXiv:2607.02770) pero no se reproducen en la model card.

Esta conversión concreta no modifica la arquitectura: Xylolabs ha convertido los pesos a GGUF y los ha cuantizado a Q4_K_M, eliminando las torres de visión y audio. El fichero `Q4_K_M-proj8` aplica una cuantización diferenciada sobre las proyecciones, con mayor tamaño (5,349 GB frente a 5,126 GB) pero, según las métricas publicadas, peor fidelidad: KL de 0,240160 y top-1 del 79,525% en WikiText-2, frente a KL de 0,027166 y top-1 del 92,505% del Q4_K_M estándar. La imatrix incluida (3,95 MB) permite reproducir la cuantización.

## Capacidades

- Generación de texto y continuación de prefijo: es un modelo base, no instruido, por lo que se usa con `llama-completion` y un prompt de texto, sin plantilla de chat.
- Razonamiento con modos de pensamiento configurables en el modelo original (etiquetas think), aunque esta conversión es base y no incorpora el ajuste instruct.
- Capacidades multilingües: el modelo base declara más de 140 idiomas; las etiquetas del repo solo listan inglés y coreano.
- Multimodalidad en el modelo original (texto, imagen y audio en E4B), no disponible en esta conversión al haberse omitido las torres de visión y audio.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repo).
- No se documenta soporte de tool calling ni de razonamiento multi-paso agéntico en esta conversión base.

## Casos de uso

- Generación de texto en local con llama.cpp: el fichero Q4_K_M de 5,126 GB cabe en una RTX 4090 o 3090 de 24 GB con contexto de 128K, lo que permite completar documentos largos sin salir del equipo.
- Prototipado de pipelines de continuación de texto: al ser un modelo base, sirve para experimentar con prompts de prefijo y evaluar la calidad antes de pasar a la variante instruida.
- Evaluación de cuantizaciones: la imatrix y las métricas de KL y top-1 frente a BF16 permiten reproducir el proceso y comparar ficheros antes de fijar una cuantización en producción.
- Despliegue en estaciones de trabajo Apple Silicon: los ficheros caben en Mac Studio M5 Max con memoria unificada de 128 GB y contexto de 128K según la tabla del autor.
- Investigación sobre modelos pequeños multilingües: el modelo base cubre más de 140 idiomas, útil para estudiar comportamiento en inglés y coreano, los dos idiomas etiquetados.
- Servicio de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` permite integrarlo en infraestructuras que ya hablan el protocolo de endpoints sin adaptadores adicionales.
- Fine-tuning posterior sobre texto: al ser base y Apache 2.0, es un punto de partida para ajuste supervisado en dominios concretos, aunque la cuantización Q4 limita la calidad respecto a BF16.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el cuantizador frente a los pesos BF16 en WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q4_K_M-proj8 | 5,349 GB | 0,240160 | 79,525% | 0,243088 | 79,912% |
| Q4_K_M | 5,126 GB | 0,027166 | 92,505% | 0,024118 | 93,578% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible para esta conversión.

## Requisitos de hardware

- VRAM estimada: 5,126 GB de pesos en Q4_K_M; el autor declara contexto de 128K en todas las configuraciones listadas, por lo que la VRAM adicional depende de la caché KV.
- GPU de consumo: RTX 4090 y RTX 3090 (24 GB), RTX 5090 (32 GB) y RTX 6000 Ada o 2 x 24 GB (48 GB).
- GPU de datacenter: H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB) y RTX PRO 6000 Blackwell (96 GB).
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB).
- Despliegue: llama.cpp (build concreto indicado por el autor, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior); el repo no documenta vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Gemma 4 E4B (esta conversion) | 7,5B | 256K (128K en la tabla del autor) | Apache 2.0 | GGUF Q4_K_M | Solo texto; sin torres de visión ni audio |
| Gemma 4 E2B | no disponible | 256K | Apache 2.0 | safetensors / GGUF | Tamaño inferior de la misma familia |
| Gemma 4 12B | no disponible | 256K | Apache 2.0 | safetensors / GGUF | Tamaño superior con audio e imagen |

No se dispone de datos de rendimiento de tarea para comparar con alternativas de otros fabricantes; la información proporcionada solo cubre la propia familia Gemma 4.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para instrucciones ni para diálogo; requiere prompts de continuación y no responde a formatos de chat.
- Sin capacidades de visión ni audio: las torres correspondientes se han eliminado en esta conversión, aunque el modelo original las soporte en E4B.
- Idiomas etiquetados limitados a inglés y coreano en el repo, pese a que el modelo base declara más de 140; el comportamiento en castellano no está verificado en esta ficha.
- Métricas de fidelidad solo en WikiText-2: no hay evaluación de tareas reales que confirme el impacto de la cuantización en razonamiento o código.
- El fichero `Q4_K_M-proj8` muestra una degradación notable (top-1 del 79,525% frente al 92,505% del Q4_K_M), por lo que no es recomendable para producción sin validación propia.
- Riesgo de alucinación inherente a un modelo base de 7,5B sin ajuste instructivo; no se han publicado evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 declarada por el modelo original, que permite uso comercial; conviene revisar los términos del modelo base en el enlace de licencia de Google.
- Dependencia de una build concreta de llama.cpp: versiones anteriores pueden no cargar los ficheros correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Informe técnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Build de llama.cpp indicada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia del modelo base: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
