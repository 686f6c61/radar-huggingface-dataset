# vladlinv/ru-pii-ner-gliner2.5

## Resumen

ru-pii-ner-gliner2.5 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales (PII) en documentos en ruso. Lo desarrolla el usuario de Hugging Face vladlinv y se distribuye también bajo la organización metrika-labs. Se trata de un ajuste fino completo del modelo base fastino/gliner2.5-multi-v1, un extractor de arquitectura GLiNER2.5 orientado a token-classification, con 287.355.159 parámetros y licencia Apache 2.0.

El problema que resuelve es concreto: la mayor parte de los datos personales que aparecen en documentos reales no son nombres o teléfonos evidentes, sino identificadores (pasaporte, SNILS, INN, datos bancarios, números médicos, judiciales, notariales, laborales, académicos, de propiedad, de transporte, de billetes o pedidos, cuentas, pases, códigos internos). El modelo está entrenado para localizarlos por contexto, no por expresiones regulares, y para distinguir datos de una persona de datos de una organización. La delimitación de fronteras sigue el espíritu de la ley rusa 152-FZ sobre datos personales.

Es relevante ahora porque permite anonimizar y clasificar documentación en ruso en pipelines de cumplimiento normativo con un único modelo de 287 M de parámetros que procesa hasta 4096 tokens por pasada y acepta etiquetas definidas en tiempo de inferencia, sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (extractor de entidades basado en transformer, predicción directa de spans y emparejamiento con etiquetas) |
| Parametros totales | 287.355.159 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens por pasada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru); el dataset de entrenamiento incluye ~6 % de ejemplos en inglés, bielorruso, uzbeko, kazajo, kirguís, tayiko, armenio, georgiano y azerí |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de fastino/gliner2.5-multi-v1. GLiNER2.5 no recorre todas las posibles ventanas de texto: predice directamente dónde empieza y termina una entidad y después empareja el fragmento encontrado con cada etiqueta. Esto implica que la longitud de la entidad no está limitada artificialmente (direcciones largas, datos bancarios y identificadores compuestos no se truncan) y que el coste no se degrada en documentos extensos. En una sola pasada acepta hasta 4096 tokens, de modo que la mayoría de documentos se procesan enteros sin fragmentación.

El conjunto de etiquetas no está fijado en los pesos: se pasa como entrada junto con el texto, de manera que puede renombrarse o ampliarse sin reentrenar. El entrenamiento se realizó sobre un dataset de 4097 ejemplos completamente generado en varias fases: definición jurídica del alcance de los datos personales y reglas de anotación, generación y aumento de documentos, y revisión manual de parte de los ejemplos. Los datos cubren documentos personales, documentación laboral e interna de organizaciones, materiales corporativos y administrativos, documentos legales y normativos, contratación, documentación comercial, financiera, contable y bancaria, documentos estatales y registrales, materiales médicos, sociales y educativos, documentación técnica y de producción, documentos de propiedad y transporte, correspondencia profesional y de usuarios, registros, directorios, formularios y tablas, además de variantes con OCR deficiente, HTML y Markdown. La anotación es conservadora: ante la duda de a quién pertenece un dato, se marca como dato personal, pero se respeta la distinción entre datos de personas y datos de organizaciones o valores de referencia.

## Capacidades

- Detección de entidades de tipo PERSON, LOCATION, DATE, PHONE y EMAIL en textos en ruso.
- Detección de una clase genérica PII que agrupa identificadores contextuales: pasaporte y documentos migratorios, SNILS, INN y otros números estatales, datos bancarios, números médicos, judiciales, notariales, laborales y académicos, datos de propiedad y transporte, números de billetes y pedidos, cuentas, pases y códigos internos de sistemas.
- Delimitación precisa de fronteras de entidad (start/end) mediante `include_spans=True`.
- Etiquetas definidas en tiempo de inferencia: se pueden renombrar o añadir tipos nuevos sin reentrenar, aunque el rendimiento declarado solo está garantizado para las etiquetas documentadas.
- Robustez ante texto con OCR deficiente y ante formatos HTML y Markdown.
- Procesamiento de documentos completos de hasta 4096 tokens en una sola pasada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Anonimización previa a entrenamiento de modelos: el modelo marca y permite enmascarar nombres, teléfonos, correos e identificadores en corpus rusos antes de usarlos para ajuste fino, reduciendo el riesgo de memorización de datos personales.
- Cumplimiento de la 152-FZ en flujos documentales: clasificación automática de expedientes (contratos, expedientes laborales, historiales médicos) para localizar campos sujetos a protección y generar registros de tratamiento.
- Redacción de documentos legales y judiciales: detección de identificadores de partes, números de expediente y datos notariales en resoluciones y escritos antes de su publicación o cesión a terceros.
- Procesamiento de documentación de recursos humanos: extracción de datos de candidatos y empleados (pasaporte, SNILS, INN, teléfono, correo) en currículos y expedientes para su carga en sistemas de gestión con control de acceso.
- Depuración de logs y correspondencia: filtrado de PII en correos electrónicos y registros de aplicaciones en ruso antes de enviarlos a sistemas de observabilidad o de soporte externo.
- Digitalización de archivos con OCR deficiente: el modelo está entrenado con variantes de OCR de baja calidad, por lo que puede aplicarse directamente sobre la salida de motores OCR en procesos de escaneo masivo.
- Enmascaramiento en atención al cliente: anonimización de transcripciones y tickets en ruso antes de almacenarlos o analizarlos con modelos de lenguaje de terceros.

