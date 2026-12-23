# stanfordnlp/stanza-ckb

## Resumen

Stanza-ckb es el paquete de modelos lingüísticos de la suite Stanza de Stanford NLP para el idioma sorani (kurdo central, código ISO `ckb`). Stanza es un conjunto de herramientas de código abierto para el análisis lingüístico de texto, que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas. Este repositorio concreto está etiquetado en Hugging Face con el pipeline `token-classification` y la librería `stanza`, y corresponde a la versión 1.16.0 del proyecto.

El modelo resuelve el procesamiento lingüístico automático del sorani, un idioma con recursos escasos en comparación con lenguas mayoritarias. Al integrarse en la suite Stanza, permite ejecutar pipelines completos de anotación (segmentación de oraciones y palabras, análisis morfológico, lematización, etiquetado POS, dependencias sintácticas y NER) sobre texto en kurdo central.

Su relevancia radica en que ofrece una alternativa mantenida y con licencia permisiva (Apache 2.0) para un idioma poco cubierto por los grandes modelos multilingües, con un tamaño de repositorio de 0,9 GB que incluye los distintos componentes del pipeline. La ficha se basa únicamente en la información disponible en el repositorio de Hugging Face; los detalles de arquitectura interna y datos de entrenamiento no están publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos neuronales de la suite Stanza; la model card no detalla la arquitectura concreta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sorani (kurdo central, `ckb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de la librería `stanza`, tamano 0,9 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los modelos neuronales que componen el paquete. Stanza, como suite, emplea modelos neuronales para las distintas tareas del pipeline lingüístico (tokenización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades), pero la información disponible no especifica el tipo de red, el número de parámetros ni la configuración de capas para este idioma concreto.

Tampoco se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, y la versión corresponde a la etiqueta v1.16.0. No se describe ninguna innovación técnica destacable en la model card.

## Capacidades

- Análisis lingüístico del sorani (kurdo central) dentro del pipeline de Stanza.
- Tokenización y segmentación de oraciones y palabras.
- Etiquetado de clases de tokens (`token-classification`), que en Stanza incluye etiquetado morfosintáctico (POS) y reconocimiento de entidades nombradas.
- Análisis sintáctico y morfológico como parte de la suite Stanza (dependencias y lematización, según el pipeline estándar de Stanza).
- Capacidad monolingüe: el modelo está entrenado y etiquetado exclusivamente para `ckb`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento; Stanza es una librería de análisis, no un modelo generativo.

## Casos de uso

- Anotación lingüística de corpus en sorani: procesar textos en kurdo central para obtener tokenización, POS y dependencias sintácticas, útil en proyectos de lingüística computacional y creación de recursos para un idioma de bajos recursos.
- Extracción de entidades nombradas en documentos en sorani: aplicar el pipeline de NER de Stanza sobre noticias o textos administrativos para identificar personas, organizaciones y lugares.
- Búsqueda y recuperación de información en kurdo central: usar el análisis morfosintáctico y la lematización para normalizar términos y mejorar índices de búsqueda en un idioma con variación ortográfica.
- Preprocesamiento para otros modelos: generar anotaciones (POS, dependencias) que sirvan como características de entrada para clasificadores o sistemas posteriores entrenados sobre sorani.
- Análisis de contenido en redes sociales o prensa en kurdo central: segmentar y etiquetar textos para estudios de opinión, seguimiento de temas o análisis de discurso.
- Integración en pipelines de NLP multilingües: incorporar el sorani a una plataforma que ya use Stanza para otros idiomas, reutilizando la misma API y formato de salida (CoNLL-U) sin desarrollar un analizador propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,9 GB, lo que sugiere que el conjunto de modelos cabe en memoria de una GPU de consumo, pero no se detalla el desglose por componente.
- GPU recomendadas: no disponible. Al tratarse de modelos de análisis lingüístico de tamaño moderado, es habitual que funcionen en CPU y en GPU de gama media, pero la model card no lo confirma.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño del repositorio (0,9 GB) es plausible, pero no está documentado.
- Opciones de despliegue: la librería `stanza` (Python) es la vía de uso indicada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-ckb | Sorani (ckb) | Pipeline lingüístico (token-classification y análisis Stanza) | Apache 2.0 | Hugging Face (librería `stanza`) |
| Otros paquetes de idioma de Stanza (p. ej. para kurdo kurmanji) | Otros idiomas | Pipeline lingüístico Stanza | Apache 2.0 | Hugging Face / GitHub de Stanza |
| Modelos multilingües genéricos de NLP | Multilingüe | Tokenización, POS, NER | Variable | Variable |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a alternativas concretas; la comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- Modelo monolingüe: solo cubre sorani (`ckb`); no debe esperarse rendimiento en otros dialectos kurdos ni en otros idiomas.
- No es un modelo generativo: no produce texto, razonamiento, código ni respuestas conversacionales; su uso es de análisis lingüístico.
- Riesgo de errores en dominios no cubiertos: al ser un idioma de bajos recursos, la cobertura del corpus de entrenamiento puede ser limitada, aunque la model card no detalla el dataset.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el etiquetado puede producir anotaciones incorrectas en texto ruidoso o fuera de dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; conviene revisar las condiciones del proyecto Stanza para redistribuciones.
- Caveat de producción: el repositorio se genera automáticamente y se actualiza con cada versión de Stanza; fijar la versión (v1.16.0) para reproducibilidad.
- Tamaño del repositorio (0,9 GB): puede ser pesado para despliegues con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ckb
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
