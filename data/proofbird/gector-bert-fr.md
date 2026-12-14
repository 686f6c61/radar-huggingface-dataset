# proofbird/gector-bert-fr

## Resumen

`gector-bert-fr` es un modelo de corrección gramatical del francés desarrollado por Proofbird, pensado para ejecutarse en local (on-device) sobre CPU. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder `Geotrend/bert-base-fr-cased` (la reducción francesa de mBERT), al que se le añaden dos cabezas: una de etiquetado de ediciones con 2.214 etiquetas y otra de detección de errores. El modelo no reescribe ni parafrasea: predice una edición local por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar acento) y aplica esas ediciones de forma iterativa hasta cinco pasadas.

El modelo resuelve el problema de la corrección gramatical y ortográfica en francés en entornos donde no hay GPU ni conexión a la nube: se distribuye en formato ONNX fp32 y se ejecuta con ONNX Runtime en CPU. Forma parte de Proofbird, un asistente de escritura que funciona allí donde el usuario escribe, y se publica para que cualquiera pueda inspeccionar qué se ejecuta en su máquina.

La versión actual es la 2.1.3 (run `2026-12-06-2115`), con licencia Apache-2.0 y un tamaño de repositorio de 1,7 GB. Está entrenado exclusivamente con datos sintéticos (3,25 millones de frases) y solo soporta francés. Es relevante ahora porque ofrece corrección gramatical francesa de calidad en local, sin API key ni GPU, un caso de uso poco cubierto por los modelos generativos de corrección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) con cabezas de etiquetado de ediciones estilo GECToR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (exportación ONNX); no se documentan otras |
| Idiomas soportados | francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT base en versión francesa con cased (`Geotrend/bert-base-fr-cased`, Apache-2.0) sobre el que se montan una cabeza de etiquetado con 2.214 etiquetas de edición y una cabeza de detección de errores. En lugar de generar texto nuevo, el modelo predice para cada token una etiqueta de edición (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la terminación, restaurar un acento). Las ediciones se aplican y la frase se reetiqueta hasta cinco veces, de modo que el modelo solo propone cambios locales y nunca parafrasea.

El entrenamiento es exclusivamente sintético, con 3,25 millones de frases de tres fuentes: 1,5 millones de frases de Wikipedia francesa (`wikimedia/wikipedia`, `20231101.fr`), 1,5 millones de los proceedings del Parlamento Europeo (Europarl v10, sesiones anteriores a junio de 2011), que aportan primera y segunda persona, preguntas y argumentación, y 250.000 frases de Tatoeba con francés cotidiano. Las frases se corrompieron con reglas de error escritas a mano para el francés, en su mayoría un error por frase independientemente de su longitud, y alrededor del 10 % se dejaron limpias para que el modelo aprenda a no tocar texto correcto.

## Capacidades

- Corrección de concordancia sujeto-verbo, incluso con sujeto nominal alejado del verbo (`Les enfants joue` → `jouent`, `La Commission font` → `fait`).
- Corrección de la persona de `être` y `avoir` tras pronombre (`Nous est arrivés` → `sommes`, `Vous a raison` → `avez`).
- Concordancia de género y número en adjetivos y participios pasados, incluidos femeninos irregulares (`La voiture était très vieux` → `vieille`).
- Corrección del género del artículo (`le voiture` → `la`, `dans la cadre` → `le`).
- Corrección del número verbal en tiempos pasados (`Les enfants mangeait` → `mangeaient`, `Le chien couraient` → `courait`).
- Contracción de preposiciones (`à le` → `au`, `de le` → `du`) y elisión (`le arbre` → `l'arbre`).
- Restauración y corrección de acentos (`decisions` → `décisions`, `l'hotel` → `l'hôtel`, `inquiéte` → `inquiète`, `Voila` → `Voilà`).
- Desambiguación de homófonos que difieren por acento o letra (`a`/`à`, `ou`/`où`, `et`/`est`, `on`/`ont`).
- Detección de palabras y artículos duplicados (`la la porte`).
- Capitalización al inicio de frase.
- Devuelve sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, aptas para subrayar y ofrecer la corrección en una interfaz.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un etiquetador de tokens, no un modelo generativo.

## Casos de uso

