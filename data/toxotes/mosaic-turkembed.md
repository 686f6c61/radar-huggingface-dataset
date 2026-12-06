# Toxotes/mosaic-turkembed

## Resumen

MOSAIC-Embed es un modelo de embeddings para recuperación (retrieval) especializado en el dominio financiero turco. Lo desarrolla Toxotes (Mehmet Taha Toy y Ahmet Ali Süzen) como el componente retriever de MOSAIC, una arquitectura de generación aumentada por recuperación (RAG) federada y con preservación de privacidad diseñada para sucursales bancarias turcas. El modelo parte de `intfloat/multilingual-e5-small` y se afina sobre pares consulta-pasaje construidos a partir de documentos bancarios y financieros en turco.

La relevancia del modelo está en su enfoque: en lugar de entrenar sobre pares instrucción-respuesta (como su predecesor `mosaic-turkembed-finetuned`, que rendía peor que su modelo base), esta versión se entrena sobre pares consulta-pasaje fuente, con negativos duros minados, y mejora de forma medible a su base en el benchmark de recuperación entre sucursales de MOSAIC. Con 117,6 millones de parámetros y 384 dimensiones de embedding, es un modelo compacto pensado para desplegarse en máquinas modestas dentro de un esquema federado.

El modelo resuelve el problema de recuperar el pasaje correcto de un corpus financiero turco cuando la consulta pide una cifra o un dato concreto, manteniendo la privacidad porque cada sucursal indexa y recupera localmente sin compartir documentos con la sede central.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), basado en intfloat/multilingual-e5-small |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 384 |
| Libreria | sentence-transformers |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT heredado de `intfloat/multilingual-e5-small`, con 117,6 millones de parámetros y salida de embedding de 384 dimensiones. Sigue la convención e5: las consultas se prefijan con `query: ` y los pasajes con `passage: `, y los embeddings se normalizan para usar similitud coseno.

El entrenamiento usó 6.629 pares consulta-pasaje construidos a partir de 6.482 fragmentos (chunks), con 731 consultas de 720 fragmentos adicionales reservados para selección de modelo. Las consultas son preguntas naturales generadas por Qwen3-8B para cada fragmento, más consultas de tipo cloze construidas a partir de frases que contienen una única cifra. Los pasajes son fragmentos de 600 caracteres con solapamiento de 120 caracteres, extraídos de textos financieros turcos (divulgaciones de empresas, documentos regulatorios y del banco central, material de preguntas y respuestas bancarias). Se usaron negativos in-batch y un negativo duro minado por consulta (rango 3-30 bajo el modelo base, eliminando casi duplicados del positivo). La función de pérdida fue MultipleNegativesRankingLoss, con tamaño de lote 64, tasa de aprendizaje 2e-5, longitud máxima 256 y precisión mixta. Se entrenaron 6 épocas y se seleccionó la época 4 sobre las consultas de desarrollo reservadas. Todo fragmento que contuviera la frase fuente de cualquier pregunta de evaluación se eliminó antes del entrenamiento, y las preguntas generadas se filtraron para que terminaran en signo de interrogación y no copiaran secuencias de seis o más palabras del pasaje.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de pasajes en turco.
- Similitud semántica entre consultas y pasajes (`sentence-similarity`).
- Recuperación orientada a preguntas sobre cifras y afirmaciones concretas (consultas cloze).
- Funcionamiento como retriever en pipelines RAG, incluido el esquema federado de MOSAIC.
- Compatible con text-embeddings-inference y endpoints.
- Especialización en dominio financiero y bancario turco.
- No soporta tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- RAG federado en banca: cada sucursal indexa localmente sus documentos y recupera sus 10 mejores pasajes; la sede central fusiona resultados sin compartir los documentos originales, preservando la privacidad entre sucursales.
- Búsqueda de cifras y condiciones en documentación bancaria: el modelo destaca en preguntas que piden un dato concreto de un pasaje (tipos de interés, comisiones, plazos), con MRR@10 de 0,931 en preguntas cloze.
- Asistente interno de atención al empleado: integrado con un generador como Gemma-3-4B o Qwen3-8B, responde consultas sobre productos y normativa a partir del corpus interno de la entidad.
- Recuperación sobre documentación regulatoria y del banco central: indexación de textos normativos turcos para localizar la cláusula o el dato relevante ante una consulta.
- Búsqueda semántica en divulgaciones de empresas: localización de información financiera publicada por compañías turcas para análisis y due diligence.
- Base para re-ranking en pipelines de recuperación: combinado con un cross-encoder sobre los 20 primeros candidatos, mejora el MRR@10 a 0,868 en preguntas cloze y 0,848 en parafraseadas.
- Indexación ligera en entornos con recursos limitados: sus 117,6 millones de parámetros y 384 dimensiones permiten desplegarlo en máquinas modestas de sucursal.

