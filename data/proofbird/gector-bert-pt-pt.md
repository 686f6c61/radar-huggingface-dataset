# proofbird/gector-bert-pt-pt

## Resumen

`gector-bert-pt-pt` es un modelo de corrección gramatical para portugués europeo desarrollado por Proofbird, un asistente de escritura. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BERTimbau (`neuralmind/bert-base-portuguese-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU, sin necesidad de GPU ni de conexión a un servicio externo. El modelo forma parte del motor de corrección que la aplicación Proofbird descarga y ejecuta localmente en el dispositivo del usuario, y se publica en Hugging Face para que cualquiera pueda inspeccionar qué se ejecuta en su máquina.

A diferencia de un modelo generativo, GECToR no reescribe el texto: para cada token predice una etiqueta de edición (mantener, borrar, sustituir por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la forma verbal, restaurar una tilde) y las ediciones se aplican y se vuelven a etiquetar hasta cinco veces. Esto lo hace determinista y auditable, y limita sus propuestas a ediciones locales sin parafrasear.

La versión actual es la 2.0.0 (ejecución `2026-11-29-2135`, etiqueta `v2.0.0`), con licencia Apache 2.0 y un repositorio de 0,9 GB. Está especializado en portugués europeo (construcciones como `estar a` + infinitivo, enclisis, `facto`, `equipa`, `autocarro` y las formas de `tu`) y deja intacto el portugués de Brasil en lugar de "corregirlo".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau) con cabeza de etiquetado de secuencias estilo GECToR y cabeza de detección de errores |
| Parametros totales | no disponible (el encoder base es `bert-base`, ~110 M; el total con cabezas no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo trabaja a nivel de frase; no se especifica la ventana máxima) |
| Tipos de cuantizacion | exportación ONNX en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | portugués (pt), con especialización en portugués europeo |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32), con tokenizer asociado; incluye `quickstart.py` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT (`neuralmind/bert-base-portuguese-cased`, licencia MIT) sobre el que se montan una cabeza de etiquetado con 890 etiquetas de edición y una cabeza de detección de errores. La inferencia es iterativa: se predicen las ediciones token a token, se aplican, se vuelve a etiquetar la frase y se repite hasta cinco veces. El encoder fue preentrenado sobre texto brasileño; la señal de portugués europeo proviene del texto de ajuste fino.

Los datos de entrenamiento son exclusivamente sintéticos: 2 708 380 frases de tres fuentes. 1 261 510 provienen de Wikipedia en portugués (`wikimedia/wikipedia`, `20231101.pt`), filtrando solo artículos cuya ortografía y uso los marcan como europeos. 1 200 000 provienen de los procedimientos del Parlamento Europeo (Europarl v10, sesiones de 1996 a mayo de 2011), que aportan habla en primera y segunda persona, preguntas y argumentación. 250 000 provienen de Tatoeba, europeas o sin marca. El texto se corrompió con reglas de error escritas a mano, en su mayoría un error por frase, dejando cerca del 10 % sin corromper para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y los datos se comprobaron para evitar contradicciones (que las mismas palabras sean error en una frase y correctas en la siguiente). Por ejemplo, un artículo solo se cambia ante un sustantivo cuyo género muestra el corpus y nunca donde `a` es preposición (`a nível de`, `a favor`); el número de un verbo solo se cambia cuando su sujeto está a la vista, y con frecuencia similar en ambos sentidos.

## Capacidades

- Corrección de concordancia de género y número (artículos, adjetivos, participios, sustantivos tras determinantes).
- Concordancia sujeto-verbo en presente y pasado (`Os meus filhos está a brincar` → `estão`, `Eles tem` → `têm`, `A equipa ganharam` → `ganhou`).
- Género del artículo (`um casa` → `uma casa`).
- Contracciones (`de o` → `do`, `em a` → `na`) y preposiciones duplicadas.
- Crase (`Vou a praia` → `à praia`).
- Tildes y diacríticos (`esta cansada` → `está cansada`, `politica` → `política`).
- Plural de sustantivos en `-ão` (`informaçãos` → `informações`).
- Palabras repetidas y mayúscula al inicio de frase.
- Errores de registro cotidiano en preguntas, imperativos y primera y segunda persona.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayar y ofrecer la corrección.
- No soporta tool calling, agentes ni multimodalidad; es un etiquetador, no un generador.

## Casos de uso

- Corrección ortográfica y gramatical en el navegador: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, lo que permite subrayar errores en un editor web sin enviar el texto a un servidor.
- Asistentes de escritura en aplicaciones de escritorio o móviles: al ser un único archivo ONNX de 0,9 GB y no requerir GPU, se integra en aplicaciones de procesamiento de textos o correo para revisar borradores localmente y preservar la privacidad del usuario.
- Revisión de textos administrativos y académicos en portugués europeo: corrige concordancia, contracciones, crase y tildes en documentos formales, respetando las convenciones europeas (`facto`, `equipa`, `autocarro`).
- Preprocesado de corpus y datos de entrenamiento: como etiquetador determinista que solo aplica ediciones locales, puede usarse para normalizar tildes, contracciones y concordancias en corpus portugueses antes de otras tareas de PLN.
- Corrección en entornos sin conectividad o con requisitos de soberanía del dato: al ejecutarse íntegramente en el dispositivo, es adecuado para organismos públicos o empresas que no pueden enviar texto a la nube.
- Integración en pipelines de CI/CD de documentación: mediante `quickstart.py` o la API de ONNX Runtime, se puede ejecutar en un paso de validación para detectar errores gramaticales en documentación en portugués europeo y bloquear la integración si aparecen sugerencias.
- Filtro de calidad en plataformas de contenido generado por usuarios: detecta y sugiere correcciones de concordancia y tildes en comentarios o publicaciones antes de su publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está exportado en ONNX fp32 y diseñado para ejecutarse en CPU. El repositorio ocupa 0,9 GB, lo que da una idea del espacio en disco y en memoria necesario.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No se documentan requisitos de GPU.
- Cabe en GPU de consumo: sí, pero no es necesario; está pensado para CPU en el dispositivo.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py`), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-pt-pt` | GECToR sobre BERT, ONNX fp32 | Portugués europeo | no disponible | Apache 2.0 | Hugging Face, on-device |
| `proofbird/gector-bert-pt-br` | GECToR sobre BERT (variante brasileña) | Portugués brasileño | no disponible | no disponible en la información | Hugging Face |
| `neuralmind/bert-base-portuguese-cased` | BERT base (encoder, sin corrección) | Portugués | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo propone ediciones locales; no parafrasea ni reescribe frases completas, por lo que no corrige errores de estilo o estructura que requieran reformulación.
- Entrenado exclusivamente con datos sintéticos generados por reglas escritas a mano; los errores no cubiertos por esas reglas pueden pasar desapercibidos.
- El encoder base fue preentrenado sobre texto brasileño; la señal europea depende del ajuste fino, lo que puede introducir sesgos hacia usos brasileños en casos límite.
- No corrige ni altera el portugués de Brasil (`fato`, `ônibus`, `está estudando`); acepta tanto la ortografía anterior al Acuerdo Ortográfico de 1990 como la posterior (`acção`/`ação`, `objectivo`/`objetivo`), lo que puede no ser deseable si se exige una norma única.
- No se documentan evaluaciones de sesgo ni de robustez frente a dominios distintos de Wikipedia, Europarl y Tatoeba.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base BERTimbau (MIT) y de los datasets empleados.
- No dispone de benchmarks publicados, por lo que su calidad en producción debe validarse con datos propios.
- El repositorio ocupa 0,9 GB, lo que puede ser relevante para despliegues en dispositivos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-pt
- Etiqueta de versión v2.0.0: https://huggingface.co/proofbird/gector-bert-pt-pt/tree/v2.0.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-pt/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo hermano para portugués de Brasil: https://huggingface.co/proofbird/gector-bert-pt-br
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset Wikipedia en portugués: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
