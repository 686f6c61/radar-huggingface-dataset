# stanfordnlp/stanza-ht

## Resumen

Stanza-ht es el paquete de modelos lingüísticos de Stanza para el criollo haitiano (código ISO `ht`), distribuido por el grupo Stanford NLP. Stanza es una colección de herramientas de análisis lingüístico que cubre el pipeline completo desde texto en bruto hasta análisis sintáctico y reconocimiento de entidades nombradas. Este repositorio concreto contiene los pesos del componente de etiquetado de tokens (token classification) para haitiano, etiquetado en Hugging Face con la pipeline `token-classification`.

El modelo se enmarca dentro de la filosofía de Stanza de ofrecer procesamiento lingüístico preciso y eficiente para muchas lenguas, incluidas lenguas de bajos recursos como el criollo haitiano. No se trata de un modelo generativo de propósito general, sino de un componente especializado que se integra en la librería Stanza para tareas de anotación lingüística: tokenización, lematización, etiquetado POS, análisis de dependencias y NER, según los módulos incluidos en el paquete.

La relevancia de este modelo radica en su especialización: proporciona herramientas de NLP de calidad para una lengua con escasa cobertura en el ecosistema de modelos abiertos, bajo licencia Apache 2.0, lo que facilita su uso tanto en investigación como en producción. El repositorio ocupa 0,4 GB y está pensado para ser consumido a través de la librería Stanza más que como un checkpoint autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (componente de la libreria Stanza para token classification) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Criollo haitiano (`ht`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos consumidos por la libreria Stanza; repo de 0,4 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del componente. Stanza es un toolkit de análisis lingüístico que, en sus versiones recientes, emplea redes neuronales (habitualmente arquitecturas recurrentes o basadas en transformers según el módulo) para tareas de anotación. Este repositorio corresponde al módulo de etiquetado de tokens para haitiano, pero la información proporcionada no especifica el tipo exacto de red, el número de parámetros ni la composición del corpus de entrenamiento.

Tampoco se documentan en la información disponible detalles sobre el volumen de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas concretas. La model card indica únicamente que el repositorio y la tarjeta se generaron automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, con fecha de última actualización 2026-12-06.

## Capacidades

- Anotación lingüística de texto en criollo haitiano mediante el pipeline de Stanza.
- Etiquetado de tokens (token classification), que en el contexto de Stanza cubre tareas como POS tagging y posiblemente NER según los módulos empaquetados.
- Integración con la librería Stanza para construir pipelines de análisis lingüístico completos (tokenización, lematización, dependencias).
- Procesamiento de texto en bruto para análisis sintáctico y reconocimiento de entidades, según la descripción general de Stanza.
- Capacidades multilingües limitadas al haitiano en este repositorio concreto (el ecosistema Stanza cubre muchas otras lenguas en repositorios separados).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Anotación de corpus en criollo haitiano: el modelo permite etiquetar tokens y estructuras lingüísticas en textos haitianos para construir corpus anotados destinados a investigación lingüística o al entrenamiento de otros sistemas.
- Análisis morfosintáctico en investigación: investigadores que estudian el criollo haitiano pueden usar el pipeline de Stanza para obtener etiquetas POS y análisis de dependencias de forma automatizada.
- Preprocesamiento para sistemas downstream: la salida del etiquetado de tokens puede alimentar sistemas de búsqueda, extracción de información o clasificación de textos en haitiano.
- Extracción de entidades en documentos haitianos: si el paquete incluye el módulo NER, permite identificar nombres propios y entidades en textos como noticias o documentos administrativos.
- Enriquecimiento de aplicaciones de traducción: las anotaciones lingüísticas generadas pueden servir como señal auxiliar en pipelines de traducción automática desde o hacia el criollo haitiano.
- Docencia y preservación lingüística: el modelo facilita herramientas de análisis para programas de documentación y enseñanza del criollo haitiano, una lengua con recursos digitales limitados.
- Integración en servicios de NLP para comunidades haitianohablantes: al estar bajo Apache 2.0, puede incorporarse en productos de análisis de texto sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,4 GB) sugiere que el modelo es ligero, pero no se especifican los requisitos exactos.
- GPU recomendadas: no disponible. Por el tamaño del paquete, es probable que funcione en CPU y en GPU de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la vía prevista es la librería Stanza (Python); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a este tipo de componente de token classification.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría para el criollo haitiano, ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Cobertura monolingüe: el modelo está entrenado únicamente para criollo haitiano; no debe esperarse un comportamiento correcto en otras lenguas.
- Naturaleza especializada: no es un modelo generativo ni un asistente conversacional; su uso está limitado a tareas de anotación lingüística dentro del ecosistema Stanza.
- Datos de entrenamiento no documentados: se desconoce la composición del corpus, lo que dificulta evaluar sesgos o dominios cubiertos.
- Riesgo de errores en dominios no representados: al no conocerse el corpus de entrenamiento, no puede garantizarse un rendimiento uniforme en registros formales, informales o técnicos.
- Dependencia de la librería Stanza: el modelo no está pensado para consumo directo como checkpoint autónomo; requiere la infraestructura de Stanza.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones de atribución y las dependencias de la librería Stanza.
- Sin datos de benchmarks: no hay evidencia publicada en la información disponible sobre su precisión frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-ht
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de scripts de publicación: https://github.com/stanfordnlp/huggingface-models
