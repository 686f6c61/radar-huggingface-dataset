# stanfordnlp/stanza-qaf

## Resumen

Stanza-qaf es el paquete de modelos lingüísticos de la suite Stanza (Stanford NLP) para el código de idioma `qaf`, que corresponde a magrebí árabe-francés (Maghrebi Arabic French). No es un modelo generativo ni un LLM: es un conjunto de modelos de análisis lingüístico entrenados para tokenización, etiquetado morfosintáctico (POS), lematización, análisis de dependencias y reconocimiento de entidades nombradas sobre texto en este registro lingüístico mixto.

El modelo se distribuye como repositorio de la librería `stanza` con un tamaño aproximado de 1,8 GB, lo que refleja que contiene varios componentes (pipeline completo) en lugar de un único checkpoint. La versión publicada es la 1.16.0 y se actualiza de forma automática mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

Su relevancia es acotada pero específica: cubre un idioma de bajos recursos y registro mixto (árabe magrebí con fuerte presencia de francés) que rara vez está soportado por herramientas de PLN convencionales, y lo hace bajo licencia Apache 2.0, lo que facilita su integración en productos y pipelines de investigación sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenización, POS, lematización, dependencias y NER); arquitectura interna no detallada en la model card |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por frase/oración, no ventana de contexto generativa) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `qaf` (magrebí árabe-francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de la librería Stanza (repositorio de 1,8 GB); no se indica safetensors ni GGUF |
| Pipeline | token-classification |
| Libreria | stanza |
| Version | 1.16.0 (tag v1.16.0) |
| Descargas | 95 |
| Likes | 0 |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que va desde texto crudo hasta análisis sintáctico y reconocimiento de entidades. Cada idioma se sirve como un paquete de modelos neuronales independientes que se encadenan en un pipeline: segmentación de frases, tokenización, etiquetado POS y rasgos morfológicos, lematización, análisis de dependencias y NER.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en un pipeline de etiquetado). Tampoco se documentan innovaciones técnicas específicas para esta variante. El repositorio se genera y actualiza automáticamente con `hugging_stanza.py` en el repositorio `stanfordnlp/huggingface-models`, lo que indica que el contenido sigue el formato estándar de los paquetes Stanza más que un desarrollo ad hoc.

## Capacidades

- Tokenización y segmentación de frases para texto en `qaf` (magrebí árabe-francés).
- Etiquetado morfosintáctico (POS) y rasgos morfológicos.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), coherente con el pipeline `token-classification`.
- Procesamiento de texto mixto árabe-francés, propio del registro magrebí.
- No es un modelo generativo: no produce texto, no razona en sentido amplio, no soporta tool calling ni agentes, y no dispone de modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Análisis lingüístico de corpus magrebíes: procesar textos que mezclan árabe dialectal y francés para obtener POS, lemas y dependencias, algo que los pipelines monolingües no cubren bien.
- Extracción de entidades en documentos norteafricanos: aplicar NER sobre prensa, redes sociales o formularios en `qaf` para detectar personas, lugares y organizaciones.
- Normalización y lematización para búsqueda: usar la lematización y el etiquetado POS para construir índices de búsqueda más robustos en corpus con variación ortográfica.
- Investigación en lingüística computacional de bajos recursos: disponer de un pipeline reproducible y de código abierto para estudiar fenómenos de contacto árabe-francés.
- Preprocesamiento para modelos posteriores: generar anotaciones morfosintácticas que alimenten clasificadores, sistemas de extracción de información o modelos de dominio.
- Análisis de opinión y monitorización social: segmentar y anotar publicaciones en redes sociales en registro magrebí antes de aplicar clasificadores de sentimiento o tópicos.
- Construcción de treebanks y datasets anotados: usar las salidas de dependencias y POS como base para anotación asistida en proyectos de corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,8 GB en disco, por lo que la inferencia en CPU es viable y en GPU el consumo es moderado (no se documenta cifra exacta).
- GPU recomendadas: no se especifican; al ser un pipeline de etiquetado, funciona en CPU y en GPU consumer (por ejemplo, RTX 3060 o superiores) sin requisitos de memoria elevados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; también en CPU.
- Opciones de despliegue: librería `stanza` (Python); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-qaf | Pipeline PLN (token-classification) | `qaf` (magrebí árabe-francés) | Apache 2.0 | Hugging Face / Stanza |
| Otros paquetes Stanza por idioma | Pipeline PLN | Árabe estándar, francés, etc. | Apache 2.0 | Hugging Face / Stanza |
| Herramientas PLN genéricas multilingües | Pipeline PLN | Múltiples | Variable | Variable |

No se dispone de datos comparativos de rendimiento entre esta variante y alternativas equivalentes para `qaf`; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Registro de bajos recursos: `qaf` es un código de idioma poco representado, por lo que la cobertura y la precisión pueden ser inferiores a las de idiomas mayoritarios.
- No es un modelo generativo: no debe usarse para generación de texto, razonamiento ni tareas conversacionales.
- Riesgo de alucinación en el sentido de anotaciones erróneas: el etiquetado puede fallar en texto ruidoso, dialectal o con mezcla de códigos no vista en entrenamiento.
- Limitaciones de contexto: el pipeline procesa por frases/oraciones; no hay ventana de contexto larga documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes y datasets subyacentes de Stanza.
- Caveat de producción: el repositorio se actualiza automáticamente; fijar la versión (v1.16.0) para reproducibilidad.
- Sin datos de benchmarks publicados en la información disponible, por lo que la evaluación debe hacerse con un conjunto propio antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-qaf
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