## Benchmarks y rendimiento

Evaluación sobre una muestra de validación de 405 documentos y 4134 entidades, con métricas estrictas (el span solo cuenta si coincide exactamente con la referencia). Coverage es una métrica más laxa: proporción de entidades de referencia completamente cubiertas por predicciones de la misma clase.

| Clase | Entidades | Precision | Recall | F1 | Coverage |
|---|---:|---:|---:|---:|---:|
| PERSON | 789 | 93,28 % | 91,51 % | 92,39 % | 92,52 % |
| LOCATION | 249 | 88,94 % | 74,30 % | 80,96 % | 78,31 % |
| DATE | 562 | 89,64 % | 75,44 % | 81,93 % | 78,11 % |
| PHONE | 136 | 95,04 % | 84,56 % | 89,49 % | 86,03 % |
| EMAIL | 62 | 100,00 % | 87,10 % | 93,10 % | 87,10 % |
| PII | 2336 | 89,91 % | 80,86 % | 85,15 % | 83,05 % |
| **Total** | 4134 | 90,83 % | 81,98 % | 86,18 % | 84,06 % |

Sensibilidad al umbral de decisión (por defecto 0,5):

| Umbral | Precision | Recall | F1 | TP | FP | FN |
|---:|---:|---:|---:|---:|---:|---:|
| 0,02 | 0,834 | 0,838 | 0,836 | 3464 | 689 | 670 |
| 0,10 | 0,868 | 0,834 | 0,851 | 3447 | 522 | 687 |
| 0,30 | 0,897 | 0,828 | 0,861 | 3422 | 392 | 712 |
| **0,50** | **0,908** | **0,820** | **0,862** | **3389** | **342** | **745** |
| 0,70 | 0,917 | 0,810 | 0,860 | 3349 | 302 | 785 |
| 0,90 | 0,929 | 0,795 | 0,857 | 3286 | 252 | 848 |
| 0,99 | 0,947 | 0,707 | 0,809 | 2922 | 164 | 1212 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 287 M de parámetros en fp16 el peso ocupa aproximadamente 0,57 GB; en fp32, unos 1,15 GB. El repositorio ocupa 1,2 GB, coherente con pesos en fp32 o fp16 más metadatos del extractor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; una RTX 4090, A100 o H100 ofrece margen amplio para procesar lotes de documentos de hasta 4096 tokens.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090). También es viable en CPU para volúmenes moderados.
- Opciones de despliegue: la librería oficial es `gliner2` (`AutoExtractor.from_pretrained`), con soporte de `.to("cuda")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El diseño de predicción directa de spans, sin recorrer todas las ventanas posibles, reduce el coste en documentos largos en comparación con esquemas de clasificación por fragmentos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| vladlinv/ru-pii-ner-gliner2.5 | 287 M | 4096 tokens | Ruso (con ~6 % multilingüe en entrenamiento) | Apache 2.0 | Etiquetas definidas en inferencia; F1 total 86,18 % en su validación |
| metrika-labs/ru-pii-ner-gliner2.5 | no disponible | no disponible | Ruso | no disponible | Variante del mismo autor/organización citada en la model card; no se detallan diferencias |
| fastino/gliner2.5-multi-v1 | no disponible | no disponible | Multilingüe | no disponible | Modelo base sin ajuste específico de PII en ruso |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento declarado (F1 total 86,18 %) corresponde únicamente a las etiquetas documentadas; con etiquetas arbitrarias definidas por el usuario no hay garantía de calidad.
- Recall moderado en LOCATION (74,30 %) y DATE (75,44 %): pueden perderse ubicaciones y fechas, lo que es crítico en flujos de anonimización donde un falso negativo implica una fuga de datos.
- El umbral por defecto de 0,5 prioriza precisión (0,908) sobre recall (0,820); para anonimización conviene bajarlo, asumiendo más falsos positivos.
- El dataset es completamente generado (4097 ejemplos), con solo una parte revisada manualmente; puede no representar la distribución real de documentos en producción.
- El modelo está orientado al ruso; el ~6 % de ejemplos en otras lenguas no constituye una garantía de calidad multilingüe.
- Riesgo de alucinación de spans: como cualquier extractor, puede marcar fragmentos que no son datos personales o delimitar mal entidades compuestas.
- Posibles sesgos derivados de la definición jurídica rusa de dato personal (152-FZ), que puede no coincidir con el RGPD u otras normativas; la distinción entre datos de persona y de organización sigue ese criterio.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base fastino/gliner2.5-multi-v1, cuya licencia no se detalla en la información disponible.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia distintos de `gliner2`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vladlinv/ru-pii-ner-gliner2.5
- Variante de metrika-labs: https://huggingface.co/metrika-labs/ru-pii-ner-gliner2.5
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Repositorio del proyecto ru-pii (banner y recursos): https://github.com/metrika-labs/ru-pii
- Librería de inferencia: `pip install gliner2` (no se proporciona URL del repositorio en la información disponible)
