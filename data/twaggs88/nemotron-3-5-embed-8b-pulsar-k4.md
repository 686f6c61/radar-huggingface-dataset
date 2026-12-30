# twaggs88/Nemotron-3.5-Embed-8B-pulsar-k4

## Resumen

Nemotron-3.5-Embed-8B-pulsar-k4 es una cuantización de tipo contenedor lista para servir del modelo de embeddings multimodal nvidia/Nemotron-3.5-Embed-8B-BF16, publicada por el usuario twaggs88 bajo el motor de inferencia pulsar. El tronco de texto (lineales de atención q/k/v/o y de MLP gate/up/down) está cuantizado a EXL3 4,0 bpw mediante exllamav3 1.7.6 con codebook `mul1`, mientras que el embedding de tokens, las normalizaciones, la torre de visión y el proyector multimodal se mantienen en BF16 tal como los distribuye NVIDIA. El repositorio ocupa 16,1 GB (el contenedor pesa 5,7 GB en disco) y los metadatos del Hub informan de 4.678.961.152 parámetros de pesos, aunque el autor indica que el modelo tiene 8,38B parámetros reales y que el conteo automático es inferior porque cuenta los bytes empaquetados de EXL3 como parámetros.

El modelo resuelve tareas de *feature extraction* para recuperación (RAG, búsqueda semántica) y clasificación por similitud, con vectores de 4096 dimensiones, normalizados L2 tras un *pooling* de media sobre los tokens de la entrada. Su relevancia ahora radica en que permite desplegar un modelo de embeddings de 8B en GPU Turing (sm_75), donde el original en BF16 no cabría cómodamente, con una pérdida de fidelidad medida de coseno medio 0,9957 frente al modelo fp16 de NVIDIA y una ventana de contexto de 32.768 tokens (16.384 en pulsar anterior a v0.5.9-beta.14). La tarjeta destaca una actualización del 30 de diciembre de 2026 que recalibró los pesos leyendo la entrada en ambos sentidos, lo que obliga a reeindexar cualquier corpus vectorizado con la revisión anterior.

Contexto de 32.768 tokens, soporte de pasajes de imagen (PNG o JPEG) además de texto y licencia OpenMDW-1.1 son los datos operativos más determinantes para evaluar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Ministral-3-8B-Instruct-2512 (etiqueta `mistral3` en el Hub), con torre de visión y proyector multimodal; tronco de texto cuantizado a EXL3 4,0 bpw |
| Parametros totales | 8,38B según el autor (4.678.961.152 reportados por el Hub, que cuenta bytes empaquetados de EXL3 como parámetros) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 32.768 tokens por entrada (16.384 en pulsar anterior a v0.5.9-beta.14); `--ctx` permite fijar un límite menor y `"truncate": "END"` recorta en lugar de rechazar |
| Tipos de cuantizacion | EXL3 4,0 bpw en lineales del decodificador (codebook `mul1`, exllamav3 1.7.6); BF16 en embedding de tokens, normas, torre de visión y proyector; etiqueta Hub `8-bit` |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (licencia del modelo NVIDIA); modelo base Ministral-3-8B-Instruct-2512 bajo Apache-2.0 según el NOTICE |
| Formato de pesos | Contenedor pulsar con safetensors empaquetados; requiere pulsar v0.5.9-beta.3 o posterior (versiones anteriores rechazan el contenedor) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Ministral-3-8B-Instruct-2512 según la tarjeta (etiqueta `mistral3`, modelo base nvidia/Nemotron-3.5-Embed-8B-BF16), con un codificador multimodal que incluye torre de visión y proyector. No se detallan en la tarjeta el número de capas, cabezas de atención ni la ventana de atención deslizante. La innovación de esta publicación no está en el entrenamiento sino en la cuantización: los lineales de atención (q, k, v, o) y de MLP (gate, up, down) se cuantificaron a EXL3 4,0 bpw con exllamav3 1.7.6 (`mul1` codebook) y se reempaquetaron byte a byte en el contenedor de pulsar; embedding de tokens, normas, torre de visión y proyector se conservan en BF16 sin modificar. Las estadísticas de calibración se recogieron con el código de NVIDIA sobre texto público en el formato de entrada propio del modelo, leyendo la entrada en ambos sentidos, ya que el modelo procesa la entrada de forma bidireccional.

No se proporciona información sobre el dataset de entrenamiento original, número de tokens, composición, ni sobre etapas de RLHF o DPO. El pooling es media sobre los tokens de la entrada seguida de normalización L2, igual que en el original. Los vectores tienen 4096 componentes de longitud unidad. El autor indica que este modelo lee su entrada en ambos sentidos y que la revisión del 30 de diciembre corrigió la calibración para reflejarlo (la revisión anterior, `dab09ba5`, calibraba de izquierda a derecha). El archivo `SHA256SUMS` cubre todos los ficheros salvo él mismo y `.gitattributes`.

