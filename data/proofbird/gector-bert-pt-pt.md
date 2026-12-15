# proofbird/gector-bert-pt-pt

## Resumen

`gector-bert-pt-pt` es un modelo de corrección gramatical (GEC) para portugués europeo desarrollado por Proofbird, un asistente de escritura que funciona en local. Se trata de un etiquetador de secuencias al estilo GECToR construido sobre el encoder `neuralmind/bert-base-portuguese-cased` (BERTimbau), exportado a ONNX en fp32 para ejecutarse en CPU sin GPU ni clave de API. Es el modelo de gramática on-device de la aplicación Proofbird y se publica para que cualquiera pueda inspeccionar lo que se ejecuta en su máquina.

A diferencia de los modelos generativos, GECToR no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, sustituir por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la forma verbal, restaurar un acento) y las ediciones se aplican y se re-etiqueta la frase hasta cinco iteraciones. El modelo solo propone ediciones locales y nunca parafrasea. La versión actual es la 2.2.2 (run `2026-11-29-2135`), con un head de etiquetado de 890 etiquetas de edición y un head de detección de errores.

Su relevancia radica en que cubre específicamente portugués europeo (normas como `estar a` + infinitivo, enclisis, `facto`, `equipa`, `autocarro`, formas de `tu`), dejando intacta la ortografía y usos brasileños, y acepta tanto la grafía anterior como la posterior al Acuerdo Ortográfico de 1990. El repositorio ocupa 0,9 GB y tiene 196 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT (BERTimbau, `bert-base-portuguese-cased`) con heads de etiquetado GECToR (890 etiquetas de edición) y detección de errores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp32 (única exportación publicada) |
| Idiomas soportados | Portugués (variante europea, `pt-PT`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un etiquetador de secuencias que, en lugar de generar texto corregido, asigna a cada token una etiqueta de edición entre 890 posibles (keep, delete, replace, append, cambio de mayúsculas, cambio de forma verbal, restauración de acentos). Las ediciones propuestas se aplican sobre la frase y el resultado se vuelve a etiquetar hasta un máximo de cinco iteraciones. Sobre el encoder BERTimbau se añaden dos heads: uno de etiquetado de ediciones y otro de detección de errores. El encoder base fue preentrenado con texto brasileño; la señal de portugués europeo proviene del ajuste fino.

El entrenamiento es exclusivamente sintético, con 2 708 380 frases de tres fuentes: 1 261 510 frases de Wikipedia en portugués (`wikimedia/wikipedia`, `20231101.pt`), filtrando solo artículos cuya ortografía y uso los identifican como europeos; 1 200 000 frases de los procedimientos del Parlamento Europeo (Europarl v10, sesiones de 1996 a mayo de 2011), que aportan primera y segunda persona, preguntas y argumentación; y 250 000 frases de Tatoeba, europeas o sin marca. El texto se corrompió con reglas de error escritas a mano, normalmente un error por frase independientemente de su longitud, y aproximadamente un 10 % queda limpio para que el modelo aprenda a no tocar texto correcto. Cada regla se ejecutó sobre texto real y se revisó en frases reales antes de usarse.

## Capacidades

- Corrección de concordancia de género y número (artículos, adjetivos, participios, nombres tras determinantes).
- Concordancia sujeto-verbo en presente y pasado (`Os meus filhos está a brincar` → `estão`, `Eles tem` → `têm`, `A equipa ganharam` → `ganhou`).
- Género del artículo (`um casa` → `uma casa`).
- Contracciones (`de o` → `do`, `em a` → `na`) y preposiciones escritas dos veces.
- Crase (`Vou a praia` → `à praia`).
- Acentos y diacríticos (`esta cansada` → `está cansada`, `politica` → `política`).
- Plural de nombres en `-ão` (`informaçãos` → `informações`).
- Palabras repetidas y capitalización al inicio de frase.
- Errores de registro coloquial en preguntas, imperativos y primera y segunda persona.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayar y ofrecer la corrección en una interfaz.
- No soporta tool calling, agentes, visión ni audio; no es un modelo generativo.

## Casos de uso

- Asistente de escritura integrado en el navegador o en el editor: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar el error y ofrecer el reemplazo sin enviar el texto a un servidor.
- Corrección de textos administrativos y académicos en portugués europeo: al estar entrenado con Europarl y Wikipedia, maneja registro formal, concordancia y acentuación en documentos largos procesados frase a frase.
- Revisión de contenido editorial portugués: distingue y respeta las grafías anteriores y posteriores al Acuerdo Ortográfico de 1990 (`acção`/`ação`, `objectivo`/`objetivo`), útil en publicaciones con normas de estilo propias.
- Normalización de textos de usuarios en formularios y chats: corrige errores de registro coloquial en preguntas e imperativos y concordancia laxa sin reescribir ni parafrasear el mensaje original.
- Herramienta de línea de comandos para desarrolladores: `python quickstart.py "A casa são muito bonito."` imprime cada paso del proceso, útil para depurar pipelines de corrección o generar conjuntos de datos corregidos.
- Filtrado previo en pipelines de anotación lingüística: la detección de errores y las etiquetas de edición permiten marcar frases sospechosas antes de un procesamiento posterior.
- Aplicaciones de privacidad estricta: al ser on-device y de código abierto bajo Apache 2.0, encaja en entornos donde no se permite enviar texto a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 precisamente para ejecutarse en CPU sin GPU.
- VRAM estimada: no aplica en el modo CPU previsto; el repositorio ocupa 0,9 GB en disco.
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- Cabe en consumer GPU: no disponible (el diseño apunta a CPU).
- Opciones de despliegue: ONNX Runtime (`pip install onnxruntime tokenizers huggingface_hub`), con el script `quickstart.py` incluido en el repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Variante | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-pt-pt` | Portugués europeo | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX fp32) |
| `proofbird/gector-bert-pt-br` | Portugués brasileño | no disponible | no disponible | no disponible | Hugging Face |
| `neuralmind/bert-base-portuguese-cased` | Portugués (BR) | no disponible | no disponible | MIT | Hugging Face |

El modelo brasileño `gector-bert-pt-br` es el equivalente del mismo autor para portugués de Brasil; el modelo base BERTimbau es el encoder sobre el que se construye y no es un corrector gramatical por sí mismo.

## Limitaciones y advertencias

- Retraining planificado: una comprobación más amplia sobre texto no visto mostró que esta versión falla en confusiones de palabras pequeñas no vistas en entrenamiento: cuantificadores, demostrativos o posesivos que no concuerdan con su nombre, preposiciones unidas al artículo equivocado (`no`/`na`, `do`/`da`, `pelo`/`pela`, `ao`/`à`, `num`/`numa`), `há` escrito por `a` y `é` escrito por `e`.
- También maneja peor de lo debido una palabra escrita dos veces al inicio de frase (`O o`).
- Entrenamiento exclusivamente sintético: los errores provienen de reglas escritas a mano, por lo que los fenómenos no cubiertos por esas reglas quedan fuera del alcance del modelo.
- Solo propone ediciones locales; no reescribe ni parafrasea, por lo que no corrige problemas de estilo o estructura de discurso.
- Diseñado para portugués europeo: deja intacta la ortografía y usos brasileños en lugar de cambiarlos, lo que puede ser una limitación si se espera normalización hacia otra variante.
- El encoder base fue preentrenado con texto brasileño; la señal europea depende del ajuste fino.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales documentadas.
- No se han publicado métricas de evaluación (precisión, recall, F1) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-pt
- Versión fijada v2.2.2: https://huggingface.co/proofbird/gector-bert-pt-pt/tree/v2.2.2
- Modelo hermano para portugués de Brasil: https://huggingface.co/proofbird/gector-bert-pt-br
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Aplicación Proofbird: https://proofbird.app
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-pt/blob/main/quickstart.ipynb
