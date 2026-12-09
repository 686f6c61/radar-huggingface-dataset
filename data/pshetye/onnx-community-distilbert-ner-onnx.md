# pshetye/onnx-community-distilbert-NER-ONNX

## Resumen

`pshetye/onnx-community-distilbert-NER-ONNX` es un espejo (mirror) sin modificaciones del modelo `onnx-community/distilbert-NER-ONNX`, publicado en Hugging Face con el objetivo de garantizar la disponibilidad y la integridad de los ficheros para la plataforma TinyBench.Tools. No se trata de un modelo entrenado por el autor del repositorio, sino de una copia byte a byte de la revisión `3a19fe9404a4469d91aa3d551558a97f68872f67` del modelo original, verificada mediante hashes SHA-256.

El modelo subyacente es una versión en formato ONNX de DistilBERT afinada para reconocimiento de entidades nombradas (NER). DistilBERT es una variante destilada de BERT que reduce el número de capas a la mitad (6 capas frente a 12), manteniendo aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión del lenguaje según sus autores originales. El resultado es un modelo de unos 66 millones de parámetros, adecuado para inferencia de baja latencia en CPU o GPUs modestas.

La relevancia de este repositorio es fundamentalmente operativa: sirve como fuente estable y verificable de un artefacto ONNX cuantizado (65,7 MB) para pipelines de extracción de entidades. No aporta innovaciones de arquitectura ni nuevos pesos; su valor está en la reproducibilidad y en la trazabilidad de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | no disponible en la informacion proporcionada (DistilBERT base: ~66 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base: 512 tokens) |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`, 65.772.734 bytes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo DistilBERT, la variante destilada de BERT desarrollada por Hugging Face. La destilación reduce el número de capas de 12 a 6 y elimina la tarea de predicción de la siguiente frase, lo que rebaja el coste computacional aproximadamente a la mitad respecto a BERT-base. Sobre esta base, el modelo original de `onnx-community` fue afinado para la tarea de token classification orientada a NER, es decir, asignar etiquetas BIO a cada token de la secuencia de entrada.

No se dispone en la informacion proporcionada de detalles sobre el dataset de afinado, el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos NER). El artefacto publicado es una exportación a ONNX con cuantizacion, pensada para inferencia optimizada en entornos de producción ligeros. El repositorio no modifica ningún fichero respecto al original: se conservan los hashes SHA-256 de cada artefacto para verificación.

## Capacidades

- Reconocimiento de entidades nombradas (NER) a nivel de token sobre texto en el idioma o idiomas para los que fue afinado el modelo original.
- Clasificación por etiquetas BIO (persona, organización, localización, miscelánea, según el esquema del dataset de afinado original).
- Inferencia en formato ONNX, apta para ejecución en CPU con ONNX Runtime y en GPUs mediante los execution providers correspondientes.
- Cuantizacion incluida, lo que reduce el tamaño del artefacto a unos 66 MB y acelera la inferencia en hardware modesto.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio: es un modelo discriminativo de clasificación de tokens, no generativo.
- Capacidades multilingües: no disponibles en la informacion proporcionada.

## Casos de uso

- Extracción de entidades en pipelines de procesamiento documental: el modelo etiqueta tokens de personas, organizaciones y lugares en contratos, facturas o correos, integrándose como paso previo a la indexación en un motor de búsqueda.
- Anonimización y enmascaramiento de datos personales (PII): detección de nombres y localizaciones antes de almacenar o compartir textos, útil en cumplimiento de RGPD en entornos con recursos limitados.
- Enriquecimiento de bases de datos de CRM: identificación automática de entidades en notas de reuniones o correos para poblar campos estructurados.
- Preprocesado para sistemas RAG: extracción de entidades para construir grafos de conocimiento o metadatos que mejoren la recuperación de documentos.
- Moderación y análisis de contenido: detección de menciones a organizaciones o personas en grandes volúmenes de texto con latencia baja gracias al tamaño reducido del modelo.
- Despliegue en el borde (edge) o en contenedores ligeros: al ser un ONNX cuantizado de 66 MB, puede ejecutarse en dispositivos con poca memoria o en funciones serverless sin GPU.
- Verificación de integridad en pipelines de CI: el repositorio incluye hashes SHA-256 por fichero, lo que permite validar el artefacto antes de usarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el artefacto ONNX cuantizado de 66 MB, incluyendo overhead de runtime y buffers de activación.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; funciona igualmente en CPU con ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/TensorRT), Transformers con `optimum` para carga ONNX, servidores de inferencia compatibles con ONNX (p. ej. Triton Inference Server). No aplica vLLM ni llama.cpp, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño del modelo se espera latencia de milisegundos por secuencia corta en CPU moderna, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| pshetye/onnx-community-distilbert-NER-ONNX (este) | ~66 M (no confirmado en la info) | no disponible | NER | Apache-2.0 | ONNX cuantizado |
| onnx-community/distilbert-NER-ONNX (original) | ~66 M (no confirmado) | no disponible | NER | Apache-2.0 | ONNX |
| dslim/bert-base-NER | ~110 M (BERT-base) | 512 tokens | NER | MIT (segun model card original) | safetensors / PyTorch |

La comparación con `dslim/bert-base-NER` se ofrece como referencia de categoría; los datos de parámetros y contexto de ese modelo no provienen de la informacion proporcionada en esta ficha y deben verificarse en su repositorio. No se dispone de datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- El repositorio es un espejo sin modificaciones; cualquier limitación del modelo original (`onnx-community/distilbert-NER-ONNX`) se hereda íntegramente.
- No se especifican en la informacion proporcionada los idiomas ni el dominio de entrenamiento; el rendimiento fuera de ese dominio puede degradarse notablemente.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de entidades, especialmente en textos con jerga, abreviaturas o dominios especializados.
- Sesgos conocidos: no documentados en la informacion proporcionada; los modelos NER afinados en corpus genéricos suelen mostrar sesgos de género, origen geográfico y cultural en las entidades detectadas.
- Limitación de contexto: no confirmada en la informacion proporcionada; los modelos DistilBERT suelen limitarse a 512 tokens, por lo que textos largos requieren segmentación previa.
- Licencia Apache-2.0: permite uso comercial y modificación, siempre que se conserve el aviso de licencia y se indique que el modelo es una copia del original; conviene revisar el contenido de la carpeta `original/` del repositorio para los términos exactos.
- El pipeline no está declarado en los metadatos del repositorio (`Pipeline: no disponible`), por lo que la integración automática con la librería Transformers puede requerir configuración manual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/onnx-community-distilbert-NER-ONNX
- Modelo original: https://huggingface.co/onnx-community/distilbert-NER-ONNX
- Revisión original concreta: https://huggingface.co/onnx-community/distilbert-NER-ONNX/tree/3a19fe9404a4469d91aa3d551558a97f68872f67
- Plataforma TinyBench.Tools: https://tinybench.tools