## Capacidades

- Generación de vectores de 4096 dimensiones normalizados L2 para *feature extraction*, con pipeline `feature-extraction`.
- Recuperación densa de pasajes (*retrieval*) y búsqueda semántica, con roles diferenciados `"input_type": "query"` para preguntas y `"passage"` (por defecto) para documentos; el servidor escribe el prefijo de rol, así que no debe prefijarse el texto manualmente.
- Embeddings multimodales: un pasaje puede ser una imagen (PNG o JPEG, enviada en línea, una por pasaje, hasta 128 por petición) o imagen con texto, como `{"image": "data:image/png;base64,...", "text": "..."}`; las consultas (*query*) son solo texto.
- Contexto de 32.768 tokens por entrada, útil para pasajes largos, documentos técnicos y tablas.
- API compatible con la forma de OpenAI (`POST /v1/embeddings`) más el campo `input_type` del estilo NVIDIA NIM; `"encoding_format": "base64"` devuelve float32 en little-endian.
- Opción `--no-vision` para omitir la torre de visión en despliegues solo-texto.
- Carga en GPU Turing (sm_75, probado en Quadro RTX 5000), además de sm_86 (RTX A6000) y sm_120f (DGX Spark) según las instrucciones de compilación.
- No se documentan capacidades de *tool calling*, agentes o razonamiento multi-paso: el modelo está optimizado para representación vectorial, no para generación de texto.

## Casos de uso

- Búsqueda semántica sobre documentación técnica: el modelo indexa fragmentos de manuales y notas técnicas y recupera pasajes para consultas en lenguaje natural; en las pruebas del autor, con 744 pasajes y 739 consultas de una frase, obtiene MRR 0,772, frente a 0,769 del original en fp16.
- RAG en producción: los vectores de 4096 dimensiones y 32.768 tokens de contexto permiten representar fragmentos largos sin troceado agresivo; el contenedor de 5,7 GB cabe en GPUs Turing de gama profesional y el servidor expone `/v1/embeddings`, facilitando la integración en pipelines existentes.
- Recuperación multimodal de figuras y tablas: pasajes que combinan imagen y pie de texto (por ejemplo, "Figure 3: derating curve") se vectorizan en un único embedding con coseno mínimo 0,989 frente al original en f32, lo que permite construir buscadores que devuelvan gráficas y diagramas junto con texto.
- Clasificación y agrupamiento por similitud: los embeddings normalizados admiten umbrales de coseno para deduplicación de documentos, clustering de incidencias de soporte o enrutamiento de peticiones.
- Búsqueda interna sobre corpus privados con reindexado controlado: la revisión del 30 de diciembre exige regenerar los vectores (coseno aproximado 0,99 respecto a la anterior, no intercambiables), por lo que encaja en entornos donde el corpus se reindexa por lotes y se dispone de control de versiones del índice.
- Despliegue en infraestructura con GPU antiguas: el modelo está probado en Quadro RTX 5000 con sm_75, lo que permite servicios de embeddings en equipos Turing que no soportan kernels de cuantización más recientes.
- Filtrado de preguntas frecuentes y emparejamiento consulta-pasaje: el rol `"query"`/`"passage"` enrutado por el servidor simplifica la separación entre preguntas de usuario y corpus sin recompilar el modelo.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el contenedor con el original en fp16 ejecutado con el código de NVIDIA sobre 1.505 entradas de sus propios documentos (744 pasajes y 761 consultas, ninguna usada para calibración):

| Metrica | Original fp16 | Este contenedor | Version previa |
|---|---|---|---|
| Cosano medio (texto) | 1,000 (referencia) | 0,9957 | 0,9953 |
| Cosano minimo (texto) | 1,000 (referencia) | 0,981 | 0,978 |
| MRR con 739 consultas de una frase | 0,769 | 0,772 | 0,772 |
| MRR con 22 preguntas redactadas | 0,932 | 0,886 | 0,955 |
| Cosano minimo (imagenes, 12 entradas, contra f32 de NVIDIA) | 1,000 (referencia) | 0,989 | 0,988 |

El autor indica que los vectores generados por pulsar coincidieron con los de los mismos pesos ejecutados con el código de NVIDIA a un coseno medio de 0,99998. Señala también que el conjunto de 22 preguntas es pequeño y que tres empates cercanos explican toda la dispersión de esa columna. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

En rendimiento, el autor reporta aproximadamente 1.100 tokens/s en modo por lotes sobre una única RTX 5000 limitada a 125 W.

## Requisitos de hardware

