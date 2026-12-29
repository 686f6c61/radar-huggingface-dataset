# tensorwire/MPropositionneur-V2-int5k32

## Resumen

MPropositionneur-V2-int5k32 es una cuantización a 5 bits realizada por Tensorwire sobre el modelo Zual/MPropositionneur-V2, a su vez un fine-tune de Qwen/Qwen3-0.6B. No es un modelo nuevo: es un reformateo de pesos orientado exclusivamente al motor de inferencia Tensorwire, que cambia el formato numérico (int5k32, 5,5 bits por peso) y la disposición de ficheros (un safetensors por capa, 28 en total).

La tarea del modelo es acotada: segmentar o trocear un texto en afirmaciones cortas (proposiciones). No es un modelo conversacional generalista pese a la etiqueta "conversational" del repositorio. El valor práctico de esta ficha está en poder evaluar rápidamente si la cuantización es útil para despliegue: reduce el repo a 0,98 GB y mantiene la licencia Apache-2.0 del original.

Es relevante ahora porque el ecosistema de cuantizaciones alternativas a GGUF está creciendo, pero conviene advertir que este formato no es portable: ni transformers ni vLLM pueden cargarlo como modelo, y llama.cpp no lo reconoce. Solo el motor Tensorwire lo consume.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3-0.6B; 28 capas) |
| Parametros totales | no disponible (el recuento está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits/peso, bloques de 32 con escala y mínimo de 6 bits, factores FP16 por grupo de 256) en capas lineales y cabeza de salida; FP16 en embeddings y normas; 197 tensores int5k32 (0,41 GB) y 114 tensores F16 (0,31 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con disposición propia de Tensorwire (L00000.safetensors a L00027.safetensors + skeleton.safetensors, chain-freeze.json, model.safetensors.index.json, MANIFEST.md5); no es GGUF |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen/Qwen3-0.6B, de arquitectura transformer de tipo decoder-only con 28 capas. La model card de esta cuantización no aporta detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineamiento (RLHF/DPO) aplicados por Zual.

La innovación técnica de esta ficha es la propia cuantización: int5k32 segmenta cada fila de una matriz de pesos en grupos de 256, divididos en 8 bloques de 32 pesos; cada peso es un entero de 5 bits, cada bloque lleva una escala y un mínimo de 6 bits, y cada grupo dos factores FP16. El resultado son 5,5 bits por peso efectivos. Estructuralmente replica el bloque de Q5_K de llama.cpp, pero con un orden de bytes propio. Además, la embedding y la cabeza de salida se han separado en dos tensores (antes compartían matriz): la embedding queda en FP16 y la cabeza en int5k32. Los tensores BF16 de las partes FP16 pasan a FP16, con pérdida de precisión en valores muy pequeños.

## Capacidades

- Segmentación de texto en afirmaciones cortas o proposiciones: es la única tarea declarada del modelo. Sirve para descomponer párrafos en unidades semánticas mínimas.
- No es un modelo de chat generalista; la model card lo advierte de forma explícita.
- Soporte multilingüe: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no documentados.
- Capacidades de visión o audio: no disponibles.
- Etiquetas think: no disponibles (la model card no las menciona, pero se conserva su tokenizador y plantilla de chat del original).

## Casos de uso

- Descomposición de documentos para extracción de conocimiento: el modelo trocea un texto largo en proposiciones atómicas que luego se indexan en una base vectorial para RAG. Al ser específico para esta tarea, evita las instrucciones de "segmenta en frases atómicas" que consumirían contexto en un modelo generalista.
- Construcción de grafos de conocimiento: cada proposición resultante se puede mapear a un triplete sujeto-relación-objeto con un extractor posterior, reduciendo el ruido de las frases compuestas.
- Verificación de hechos a nivel de afirmación: la salida en unidades atómicas permite comprobar cada proposición contra una fuente independiente en lugar de validar párrafos completos.
- Preparación de conjuntos de datos para anotación: fragmentar reseñas, informes o transcripciones en proposiciones facilita el etiquetado posterior por anotadores humanos con menos ambigüedad.
- Limpieza de contenido en pipelines de moderación: separar afirmaciones individuales ayuda a clasificar cada una contra políticas (por ejemplo, detectar afirmaciones médicas o legales) sin que una frase inocua contamine a una problemática.
- Anonimización y redacción selectiva: tras trocear, se aplican reglas de eliminación de identificadores por proposición, reduciendo falsos positivos frente a un borrado por párrafo.
- Análisis de argumentación: tomar cada proposición como unidad permite medir densidad de afirmaciones, citas o evidencia asociada en un documento.

## Benchmarks y rendimiento

La model card indica expresamente que las puntuaciones del modelo original corresponden a sus pesos originales y a su software, no a esta cuantización, y no aporta resultados propios.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 0,98 GB (197 tensores int5k32 con 0,41 GB + 114 tensores F16 con 0,31 GB + metadatos). De aquí se deduce que la inferencia cabe sobradamente en VRAM de cualquier GPU consumer contemporánea, pero el dato exacto de VRAM en ejecución no está disponible.
- No se infiere el número de parámetros del tamaño de pesos, por indicación expresa del proveedor de datos.
- GPU recomendadas: no disponible en la información proporcionada.
- Despliegue: exclusivamente con el motor Tensorwire. No es cargable por transformers, vLLM, llama.cpp, Ollama ni TGI; para esos programas hay que usar Zual/MPropositionneur-V2 original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Motor de carga | Licencia |
|---|---|---|---|---|---|
| tensorwire/MPropositionneur-V2-int5k32 | no disponible (28 capas, base Qwen3-0.6B) | no disponible | safetensors con disposición Tensorwire | solo Tensorwire | Apache-2.0 |
| Zual/MPropositionneur-V2 (original) | no disponible | no disponible | safetensors | transformers, vLLM (previsiblemente) | Apache-2.0 |
| Qwen/Qwen3-0.6B | ~0,6 B | no disponible | safetensors, GGUF (versiones de la comunidad) | transformers, vLLM, llama.cpp | Apache-2.0 |

No se dispone de más modelos comparables en la información proporcionada; no se inventan alternativas de misma tarea (segmentación en proposiciones) ni puntuaciones.

## Limitaciones y advertencias

- La cuantización a 5 bits aproxima los pesos originales: las respuestas pueden diferir de las del original. La model card lo advierte literalmente.
- Pérdida de precisión adicional al recortar BF16 a FP16 en embeddings y normas, con afectación visible en valores muy pequeños.
- AMD: la salida de la cuantización no se ha validado; es trabajo de Tensorwire y Zual no lo ha revisado.
- El modelo hace una sola tarea (trocear textos en proposiciones). No es un chatbot generalista y usarlo como tal dará resultados pobres.
- No es portable: transformers y vLLM no pueden cargar esta disposición. Solo el motor Tensorwire. Los `.safetensors` se abren con cualquier lector de safetensors, pero el layout no se interpreta como modelo.
- Idiomas soportados: no disponibles; si se hereda del base (Qwen3), la cobertura multilingüe del original podría aplicarse, pero no está documentado para este fine-tune.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio no contiene `LICENSE` y esta es una copia del fichero de Qwen3 con copyright de Alibaba Cloud; conviene conservar los avisos del original.
- Sesgos y riesgo de alucinación: no hay informes específicos en la model card; se aplican los del original.
- No hay resultados de benchmarks para esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/MPropositionneur-V2-int5k32
- Modelo base (Zual): https://huggingface.co/Zual/MPropositionneur-V2
- Modelo original sobre el que se apoya: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia referenciada del original: https://huggingface.co/Zual/MPropositionneur-V2/blob/f4fd04f8168925aeeef040a1ef605c2aee9419b7/README.md
- Documentación de safetensors: no disponible en la información proporcionada
- Motor Tensorwire y forma de uso: no disponible en la información proporcionada
