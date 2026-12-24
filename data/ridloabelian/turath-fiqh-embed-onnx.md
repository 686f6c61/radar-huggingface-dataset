# ridloabelian/turath-fiqh-embed-onnx

## Resumen
`turath-fiqh-embed-onnx` es un encoder de recuperación densa (feature-extraction) trilingüe en árabe, indonesio e inglés, desarrollado por ridloabelian y afinado a partir de `intfloat/multilingual-e5-small`. Está especializado en corpus islámicos: Corán, tafsir, hadiz Sahih, fiqh muashir contemporáneo (DSN-MUI, AAOIFI, IIFA), dictámenes de las cuatro escuelas jurídicas y estándares indonesios PSAK 412 / 109 ZISWAF. Con 117.653.760 parámetros, un backbone de 12 capas y dimensión oculta de 384, resuelve el problema de la búsqueda semántica y transcruzada entre idiomas en dominios donde los modelos genéricos rinden muy por debajo.

Su relevancia práctica radica en que conserva casi todo el rendimiento del modelo afinado en FP32 tras exportarlo a ONNX INT8 (`int8_qint8_per_channel_gather`, 112,81 MB), y en que soporta dimensiones Matryoshka de 384, 256 y 128 para reducir el índice vectorial hasta tres veces. La longitud máxima de entrada es de 256 tokens, por lo que está pensado para fragmentos cortos de versículos, hadices o fatwas, no para documentos completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone `intfloat/multilingual-e5-small`, 12 capas, d=384), pooling de media enmascarada + normalización L2 |
| Parámetros totales | 117.653.760 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | INT8 (`int8_qint8_per_channel_gather`), FP16 (safetensors), FP32 (referencia de evaluación) |
| Idiomas soportados | Árabe (ar), indonesio (id), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/turath-fiqh-embed-v1-int8.onnx`, 112,81 MB) y `model.safetensors` FP16 (224,43 MB); tokenizador XLM-R SentencePiece completo |

## Arquitectura y entrenamiento
El modelo parte de `intfloat/multilingual-e5-small`, un encoder transformer de 12 capas con dimensión de 384 y tokenizador SentencePiece de XLM-R. El pipeline de embeddings aplica pooling de media con máscara de atención y normalización L2. Mantiene la convención de prefijos de la familia E5: `"query: "` para consultas y `"passage: "` para documentos. Las dimensiones Matryoshka (384/256/128) se obtienen recortando el vector (`emb[:, :d]`) y renormalizando, lo que permite un único índice para distintos compromisos entre precisión y tamaño.

El ajuste se realizó con entrenamiento supervisado de recuperación sobre conjuntos construidos específicamente: splits del Corán disjuntos por sura (entrenamiento 4915 aleyas / 91 suras, validación 714, test 607, con 0 solapamiento de suras) y splits de Sahih Bukhari y Muslim disjuntos por libro y matn (entrenamiento 10763, validación 1478, test 1163, con 0 solapamiento de capítulos y 0 de matn árabe). Los datos relacionados son `ridloabelian/fiqh-muashir`, `ridloabelian/indonesian-ziswaf-standards` y `ridloabelian/dalil-citation-bench`. Los conjuntos de evaluación fiqh muashir (59 fatwas), turath-graph (18 masalah / 75 dictámenes) y estándares PSAK/BWI (153 registros) quedaron excluidos al 100 % del entrenamiento y la validación. La model card no detalla el uso de RLHF, DPO ni el número total de tokens de entrenamiento.

## Capacidades
- Generación de representaciones vectoriales densas para búsqueda semántica en árabe, indonesio e inglés, con recuperación cruzada entre idiomas (ID→AR, EN→AR, AR→ID y combinaciones equivalentes).
- Embeddings Matryoshka truncables a 384, 256 o 128 dimensiones sin reentrenar.
- Recuperación específica sobre Corán y tafsir, incluyendo correspondencia entre texto de tafsir en indonesio y la aleya árabe de referencia.
- Recuperación sobre Sahih Bukhari y Sahih Muslim con generalización a capítulos y matn no vistos.
- Cálculo de similitud y ranking para dictámenes fiqh muashir contemporáneo y referencia a dalil primario en árabe desde fatwas en indonesio.
- Soporte de recuperación sobre grafos de turath de las cuatro escuelas (masalah en indonesio o árabe hacia dictamen en otro idioma).
- Codificación de estándares indonesios PSAK 412 / 109 y normativa ZISWAF.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni modos de razonamiento. Tampoco tiene capacidades de visión ni audio.

## Casos de uso
- **Buscador de aleyas transcruzado**: una consulta en indonesio o inglés se codifica con `"query: "` y se compara contra el índice árabe de aleyas; con MRR@10 de 0,9109 (ID→AR) y 0,8856 (EN→AR) en suras no vistas, es adecuado para interfaces de consulta del Corán sin término árabe exacto.
- **Recuperación de hadiz en producción**: el modelo generaliza entre libros y matn no vistos (MRR@10 0,9158 de EN→AR y 0,8444 de ID→AR), por lo que puede alimentar un índice de Sahih Bukhari y Muslim con consultas en inglés o indonesio.
- **Asistente de dalil para fatwas indonesias**: dado un fragmento de fatwa, se busca el dalil árabe primario correspondiente; con MRR@10 de 0,2501 en this task el modelo sirve como primera fase de filtrado y requiere un re-ranking posterior para resultados fiables.
- **Motor de búsqueda en grafos de dictámenes por escuela**: consultas de masalah que devuelven dictámenes de las cuatro escuelas en otro idioma (MRR@10 0,9306 ID→EN y 0,9028 AR→ID en modo zero-shot); útil en aplicaciones de comparativa entre madhabs.
- **Indexación de normativa ZISWAF y PSAK 412/109**: codificación de 153 registros regulatorios indonesios con ambos prefijos y filtrado semántico de referencias normativas (MRR@10 0,2852); funciona mejor como componente de un pipeline con búsqueda híbrida léxico-vectorial.
- **Despliegue en borde o servidor con CPU**: al ser ONNX INT8 de 112,81 MB y con vectores de 128 o 256 dimensiones, cabe en dispositivos modestos y permite recuperación local con latencia baja y consumo de memoria reducido.
- **Fase de recuperación en RAG islámico**: se integra como retriever dentro de un pipeline RAG que pase los fragmentos recuperados (aleyas, hadices, fatwas) a un modelo generativo, aplicando los prefijos `"query: "` y `"passage: "` según corresponda.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados externamente). Todos con MRR@10, salvo la columna Recall@5 indicada. `Stock` es `intfloat/multilingual-e5-small` sin ajustar.

| Benchmark | Stock | Fine-tuned FP32 | INT8 ONNX 384d | Ganancia vs Stock | INT8 Recall@5 |
|---|---:|---:|---:|---:|---:|
| Quran Held-Out Surah (ID→AR) | 0,5977 | 0,9113 | 0,9109 | +0,3132 | 0,9654 |
| Quran Held-Out Surah (EN→AR) | 0,6131 | 0,8848 | 0,8856 | +0,2725 | 0,9341 |
| Quran Held-Out Tafsir (Tafsir ID→AR) | 0,1005 | 0,2186 | 0,2172 | +0,1167 | 0,3147 |
| Sahih Bukhari/Muslim Held-Out Book (EN→AR) | 0,3755 | 0,9161 | 0,9158 | +0,5403 | 0,9738 |
| Sahih Bukhari/Muslim Held-Out Book (ID→AR) | 0,3354 | 0,8505 | 0,8444 | +0,5090 | 0,9033 |
| Zero-Shot fiqh-muashir (AR→ID) | 0,8071 | 0,8033 | 0,8054 | −0,0017 | 0,9322 |
| Zero-Shot fiqh-muashir (EN→ID) | 0,7841 | 0,7954 | 0,7963 | +0,0122 | 0,9492 |
| Zero-Shot fiqh-muashir Cross-Authority | 0,7968 | 0,8340 | 0,8442 | +0,0474 | 0,8605 |
| Zero-Shot fiqh-muashir (Fatwa ID→Dalil árabe) | 0,1625 | 0,2545 | 0,2501 | +0,0876 | 0,1794 |
| Zero-Shot turath-graph (Masalah ID→EN) | 0,9444 | 0,9583 | 0,9306 | −0,0138 | 0,8889 |
| Zero-Shot turath-graph (Masalah AR→ID) | 0,9153 | 0,9306 | 0,9028 | −0,0125 | 0,6667 |
| Zero-Shot indonesian-ziswaf-standards | 0,2135 | 0,2890 | 0,2852 | +0,0717 | 0,3819 |

Comparativa en versión truncada Matryoshka (MRR@10):

| Benchmark | Stock 128d | FP32 128d | INT8 128d | Ganancia 128d | INT8 256d |
|---|---:|---:|---:|---:|---:|
| Quran Held-Out Surah (ID→AR) | 0,4649 | 0,8832 | 0,8819 | +0,4170 | 0,9119 |
| Quran Held-Out Surah (EN→AR) | 0,4677 | 0,8524 | 0,8493 | +0,3816 | 0,8768 |
| Quran Held-Out Tafsir (Tafsir ID→AR) | 0,0535 | 0,1667 | 0,1680 | +0,1145 | 0,2068 |
| Sahih Bukhari/Muslim Held-Out Book (EN→AR) | 0,1893 | 0,8774 | 0,8748 | +0,6855 | 0,9165 |
| Sahih Bukhari/Muslim Held-Out Book (ID→AR) | 0,1838 | 0,7926 | 0,7896 | +0,6058 | 0,8317 |
| Zero-Shot fiqh-muashir (AR→ID) | 0,5848 | 0,6792 | 0,6745 | +0,0897 | 0,7346 |
| Zero-Shot fiqh-muashir (EN→ID) | 0,5895 | 0,6849 | 0,6757 | +0,0862 | 0,7599 |
| Zero-Shot fiqh-muashir Cross-Authority | 0,6950 | 0,7767 | 0,7706 | +0,0756 | 0,8163 |
| Zero-Shot fiqh-muashir (Fatwa ID→Dalil) | 0,0623 | 0,1366 | 0,1352 | +0,0729 | 0,1737 |

La pérdida por la cuantización INT8 frente a FP32 es inferior a 0,006 puntos de MRR@10 en la mayoría de tareas, salvo en `turath-graph`, donde la caída frente a FP32 es de hasta 0,0267 puntos (AR→ID).

## Requisitos de hardware
- **VRAM de inferencia**: el artefacto ONNX INT8 ocupa 112,81 MB y el `model.safetensors` FP16 224,43 MB; en CPU la inferencia no consume VRAM y en GPU el modelo entra holgadamente en cualquier tarjeta con más de 1 GB (más el overhal del entorno de ejecución).
- **GPU recomendadas**: no se requiere GPU; con una RTX 4090, A100 o H100 el cuello de botella será el lote y no la memoria, al tratarse de un encoder de 117 millones de parámetros y 256 tokens por entrada.
- **GPU de consumo**: cabe en cualquier GPU de consumo actual, incluida una RTX 3060 de 8 GB y tarjetas integradas modestas con ejecución en CPU; incluso es viable en Raspberry Pi o portátiles sin GPU.
- **Opciones de despliegue**: ONNX Runtime (CPU y GPU), integrable en bases vectoriales que aceptan modelos ONNX como fasthuggingface o en pipelines propios; el checkpoint safetensors permite usar Transformers, Text Embeddings Inference (TGI) o Sentence-Transformers recargando el backbone. No se declaran soporte específico de vLLM, llama.cpp ni Ollama, ya que no es un modelo generativo con pesos GGUF.
- **Latencia y throughput**: no disponibles en la documentación proporcionada. Al ser un encoder de 12 capas con secuencias de 256 tokens, el coste por consulta es reducido, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Estado | Notable |
|---|---|---|---|---|---|---|
| `ridloabelian/turath-fiqh-embed-onnx` | 117,65 M | 256 tokens | ar, id, en | MIT | Publicado (según metadatos) | Matryoshka 384/256/128, ONNX INT8, dominio islámico |
| `intfloat/multilingual-e5-small` (modelo base) | 118 M aprox. | 512 tokens | Multilingüe amplio | MIT | Disponible en Hugging Face | Es el baseline usado en las evaluaciones; en dominio islámico rinde entre 0,10 y 0,61 de MRR@10 según la tarea |
| Otros modelos de embeddings multilingües de tamaño pequeño (p. ej. familia BGE, GTE) | No disponible | No disponible | Multilingüe | Variadas | No evaluados en la ficha | No hay resultados comparativos en la información proporcionada |

La comparativa se limita al baseline documentado por el autor; no se dispone de datos de benchmark de otros modelos de embeddings de dominio islámico en la información proporcionada.

## Limitaciones y advertencias
- **Dominio estricto**: el ajuste se centra en textos islámicos trilingües; su rendimiento fuera de este ámbito no está documentado y probablemente será inferior al de modelos generalistas.
- **Longitud de contexto**: 256 tokens. No es adecuado para documentos largos sin fragmentar; los textos de tafsir y fatwas deben trocearse.
- **Tareas con MRR bajo**: fatwa en indonesio hacia dalil árabe primario (0,2501), tafsir ID→AR (0,2172) y estándares ZISWAF (0,2852) siguen siendo débiles; requieren re-ranking, búsqueda híbrida o un modelo más potente.
- **Riesgo de alucinación**: no aplica en sentido generativo, pero un embedding puede crear falsos positivos en búsqueda; en contextos jurídicos o religiosos la recuperación debe verificarse con el texto original.
- **Sesgos**: los datos de entrenamiento proceden de fuentes mayoritariamente indonesias y sunníes (Sahih Bukhari/Muslim, DSN-MUI, PSAK), con representación de las cuatro escuelas fiqh; no se documenta cobertura de otras tradiciones ni de otras variantes del indonesio ni del árabe.
- **Resultados no verificados**: todos los benchmarks están marcados como `verified: false` en el `model-index`; no han sido reproducidos por terceros.
- **Adopción baja**: 247 descargas y 1 like en el momento de redactar; madurez y soporte comunitario limitados.
- **Licencia**: MIT, permite uso comercial con atribución y sin garantía. Las fuentes de datos empleadas (textos coránicos y hadices) pueden tener sus propias condiciones, no cubiertas por la licencia del modelo.
- **Dependencia de prefijos**: omitir `"query: "` o `"passage: "` degradará el rendimiento de recuperación.
- **Matryoshka**: al truncar a 128 o 256 hay que renormalizar L2; la pérdida de calidad es notable en tareas débiles (fatwa ID→dalil pasa de 0,2501 a 0,1352 en 128d).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ridloabelian/turath-fiqh-embed-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset fiqh muashir: https://huggingface.co/datasets/ridloabelian/fiqh-muashir
- Dataset estándares ZISWAF indonesios: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- Dataset de citación de dalil: https://huggingface.co/datasets/ridloabelian/dalil-citation-bench
- Referencia arXiv indicada en tags: arxiv:2612.34617 (no se ha verificado su contenido)
- Repositorio o demo adicionales: no disponibles en la información proporcionada
