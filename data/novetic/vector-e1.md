# novetic/vector-e1

## Resumen

Novetic Vector E1 es un modelo de embeddings de frases y pasajes derivado de `intfloat/multilingual-e5-small`, publicado por el autor novetic como lanzamiento experimental de investigación en diciembre de 2026. Se trata de un encoder BERT multilingüe afinado para producir vectores normalizados de 384 dimensiones, pensados para tareas de recuperación de información y búsqueda semántica. El modelo emplea los prefijos de consulta y pasaje propios de la familia E5 y un pooling de medias con máscara de atención, tal como se documenta en el ejemplo incluido en el repositorio.

El modelo cuenta con 117.653.760 parámetros y un repositorio de 0,5 GB en formato SafeTensors. Su relevancia es limitada y de carácter exploratorio: la propia model card indica que la transferencia multilingüe y la mejora frente al modelo base no están verificadas, y que la evaluación realizada es muy reducida (48 consultas de desarrollo de SQuAD v1.1 en inglés). No obstante, al estar bajo licencia MIT y heredar los pesos de Microsoft, puede servir como punto de partida reproducible para experimentos de recuperación semántica en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder, derivado de intfloat/multilingual-e5-small) |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors; inferencia de ejemplo en CPU) |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero la transferencia multilingüe no está verificada) |
| Licencia | MIT (parámetros); código de Novetic bajo Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 117,6 millones de parámetros obtenido por ajuste fino (finetune) de `intfloat/multilingual-e5-small`, revisión base `614241f622f53c4eeff9890bdc4f31cfecc418b3`. La arquitectura sigue el esquema estándar de la familia E5: codificación bidireccional con atención completa, prefijos de texto (`query:` y `passage:`) para distinguir consultas de documentos, y pooling de medias enmascarado por atención para obtener un vector de 384 dimensiones que se normaliza antes de calcular similitudes.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de alineación como RLHF o DPO (poco habituales en modelos de embeddings). La model card únicamente declara que se trata de un primer snapshot público de investigación y que los resultados se refieren a la evaluación limitada descrita. El paquete incluye los parámetros de inferencia en SafeTensors y un fichero `SHA256SUMS` para verificación de integridad, y omite el estado del optimizador.

## Capacidades

- Generación de embeddings de texto: produce vectores normalizados de 384 dimensiones para consultas y pasajes.
- Recuperación semántica: pensado para ranking de pasajes y búsqueda por similitud vectorial (por ejemplo, coseno o producto escalar tras normalización).
- Soporte de prefijos E5: requiere usar `query:` para consultas y `passage:` para documentos, según el ejemplo del repositorio.
- Pooling de medias con máscara de atención: implementado en el código de ejemplo (`example.py`).
- Ejecución en CPU: el ejemplo incluido funciona localmente sin GPU.
- Multilingüe: heredado del modelo base multilingüe, aunque la transferencia multilingüe no está verificada por el autor.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar pasajes con el prefijo `passage:` y consultar con `query:` para recuperar fragmentos relevantes en una base de conocimiento interna, aprovechando los 384 dimensiones para almacenar los vectores en índices como FAISS o pgvector.
- RAG ligero en CPU: usar el modelo como recuperador en pipelines de generación aumentada por recuperación donde el presupuesto de cómputo sea reducido, ya que el ejemplo oficial se ejecuta en CPU sin GPU.
- Deduplicación de contenidos: calcular embeddings de artículos o tickets y agrupar por similitud coseno para detectar duplicados o casi duplicados en corpus de texto.
- Clasificación zero-shot por prototipos: construir embeddings de etiquetas descriptivas y asignar cada documento a la etiqueta más cercana, útil para triaje de correos o categorización de incidencias.
- Evaluación comparativa de recuperadores: servir como línea base experimental frente al modelo base `multilingual-e5-small` en experimentos de investigación, dado su carácter de snapshot reproducible con sumas SHA256.
- Filtrado de candidatos en motores de recomendación de contenido: generar embeddings de titulares o descripciones y recuperar los más afines a un perfil de usuario expresado como texto libre.
- Búsqueda en catálogos multilingües (con cautela): el modelo base es multilingüe, por lo que puede probarse en escenarios con varios idiomas, aunque el autor advierte de que la transferencia multilingüe no está verificada y conviene validarla antes de producción.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la evaluación propia del autor:

