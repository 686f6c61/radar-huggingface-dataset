# OpenMed/mmBERT-PII-Multilingual-Base-v1

## Resumen

mmBERT-PII-Multilingual-Base-v1 es un modelo de clasificación de tokens (token classification) desarrollado por OpenMed para la detección y enmascarado de información personal identificable (PII) en textos clínicos. El modelo se construye sobre el checkpoint base jhu-clsp/mmBERT-base y se ajusta para la tarea de de-identificación, devolviendo cada identificador como un span de caracteres exacto con una puntuación de confianza, listo para ser enmascarado.

El modelo cubre principalmente texto clínico en español y se ha evaluado también en inglés, francés, alemán, italiano, neerlandés y sueco sobre documentos financieros sintéticos. Con 307,5 millones de parámetros, se ejecuta en CPU y en GPUs de consumo, lo que lo hace adecuado para entornos sanitarios donde los datos no pueden salir de la infraestructura local.

Su relevancia actual radica en la combinación de licencia Apache-2.0, un tamaño contenido y un rendimiento alto en el corpus clínico español MEDDOCAN (F2 de carácter de 98,12), lo que lo convierte en una pieza práctica para pipelines de anonimización previos a la compartición de datos clínicos o a su uso en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, en, fr, de, it, nl, sv |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT, y se ajusta como clasificador de tokens con tres etiquetas: `O`, `B-PII` e `I-PII`. La salida es un conjunto de spans `(start, end, score)` que delimitan cada identificador en el texto original mediante el mapeo de offsets del tokenizador. El umbral por defecto de decisión es 0,35.

El ajuste se ha realizado con datos de tres fuentes: el corpus clínico español MEDDOCAN (bigbio/meddocan), el conjunto sintético multilingüe de PII financiera de Gretel (gretelai/synthetic_pii_finance_multilingual) y el corpus alemán de reconocimiento de entidades de persona (elenanereiss/german-ler). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Detección y enmascarado de PII en texto clínico: nombres, números de historia clínica, números de colegiado, fechas, edades, direcciones, teléfonos y correos electrónicos.
- Salida como spans de caracteres exactos con puntuación, apta para sustitución directa por marcadores como `[PII]`.
- Clasificación de tokens con una etiqueta genérica de PII, sin distinción fina entre tipos de identificador.
- Cobertura multilingüe: español en texto clínico; inglés, francés, alemán, italiano, neerlandés y sueco evaluados sobre texto financiero sintético.
- Ejecución en CPU y en GPU de consumo, sin dependencias de librerías adicionales más allá de transformers y torch.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de clasificación, no generativo.

## Casos de uso

- Anonimización previa a la compartición de informes clínicos: el modelo detecta nombres, números de colegiado y correos en notas de alta o informes de servicio, permitiendo sustituirlos por marcadores antes de enviar el documento a un repositorio de investigación o a un tercero.
- Construcción de datasets clínicos para investigación: se integra en un pipeline de preprocesado que enmascara identificadores en lotes de historias clínicas, reduciendo el riesgo de reidentificación en corpus derivados.
- Cumplimiento de normativa de protección de datos en entornos sanitarios: al ejecutarse localmente en CPU, permite procesar textos sin enviarlos a servicios externos, lo que facilita el cumplimiento de requisitos de residencia de datos.
- Preprocesado para entrenamiento de modelos clínicos: se aplica como paso previo a la anotación o al ajuste de modelos de lenguaje, eliminando PII de los textos de entrenamiento.
- Desidentificación en pipelines de integración con FHIR/HL7: el SDK de OpenMed incluye herramientas para FHIR y HL7, y este modelo puede actuar como componente de detección dentro de esos flujos.
- Filtrado de documentos financieros multilingües: aunque su evaluación principal es clínica en español, el modelo se ha probado sobre documentos financieros sintéticos en siete idiomas, lo que permite usarlo como primera capa de detección en textos administrativos o financieros.
- Auditoría de textos ya publicados: permite revisar corpus existentes en busca de identificadores residuales antes de su difusión.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Dataset | Metrica | Valor |
|---|---|---|
| MEDDOCAN (91 informes clínicos españoles held-out) | F2 de caracter (umbral 0,35) | 98,12 |
| MEDDOCAN (91 informes clínicos españoles held-out) | F1 de span exacto (umbral 0,35) | 95,97 |
| MEDDOCAN (91 informes clínicos españoles held-out) | Identificadores críticos totalmente enmascarados (umbral 0,35) | 97,89 |
| Gretel synthetic PII finance multilingual (588 documentos held-out, 7 idiomas) | F2 de caracter, macro sobre 7 idiomas (umbral 0,35) | 74,04 |
| German LER (107 nombres de persona, split train) | Nombres totalmente enmascarados (umbral 0,35) | 36,45 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB para los pesos, más memoria para activaciones y el tokenizador; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- En fp16 o bf16, el modelo ocupa alrededor de 0,6 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, una RTX 4090, A100 o H100 aceleran el procesamiento, pero no son necesarias.
- Cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con `AutoModelForTokenClassification` (probado con transformers 5.23.0), y el SDK de OpenMed (`pip install openmed`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/mmBERT-PII-Multilingual-Base-v1 | 307,5 M | no disponible | Clasificación de tokens PII, multilingüe | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible | no disponible | Encoder base multilingüe | no disponible | Hugging Face |
| Modelos clínicos de de-identificación de OpenMed (familia) | variable | no disponible | NER clínico y de-identificación | Apache-2.0 | Hugging Face (2.300+ modelos) |

La información proporcionada no incluye resultados de benchmarks de los modelos comparables, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El rendimiento en alemán es bajo: solo el 36,45 % de los nombres de persona del corpus German LER quedaron totalmente enmascarados, lo que desaconseja su uso como única capa de protección en ese idioma.
- El F2 macro sobre documentos financieros multilingües es de 74,04, notablemente inferior al rendimiento en español clínico, lo que indica una cobertura desigual entre idiomas y dominios.
- La evaluación principal se realiza sobre 91 informes clínicos españoles held-out; el tamaño reducido de la muestra limita la generalización de los resultados.
- El modelo usa una única etiqueta genérica de PII, sin distinguir tipos de identificador, lo que puede complicar políticas de enmascaramiento diferenciadas.
- Riesgo de falsos negativos en identificadores poco frecuentes o con formatos atípicos; en entornos regulados conviene combinarlo con reglas y revisión humana.
- No se documentan sesgos específicos ni análisis de equidad en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no debe considerarse una garantía de cumplimiento normativo por sí solo.
- El umbral por defecto de 0,35 prioriza la cobertura sobre la precisión; ajustarlo según el caso de uso puede alterar el equilibrio entre falsos positivos y negativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/mmBERT-PII-Multilingual-Base-v1
- Organización OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK de OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- SDK de OpenMed en PyPI: https://pypi.org/project/openmed/
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset MEDDOCAN: https://huggingface.co/datasets/bigbio/meddocan
- Dataset Gretel synthetic PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset German LER: https://huggingface.co/datasets/elenanereiss/german-ler
- Paper de referencia (arxiv:2508.01630): https://arxiv.org/abs/2508.01630
- Paper de referencia (arxiv:2509.06888): https://arxiv.org/abs/2509.06888
- OpenMed en X: https://x.com/OpenMed_AI
