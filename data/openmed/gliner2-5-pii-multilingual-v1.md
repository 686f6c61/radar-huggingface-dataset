# OpenMed/GLiNER2.5-PII-Multilingual-v1

## Resumen

OpenMed GLiNER2.5-PII-Multilingual-v1 es un modelo extractor de entidades entrenado especificamente para la desidentificacion de informacion personal (PII) en texto clinico. Lo desarrolla OpenMed, un proyecto que publica mas de 2.300 modelos abiertos orientados a texto clinico y biomedico ejecutables en hardware propio. El modelo resuelve un problema concreto: localizar identificadores personales (nombres, numeros de historia clinica, fechas, edades, direcciones, telefonos, correos) en notas clinicas y devolverlos como spans de caracteres exactos con una puntuacion, listos para enmascarar.

Tecnicamente es un fine-tuning de fastino/gliner2.5-multi-v1, un extractor de arquitectura GLiNER2 con 287.355.159 parametros (unos 287,4 M). No es un modelo generativo: la tarea es token-classification con un unico label generico, `personally identifying information`, que actua como prompt. La salida es una lista de entidades con `text`, `start`, `end`, `label` y `score`, donde `text[start:end]` es el span exacto.

Su relevancia actual reside en que cubre espanol clinico con un rendimiento declarado muy alto en MEDDOCAN (F2 de caracteres 98,57) y ademas generaliza a otros seis idiomas (ingles, frances, aleman, italiano, neerlandes y sueco) sobre documentos financieros sinteticos. Con licencia Apache-2.0 y capacidad de ejecucion en CPU, es una pieza practica para pipelines de anonimizacion en entornos sanitarios con requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (extractor de entidades zero-shot sobre encoder transformer; fine-tuning de fastino/gliner2.5-multi-v1) |
| Parametros totales | 287.355.159 (287,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor nominal; en evaluacion se usaron ventanas de como maximo 438 bytes UTF-8 (aprox. 480 caracteres con `max_length=120`) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | es (texto clinico); en, fr, de, it, nl, sv (probado en texto financiero sintetico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de fastino/gliner2.5-multi-v1, un extractor de entidades de la familia GLiNER2. A diferencia de los modelos generativos, GLiNER formula la extraccion como una tarea de emparejamiento entre etiquetas (prompts) y spans del texto, lo que permite definir las entidades en tiempo de inferencia mediante el parametro `labels`. En este caso el entrenamiento fija un unico label generico, `personally identifying information`, de modo que el modelo no clasifica el tipo de identificador sino que senala que fragmentos deben enmascararse.

El fine-tuning se realizo por OpenMed sobre un conjunto de datos que combina bigbio/meddocan (informes clinicos espanoles), gretelai/synthetic_pii_finance_multilingual (documentos financieros sinteticos multilingues) y elenanereiss/german-ler (nombres de persona en aleman). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La decodificacion recomendada usa `threshold=0.1` para proponer spans y `confidence_threshold=0.15` para conservarlos, un umbral elegido sobre los datos de ajuste para favorecer el recall.

## Capacidades

- Extraccion de PII como spans de caracteres exactos con puntuacion de confianza, lista para enmascarar directamente (`text[start:end]`).
- Deteccion de nombres de persona, numeros de historia clinica y de colegiado, fechas, edades, direcciones, telefonos y correos electronicos.
- Uso de un label generico entrenado (`personally identifying information`); no desglosa la categoria del identificador.
- Capacidad multilingue: espanol clinico como idioma principal y cobertura probada en en, fr, de, it, nl y sv sobre texto financiero sintetico.
- Extraccion zero-shot por prompt de etiqueta, propia de la familia GLiNER2.
- Inferencia en CPU, sin necesidad de GPU.
- Integracion con el SDK de OpenMed (`pip install openmed[gliner2]`) mediante `analyze_text`, con parametros de umbral y agrupacion en fragmentos.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni soporte de tool calling.

## Casos de uso

- Desidentificacion de informes clinicos en espanol: procesar notas de alta, historias y evolutivos para sustituir nombres, NHC y fechas por marcadores antes de almacenar o compartir los datos, aprovechando el F2 de 98,57 en MEDDOCAN.
- Pipeline de cumplimiento RGPD en entornos sanitarios: ejecutar el modelo localmente sobre lotes de documentos para anonimizar antes de enviar datos a sistemas de analitica o a terceros, sin que la PII salga del perimetro.
- Preprocesamiento para investigacion clinica: enmascarar identificadores en corpus de texto antes de entrenar modelos o construir datasets compartibles, reduciendo el riesgo de reidentificacion.
- Anonimizacion de documentacion financiera multilingue: usar la cobertura en siete idiomas para enmascarar PII en expedientes y formularios sinteticos o reales de varias lenguas.
- Generacion de datos sinteticos y pruebas: integrar el extractor en un pipeline que valide que los documentos sinteticos no contienen identificadores reales residuales.
- Enmascarado previo a la inferencia de LLM: colocar el modelo delante de un modelo generativo para eliminar PII del prompt y restaurarla despues, cumpliendo requisitos de privacidad en asistentes clinicos.
- Auditoria de ficheros existentes: rastrear repositorios de documentos para detectar PII no enmascarada y priorizar su tratamiento, dado que el modelo corre en CPU y se puede desplegar a escala.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Dataset | Metrica | Valor |
|---|---|---|
| MEDDOCAN (91 informes clinicos espanoles held-out) | F2 de caracteres (umbral 0,15) | 98,57 |
| MEDDOCAN (91 informes clinicos espanoles held-out) | F1 de span exacto (umbral 0,15) | 97,60 |
| MEDDOCAN (91 informes clinicos espanoles held-out) | Recall de identificadores criticos totalmente enmascarados (umbral 0,15) | 98,94 |
| Gretel synthetic PII finance multilingual (588 documentos held-out, 7 idiomas) | F2 de caracteres, macro sobre 7 idiomas (umbral 0,15) | 76,95 |
| German LER (107 nombres de persona, split train) | Recall de nombres totalmente enmascarados (umbral 0,15) | 61,68 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 287,4 M de parametros, en precision FP16 requiere aproximadamente 0,6 GB de pesos; con overhead de activaciones y tokenizador, el consumo se mantiene por debajo de 1-2 GB. En FP32, alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en GPU de datacenter (A100, H100) aunque no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM.
- Ejecucion en CPU: si, es uno de los modos soportados y recomendados por el autor.
- Opciones de despliegue: SDK de OpenMed (`openmed[gliner2]`) como via principal; al ser un modelo de token-classification en safetensors, es desplegable con frameworks de inferencia estandar de Hugging Face (transformers, TGI) segun el soporte de la arquitectura GLiNER2.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed GLiNER2.5-PII-Multilingual-v1 | 287,4 M | ventanas de aprox. 480 caracteres en evaluacion | Extraccion de PII zero-shot (GLiNER2), multilingue | Apache-2.0 | Hugging Face |
| fastino/gliner2.5-multi-v1 (modelo base) | no disponible | no disponible | Extraccion de entidades generica GLiNER2 | no disponible | Hugging Face |
| Modelos NER clinicos especializados (p. ej. RoBERTa-BNE sobre MEDDOCAN) | variable | 512 tokens tipicos | Token-classification supervisada, monolingue | variable | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks de los modelos alternativos para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El modelo devuelve un unico label generico; no distingue el tipo de identificador (nombre, fecha, telefono), lo que limita tareas que requieran categorizacion.
- El rendimiento cae fuera del espanol clinico: el F2 macro multilingue es 76,95 y el recall de nombres en aleman solo 61,68, por lo que en esos idiomas quedan identificadores sin enmascarar.
- El umbral bajo (0,15) prioriza el recall sobre la precision; subirlo reduce falsos positivos pero deja mas PII expuesta. La eleccion del umbral debe validarse en el dominio de produccion.
- Riesgo de alucinacion de spans: al ser un extractor, puede proponer fragmentos que no son PII o fallar identificadores poco frecuentes (nombres raros, formatos locales).
- Los benchmarks estan declarados por el autor y no verificados de forma independiente.
- La evaluacion de los idiomas no espanoles se realizo sobre texto financiero sintetico, no clinico real, por lo que la generalizacion a clinico en esos idiomas no esta demostrada.
- La licencia Apache-2.0 permite uso comercial, pero el tratamiento de datos personales exige cumplimiento normativo (RGPD, HIPAA) independientemente de la licencia del modelo.
- No sustituye una revision humana en flujos regulados: conviene combinarlo con verificacion y auditoria de los documentos anonimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/GLiNER2.5-PII-Multilingual-v1
- Organizacion OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete en PyPI: https://pypi.org/project/openmed/
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Dataset MEDDOCAN: https://huggingface.co/datasets/bigbio/meddocan
- Dataset Gretel synthetic PII finance multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset German LER: https://huggingface.co/datasets/elenanereiss/german-ler
- Paper GLiNER2 (referencia arXiv 2508.01630): https://arxiv.org/abs/2508.01630
- Paper de referencia (arXiv 2507.18546): https://arxiv.org/abs/2507.18546
- OpenMed en X: https://x.com/OpenMed_AI