- VRAM estimada de inferencia: no se indica de forma explícita; el contenedor ocupa 5,7 GB en disco (16,1 GB de repositorio) con el tronco de texto en EXL3 4,0 bpw y torre de visión y proyector en BF16, por lo que la huella de pesos en memoria se acercaría a esos 5,7 GB más las activaciones y la caché de contexto hasta 32.768 tokens.
- GPU recomendadas según la tarjeta: Quadro RTX 5000 (Turing, sm_75), probada por el autor; se cita compilación para RTX A6000 (sm_86) y DGX Spark (sm_120f) con `CUDA_ARCH` en `make pulsar-server`.
- Compatibilidad con GPU de consumo: no se documenta; la referencia de Turing sugeriría compatibilidad con gamas sm_75 equivalentes, pero el dato concreto para tarjetas de consumo no está disponible.
- Opciones de despliegue: motor pulsar v0.5.9-beta.3 o posterior (`pulsar-server -m /ruta/al/repo --host 0.0.0.0 --port 8400`), con API `/v1/embeddings` compatible con la forma de OpenAI. El formato contenedor es propio de pulsar; no se indican pesos GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: sobre una RTX 5000 limitada a 125 W, aproximadamente 1.100 tokens/s por lotes; durante los primeros 16.384 tokens (16.384 antes de pulsar v0.5.9-beta.14) el límite de contexto efectivo se reduce a 16.384.
- Ahorro opcional: `--no-vision` elimina la torre de visión y reduce el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twaggs88/Nemotron-3.5-Embed-8B-pulsar-k4 (este) | 8,38B (Hub: 4,68B) | 32.768 tokens | Cos. medio 0,9957 frente al original; MRR 0,772 en consultas de una frase | OpenMDW-1.1 | Hugging Face, contenedor pulsar; 38 descargas |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8,38B | 32.768 tokens | Referencia fp16 | OpenMDW-1.1 | Hugging Face |
| Revision previa de este contenedor (`dab09ba5`) | 8,38B | 16.384 en pulsar anterior a v0.5.9-beta.14 | Cos. medio 0,9953; MRR 0,955 en 22 preguntas redactadas | OpenMDW-1.1 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (modelo base) | No disponible | No disponible | No es un modelo de embeddings; no comparable en MRR | Apache-2.0 | Hugging Face |

No se dispone de comparación con otros modelos de embeddings de 8B de la misma categoría en la información suministrada.

## Limitaciones y advertencias

- La revisión del 30 de diciembre de 2026 recalibra los pesos leyendo la entrada en ambos sentidos; los vectores son cercanos a los de la revisión anterior (coseno aproximado 0,99) pero no intercambiables, por lo que hay que regenerar cualquier índice construido en la revisión `dab09ba5`.
- Requiere pulsar v0.5.9-beta.3 o posterior: versiones anteriores rechazan el contenedor, y antes de la beta.14 el límite de contexto efectivo era de 16.384 tokens.
- El MRR con preguntas redactadas baja de 0,932 (original fp16) a 0,886 en el contenedor actual, frente a 0,955 en la versión previa; el autor matiza que el conjunto de 22 preguntas es pequeño, pero el dato conviene verificarlo en el corpus propio.
- Los roles `query` y `passage` se insertan automáticamente en el servidor; prefijar manualmente el texto puede degradar la calidad de recuperación.
- La ventana de contexto está limitada a 32.768 tokens; entradas más largas se rechazan salvo con `"truncate": "END"`, que descarta el final.
- Las consultas son solo de texto; las imágenes solo pueden usarse en pasajes, con un máximo de 128 por petición y formato PNG o JPEG en línea.
- Los números de calidad proceden de 1.505 entradas de documentos internos del autor (744 pasajes y 761 consultas) y de 12 entradas de imagen, conjuntos pequeños y sesgados a su dominio; no sustituyen a una evaluación sobre el dato de producción.
- La licencia OpenMDW-1.1 es distinta de Apache-2.0, la del modelo base; antes de uso comercial hay que revisar los términos de OpenMDW-1.1 y el NOTICE con las modificaciones realizadas.
- El modelo está optimizado para *feature extraction*: no se documentan capacidades de generación de texto, razonamiento, código ni *tool calling*, y no debe usarse como un LLM conversacional.
- Sesgos conocidos, cobertura idiomática y riesgo de alucinación en tareas generativas no están documentados en la información disponible; al ser un modelo de embeddings, el riesgo relevante es de recuperación sesgada o de falsos positivos en similitud, no de alucinación de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/twaggs88/Nemotron-3.5-Embed-8B-pulsar-k4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Modelo base de Ministral: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Revisiones citadas en la tarjeta: `b1f23f96fa8db77c5137e60d949a564cf31ce814` (contenedor solo-texto anterior) y `dab09ba5` (calibración anterior a la actualización del 30 de diciembre de 2026)
