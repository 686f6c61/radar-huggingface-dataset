# proofbird/gector-bert-fr

## Resumen

`gector-bert-fr` es un modelo de corrección gramatical del francés desarrollado por Proofbird, pensado para ejecutarse en local (on-device) sobre CPU. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder `Geotrend/bert-base-fr-cased` (la reducción francesa de mBERT) y exportado a ONNX en fp32. En lugar de reescribir o parafrasear el texto, el modelo predice para cada token una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar acento) y aplica esas ediciones de forma iterativa hasta cinco veces.

El modelo forma parte de Proofbird, un asistente de escritura que funciona allí donde el usuario escribe, y se publica en Hugging Face para que cualquiera pueda inspeccionar qué se ejecuta en su máquina. La versión actual es la 2.1.0 (run `2026-12-06-2115`), con una receta de entrenamiento de noviembre de 2026 que incorpora un segundo corpus oral además de Wikipedia y pares de entrenamiento dirigidos, con mayoritariamente un error por frase.

Su relevancia radica en el despliegue: un único archivo ONNX que corre con ONNX Runtime sin GPU ni clave de API, con sugerencias que incluyen posición de carácter, texto original y reemplazo, lo que facilita integrarlo en editores y ofrecer subrayados y correcciones puntuales. El modelo solo propone ediciones locales y nunca reformula el contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base francés) con cabeza de etiquetado de ediciones (2 214 etiquetas) y cabeza de detección de errores, estilo GECToR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Exportación fp32 en ONNX (no se documentan otras) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT base en versión francesa con case (Geotrend/bert-base-fr-cased) sobre el que se montan dos cabezas, una de etiquetado de ediciones con 2 214 etiquetas y otra de detección de errores. La inferencia es iterativa: se predicen etiquetas por token, se aplican las ediciones y se vuelve a etiquetar la frase hasta un máximo de cinco pasadas. Las etiquetas cubren operaciones como mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar terminación o restaurar un acento.

El entrenamiento es exclusivamente sintético, con 3 250 000 frases de tres fuentes: 1 500 000 de Wikipedia francesa (`wikimedia/wikipedia`, `20231101.fr`), 1 500 000 de los proceedings del Parlamento Europeo (Europarl v10, sesiones anteriores a junio de 2011) y 250 000 de Tatoeba. Las frases se corrompen con reglas de error escritas a mano para el francés, mayoritariamente un error por frase independientemente de su longitud, y cerca del 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Las listas de palabras usadas por las reglas se cuentan sobre el propio texto de entrenamiento: 3 408 adjetivos con sus cuatro formas, 980 verbos con singular y plural, y 828 más en imperfecto y pasado simple. Las reglas se validaron contra el texto limpio y se leyeron sobre frases reales antes de aplicarse.

## Capacidades