| Evaluación | Resultado |
|---|---|
| SQuAD v1.1 dev, inglés, ranking de 5 candidatos (48 consultas) | El párrafo respuesta quedó primero en 45 de 48 consultas |
| Comparación con coincidencia por palabras clave (misma evaluación) | 38 de 48 consultas |
| Recall sintético@1 | 100%, empatado con el modelo base |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, BEIR, etc.) en la información disponible. La muestra de 48 consultas es demasiado pequeña para extraer conclusiones robustas, y el propio autor señala que se requiere una evaluación independiente adicional antes del despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precisión completa (fp32) para los 117,6 millones de parámetros; alrededor de 0,25 GB en fp16/bf16. El repositorio ocupa 0,5 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere hardware de gama alta. El ejemplo oficial está pensado para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1060, RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: inferencia directa con PyTorch/Transformers cargando los SafeTensors del repositorio; el paquete incluye `requirements.txt` y `example.py` para ejecución local. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos generativos, no a encoders de embeddings).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de un encoder de 117,6 millones de parámetros, la latencia por lote pequeño en CPU será del orden de decenas de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensiones de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novetic/vector-e1 | 117,6 M | no disponible | 384 | MIT | Hugging Face (0 descargas, 0 likes) |
| intfloat/multilingual-e5-small (modelo base) | 117,6 M | no disponible | 384 | MIT | Hugging Face, ampliamente utilizado |
| Otros encoders multilingües pequeños (por ejemplo, paraphrase-multilingual-MiniLM) | ~118 M | no disponible | 384 | Apache 2.0 / MIT según variante | Hugging Face |

La comparación directa con el modelo base es la más relevante: comparten arquitectura, tamaño y dimensionalidad de embedding, y el autor declara que el recall sintético@1 empata con el base al 100%. La única ventaja documentada es el ranking en SQuAD v1.1 (45/48 frente a 38/48 de la línea base por palabras clave, no frente al modelo base). No hay datos publicados que permitan comparar con alternativas como los modelos de la familia BGE o GTE en benchmarks estándar como MTEB.

## Limitaciones y advertencias

- Modelo experimental: la model card lo etiqueta explícitamente como lanzamiento de investigación y advierte de que se requiere evaluación independiente antes del despliegue.
- Evaluación insuficiente: solo 48 consultas de SQuAD v1.1 en inglés; no hay resultados en MTEB, BEIR ni en otros dominios.
- Transferencia multilingüe no verificada: aunque el modelo base es multilingüe, el ajuste fino podría haber degradado el rendimiento en idiomas distintos del inglés.
- Mejora sobre el modelo base no demostrada: el propio autor indica que la mejora frente al base permanece sin verificar.
- Riesgo de alucinación no aplicable en sentido estricto (es un encoder, no genera texto), pero sí existe riesgo de recuperar pasajes irrelevantes si los umbrales de similitud no se calibran.
- Sesgos: no se documentan análisis de sesgo; al heredar los pesos de un modelo entrenado con datos web multilingües, es esperable que arrastre sesgos de esos corpus.
- Licencia: parámetros bajo MIT y código de Novetic bajo Apache 2.0; es obligatorio conservar los avisos de copyright de Microsoft (`Microsoft-MIT.txt`). El uso comercial está permitido por la licencia MIT, pero la falta de validación técnica desaconseja su uso en producción sin pruebas propias.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en el Hub, lo que dificulta encontrar soporte o ejemplos de la comunidad.
- Requiere seguir el protocolo E5 (prefijos `query:`/`passage:` y pooling enmascarado); usarlo de otra forma puede degradar la calidad de los embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novetic/vector-e1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Repositorio de ejemplo incluido en el propio repositorio del modelo (`example.py`, `requirements.txt`, `SHA256SUMS`)
