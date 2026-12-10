# proofbird/gector-bert-pt-br

## Resumen

`gector-bert-pt-br` es un modelo de corrección gramatical (GEC, del inglés *grammatical error correction*) para portugués de Brasil, desarrollado por Proofbird y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BERTimbau (`neuralmind/bert-base-portuguese-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU, sin GPU ni clave de API. Es el modelo de gramática on-device de la aplicación Proofbird, un asistente de escritura, y se publica para que cualquiera pueda inspeccionar qué se ejecuta en su máquina.

La relevancia del modelo está en su enfoque: no reescribe ni parafrasea el texto. Para cada token predice una etiqueta de edición (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la forma verbal, restaurar un acento) y aplica las ediciones, reetiquetando la frase hasta cinco veces. Esto lo hace determinista y auditable, adecuado para corrección local en el navegador o en el dispositivo.

La versión actual es la 2.1.0 (run `2026-12-09-1028`, etiqueta `v2.1.0`), con un recetario de entrenamiento de noviembre de 2026 que incorpora un segundo corpus oral junto a Wikipedia y pares de entrenamiento dirigidos, con mayoritariamente un error por frase. El portugués europeo tiene su propio modelo, entrenado con texto europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza de etiquetado de secuencias estilo GECToR y cabeza de detección de errores |
| Parametros totales | no disponible (repo de 1,3 GB, incluye pesos ONNX fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportación ONNX en fp32; no se documentan otras |
| Idiomas soportados | portugués (pt), específicamente portugués de Brasil |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo parte del encoder `neuralmind/bert-base-portuguese-cased` (BERTimbau, licencia MIT) y añade sobre él una cabeza de etiquetado con 1 004 etiquetas de edición y una cabeza de detección de errores. Sigue el paradigma GECToR: en lugar de generar una reescritura, clasifica cada token con una etiqueta de edición y aplica las ediciones de forma iterativa, reetiquetando la frase hasta cinco veces. El tagger solo propone ediciones locales y nunca parafrasea.

El entrenamiento es exclusivamente sintético, con 3 250 000 frases de tres fuentes: 1 500 000 frases de Wikipedia en portugués (`wikimedia/wikipedia`, `20231101.pt`), filtrando solo artículos cuya ortografía y uso los marcan como brasileños; 1 500 000 frases de discursos de pleno de la Cámara de Diputados de Brasil (datos abiertos, 2015 a finales de 2024), que aportan primera y segunda persona, preguntas, argumentación y frases largas; y 250 000 frases de Tatoeba, brasileñas o sin marcar. Se excluyeron las frases con ortografía anterior al acuerdo ortográfico de 1990, de modo que el modelo aprende una única dirección: ortografía antigua a nueva. El texto se corrompió con reglas de error en portugués escritas a mano, mayoritariamente un error por frase con independencia de su longitud; alrededor del 10 % queda limpio para que el modelo aprenda a no tocar texto correcto. Las listas de palabras que usan las reglas se cuentan sobre el propio texto de entrenamiento: 13 368 sustantivos con su género, 13 843 palabras escritas con acento, etc. (la información disponible se corta en ese punto).

## Capacidades

- Corrección de concordancia sujeto-verbo en presente y pasado, incluido con sujeto nominal (`As crianças brinca` → `brincam`, `Os meninos come` → `comem`, `Eles tem` → `têm`, `Os alunos terminou a prova` → `terminaram`).
- Corrección de la persona del verbo (`Nós vai` → `vamos`).
- Concordancia de género y número en artículos, adjetivos y participios (`As três finalistas foram anunciados` → `anunciadas`).
- Corrección del género del artículo (`um casa` → `uma casa`).
- Resolución de contracciones (`de o` → `do`, `em a` → `na`).
- Corrección de la crase (`Vou a praia` → `à praia`, `não vá a votação` → `à votação`).
- Restauración de acentos y diacríticos (`esta cansada` → `está cansada`, `Voce` → `Você`).
- Corrección del plural de sustantivos en `-ão` (`informaçãos` → `informações`).
- Eliminación de palabras duplicadas (`Me passa o o sal` → `o sal`).
- Capitalización al inicio de frase.
- Detección de un único error en frases de 40 palabras o más con la misma frecuencia que en frases cortas.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayar y ofrecer la corrección.
- No soporta tool calling, agentes ni razonamiento multi-step; no es un modelo generativo.

## Casos de uso

- Asistente de escritura en el navegador o en el dispositivo: el modelo se ejecuta en CPU vía ONNX Runtime sin GPU ni clave de API, por lo que puede integrarse en un editor web o una app de escritorio para subrayar errores y ofrecer correcciones en tiempo real.
- Corrección de textos administrativos y jurídicos en portugués de Brasil: su entrenamiento con discursos parlamentarios y frases largas le permite detectar un único error en frases de 40 o más palabras, útil para revisar actas, oficios y borradores normativos.
- Revisión de artículos y documentación en wikis o CMS: al entrenarse con Wikipedia en portugués, corrige concordancias, acentos y contracciones en registros enciclopédicos sin parafrasear el contenido.
- Preprocesado de corpus antes de entrenar otros modelos: normaliza ortografía antigua a nueva y corrige errores locales, lo que reduce ruido en datasets de texto en portugués.
- Herramienta de aprendizaje de portugués: las sugerencias con posición de carácter permiten mostrar al estudiante qué cambió y por qué, con correcciones locales y explicables.
- Filtrado de calidad en pipelines de datos: la cabeza de detección de errores y las etiquetas de edición pueden usarse para puntuar o descartar frases mal formadas antes de ingerirlas en un sistema mayor.
- Corrección en aplicaciones de mensajería o formularios: al ser determinista y no parafrasear, es adecuado para campos donde el texto del usuario no debe reescribirse más allá de la corrección puntual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 y está pensado para ejecutarse en CPU con ONNX Runtime, sin GPU.
- VRAM estimada: no aplica en el caso CPU; para ejecución en GPU no se documentan requisitos.
- GPU recomendadas: no disponible; el diseño es on-device y CPU-first.
- Cabe en GPU consumer: no es el objetivo declarado; el despliegue previsto es CPU.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` o el notebook de Colab), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo aplica hasta cinco iteraciones de reetiquetado por frase, lo que condiciona el coste por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-pt-br | no disponible (BERT base + cabezas) | no disponible | GECToR sobre BERTimbau, ONNX CPU | Apache 2.0 | Hugging Face |
| Modelo de portugués europeo de Proofbird | no disponible | no disponible | GECToR entrenado con texto europeo | no disponible | citado en la model card |
| neuralmind/bert-base-portuguese-cased | BERT base | no disponible | Encoder base sin cabeza GEC | MIT | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo corrige portugués de Brasil: deja intacta la ortografía y el uso europeos (`facto`, `equipa`, `autocarro`, `está a trabalhar`) en lugar de cambiarlos, por lo que no sirve como corrector de portugués europeo.
- Entrenamiento exclusivamente sintético: los errores provienen de reglas escritas a mano, no de errores humanos reales, lo que puede limitar la cobertura de errores no contemplados por esas reglas.
- Solo propone ediciones locales y nunca parafrasea; no corrige problemas de estilo, estructura discursiva ni coherencia global.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-step.
- Riesgo de falsos positivos en texto correcto, aunque se entrenó con un 10 % de frases limpias para mitigarlo; conviene validar las sugerencias antes de aplicarlas automáticamente.
- Deja intactos nombres repetidos (`Wagga Wagga`), lo que puede omitir errores reales en ese patrón.
- No se documentan sesgos específicos ni evaluación sobre corpus de errores humanos; no hay benchmarks publicados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base BERTimbau es MIT y conviene conservar los avisos correspondientes.
- El repositorio ocupa 1,3 GB por los pesos ONNX en fp32; no se documentan variantes cuantizadas para reducir tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-br
- Versión fijada v2.1.0: https://huggingface.co/proofbird/gector-bert-pt-br/tree/v2.1.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-br/blob/main/quickstart.ipynb
- Script quickstart.py: https://huggingface.co/proofbird/gector-bert-pt-br/blob/main/quickstart.py
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset Wikipedia en portugués: https://huggingface.co/datasets/wikimedia/wikipedia
- Datos abiertos de la Cámara dos Deputados: https://dadosabertos.camara.leg.br
- Tatoeba: https://tatoeba.org
