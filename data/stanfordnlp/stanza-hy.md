# stanfordnlp/stanza-hy

## Resumen

Stanza-hy es el paquete de modelos linguisticos de Stanza para el armenio (codigo ISO `hy`), desarrollado por el grupo Stanford NLP. Stanza es una coleccion de herramientas para el analisis linguistico de texto crudo que cubre desde la tokenizacion y el etiquetado morfosintactico hasta el analisis sintactico de dependencias y el reconocimiento de entidades nombradas. Este repositorio concreto agrupa los modelos entrenados especificamente para el armenio y se distribuye con la libreria `stanza` como interfaz de uso.

El modelo se publica bajo la pipeline `token-classification` en Hugging Face, aunque en la practica el paquete incluye varios componentes (tokenizador, lematizador, POS tagger, parser de dependencias y NER) que se ejecutan en cadena. La version etiquetada en el repositorio es la v1.16.0 y el contenido se regenera automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

Es relevante para quienes necesitan procesamiento linguistico del armenio en pipelines de NLP: al ser un modelo especializado en una lengua de recursos limitados, cubre una necesidad que los modelos multilingues genericos suelen resolver con menor precision. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos Stanza (tokenizador, lematizador, POS tagger, parser de dependencias y NER); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (hy) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (paquete distribuido a traves de la libreria `stanza`; tamano del repo 11,9 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los componentes. Stanza se describe como una coleccion de herramientas para el analisis linguistico, desde texto crudo hasta analisis sintactico y reconocimiento de entidades, con modelos de ultima generacion para cada lengua. El paquete incluye los modulos necesarios para el procesamiento completo del armenio: segmentacion de frases y tokens, lematizacion, etiquetado de partes de la oracion, analisis de dependencias y reconocimiento de entidades nombradas.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en tareas de etiquetado linguistico). El repositorio se regenera automaticamente con cada version de Stanza, lo que sugiere un proceso de publicacion estandarizado mas que un entrenamiento ad hoc para este modelo.

## Capacidades

- Tokenizacion y segmentacion de frases en armenio.
- Lematizacion de formas verbales y nominales.
- Etiquetado de partes de la oracion (POS tagging) con inventario universal.
- Analisis sintactico de dependencias (dependency parsing).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante la pipeline de Stanza.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling: es un modelo de etiquetado, no un modelo generativo.

## Casos de uso

- Analisis linguistico de corpus en armenio: extraer estructuras sintacticas y morfologicas de textos para investigacion en linguistica computacional, usando la pipeline completa de Stanza sobre documentos crudos.
- Construccion de arboles de dependencias para estudios tipologicos: el parser permite obtener representaciones sintacticas comparables entre lenguas dentro del ecosistema Stanza.
- Preprocesado para pipelines de NLP en armenio: tokenizacion y lematizacion como paso previo a tareas de recuperacion de informacion, indexacion o clasificacion de documentos.
- Extraccion de entidades nombradas en textos armenios: identificacion de personas, organizaciones y lugares en noticias o documentos administrativos para tareas de enriquecimiento de metadatos.
- Enriquecimiento de bases de datos documentales: anotacion morfosintactica de archivos para busquedas linguisticas avanzadas (por lema, por categoria gramatical).
- Investigacion en lenguas de recursos limitados: el modelo sirve como referencia base para experimentos de transferencia y evaluacion en armenio, dado que Stanza publica modelos por lengua con interfaces homogeneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamano del repositorio (11,9 GB) incluye todos los componentes del paquete y no equivale a la memoria necesaria en ejecucion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de modelos de etiquetado de tamano moderado, es probable que quepan en GPU de consumo, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: libreria `stanza` (Python); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Parametros | Contexto | Licencia |
|---|---|---|---|---|---|
| stanfordnlp/stanza-hy | armenio | Pipeline linguistico (tokenizacion, POS, dependencias, NER) | no disponible | no disponible | Apache 2.0 |
| stanfordnlp/stanza-multilingual | multilingue | Pipeline linguistico | no disponible | no disponible | Apache 2.0 |
| spaCy models para armenio | armenio | Pipeline linguistico | no disponible | no disponible | MIT (mayoria) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a aspectos de cobertura, licencia y ecosistema.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para armenio; no procesa otras lenguas.
- Al ser un modelo de etiquetado y no generativo, no produce texto libre ni razonamiento; no debe evaluarse con benchmarks de generacion.
- No se documentan sesgos especificos ni tasas de error; la calidad dependera del dominio y del registro del texto de entrada (formal, coloquial, redes sociales).
- Riesgo de errores en textos ruidosos, con ortografia no estandar o con mezcla de lenguas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias de la libreria `stanza` y los corpus de origen de los modelos.
- No hay informacion sobre limites de longitud de entrada ni sobre el comportamiento con documentos muy largos; la segmentacion se gestiona por frases dentro de la pipeline.
- El repositorio se regenera automaticamente con cada version; fijar la version (v1.16.0) es recomendable para reproducibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hy
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face: https://github.com/stanfordnlp/huggingface-models
