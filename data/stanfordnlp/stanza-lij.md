# stanfordnlp/stanza-lij

## Resumen

Stanza-lij es el paquete de modelos lingüísticos de Stanza para el ligur (código ISO 639-3 `lij`), una lengua romance minoritaria hablada principalmente en Liguria (Italia) y en comunidades emigrantes. Lo desarrolla el grupo Stanford NLP y forma parte de la colección Stanza, una suite de herramientas para el análisis lingüístico de más de 70 idiomas que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. El modelo se publica bajo licencia Apache 2.0 y se distribuye como un repositorio de 2,4 GB con pesos en formato nativo de Stanza.

El modelo resuelve la tarea de token classification (etiquetado a nivel de token), que en el pipeline de Stanza engloba el etiquetado morfosintáctico (POS), la lematización y el reconocimiento de entidades nombradas, según la configuración del pipeline. Está pensado para integrarse en la librería Stanza, que encadena los distintos componentes (tokenización, lematización, POS, dependencias, NER) sobre texto en crudo.

Es relevante ahora porque cubre un idioma de bajos recursos con un pipeline de anotación listo para producción, algo poco habitual en lenguas minoritarias. La versión del modelo es la 1.16.0, etiquetada como `v1.16.0` en el repositorio, y el paquete se actualizó por última vez el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de etiquetado por token (token classification) integrada en el pipeline de Stanza; arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de Stanza) |
| Idiomas soportados | ligur (`lij`) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato nativo de Stanza (repositorio de 2,4 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de clasificar el modelo como `token-classification` dentro de la librería Stanza. Stanza emplea habitualmente redes neuronales recurrentes y/o basadas en transformers para sus componentes de etiquetado, pero la información proporcionada no especifica la topología concreta, el número de parámetros ni la composición del corpus de entrenamiento para el ligur.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, si hubo ajuste fino con RLHF/DPO ni innovaciones técnicas destacables. El modelo se publica como versión 1.16.0, generada automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Etiquetado a nivel de token sobre texto en ligur, dentro del pipeline de Stanza.
- Análisis morfosintáctico (POS tagging) y, según la configuración del pipeline, lematización.
- Reconocimiento de entidades nombradas (NER) como parte del pipeline de Stanza.
- Integración con el resto de componentes de Stanza (tokenización, dependencias) para análisis lingüístico completo.
- Soporte monolingüe: únicamente ligur.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Anotación lingüística de corpus en ligur: el modelo permite etiquetar POS y entidades sobre textos en crudo, útil para construir corpus anotados de una lengua minoritaria con pocos recursos.
- Digitalización y análisis de patrimonio textual ligur: procesamiento de documentos históricos o literarios en ligur para extraer estructura morfosintáctica y entidades.
- Investigación en lingüística computacional de lenguas romances minoritarias: base para estudios comparativos entre el ligur y lenguas mejor dotadas.
- Preservación digital del idioma: generación de anotaciones que alimenten diccionarios, glosarios y recursos léxicos del ligur.
- Enriquecimiento de aplicaciones de lectura o edición: resaltado de categorías gramaticales y entidades en herramientas para hablantes de ligur.
- Pipelines de procesamiento multilingüe: combinado con otros paquetes de Stanza, permite tratar documentos que mezclan ligur con italiano u otras lenguas, segmentando por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,4 GB, por lo que el modelo puede ejecutarse en CPU con memoria RAM suficiente para cargar los pesos.
- GPU recomendadas: no especificadas; al tratarse de un modelo de etiquetado por token de tamaño moderado, es viable en GPU consumer (por ejemplo, RTX 3060 o superiores) y en CPU.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del repositorio; no se detalla el consumo exacto.
- Opciones de despliegue: librería Stanza (Python); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-lij | Ligur (`lij`) | Token classification (pipeline Stanza) | Apache 2.0 | Hugging Face |
| stanfordnlp/stanza-it | Italiano (`it`) | Token classification (pipeline Stanza) | Apache 2.0 | Hugging Face |
| stanfordnlp/stanza-co | Corso (`co`) | Token classification (pipeline Stanza) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo cubre el ligur; no procesa otros idiomas.
- Lengua de bajos recursos: la cobertura y calidad del etiquetado pueden ser inferiores a las de lenguas con más corpus anotados.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo de etiquetado, el riesgo de alucinación se limita a errores de clasificación.
- No se especifican límites de longitud de contexto; conviene procesar textos en fragmentos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar los términos completos.
- La model card indica que el repositorio se generó automáticamente, por lo que puede carecer de documentación detallada sobre el entrenamiento.
- Para producción, validar el rendimiento en el dominio concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-lij
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos: https://github.com/stanfordnlp/huggingface-models
