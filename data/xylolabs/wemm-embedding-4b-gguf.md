# Xylolabs/WeMM-Embedding-4B-GGUF

## Resumen

WeMM-Embedding-4B-GGUF es la conversión a formato GGUF del modelo de embeddings multimodales WeMM-Embedding-4B, desarrollado originalmente por Tencent y convertido por Xylolabs para su uso con llama.cpp. Se trata de un modelo de extracción de características (feature-extraction) que genera representaciones vectoriales densas de texto e imágenes, pensado para tareas de búsqueda semántica, recuperación de información y ranking por similitud coseno. Su relevancia radica en que lleva un modelo de embeddings multimodal de 4.205 millones de parámetros al ecosistema llama.cpp, lo que permite desplegarlo en entornos sin dependencias de PyTorch ni de la pila de Transformers.

El modelo emplea una arquitectura híbrida que combina atención clásica con capas Gated DeltaNet, e incorpora soporte Matryoshka (MRL), de modo que el vector de embedding completo de 2.560 dimensiones puede truncarse a 1.024, 512, 256, 128 o 64 valores sin reentrenar. Incluye además un proyector visual separado (mmproj-F16) que habilita la codificación de imágenes junto al texto. La licencia es Apache-2.0, lo que facilita su uso comercial.

La ficha se basa en la información publicada en el repositorio de Hugging Face; los resultados de validación de la conversión (cosine similarity frente al modelo BF16 original, SciFact nDCG@10 y Recall@10) figuran como pendientes en la model card en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención clásica y capas Gated DeltaNet; embeddings Matryoshka (MRL) |
| Parametros totales | 4.205.131.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuración de ejemplo en llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q8_0-XL, Q4_K_M y otros derivados de `llama-quantize`; proyector visual en F16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el conjunto de calibración incluye pasajes en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo de lenguaje + `mmproj-F16.gguf` para visión) |

## Arquitectura y entrenamiento

El modelo es un codificador de 4.205 millones de parámetros que combina bloques de atención estándar con capas Gated DeltaNet, una variante de atención lineal con estado recurrente que reduce el coste computacional en secuencias largas. La representación de cada entrada se obtiene como el estado oculto final de un token especial `` (ID 248077) que el GGUF añade a cada input; el pooling es de tipo LAST y la normalización L2 se aplica en BF16 sobre las 2.560 dimensiones completas. Para dimensiones reducidas (64, 128, 256, 512 o 1.024) se toman los primeros valores del vector y se renormalizan, lo que materializa el comportamiento Matryoshka.

La conversión se realizó con llama.cpp b13072 (`ad10e73c`) a partir del checkpoint `tencent/WeMM-Embedding-4B` en el commit `41a4fafdd26252ddff05c025413af7e61e26f08e`, con un cambio local en el conversor: se omite la cabeza de vocabulario (el embedding usa el estado oculto final), se mantienen separadas las proyecciones de entrada de atención y Gated DeltaNet como en los ficheros de Tencent, y se escriben en la cabecera el tipo de pooling LAST y el token de embedding. Los ficheros cuantizados usan `llama-quantize`; todos salvo Q8_0 y Q8_0-XL emplean una importance matrix derivada de 2.600 párrafos de calibración renderizados en el formato de entrada del modelo. Q4_K_M mantiene atención y Gated DeltaNet en Q6_K; Q8_0-XL conserva atención, Gated DeltaNet y las proyecciones down del feed-forward en BF16. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica, recuperación densa y ranking por similitud coseno.
- Codificación de imágenes mediante el proyector `mmproj-F16.gguf`, con el marcador de medio `LLAMA_MEDIA_MARKER='<__media__>'` en llama-server.
- Embeddings multimodales en un espacio compartido texto-imagen, aptos para búsqueda cruzada (texto a imagen y viceversa).
- Soporte Matryoshka: vectores truncables a 1.024, 512, 256, 128 y 64 dimensiones con renormalización L2 en BF16.
- Integración con llama.cpp mediante `llama-server --embeddings --pooling last`.
- Cliente de referencia `wemm_embed.py` que reproduce el pooling del checkpoint sobre la salida de llama-server y solicita el vector crudo (`"embd_normalize": -1`).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; el modelo es exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica sobre documentación técnica: indexar los pasajes con el vector completo de 2.560 dimensiones y consultar con la misma anchura, ordenando por similitud coseno; el contexto de 8.192 tokens permite indexar secciones extensas sin trocear en exceso.
- Recuperación aumentada (RAG) en producción: usar la variante Q8_0 o Q4_K_M con llama.cpp para generar embeddings en un servicio sin dependencias de PyTorch, reduciendo el peso del despliegue frente a la pila de Transformers.
- Búsqueda multimodal en catálogos de imágenes: codificar fotos con el proyector F16 y consultas de texto con el mismo modelo, aprovechando el espacio compartido para recuperar imágenes a partir de descripciones.
- Deduplicación y clustering de contenidos: generar embeddings truncados a 256 o 64 dimensiones para agrupar documentos o detectar near-duplicates con un coste de almacenamiento muy inferior al vector completo.
- Filtrado y ranking de candidatos en motores de recomendación: calcular similitudes coseno entre perfiles y elementos usando la anchura reducida en la primera fase y la completa en la reordenación.
- Evaluación de recuperación científica: la model card reporta métricas sobre SciFact (300 consultas de test frente a 2.400 documentos), lo que lo hace adecuado para prototipos de búsqueda de literatura científica.
- Indexación de contenido multilingüe: el conjunto de calibración incluye pasajes en coreano, lo que sugiere cobertura más allá del inglés, aunque la lista oficial de idiomas no está publicada.

