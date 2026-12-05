# ununununununununununununununununununun/embeddinggemma-2-phi-lattice-v2

## Resumen

embeddinggemma-2-phi-lattice-v2 es una compilación cuantizada a 4 bits del modelo de embeddings google/embeddinggemma-2, publicada por el usuario ununununununununununununununununununun. Aplica una técnica propietaria de cuantización denominada phi-lattice v2, que combina cuantización vectorial con dispersión estructurada para reducir el peso del checkpoint de 1.419,9 MiB (BF16) a 590,3 MiB, manteniendo una alta fidelidad respecto al modelo original. El modelo base es multimodal (740M parámetros, con torres de visión y audio) y conserva un backbone de texto de 270M parámetros distribuido en 1.376 tensores.

El modelo resuelve el problema del coste de memoria en el despliegue de sistemas de recuperación de información (RAG, búsqueda semántica, clustering) en entornos con VRAM limitada. La innovación principal reside en la técnica phi-lattice v2, que logra 21,07 dB de SQNR en el modelo completo y un 24,80 % de dispersión, superando a la cuantización uniforme estándar de 4 bits (19,18 dB) y a la versión anterior phi-lattice v1 (19,28 dB). Los tensores de mayor sensibilidad, como la tabla de tokens de 262k entradas y las cabezas de proyección Matryoshka, se mantienen en bfloat16 para preservar la alineación exacta de los ejes MRL.

La relevancia actual del modelo radica en su capacidad para ejecutarse en modo texto con solo 326,0 MiB de RAM/VRAM, lo que permite desplegar un sistema de embeddings de calidad en GPUs de consumo, entornos edge o instancias CPU. La licencia Apache 2.0 facilita su integración comercial, y la compatibilidad con SentenceTransformer y transformers reduce la fricción de adopción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (embedding_gemma2) con backbone de texto de 270M parámetros y torres de visión y audio; cuantización phi-lattice v2 a 4 bits |
| Parámetros totales | 744.371.512 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (phi-lattice v2, archivo packed_4bit.pt); bfloat16 (fallback model.safetensors); precisión mixta con embed_tokens y cabezas Matryoshka en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), PyTorch packed (.pt, 4 bits) |

## Arquitectura y entrenamiento

El modelo base google/embeddinggemma-2 es un transformer multimodal con 740M parámetros totales, del cual 270M corresponden al backbone de texto. La arquitectura incluye torres de visión y audio, además de cabezas de proyección Matryoshka que permiten obtener embeddings de dimensiones reducidas (768, 512, 256 y 128) a partir de una representación de mayor dimensionalidad. El modelo se distribuye en 1.376 tensores.

La compilación phi-lattice v2 no reentrena el modelo, sino que aplica una cuantización post-entrenamiento a 4 bits sobre 478 capas, combinando cuantización vectorial con dispersión estructurada del 24,80 %. La tabla de tokens de 262k entradas (embed_tokens) y las cabezas de proyección Matryoshka se mantienen en bfloat16 para preservar la alineación exacta de los ejes MRL en todas las anchuras. El resultado se empaqueta en un archivo .pt de 590,3 MiB que contiene los 1.376 tensores, y se ofrece además un fallback en safetensors bfloat16 de 1.419,9 MiB para uso directo con SentenceTransformer. No se dispone de información sobre los datos de entrenamiento del modelo base, el número de tokens utilizados ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica, similitud y recuperación de información.
- Capacidades multimodales heredadas del modelo base (torres de visión y audio), aunque la model card no detalla tareas concretas de visión o audio.
- Soporte de Matryoshka Representation Learning: embeddings truncables a 768, 512, 256 y 128 dimensiones con degradación controlada del rendimiento.
- Compatibilidad con SentenceTransformer mediante prompt_name ("SearchQuery", "Document") para tareas de recuperación asimétrica.
- Ejecución en modo texto-only (text_only=True) que omite las torres de visión y audio para reducir el consumo a 326,0 MiB.
- Carga mediante phi_loader.py con modos low_vram_4bit y unrolled_bf16, con soporte para CPU y GPU.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica en producción con VRAM limitada: el modo text_only con 326,0 MiB permite ejecutar un motor de embeddings en GPUs de consumo o instancias CPU, sirviendo consultas y documentos con una pérdida mínima de calidad (Spearman 0,8668 en STSBenchmark a 768d frente a 0,8743 del baseline BF16).
- Recuperación aumentada por generación (RAG) en entornos edge: el modelo puede indexar y recuperar pasajes de una base documental en dispositivos con poca memoria, usando embeddings de 256 o 128 dimensiones para reducir el tamaño del índice vectorial sin reentrenar.
- Búsqueda científica sobre corpus BEIR SciFact: con nDCG@10 de 0,8388 a 768d y 0,7732 a 128d, es adecuado para sistemas de recuperación de literatura científica en los que el espacio de almacenamiento es crítico.
- Clustering y deduplicación de documentos: los embeddings normalizados L2 y la posibilidad de truncar a 128 dimensiones permiten agrupar grandes volúmenes de texto con un coste de memoria reducido.
- Sistemas de recomendación basados en similitud de contenido: el modelo puede generar representaciones vectoriales de ítems textuales y compararlas mediante similitud coseno, con la ventaja de que el checkpoint completo cabe en 590,3 MiB.
- Despliegue en pipelines de CI/CD para evaluación de similitud: la carga mediante phi_loader.py y la compatibilidad con transformers permiten integrar el modelo en tests automatizados de calidad de embeddings sin requerir GPUs de gama alta.
- Procesamiento multimodal en modo completo: con text_only=False y 589,7 MiB, se pueden generar embeddings que combinen texto, visión y audio, aunque la model card no detalla los casos de uso concretos de las torres multimodales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre STSBenchmark (1.379 pares, correlación de Spearman) y BEIR SciFact (300 consultas, 5.183 artículos, nDCG@10):

