# starobject/gliner2-pii-onnx

## Resumen

`starobject/gliner2-pii-onnx` es una conversión a ONNX del modelo de detección de información personal identificable (PII) `fastino/gliner2-privacy-filter-PII-multi`, publicado por el usuario `starobject`. Se trata de un modelo de etiquetado de tokens basado en la arquitectura GLiNER2 (Generalist and Lightweight Named Entity Recognition), que permite detectar entidades nombradas de forma zero-shot: el usuario proporciona las etiquetas de entidad que le interesan y el modelo puntúa los fragmentos de texto candidatos contra esas etiquetas.

La conversión está orientada a ejecución local en CPU: el repositorio ocupa 0,3 GB (342 MB) y el autor indica que la única modificación respecto a la versión ONNX de la que deriva es el ajuste de `accuracy_level` a 4 en las operaciones `MatMulNBits`, lo que según la model card lo hace aproximadamente un 30 % más rápido en procesador sin cambiar los pesos. El modelo soporta siete idiomas (inglés, francés, alemán, español, italiano, portugués y neerlandés) y se distribuye bajo licencia Apache 2.0.

Su relevancia práctica radica en que ofrece una alternativa ejecutable en el propio dispositivo para tareas de privacidad (redacción de datos personales en textos antes de enviarlos a servicios externos), sin necesidad de GPU ni de conexión a un servicio en la nube. El autor lo presenta como el modelo que utilizan sus productos ChatWall y DocWall para localizar nombres, direcciones y números en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (encoder transformer + cabezas de representación de etiquetas y spans), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona spans de hasta ocho palabras) |
| Tipos de cuantizacion | ONNX con operaciones `MatMulNBits` (hereda la cuantizacion de `Aluci/gliner2-pii-onnx-q8g4`); no se detalla el esquema exacto |
| Idiomas soportados | en, fr, de, es, it, pt, nl |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `count_embed.onnx`, `span_rep.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño GLiNER2 para reconocimiento de entidades nombradas generalista y ligero. Según la model card, la inferencia se reparte en tres grafos ONNX: `encoder.onnx` procesa conjuntamente las etiquetas y el texto, `count_embed.onnx` genera un vector para cada etiqueta y `span_rep.onnx` genera un vector para cada tramo de hasta ocho palabras. La puntuación de una entidad candidata se obtiene mediante el producto escalar de ambos vectores pasado por una función sigmoide, lo que permite puntuar cualquier etiqueta definida en tiempo de inferencia sin reentrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; la model card de esta conversión no los detalla y remite al modelo original `fastino/gliner2-privacy-filter-PII-multi`. La innovación técnica declarada en esta versión concreta es únicamente de optimización: el ajuste de `accuracy_level` a 4 en las operaciones `MatMulNBits`, que según el autor acelera la ejecución en CPU alrededor de un 30 % manteniendo los pesos idénticos.

## Capacidades

- Detección de entidades nombradas de tipo PII (nombres, direcciones, números) en texto, con etiquetas definidas por el usuario en tiempo de inferencia (zero-shot).
- Etiquetado de tokens y extracción de spans de hasta ocho palabras mediante la cabeza `span_rep`.
- Soporte multilingüe en siete idiomas: inglés, francés, alemán, español, italiano, portugués y neerlandés.
- Ejecución local en CPU mediante ONNX Runtime, sin dependencia de GPU ni de servicios en la nube.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente un clasificador de tokens.

## Casos de uso

- Redacción de PII antes de enviar texto a un LLM externo: el modelo localiza nombres, direcciones y números en el prompt y permite sustituirlos por marcadores antes de la llamada a la API, reduciendo la exposición de datos personales.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo al almacenamiento o al análisis de documentos, permite anonimizar campos personales en siete idiomas europeos sin enviar el contenido a terceros.
- Procesamiento de documentos en el propio dispositivo (DocWall): extracción y ocultación de datos personales en contratos, facturas o formularios antes de compartirlos, aprovechando que el modelo cabe en 342 MB y corre en CPU.
- Moderación y filtrado en aplicaciones de chat (ChatWall): detección en tiempo real de datos personales que un usuario está a punto de publicar o enviar, con latencia baja gracias a la ejecución ONNX optimizada.
- Enmascarado en registros y logs: análisis por lotes de ficheros de log para localizar y eliminar identificadores personales antes de archivarlos o enviarlos a sistemas de observabilidad.
- Extracción estructurada de entidades en back-office: identificación de nombres y direcciones en correos o tickets de soporte para poblar bases de datos, con etiquetas adaptadas al dominio sin reentrenar el modelo.
- Preprocesado para tareas de NLP posteriores: eliminación de ruido PII antes de entrenar o evaluar otros modelos sobre corpus multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica declarada por el autor es una mejora de velocidad de aproximadamente el 30 % en CPU respecto a la versión ONNX de la que deriva, atribuida al ajuste de `accuracy_level` a 4 en `MatMulNBits`.

## Requisitos de hardware

- VRAM: no aplica en el caso previsto; el modelo está pensado para ejecución en CPU con ONNX Runtime. El repositorio ocupa 0,3 GB (342 MB).
- GPU: no se especifican GPU recomendadas; al ser un grafo ONNX, podría ejecutarse en GPU con los proveedores de ejecución de ONNX Runtime, pero no hay datos publicados al respecto.
- GPU de consumo: no hay información sobre compatibilidad con RTX 4090 u otras GPU de consumo; el diseño apunta a CPU.
- Despliegue: ONNX Runtime (CPU o GPU), con los tres grafos `encoder.onnx`, `count_embed.onnx` y `span_rep.onnx`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se indica la mejora relativa del 30 % en CPU frente a la versión previa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `starobject/gliner2-pii-onnx` | no disponible | no disponible | 7 (en, fr, de, es, it, pt, nl) | Apache 2.0 | ONNX | Conversión optimizada para CPU, 342 MB |
| `fastino/gliner2-privacy-filter-PII-multi` | no disponible | no disponible | 7 | Apache 2.0 | no disponible | Modelo base original |
| `Aluci/gliner2-pii-onnx-q8g4` | no disponible | no disponible | no disponible | no disponible | ONNX | Versión ONNX cuantizada de la que deriva esta conversión |

No se dispone de datos de rendimiento ni de parámetros de ninguno de los tres modelos en la información proporcionada, por lo que la comparativa se limita a licencia, formato, idiomas y disponibilidad.

## Limitaciones y advertencias

- El modelo solo detecta entidades PII; no genera texto ni resuelve otras tareas de NLP.
- La cobertura lingüística se limita a los siete idiomas declarados; el rendimiento en otros idiomas no está documentado.
- Los spans que evalúa la cabeza `span_rep` tienen un máximo de ocho palabras, por lo que entidades más largas podrían no detectarse correctamente.
- No hay benchmarks publicados que permitan estimar la precisión o la tasa de falsos positivos y falsos negativos en producción.
- La cuantizacion heredada de la versión `q8g4` puede introducir pérdida de precisión frente al modelo original, aunque no se cuantifica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `fastino/gliner2-privacy-filter-PII-multi` y de la versión intermedia.
- Al tratarse de una conversión de terceros, no hay garantía de que el comportamiento sea idéntico al del modelo original más allá de la afirmación del autor de que los pesos no cambian.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/starobject/gliner2-pii-onnx
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Versión ONNX intermedia: https://huggingface.co/Aluci/gliner2-pii-onnx-q8g4 (revisión `c23cc6c4a49ea53a4746a4350efbf3333aad689c`)