## Benchmarks y rendimiento

La model card incluye una tabla de validación de la conversión, pero todos los valores figuran como pendientes en el momento de la consulta:

| Metrica | Q8_0 | Estado |
|---|---|---|
| Cosine 2560 (vs. BF16) | pendiente | pendiente |
| Cosine 256 (vs. BF16) | pendiente | pendiente |
| Cosine 64 (vs. BF16) | pendiente | pendiente |
| SciFact nDCG@10 | pendiente | pendiente |
| SciFact Recall@10 | pendiente | pendiente |

La metodología descrita mide la similitud coseno media entre el embedding agrupado de cada fichero y el del modelo BF16 (Transformers 5.2.0, código de Tencent) sobre 2.170 textos: 2.000 párrafos de calibración y 170 pasajes reservados de Wikipedia en coreano y código. SciFact emplea sus 300 consultas de test frente a 2.400 documentos con el vector de 2.560 dimensiones. Un fichero se considera válido si no supera en tamaño al GGUF de Tencent con el que se compara, su coseno es superior con un intervalo bootstrap pareado del 95 % por encima de cero en las tres anchuras, y sus métricas de SciFact no caen más allá de ese intervalo. Los ficheros por debajo de 4,5 bits por peso se someten a un umbral de usabilidad alternativo: al menos el 80 % del Recall@10 del modelo BF16 en cada anchura. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 4.481.739.264 bytes (unos 4,2 GiB) y el proyector F16 672.423.008 bytes (unos 641 MiB); en total, en torno a 5 GiB de pesos, más overhead de contexto y de caché KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la variante Q8_0 con contexto moderado; A100, H100 o L40S para despliegues de alto throughput con contexto de 8.192 tokens.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090; en tarjetas de 8 GB puede requerir reducir el contexto o usar una cuantización menor que Q8_0.
- Opciones de despliegue: llama.cpp mediante `llama-server -m WeMM-Embedding-4B-Q8_0.gguf --mmproj WeMM-Embedding-4B-mmproj-F16.gguf --embeddings --pooling last -ngl 99 -c 8192`; el cliente `wemm_embed.py` del repositorio aplica el pooling del checkpoint sobre la salida del servidor. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible; la model card no publica medidas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-4B-GGUF (esta ficha) | 4.205 M | 8.192 tokens | Sí (texto + imagen) | Apache-2.0 | GGUF |
| tencent/WeMM-Embedding-4B | 4.205 M | no disponible | Sí (texto + imagen) | Apache-2.0 | safetensors (BF16) |
| Alternativas de embeddings de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación natural es con el checkpoint original de Tencent, del que esta conversión deriva: comparten parámetros, licencia y arquitectura, y difieren en el formato (GGUF frente a safetensors) y en el esquema de cuantización. La model card no proporciona comparaciones con otros modelos de embeddings de la misma categoría, por lo que no se dispone de datos para contrastar con alternativas de terceros.

## Limitaciones y advertencias

- Los resultados de validación de la conversión (cosine similarity, SciFact nDCG@10 y Recall@10) están pendientes; no hay confirmación publicada de que las cuantizaciones preserven la calidad del modelo BF16.
- La comprobación de imágenes frente al modelo BF16 tampoco está finalizada, de modo que el comportamiento multimodal de esta conversión no está verificado.
- El uso de imágenes requiere fijar `LLAMA_MEDIA_MARKER='<__media__>'`; sin esta variable, la build de llama.cpp elige un marcador aleatorio por petición y rechaza la imagen.
- Es necesario usar la misma anchura de dimensión para consultas y documentos; mezclar anchuras invalida el ranking por similitud coseno.
- La lista de idiomas soportados no está publicada; la evidencia de cobertura multilingüe se limita a pasajes en coreano del conjunto de calibración.
- Con 300 consultas, SciFact no separa diferencias pequeñas del modelo BF16 según la propia model card, por lo que las métricas de recuperación tienen poder discriminante limitado.
- El modelo es de extracción de características: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe emplearse como modelo conversacional.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un codificador de embeddings, el riesgo se traslada a la calidad de la recuperación (falsos positivos en el ranking) más que a la generación.
- Licencia Apache-2.0, que permite uso comercial; deben conservarse los ficheros `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-4B
- Detalles de benchmarks de la conversión: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
