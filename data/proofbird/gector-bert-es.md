# proofbird/gector-bert-es

## Resumen
Proofbird Grammar — Spanish (`proofbird/gector-bert-es`) es un modelo de corrección gramatical en español basado en GECToR, desarrollado por Proofbird como componente local de su asistente de escritura. Se construye sobre el encoder BETO (`dccuchile/bert-base-spanish-wwm-cased`) y añade una cabeza de etiquetado de secuencia con 219 etiquetas de edición y una cabeza de detección de errores.

A diferencia de un modelo generativo, no reescribe texto: predice una etiqueta de edición por token (mantener, borrar, sustituir, añadir, cambiar mayúsculas o cambiar forma verbal) y aplica las ediciones de forma iterativa, hasta cinco pasadas. Está exportado a ONNX en fp32 para ejecutarse en CPU, lo que lo hace adecuado para corrección en dispositivo sin GPU ni clave de API.

La versión actual es 2.2.0 (run `2026-12-16-1508`), publicada bajo licencia CC BY 4.0, con soporte exclusivo para español y un enfoque deliberadamente conservador: solo propone ediciones locales y no parafrasea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BETO) con cabeza de etiquetado de secuencia GECToR (219 etiquetas de edición) y cabeza de detección de errores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportación ONNX en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | español (es) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (fp32) |
| Modelo base | dccuchile/bert-base-spanish-wwm-cased |
| Pipeline | token-classification |
| Tamano del repositorio | 2.2 GB |
| Libreria | onnx |
| Version | 2.2.0 (tag `v2.2.0`) |

## Arquitectura y entrenamiento
El modelo sigue el esquema GECToR: un encoder BERT en español (BETO, con wordpiece y whole-word masking, cased) sobre el que se montan dos cabezas, una de detección de errores y otra de etiquetado de secuencia con 219 etiquetas de edición. En inferencia, cada token recibe una etiqueta (mantener, eliminar, reemplazar, añadir, cambiar mayúsculas/minúsculas o cambiar forma verbal); las ediciones se aplican y la oración se vuelve a etiquetar hasta cinco iteraciones. El modelo no genera texto libre ni parafrasea.

Según la model card, la receta de noviembre de 2026 (versión mayor 2) incorpora un segundo corpus de habla junto a Wikipedia (`wikimedia/wikipedia`), pares de entrenamiento dirigidos y, en su mayoría, un error por oración. No se especifican el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades
- Corrección de concordancia sujeto-verbo, incluso con sujeto nominal alejado del verbo, en presente y pasado.
- Corrección de la persona verbal tras pronombre en presente, pretérito, imperfecto, futuro y condicional.
- Concordancia de género y número en adjetivos y participios, incluso a través de una cláusula; participio tras `haber`; `haber` impersonal en plural.
- Corrección de determinantes, demostrativos, cuantificadores y posesivos, y del número del sustantivo que los sigue; formas apocopadas (`primer`, `buen`).
- Distinción de palabras homófonas (`ha`/`a`, `hay`/`ahí`, `hecho`/`echo`, `ir a`), palabras escritas juntas o separadas (`Talvez` → `Tal vez`), y `y`/`e`, `o`/`u` ante sonido igual.
- Contracciones (`de el` → `del`, `a el` → `al`), tildes diacríticas y ortográficas, `-stes` → `-ste`, signos de apertura de interrogación y exclamación, mayúsculas en meses y días, palabras duplicadas y mayúscula inicial.
- Funciona con texto sin punto final.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayado en interfaz.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; no es un modelo generativo.

## Casos de uso
- Corrección ortográfica y gramatical en editores de texto y procesadores de documentos: el modelo devuelve sugerencias con posición de carácter y reemplazo, por lo que puede integrarse como subrayado interactivo sin reescribir el texto del usuario.
- Asistentes de escritura en dispositivo: al ejecutarse en ONNX Runtime sobre CPU, permite corrección local sin GPU ni conexión a servicios externos, útil en aplicaciones de privacidad.
- Revisión de textos académicos y periodísticos en español: detecta concordancias, tildes diacríticas, contracciones y homófonos frecuentes en producción de contenido.
- Preprocesamiento en pipelines de NLP: limpieza de errores gramaticales antes de tareas posteriores como clasificación, extracción de entidades o análisis de sentimiento.
- Corrección de mensajes y formularios en aplicaciones móviles o web: el modelo funciona con texto sin punto final y con entradas cortas, lo que encaja en campos de texto y chats.
- Evaluación y control de calidad de contenidos generados por usuarios: las sugerencias estructuradas permiten registrar y auditar errores recurrentes sin modificar automáticamente el texto.
- Integración en entornos de escritorio o navegador mediante ONNX Runtime, con un único archivo y sin dependencias de API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU: el modelo se distribuye en ONNX fp32 y está pensado para ejecutarse en CPU con ONNX Runtime, sin GPU.
- VRAM estimada: no aplica en el modo documentado (CPU); no se proporcionan cifras de memoria para GPU.
- GPU recomendadas: no disponible; el despliegue documentado no requiere GPU.
- Cabe en GPU de consumo: no disponible; el modelo está orientado a ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (documentado en `quickstart.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El repositorio ocupa 2.2 GB, aunque no se detalla el tamaño del archivo ONNX concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-es | GECToR sobre BETO, ONNX | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | Encoder BERT en español | no disponible en la informacion | no disponible | CC BY 4.0 | Hugging Face |
| Modelos GECToR en español alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos GECToR en español en la información proporcionada.

## Limitaciones y advertencias
- Solo corrige ediciones locales; no parafrasea ni reformula, por lo que no sirve para mejorar estilo o fluidez más allá de errores puntuales.
- No se documentan sesgos específicos, pero al entrenarse sobre Wikipedia y un corpus de habla, puede reflejar la distribución de esos datos.
- Riesgo de alucinación bajo en el sentido generativo, pero puede proponer ediciones incorrectas en construcciones ambiguas o en variantes normativas.
- Deja intactas las grafías admitidas en ambas formas (`solo`/`sólo`, `este`/`éste`, `periodo`/`período`, `guion`, `video`, `futbol`), lo que puede percibirse como omisión.
- Soporte exclusivo de español; no cubre otros idiomas.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene revisar las obligaciones de atribución en producción.
- No se documentan longitud máxima de entrada ni comportamiento con textos muy largos.
- El modelo está pensado para ejecución en CPU con ONNX Runtime; no se documentan rutas de despliegue en servidor con motores de inferencia de alto rendimiento.

## Enlaces
- Hugging Face: https://huggingface.co/proofbird/gector-bert-es
- Tag de versión: https://huggingface.co/proofbird/gector-bert-es/tree/v2.2.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-es/blob/main/quickstart.ipynb
- Quickstart local: https://huggingface.co/proofbird/gector-bert-es/blob/main/quickstart.py
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Aplicación Proofbird: https://proofbird.app
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