- Corrección de concordancia sujeto-verbo, incluso cuando el sujeto está lejos del verbo (`Les enfants joue` → `jouent`, `Le programme doivent changer` → `doit`).
- Corrección de la persona de `être` y `avoir` tras pronombre (`Nous est arrivés` → `sommes`, `Vous a raison` → `avez`).
- Concordancia de género y número en adjetivos y participios pasados, incluidos femeninos irregulares (`Les filles sont fatigué` → `fatiguées`, `La voiture était très vieux` → `vieille`).
- Corrección del género del artículo (`le voiture` → `la`, `dans la cadre` → `le`).
- Corrección del número verbal en tiempos pasados (`Les enfants mangeait` → `mangeaient`, `Le chien couraient` → `courait`).
- Contracción de preposiciones (`à le` → `au`, `de le` → `du`) y elisión (`le arbre` → `l'arbre`).
- Corrección de acentos ausentes o erróneos (`decisions` → `décisions`, `l'hotel` → `l'hôtel`, `inquiéte` → `inquiète`, `Voila` → `Voilà`).
- Desambiguación de homófonos que difieren por acento o letra (`a`/`à`, `ou`/`où`, `et`/`est`, `on`/`ont`).
- Detección de palabras y artículos duplicados (`la la porte`) y capitalización al inicio de frase.
- Salida con sugerencias posicionadas por carácter (`start`, `length`, `original`, `replacement`) para integrarlas en interfaces de edición.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Asistente de escritura en el navegador: el modelo se ejecuta en local sobre CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar errores en un editor web sin enviar el texto a un servidor.
- Corrección en procesadores de texto de escritorio: al ser un único archivo ONNX sin dependencia de GPU, puede empaquetarse en aplicaciones nativas para revisar concordancias y acentos mientras el usuario escribe.
- Revisión de textos administrativos y académicos en francés: el modelo está entrenado con Europarl y Wikipedia, registros con frases largas y argumentación, y detecta errores de concordancia incluso en frases de 40 palabras o más.
- Preprocesado de corpus franceses: antes de entrenar otros modelos o de indexar documentos, se puede pasar el corrector para normalizar acentos, elisiones y concordancias en textos de origen diverso.
- Herramientas de accesibilidad y aprendizaje de francés: las sugerencias con posición y reemplazo permiten mostrar al estudiante qué cambió y por qué, sin reescribir su frase.
- Integración en pipelines de CI para documentación: un paso de validación puede ejecutar el modelo sobre archivos Markdown o reStructuredText en francés y fallar si detecta errores de concordancia o acentos, usando la API de `quickstart.py`.
- Corrección de subtítulos y transcripciones: el corpus Europarl aporta registro oral y primera/segunda persona, útil para textos transcritos donde aparecen errores de persona verbal (`Vous a raison` → `avez`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está exportado a ONNX fp32 y está pensado para ejecutarse en CPU.
- GPU recomendadas: no se requieren; el modelo corre en CPU con ONNX Runtime. No se documentan requisitos de GPU.
- Cabe en GPU consumer: sí, al ser un BERT base en fp32; el tamaño del repo es de 1,7 GB, pero no se detalla el reparto entre pesos y otros artefactos.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` o el notebook de Colab), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con otros correctores gramaticales del francés. Como referencia cualitativa, el modelo se apoya en `Geotrend/bert-base-fr-cased` (Apache-2.0) y sigue el enfoque GECToR, pero no se aportan métricas frente a alternativas.

## Limitaciones y advertencias

- El modelo solo propone ediciones locales; no parafrasea ni reescribe el texto, por lo que no corrige problemas de estilo, estructura o coherencia global.
- Entrenamiento exclusivamente sintético: los errores se generan con reglas escritas a mano, lo que puede dejar fuera patrones de error reales no contemplados por esas reglas.
- Respeta las grafías que el francés admite de ambas formas desde 1990 (`connaitre`/`connaître`, `évènement`/`événement`), por lo que no unifica esas variantes.
- Solo soporta francés; no se documentan capacidades multilingües.
- No se documentan sesgos concretos, pero al entrenarse con Wikipedia, Europarl y Tatoeba hereda la distribución de esos corpus, con sobrerrepresentación de registro enciclopédico y parlamentario.
- Riesgo de alucinación: no se documenta; al ser un etiquetador de ediciones limitado a un vocabulario de etiquetas, el riesgo de generar contenido nuevo es bajo, pero no se aportan garantías formales.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los corpus de entrenamiento (Wikipedia, Europarl, Tatoeba) si se redistribuyen derivados.
- El modelo se actualiza por versiones etiquetadas; se recomienda fijar `revision="v2.1.0"` para reproducibilidad, ya que versiones anteriores permanecen disponibles bajo sus propias etiquetas.
- No se documentan limitaciones de longitud de contexto ni latencia, lo que dificulta planificar despliegues de alto volumen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-fr
- Versión etiquetada v2.1.0: https://huggingface.co/proofbird/gector-bert-fr/tree/v2.1.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-fr/blob/main/quickstart.ipynb
- Modelo base: https://huggingface.co/Geotrend/bert-base-fr-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Proofbird: https://proofbird.app