- Corrección ortográfica y gramatical en el navegador o en el editor: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posiciones de carácter, de modo que un editor puede subrayar el error y ofrecer el reemplazo sin enviar el texto a un servidor.
- Asistentes de escritura en local para procesadores de texto y clientes de correo: al no requerir GPU ni API key, puede integrarse en aplicaciones de escritorio que necesitan funcionar sin conexión y sin coste por inferencia.
- Revisión de textos administrativos y jurídicos en francés: maneja bien la concordancia con sujetos nominales alejados del verbo (`La Commission font` → `fait`), frecuente en registros formales y frases largas.
- Preprocesado de corpus franceses: al dejar intactas las grafías que el francés admite desde 1990 (`connaitre`/`connaître`), sirve para normalizar errores reales sin imponer una variante ortográfica.
- Herramientas de aprendizaje de francés: las sugerencias con posición y reemplazo permiten mostrar al estudiante qué cambió y por qué, útil en ejercicios de escritura guiada.
- Filtrado de calidad en pipelines de datos: como etiquetador de errores puede marcar frases sospechosas en corpus web antes de entrenar otros modelos, ejecutándose en CPU a bajo coste.
- Corrección en aplicaciones móviles o de borde: el formato ONNX fp32 y la ausencia de dependencia de GPU lo hacen desplegable en entornos con recursos limitados, aunque el tamaño del repositorio (1,7 GB) condiciona el empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comprobaciones cualitativas sobre texto no visto (por ejemplo, que detecta un único error en frases de 40 palabras o más casi con la misma frecuencia que en frases cortas), pero no ofrece cifras de MMLU, HumanEval, GSM8K ni métricas de corrección gramatical como F0.5 o GLEU.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 y está diseñado para ejecutarse con ONNX Runtime sin GPU ni API key.
- VRAM estimada: no aplica en el despliegue previsto (CPU); en caso de cargarse en GPU, el tamaño del repositorio (1,7 GB) da una idea del orden de magnitud de la memoria necesaria, aunque no se documenta una cifra exacta.
- GPU recomendadas: no disponibles; el modelo no está pensado para GPU.
- Cabe en GPU de consumo: sí, por tamaño, aunque el objetivo declarado es la ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un etiquetador ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros correctores gramaticales franceses (por ejemplo, modelos GECToR o seq2seq para francés), por lo que no es posible establecer una comparativa rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Solo soporta francés; no está entrenado para otros idiomas.
- Errores conocidos y documentados por el autor: no detecta confusiones de palabras pequeñas que no aparecieron en el entrenamiento, como posesivos (`mon`/`ma`, `son`/`sa`, `leur`/`leurs`), `ce`/`cette`/`cet`, `tout`/`toute`, `aucun`/`aucune`, `du`/`de`, `au`/`à`, `au`/`aux`, `ces`/`ses`, ni la concordancia de participios (`fait`/`faite`/`faits`). También maneja peor de lo deseable una palabra repetida al inicio de frase (`Le le`).
- Hay un reentrenamiento planificado para cubrir esos casos; hasta que se publique, esta versión queda como está.
- El entrenamiento es exclusivamente sintético, con corrupción mediante reglas escritas a mano; esto puede dejar sin cubrir errores reales que las reglas no modelan.
- Al ser un etiquetador de ediciones locales, no parafrasea ni reescribe frases; no corrige problemas de estilo, estructura o coherencia global.
- Riesgo de alucinación bajo en el sentido generativo, pero puede proponer ediciones incorrectas en contextos ambiguos; las sugerencias incluyen posición y reemplazo para que la interfaz permita aceptarlas o rechazarlas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (`Geotrend/bert-base-fr-cased`, también Apache-2.0) y de los datasets empleados (Wikipedia, Europarl, Tatoeba) si se redistribuye.
- El tamaño del repositorio (1,7 GB) puede ser elevado para despliegues móviles o de borde; no se documentan cuantizaciones alternativas.
- No se documentan sesgos específicos; al entrenarse con Wikipedia, Europarl y Tatoeba, puede heredar sesgos de registro y de dominio de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-fr
- Versión fijada v2.1.3: https://huggingface.co/proofbird/gector-bert-fr/tree/v2.1.3
- Aplicación Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/Geotrend/bert-base-fr-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-fr/blob/main/quickstart.ipynb
