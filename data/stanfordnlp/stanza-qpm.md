# stanfordnlp/stanza-qpm

## Resumen

Stanza-qpm es el paquete de modelos lingüísticos de Stanza para el pomaco (código ISO 639-3 `qpm`), una lengua eslava meridional hablada por la minoría pomaca en el norte de Grecia, Bulgaria y Turquía. Lo desarrolla el grupo Stanford NLP (Stanford University) y forma parte del conjunto de pipelines de Stanza, una colección de herramientas de análisis lingüístico que cubre tokenización, lematización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades sobre texto en bruto.

El modelo no es un modelo generativo de lenguaje: es un pipeline de token classification basado en redes neuronales (arquitectura BiLSTM con embeddings contextuales, según el diseño habitual de Stanza) entrenado específicamente para el procesado del pomaco. Su relevancia es la cobertura de una lengua de bajos recursos que rara vez aparece en herramientas NLP comerciales, lo que lo hace útil para investigación en lingüística computacional, preservación de lenguas minoritarias y proyectos de documentación lingüística.

El repositorio ocupa 1,5 GB y corresponde a la versión 1.16.0 del pipeline de Stanza. La licencia Apache 2.0 permite uso comercial y modificación sin restricciones significativas. No se dispone de información pública sobre el número de parámetros, la composición exacta del corpus de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal de Stanza (tokenización, lematización, POS, dependencias y NER; basado en BiLSTM con embeddings contextuales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oración, no de ventana larga) |
| Tipos de cuantizacion | no disponible (pesos PyTorch, no se distribuyen versiones cuantizadas) |
| Idiomas soportados | pomaco (código `qpm`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), cargados mediante la librería `stanza` |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline en cascada donde cada componente (tokenizador, lematizador, etiquetador POS, analizador de dependencias y reconocedor de entidades) es una red neuronal independiente. El diseño se basa en BiLSTM con embeddings de palabras y caracteres, y en versiones recientes incorpora embeddings contextuales derivados de modelos tipo transformer. El pipeline se ejecuta secuencialmente sobre texto en bruto y produce anotaciones CoNLL-U.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus pomaco utilizado ni si se aplicaron técnicas de ajuste fino adicionales. La model card indica únicamente que el paquete se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y que corresponde a la versión 1.16.0 de Stanza.

## Capacidades

- Tokenización y segmentación de oraciones en pomaco.
- Lematización de formas verbales y nominales.
- Etiquetado morfosintáctico (POS tagging) con el conjunto universal de etiquetas (UPOS).
- Análisis de dependencias sintácticas (parseo).
- Reconocimiento de entidades nombradas (NER), si el pipeline incluye ese componente para `qpm`.
- Producción de anotaciones en formato CoNLL-U compatibles con el ecosistema Stanza.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No dispone de modo de razonamiento (thinking) ni capacidades multimodales.
- Capacidad multilingüe limitada al pomaco; para otros idiomas existen paquetes Stanza independientes.

## Casos de uso

- Documentación lingüística de campo: anotar corpus orales transcritos de pomaco con POS, lemas y dependencias para su publicación en archivos lingüísticos como ELAR o Pangloss.
- Investigación en lingüística comparada eslava: comparar estructuras sintácticas del pomaco con las de búlgaro, macedonio o serbio utilizando anotaciones CoNLL-U homogéneas.
- Preservación de lengua minoritaria: construir un corpus anotado de referencia que sirva de base para futuros modelos y para materiales didácticos.
- Análisis de corpus periodísticos o literarios en pomaco: extraer entidades nombradas y estructuras sintácticas de textos digitalizados para estudios de frecuencia y estilo.
- Enseñanza asistida de la lengua: generar análisis gramaticales automáticos que apoyen a docentes en la preparación de materiales para hablantes de pomaco.
- Integración en pipelines de NLP multilingüe: usar el paquete dentro de un flujo Stanza más amplio que procese varios idiomas y derive el pipeline según el código de idioma detectado.
- Preprocesado para tareas posteriores: servir como etapa de anotación previa a la construcción de modelos de clasificación o extracción de información específicos del dominio pomaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para el pipeline completo, dado que los componentes son BiLSTM de tamaño moderado; no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100). El modelo también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPUs convencionales para volúmenes moderados.
- Opciones de despliegue: librería oficial `stanza` (Python, PyTorch); no hay soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen del hardware y del volumen de texto. En CPU se recomienda procesar por lotes para amortizar el coste por frase.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-qpm | Pomaco (qpm) | Pipeline Stanza (token classification) | no disponible | Apache 2.0 | Hugging Face, librería `stanza` |
| stanfordnlp/stanza-bul | Búlgaro (bul) | Pipeline Stanza | no disponible | Apache 2.0 | Hugging Face, librería `stanza` |
| stanfordnlp/stanza-mkd | Macedonio (mkd) | Pipeline Stanza | no disponible | Apache 2.0 | Hugging Face, librería `stanza` |
| Universal Dependencies (modelos UDPipe) | Varios, incluido pomaco en algunos treebanks | Pipeline UDPipe | no disponible | Varía (habitualmente CC BY-SA) | LINDAT, GitHub |

La comparación se limita a otros pipelines lingüísticos de la misma familia o propósito, ya que no existen modelos generativos comparables para pomaco en el ecosistema abierto.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para pomaco; no generaliza a otras lenguas ni a variantes dialectales no representadas en el corpus.
- Al ser un pipeline entrenado probablemente con un corpus de tamaño limitado (lengua de bajos recursos), la precisión en dominios distintos al de entrenamiento puede degradarse notablemente.
- No es un modelo generativo: no puede responder preguntas ni producir texto; solo anota texto existente.
- Riesgo de errores en la tokenización de textos con ortografía no normalizada o con mezcla de alfabetos (latino y cirílico) frecuente en pomaco.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los corpus subyacentes utilizados en el entrenamiento si redistribuye derivados.
- No se dispone de información pública sobre sesgos específicos, cobertura dialectal ni evaluación formal de calidad.
- El repositorio se actualiza automáticamente; conviene fijar la versión (v1.16.0) para reproducibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-qpm
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos: https://github.com/stanfordnlp/huggingface-models