## Benchmarks y rendimiento

Benchmark de recuperación entre sucursales de MOSAIC: 22.192 pasajes de dos sucursales bancarias, 600 preguntas cloze sobre una cifra de un pasaje en poder de la otra sucursal y 419 versiones parafraseadas. Métrica MRR@10 en entorno federado (cada sucursal devuelve sus 10 mejores pasajes y la sede central los fusiona).

| Modelo | Preguntas cloze | Preguntas parafraseadas |
|---|---|---|
| multilingual-e5-small (base) | 0,887 | 0,796 |
| mosaic-turkembed-finetuned (versión anterior) | 0,829 | 0,730 |
| MOSAIC-Embed (este modelo) | 0,931 | 0,803 |
| multilingual-e5-small + re-ranking con cross-encoder | 0,838 | 0,844 |
| MOSAIC-Embed + re-ranking con cross-encoder | 0,868 | 0,848 |

Diferencia frente al modelo base: +0,044 MRR@10 en preguntas cloze (IC 95% [0,027, 0,061]) y +0,007 en parafraseadas (IC 95% [-0,015, 0,028]). Hit@10 en preguntas cloze sube de 0,950 a 0,983. El re-ranker es `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` aplicado a los 20 primeros candidatos.

En el sistema MOSAIC desplegado (dos máquinas de sucursal y sede central; cada sucursal devuelve sus 10 mejores pasajes, la sede reordena con el cross-encoder y pasa los 3 mejores a Gemma-3-4B), la exactitud de coincidencia sobre 500 preguntas cloze respondidas solo por otra sucursal subió del 86,2% con el modelo base al 89,2% con MOSAIC-Embed (18 frente a 3 preguntas discordantes, McNemar p = 0,0015), 0,4 puntos por debajo de un índice central con el mismo modelo (p = 0,69). En 352 preguntas parafraseadas la exactitud no cambió (78,1% con ambos modelos), y en una prueba en vivo con 200 preguntas parafraseadas respondidas por Qwen3-8B la coincidencia exacta fue del 84,5% (85,0% con el modelo base; p = 1,00).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,5 GB de pesos; en fp16, unos 0,25 GB. El consumo real depende del tamaño de lote y de la longitud de secuencia (máximo 256 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Funciona en tarjetas de consumo como RTX 3060, RTX 4060 o superiores; también en A100 y H100, aunque está sobredimensionado para ellas.
- Cabe en GPU de consumo y en CPU: por su tamaño, es viable en CPU para cargas moderadas y en GPUs integradas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (compatible con endpoints), y servidores de embeddings estándar. No se indica soporte específico para vLLM o llama.cpp (no aplica a un encoder de este tipo).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Rendimiento (benchmark MOSAIC) |
|---|---|---|---|---|---|
| MOSAIC-Embed | 117,6 M | 256 tokens | 384 | MIT | MRR@10 0,931 cloze / 0,803 parafraseadas |
| intfloat/multilingual-e5-small (base) | 117,6 M | 512 tokens (típico en e5) | 384 | MIT | MRR@10 0,887 cloze / 0,796 parafraseadas |
| mosaic-turkembed-finetuned (versión anterior) | 117,6 M | 256 tokens | 384 | MIT | MRR@10 0,829 cloze / 0,730 parafraseadas |

La comparación se limita a la familia e5 y a la versión anterior del propio modelo, que son las alternativas evaluadas en la model card. No se han publicado comparaciones con otros modelos de embeddings turcos en la información disponible.

## Limitaciones y advertencias

- La mejora es clara en preguntas que piden una cifra o una afirmación concreta de un pasaje; en preguntas libremente parafraseadas el modelo está a la par con su base.
- Las consultas de entrenamiento fueron generadas por un modelo de lenguaje sin revisión manual, lo que puede introducir sesgos o artefactos en los datos.
- El modelo se entrenó y evaluó sobre la colección documental de una única institución; no se midió su rendimiento en otros corpus financieros turcos.
- Está especializado en turco y en dominio financiero; su uso fuera de ese ámbito no está validado.
- Riesgo de alucinación: como componente de recuperación, no genera texto, pero un retriever que devuelve pasajes poco relevantes puede inducir respuestas incorrectas en el generador aguas abajo.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los documentos indexados, que pueden tener restricciones propias.
- La longitud máxima de secuencia de 256 tokens limita la recuperación sobre pasajes largos; los fragmentos de entrenamiento son de 600 caracteres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Toxotes/mosaic-turkembed
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Versión anterior: https://huggingface.co/Toxotes/mosaic-turkembed-finetuned
- Repositorio MOSAIC: https://github.com/tahatoy/mosaic-federated-rag
- Cross-encoder usado en el re-ranking: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
