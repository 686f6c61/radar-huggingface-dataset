# stanfordnlp/stanza-it

## Resumen

Stanza-it es el paquete de modelos de análisis lingüístico para italiano del proyecto Stanza, desarrollado por el Stanford NLP Group. No se trata de un modelo generativo ni de un LLM, sino de una colección de modelos especializados (tokenización, lematización, etiquetado POS, análisis de dependencias y reconocimiento de entidades nombradas) que conforman un pipeline completo de procesamiento del lenguaje natural para el italiano.

El problema que resuelve es el análisis gramatical y morfosintáctico de texto en italiano: dado un texto en bruto, Stanza produce tokenización, lemas, categorías gramaticales, dependencias sintácticas y entidades nombradas. Es relevante para tareas de NLP clásico (NER, parsing, extracción de información) donde no se busca generación de texto sino anotación lingüística precisa y reproducible.

El repositorio ocupa 47 GB e incluye los pesos de todos los componentes del pipeline para italiano. La librería Stanza, escrita en Python sobre PyTorch, es la interfaz de uso; los modelos se cargan automáticamente mediante el identificador de idioma. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales específicas por tarea (BiLSTM y transformers según componente); pipeline Stanza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos por frases) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión completa) |
| Idiomas soportados | italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoints .pt gestionados por la librería Stanza) |

## Arquitectura y entrenamiento

Stanza es un pipeline modular en el que cada tarea lingüística se resuelve con un modelo neuronal independiente: tokenización y segmentación de frases, etiquetado de categorías gramaticales (POS), lematización, análisis de dependencias y reconocimiento de entidades nombradas. Los componentes combinan arquitecturas BiLSTM con embeddings contextuales basados en transformers, siguiendo el diseño descrito en el paper de Qi et al. (2020) sobre Stanza. La información proporcionada no detalla el número de tokens de entrenamiento ni la composición exacta del corpus para italiano.

El paquete se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la model card indica que fue actualizado por última vez el 6 de diciembre de 2026. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones de decodificación específicas.

## Capacidades

- Tokenización y segmentación de frases en italiano.
- Etiquetado de categorías gramaticales (POS tagging) con etiquetas del esquema Universal Dependencies.
- Lematización de formas verbales y nominales.
- Análisis de dependencias sintácticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER) mediante la tarea `token-classification`.
- Procesamiento por lotes de documentos completos a través de la API de Stanza.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni modo de pensamiento.

## Casos de uso

- Extracción de entidades en corpus italianos: usar el componente NER para identificar personas, organizaciones y lugares en noticias o documentos legales, aprovechando el etiquetado Universal Dependencies para desambiguar.
- Anotación lingüística para investigación: generar árboles de dependencias y lemas sobre corpus académicos en italiano para estudios de sintaxis o lexicografía computacional.
- Preprocesado para pipelines de NLP: tokenizar y lematizar texto italiano antes de alimentar modelos de recuperación de información o clasificadores, garantizando consistencia morfológica.
- Construcción de bases de datos léxicas: extraer pares lema-categoría gramatical de grandes volúmenes de texto para diccionarios o tesauros.
- Análisis de opiniones con dependencias: combinar el parsing sintáctico con reglas heurísticas para extraer relaciones sujeto-verbo-objeto en reseñas de productos en italiano.
- Enriquecimiento de motores de búsqueda: indexar documentos italianos con anotaciones POS y NER para mejorar la relevancia y los filtros facetados.
- Validación de traducciones: comparar estructuras de dependencias entre original y traducción al italiano para detectar errores sintácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el pipeline completo en precisión completa requiere varios GB de memoria, aunque cada componente se carga por separado y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para ejecución por lotes; A100 o H100 no son necesarias pero aceleran el procesamiento masivo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también funciona en CPU para volúmenes moderados.
- Opciones de despliegue: librería Stanza (Python/PyTorch); no está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del número de componentes activados.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-it | Pipeline NLP (POS, deps, NER) | Italiano | Apache 2.0 | No aplica | Hugging Face, librería Stanza |
| spaCy it_core_news_lg | Pipeline NLP (POS, deps, NER) | Italiano | MIT | No aplica | spaCy, pip |
| TINT (Italian NLP) | Modelos BERT para italiano | Italiano | MIT / variada | 512 tokens | Hugging Face |
| UDPipe Italian | Pipeline NLP (tokenización, POS, deps) | Italiano | CC BY-NC-SA (modelos) | No aplica | LINDAT, API |

Stanza-it destaca frente a spaCy por su integración con Universal Dependencies y su cobertura de tareas; frente a UDPipe, por su licencia Apache 2.0 permisiva para uso comercial. TINT es una familia de modelos transformer preentrenados, no un pipeline de anotación, por lo que la comparación es solo parcial.

## Limitaciones y advertencias

- Modelo especializado en análisis lingüístico: no genera texto ni responde preguntas; no debe evaluarse como un LLM.
- Entrenado exclusivamente para italiano; el rendimiento en otros idiomas o en code-switching no está garantizado.
- Riesgo de errores en textos muy informales, con ortografía no estándar o dominios muy alejados del corpus de entrenamiento (por ejemplo, jerga o redes sociales).
- El repositorio de 47 GB incluye todos los componentes; el despliegue requiere gestionar la carga selectiva para no consumir recursos innecesarios.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los corpus subyacentes si se redistribuyen los pesos.
- No se documentan sesgos específicos en la información disponible; como todo modelo entrenado con corpus, puede reflejar sesgos presentes en los datos.
- Las fechas de creación (2022) y actualización (2026) sugieren posible mantenimiento continuo, pero no se detalla el historial de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-it
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos: https://github.com/stanfordnlp/huggingface-models
