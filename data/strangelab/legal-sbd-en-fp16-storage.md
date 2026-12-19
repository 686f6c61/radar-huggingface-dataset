# strangelab/legal-sbd-en-fp16-storage

## Resumen

`strangelab/legal-sbd-en-fp16-storage` es un checkpoint de detección de límites de frase (sentence boundary detection, SBD) para textos legales en inglés, derivado de `rcds/distilbert-SBD-en-judgements-laws` (familia MultiLegalSBD). Se trata de un DistilBERT multilingüe afinado para etiquetado de tokens (token-classification) con dos clases relevantes en la práctica: inicio de frase y no inicio. El modelo resuelve el problema de segmentar sentencias en documentos jurídicos largos (sentencias judiciales, leyes) donde los separadores habituales (puntos, abreviaturas, citas, numeración) producen cortes erróneos.

Su relevancia es de tipo práctico y de eficiencia: el autor ha convertido los pesos a float16 para almacenamiento, reduciendo la descarga de 538,96 MB a 269,49 MB (aproximadamente la mitad) sin pérdida medible de calidad en su evaluación: F1 exacto de límites internos del 97,08 % en ambos checkpoints sobre 72 opiniones judiciales estadounidenses anotadas manualmente, con 23.643 inicios de frase predichos idénticos. La inferencia se realiza cargando los pesos en float32, por lo que el ahorro afecta al almacenamiento y a la transferencia, no a la memoria de ejecución.

El modelo tiene 134.736.387 parámetros, un tamaño de repositorio de 0,3 GB, licencia CC BY 4.0 y soporte exclusivo de inglés. Está pensado como componente de preprocesado en pipelines legales (troceado para recuperación, anotación, resumen o extracción), no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado), cabeza de token-classification |
| Parametros totales | 134.736.387 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base: 512 tokens) |
| Tipos de cuantizacion | float16 para almacenamiento en SafeTensors; inferencia en float32 |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT multilingüe base (`distilbert-base-multilingual-cased`, Apache 2.0) afinado para etiquetado de tokens con el objetivo de detectar inicios de frase en sentencias judiciales y leyes en inglés. La tarea se formula como clasificación por token: cada token recibe una etiqueta que indica si comienza una frase, y la agregación posterior (`aggregation_strategy="simple"`, `stride=64`, `batch_size=8` en el ejemplo del autor) reconstruye los spans contiguos sobre el texto original.

El checkpoint publicado no introduce entrenamiento nuevo: es una conversión de precisión del checkpoint upstream `rcds/distilbert-SBD-en-judgements-laws`, redondeando los pesos a float16 para almacenamiento. El tokenizador, el mapeo de etiquetas y la configuración del modelo se heredan del checkpoint original. El modelo upstream forma parte de MultiLegalSBD, trabajo de Tobias Brugger, Matthias Stürmer y Joel Niklaus (Institute for Public Sector Transformation), publicado en el DOI 10.1145/3594536.3595132. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Segmentación de frases en textos legales en inglés: detección de límites internos de frase en opiniones judiciales y leyes.
- Etiquetado de tokens a nivel de documento completo, preservando saltos de línea y offsets sobre el texto original.
- Manejo de texto jurídico con abreviaturas, citas, numeración y estructuras atípicas que confunden a segmentadores basados en reglas.
- Procesamiento por lotes con ventana deslizante (`stride`) para documentos que exceden la longitud máxima del encoder.
- No es un modelo generativo: no produce texto, no razona, no ejecuta tool calling ni soporta agentes.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Soporte multilingüe: no; únicamente inglés.

## Casos de uso

- Troceado previo a recuperación (RAG) en corpus jurídicos: el modelo identifica límites de frase reales en sentencias y leyes, de modo que los chunks de un sistema de búsqueda semántica no corten a mitad de una cita o de una abreviatura, mejorando la precisión de la recuperación.
- Anotación y estructuración de sentencias judiciales: permite dividir opiniones completas en frases con offsets exactos para alimentar pipelines de extracción de entidades, citas o partes procesales.
- Preprocesado para resumen automático de documentos legales: una segmentación fiable de frases es requisito previo para modelos de resumen extractivo o abstractivo que operan por unidades de frase.
- Construcción de datasets de entrenamiento: generación de corpus paralelos frase-a-frase o alineación de textos legales entre versiones, usando los límites detectados como unidad de alineación.
- Análisis de cumplimiento y revisión contractual: división de contratos y normativa en frases para clasificación posterior (cláusulas abusivas, obligaciones, plazos) con modelos downstream más pequeños.
- Indexación de bases de jurisprudencia: segmentación masiva de opiniones para construir índices de búsqueda por frase, con la ventaja de un peso de descarga reducido (269,49 MB) que facilita el despliegue en entornos con ancho de banda limitado.
- Evaluación comparativa de segmentadores: el checkpoint sirve como referencia reproducible (F1 del 97,08 % sobre 72 opiniones) para medir alternativas basadas en reglas o en modelos más grandes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto "Strange Lab test — 72 complete annotated US opinions on Apple M4 CPU":