| Método | SQNR 4-bit | Dispersión | STS Spearman 768d / 128d | SciFact nDCG@10 768d | SciFact nDCG@10 512d | SciFact nDCG@10 256d | SciFact nDCG@10 128d |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline (BF16) | Referencia | 0,00 % | 0,8743 / 0,8682 | 0,8569 | 0,8515 | 0,8331 | 0,7943 |
| Uniforme estándar (4-bit) | 19,04 dB | 0,00 % | 0,8718 / 0,8638 | 0,8366 | 0,8266 | 0,8079 | 0,7645 |
| phi-lattice v1 (4-bit) | 18,63 dB | 7,71 % | 0,8693 / 0,8629 | 0,8399 | 0,8389 | 0,8256 | 0,7787 |
| phi-lattice v2 (este repo) | 19,61 dB | 12,40 % | 0,8668 / 0,8595 | 0,8388 | 0,8368 | 0,8136 | 0,7732 |

Concordancia coseno respecto al baseline BF16 (checkpoint completo de 740M):

| Método | SQNR modelo completo | Dispersión | Coseno 768d | Coseno 512d | Coseno 256d | Coseno 128d | Recall@1 (12 pares) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline (BF16) | Referencia | 0,00 % | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,000 |
| Uniforme estándar (4-bit) | 19,18 dB | 0,00 % | 0,9819 | 0,9825 | 0,9842 | 0,9887 | 1,000 |
| phi-lattice v1 (4-bit) | 19,28 dB | 22,41 % | 0,9864 | 0,9868 | 0,9881 | 0,9911 | 1,000 |
| phi-lattice v2 (este repo) | 21,07 dB | 24,80 % | 0,9867 | 0,9872 | 0,9884 | 0,9920 | 1,000 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en modo low_vram_4bit: 326,0 MiB en text_only=True; 589,7 MiB en modo completo multimodal.
- VRAM/RAM estimada para inferencia con el fallback bfloat16: 1.419,8 MiB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para el modo 4 bits; el modo bfloat16 requiere al menos 2 GB. Funciona en CPU.
- Cabe en GPUs de consumo: sí, en cualquier GPU moderna (GTX 1050 Ti o superior) e incluso en iGPU y CPU.
- Opciones de despliegue: phi_loader.py (low_vram_4bit o unrolled_bf16), SentenceTransformer (con model.safetensors), transformers con AutoTokenizer. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Memoria mínima | Formato |
|---|---:|---|---|---|---:|---|
| embeddinggemma-2-phi-lattice-v2 (este repo) | 744M (270M texto) | No disponible | Apache 2.0 | 4 bits phi-lattice v2 + bfloat16 | 326 MiB (texto) / 590 MiB (completo) | safetensors, .pt |
| google/embeddinggemma-2 (modelo base) | 740M | No disponible | No disponible | bfloat16 | 1.420 MiB | safetensors |
| Quantización uniforme 4-bit de embeddinggemma-2 | 740M | No disponible | No disponible | 4 bits uniforme | No disponible | No disponible |

No se dispone de información sobre otros modelos de embeddings comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una degradación medible: el Spearman en STSBenchmark baja de 0,8743 a 0,8668 a 768d, y el nDCG@10 en SciFact baja de 0,8569 a 0,8388. La pérdida es mayor en dimensiones reducidas (128d: 0,7943 a 0,7732).
- La model card no documenta sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- No se especifican los idiomas soportados, lo que impide evaluar su idoneidad para entornos multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/embeddinggemma-2 podría tener condiciones adicionales no reflejadas en esta ficha; se recomienda verificar la licencia del modelo base.
- El archivo .pt de 4 bits requiere el script phi_loader.py para su carga; no es compatible directamente con SentenceTransformer sin usar el fallback safetensors.
- La arquitectura multimodal (visión y audio) se hereda del modelo base, pero la model card no documenta tareas, métricas ni limitaciones específicas para esos dominios.
- No se dispone de información sobre la longitud de contexto máxima, lo que limita la planificación de despliegues con documentos largos.
- El modelo tiene 107 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ununununununununununununununununununun/embeddinggemma-2-phi-lattice-v2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
