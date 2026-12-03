# permissive-models/multilingual-esg-classification-base

## Resumen

El modelo `permissive-models/multilingual-esg-classification-base` es un clasificador de texto multilingüe especializado en la clasificación de frases de comunicados de empresas y noticias financieras según el pilar ESG (ambiental, social, gobernanza o ninguno). Lo desarrolla el colectivo `permissive-models` y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones. Su función es determinar el tema principal de una sola frase, no el sector de la empresa.

Se trata de un fine-tune del modelo `jhu-clsp/mmBERT-base`, una arquitectura ModernBERT multilingüe, con 307.533.316 parámetros totales. El modelo se distribuye en formatos safetensors y ONNX, y está pensado para integrarse en pipelines de clasificación de documentos financieros y de sostenibilidad en producción.

Su relevancia actual radica en la demanda creciente de automatización del análisis ESG en informes corporativos multilingües, un ámbito donde los modelos genéricos suelen fallar por falta de especialización. El modelo cubre siete idiomas con texto real de entrenamiento (inglés, alemán, francés, español, italiano, portugués y neerlandés) y añade japonés solo con datos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), fine-tune de jhu-clsp/mmBERT-base |
| Parametros totales | 307.533.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, ja (japonés solo con datos sintéticos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `jhu-clsp/mmBERT-base`, un encoder transformer de la familia ModernBERT adaptado a múltiples idiomas. La tarea es de clasificación de secuencias (text-classification) con cuatro etiquetas posibles: `environmental`, `social`, `governance` y `none`. La cabeza de clasificación se entrena sobre representaciones contextuales del encoder base.

Los datos de entrenamiento provienen de comunicados de empresas y noticias financieras en siete idiomas. Las etiquetas del conjunto de entrenamiento se generaron a partir del acuerdo entre dos modelos open-weight, lo que introduce un sesgo de destilación cruzada. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de clasificación. El modelo se distribuye también en formato ONNX, lo que facilita su despliegue en entornos de inferencia optimizados.

## Capacidades

- Clasificación de frases de comunicados corporativos y noticias financieras en cuatro categorías ESG: ambiental, social, gobernanza o ninguna.
- Funciona a nivel de frase individual, identificando el tema principal y no el sector de la empresa.
- Soporte multilingüe real en inglés, alemán, francés, español, italiano, portugués y neerlandés.
- Japonés disponible solo con datos sintéticos de entrenamiento y sin conjunto de test.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación automática de comunicados de prensa corporativos: el modelo etiqueta cada frase según su pilar ESG, permitiendo a los equipos de análisis filtrar y agregar contenido relevante en siete idiomas sin revisión manual inicial.
- Análisis de informes de sostenibilidad: se puede procesar frase a frase un informe anual multilingüe para cuantificar la proporción de contenido ambiental, social y de gobernanza, alimentando dashboards de cumplimiento.
- Monitorización de noticias financieras: integrado en un pipeline de ingesta, clasifica titulares y párrafos en tiempo real para alertar sobre eventos ESG relevantes por empresa o región.
- Enriquecimiento de bases de datos de ESG: permite etiquetar grandes volúmenes de documentos históricos para construir datasets estructurados que alimenten modelos de scoring o motores de búsqueda temáticos.
- Filtrado previo en due diligence: antes de un análisis manual profundo, el modelo descarta frases sin contenido ESG (`none`) y prioriza las que sí lo tienen, reduciendo el volumen de revisión humana.
- Localización de contenido normativo: al cubrir siete idiomas europeos, facilita la comparación de comunicados de filiales en distintos países bajo una misma taxonomía de clasificación.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index son los siguientes. Todos ellos están marcados como no verificados (`verified: false`).

| Conjunto de evaluacion | Idioma | Accuracy | Macro F1 |
|---|---|---|---|
| Comunicados de empresa (acuerdo de dos modelos), 7 idiomas | multilingüe | 0,9659 | 0,8610 |
| Comunicados de empresa (acuerdo de dos modelos) | de | 0,9777 | 0,7885 |
| Comunicados de empresa (acuerdo de dos modelos) | en | 0,9755 | 0,8655 |
| Comunicados de empresa (acuerdo de dos modelos) | es | 0,9660 | 0,9474 |
| Comunicados de empresa (acuerdo de dos modelos) | fr | 0,9620 | 0,8427 |
| Comunicados de empresa (acuerdo de dos modelos) | it | 0,9632 | 0,8767 |
| Comunicados de empresa (acuerdo de dos modelos) | nl | 0,9707 | 0,8185 |
| Comunicados de empresa (acuerdo de dos modelos) | pt | 0,9296 | 0,6634 |
| ESG-EN (frases de informes de sostenibilidad etiquetadas por personas) | en | 0,6800 | 0,6783 |
| ESG Spanish Events (titulares financieros etiquetados por una persona) | es | 0,7031 | 0,7037 |

Se observa una caída notable de rendimiento al pasar de conjuntos de evaluación derivados del mismo origen que los datos de entrenamiento (accuracy superior al 96 %) a conjuntos gold etiquetados por personas (accuracy en torno al 68-70 %). El portugués presenta el Macro F1 más bajo del primer grupo (0,6634).

## Requisitos de hardware

- Con 307 millones de parámetros, el modelo en precisión completa (fp32) ocupa aproximadamente 1,2 GB; en fp16, unos 615 MB.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.).
- Para lotes grandes o alto throughput, se recomienda una GPU de datacenter como A100 o H100, aunque no es imprescindible.
- Despliegue posible con vLLM, Text Embeddings Inference (TEI), ONNX Runtime (gracias al formato ONNX incluido), o directamente con transformers.
- No se han publicado datos de latencia ni throughput en la información disponible.
- Al ser un encoder de clasificación, la inferencia es mucho más ligera que la de un modelo generativo del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| multilingual-esg-classification-base | 307,5 M | no disponible | 8 (7 con datos reales) | Apache-2.0 | Clasificación ESG especializada |
| multilingual-esg-classification-small | no disponible | no disponible | no disponible | Apache-2.0 (presumible) | Versión reducida del mismo modelo |
| jhu-clsp/mmBERT-base | no disponible | no disponible | multilingüe | no disponible | Modelo base generalista, sin especialización ESG |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento se generaron por acuerdo entre dos modelos open-weight, no por anotación humana, lo que puede propagar sesgos y errores sistemáticos de esos modelos.
- La caída de rendimiento en conjuntos gold etiquetados por personas (accuracy en torno al 68-70 % frente a más del 96 % en datos del mismo origen) sugiere un posible sobreajuste al dominio y a la distribución de las etiquetas sintéticas.
- El japonés solo cuenta con datos sintéticos de entrenamiento y carece de conjunto de test, por lo que su rendimiento real es desconocido.
- El portugués muestra el Macro F1 más bajo del grupo principal (0,6634), lo que indica menor fiabilidad en ese idioma.
- El modelo clasifica frases individuales, no documentos completos; no captura contexto más allá de una oración.
- No es un modelo generativo ni de razonamiento: no debe usarse para tareas de generación, resumen o respuesta a preguntas.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones, el autor incluye un descargo de responsabilidad (disclaimer) que conviene revisar antes de integrarlo en producción.
- No se especifica la longitud máxima de contexto, lo que puede afectar a frases muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/permissive-models/multilingual-esg-classification-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Versión reducida: https://huggingface.co/permissive-models/multilingual-esg-classification-small
- Dataset ESG-EN: https://huggingface.co/datasets/nowzero/ESG-EN
- Dataset ESG Spanish Events: https://huggingface.co/datasets/DReggio/esg-spanish-events