| Metrica | Checkpoint original | Checkpoint compacto (este) |
|---|---|---|
| Descarga de pesos (MB) | 538,96 | 269,49 |
| F1 exacto de límites internos (%) | 97,08 | 97,08 |
| Tiempo mediano en caliente por opinión (s) | 1,15 | 1,15 |
| Inicios de frase predichos | 23.643 | 23.643 (idénticos) |
| Inicios extra | 728 | 728 |
| Inicios omitidos | 652 | 652 |

El conjunto de evaluación cubre apelaciones de veteranos, cibercrimen, propiedad intelectual y opiniones del Tribunal Supremo de EE. UU. Ocho opiniones adicionales de cribado también produjeron inicios idénticos. El autor advierte de que se desconoce si esos documentos estuvieron expuestos durante el entrenamiento del modelo original. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y no aplican a un modelo de etiquetado de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo se carga en float32 (unos 539 MB de pesos) más activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: no requiere GPU; el autor midió 1,15 s por opinión en CPU Apple M4 con cuatro hilos de PyTorch. Cualquier GPU consumer (RTX 3060, RTX 4090) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")` (versiones probadas: torch 2.8.0, transformers 4.57.6, safetensors 0.8.0); exportación a ONNX o a GGUF no documentada en la información disponible.
- Latencia y throughput estimados: 1,15 s por opinión completa en caliente sobre Apple M4 CPU con cuatro hilos; el procesamiento por lotes (`batch_size=8`) y `stride=64` están soportados en el pipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 límites (72 opiniones US) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/legal-sbd-en-fp16-storage | 134,7 M | no disponible (DistilBERT: 512) | 97,08 % | CC BY 4.0 | Hugging Face, 269,49 MB |
| rcds/distilbert-SBD-en-judgements-laws | 134,7 M | no disponible (DistilBERT: 512) | 97,08 % | CC BY 4.0 | Hugging Face, 538,96 MB |
| Segmentadores basados en reglas (p. ej. heurísticas de puntuación) | no aplica | no aplica | no disponible | variable | múltiples |

La única diferencia medible entre este checkpoint y su upstream es el tamaño de descarga (269,49 MB frente a 538,96 MB), con resultados idénticos en la evaluación del autor. No se dispone de comparativas con otros modelos SBD legales en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no está entrenado ni evaluado para otros idiomas, pese a que el DistilBERT base es multilingüe.
- Dominio restringido a texto legal (opiniones judiciales y leyes); su rendimiento en texto general no está documentado.
- Riesgo de errores de segmentación en abreviaturas, citas y numeración atípicas: en la evaluación del autor se registraron 728 inicios extra y 652 omitidos sobre 23.643 predichos.
- El autor advierte de que se desconoce si los documentos de evaluación estuvieron expuestos durante el entrenamiento del modelo original, por lo que el F1 del 97,08 % podría estar sobreestimado.
- La conversión a float16 es solo de almacenamiento; la inferencia se hace en float32, de modo que no hay ahorro de memoria en ejecución.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a los autores de MultiLegalSBD (Tobias Brugger, Matthias Stürmer y Joel Niklaus) y al DistilBERT base (Apache 2.0).
- No es un modelo generativo ni un asistente: no debe usarse para responder preguntas, redactar texto ni como base de agentes.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- La información de búsqueda web disponible no contiene fuentes técnicas relevantes sobre este modelo y no debe usarse como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/legal-sbd-en-fp16-storage
- Checkpoint original: https://huggingface.co/rcds/distilbert-SBD-en-judgements-laws/tree/7ef3ce2067039e01e4000d5e6a6d46128c569f56
- Repositorio MultiLegalSBD: https://github.com/tobiasbrugger/MultiLegalSBD/blob/cd96f9790462e301d0eedf3f48a050c5f5319827/LICENSE
- Paper MultiLegalSBD: https://doi.org/10.1145/3594536.3595132
- DistilBERT base multilingüe: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Corpus anotado de opiniones: https://github.com/jsavelka/sbd_adjudicatory_dec/tree/5ca792d16fca21b84a4826146de9315ca6d34579
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/legal-sbd-en-fp16-storage/blob/35f583050bd8bfeea14b2bc0334a02a1757e5e34/README.md
