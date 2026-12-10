# stanfordnlp/stanza-gd

## Resumen

Stanza-gd es el paquete de modelos lingüísticos de Stanza para gaélico escocés (código ISO `gd`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas para el análisis lingüístico de texto crudo que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades, ofreciendo modelos de última generación para multitud de idiomas. Este repositorio concreto contiene los modelos entrenados específicamente para el gaélico escocés en la versión 1.16.0 del proyecto.

El modelo se publica bajo la etiqueta `token-classification` en Hugging Face y se integra en la librería Stanza, que gestiona internamente la carga y ejecución de los distintos componentes del pipeline (segmentación de frases, tokenización, lematización, etiquetado POS, análisis de dependencias y NER). No se trata de un modelo generativo de lenguaje, sino de un conjunto de modelos discriminativos especializados en tareas de etiquetado y análisis estructural.

Su relevancia radica en que el gaélico escocés es un idioma de bajos recursos, y disponer de un pipeline de análisis lingüístico completo y gratuito (licencia Apache 2.0) facilita la investigación, la docencia y el desarrollo de aplicaciones de procesamiento del lenguaje para esta lengua. El repositorio ocupa 2,9 GB, lo que refleja el conjunto de pesos de los distintos componentes del pipeline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos discriminativos tipo BiLSTM/transformer por componente (tokenización, POS, dependencias, NER) dentro del pipeline Stanza; arquitectura exacta no disponible en la información proporcionada |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Gaélico escocés (`gd`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de Stanza (cargados vía librería `stanza`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Stanza es un toolkit de análisis lingüístico que encadena varios modelos neuronales: segmentación de frases, tokenización, lematización, etiquetado de partes de la oración (POS), análisis morfológico, análisis de dependencias y reconocimiento de entidades nombradas. Cada componente se entrena de forma supervisada sobre corpus anotados del idioma correspondiente. La información proporcionada no detalla la arquitectura interna exacta de cada componente para este paquete concreto, ni el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO (poco habituales en tareas de etiquetado estructurado).

La versión del modelo es la 1.16.0, etiquetada como `v1.16.0` en el repositorio. El paquete se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que indica un proceso de publicación reproducible y estandarizado para todos los idiomas soportados por Stanza.

## Capacidades

- Tokenización y segmentación de frases en gaélico escocés.
- Lematización de tokens.
- Etiquetado de partes de la oración (POS tagging) y rasgos morfológicos.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante el pipeline de Stanza.
- Integración con la librería `stanza` y su API de Python.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Análisis lingüístico de corpus en gaélico escocés: investigadores pueden procesar textos históricos o literarios para obtener anotaciones POS, lemas y dependencias sintácticas, aprovechando que Stanza ofrece un pipeline completo y reproducible.
- Construcción de treebanks y recursos anotados: el modelo facilita el preanotado automático de corpus que luego se revisan manualmente, acelerando la creación de recursos para una lengua de bajos recursos.
- Enseñanza y aprendizaje del gaélico: aplicaciones didácticas pueden usar el etiquetado morfosintáctico para mostrar la estructura gramatical de frases a estudiantes.
- Búsqueda y recuperación de información en gaélico: la lematización y el etiquetado permiten normalizar términos y mejorar la indexación en motores de búsqueda especializados en esta lengua.
- Extracción de entidades en documentos: el componente NER permite identificar nombres propios, lugares y organizaciones en textos administrativos o periodísticos en gaélico.
- Investigación en lingüística computacional comparada: al formar parte del ecosistema Stanza, permite comparar fenómenos sintácticos del gaélico con otros idiomas usando la misma interfaz y formato de anotación.
- Digitalización y preservación de patrimonio documental: procesamiento automático de archivos en gaélico para su catalogación y análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 2,9 GB, correspondiente al conjunto de pesos de los componentes del pipeline para gaélico escocés.
- Al no ser un modelo generativo de gran tamaño, la inferencia es ligera en comparación con LLM; los componentes individuales caben holgadamente en GPU de consumo, aunque no se dispone de cifras exactas de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; por el tipo de tareas (BiLSTM/transformer pequeños), una GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, si bien no se confirma.
- Cabe en GPU de consumo: probablemente sí, pero no se dispone de confirmación explícita.
- Opciones de despliegue: librería `stanza` (Python); no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-gd | Gaélico escocés | Pipeline lingüístico completo (tokenización, POS, dependencias, NER) | Apache 2.0 | Hugging Face / Stanza |
| spaCy (modelos para lenguas de bajos recursos) | Variable | Pipeline lingüístico (POS, dependencias, NER) | MIT (librería); modelos con licencias variables | Disponible, cobertura limitada para `gd` |
| UDPipe (modelos Universal Dependencies) | Multilingüe, incluido `gd` | Tokenización, POS, dependencias | Modelos con licencias variables | Disponible vía LINDAT |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para gaélico escocés; su uso con otros idiomas producirá resultados incorrectos.
- Al ser un modelo de etiquetado y no generativo, no puede emplearse para generación de texto, diálogo ni razonamiento libre.
- La calidad depende del dominio y del registro del texto de entrada; los corpus de entrenamiento para lenguas de bajos recursos suelen ser limitados, lo que puede reducir la precisión en dominios especializados.
- Posibles sesgos derivados de la composición del corpus de entrenamiento (no documentada en la información disponible).
- Riesgo de errores en la anotación (falsos positivos en NER, lematizaciones incorrectas), especialmente en texto con ortografía no estándar o variantes dialectales.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento subyacentes, no detalladas.
- No se documentan limitaciones de longitud de contexto ni de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-gd
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
