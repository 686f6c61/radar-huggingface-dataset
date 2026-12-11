# proofbird/gector-bert-fr

## Resumen

`gector-bert-fr` es un modelo de corrección gramatical del francés desarrollado por Proofbird, pensado para ejecutarse en el dispositivo del usuario (on-device) sobre CPU. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder `Geotrend/bert-base-fr-cased`, exportado a ONNX en fp32, que predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación o restaurar acento) en lugar de reescribir el texto. Es el motor gramatical de la aplicación de escritura Proofbird y se publica para que cualquiera pueda inspeccionar lo que se ejecuta en su máquina.

El modelo aborda la corrección de errores gramaticales locales en francés: concordancia sujeto-verbo (incluso con sujetos alejados del verbo), concordancia de género y número en adjetivos y participios, elección del artículo, número verbal en pasados, preposiciones contractas (`à le` → `au`), elisión, acentos, homófonos que difieren por un acento o una letra y mayúsculas iniciales. No parafrasea: solo propone ediciones locales, lo que lo hace adecuado para interfaces de subrayado y sugerencia.

La versión publicada es la 2.1.1 (run `2026-12-06-2115`), con licencia Apache-2.0, un tamaño de repositorio de 1,7 GB y un pipeline de `token-classification`. Es relevante para quien necesite corrección ortográfica y gramatical francesa de baja latencia, sin GPU ni clave de API, integrable en editores, correctores de escritorio o extensiones de navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT con cabeza de etiquetado de ediciones y cabeza de detección de errores (estilo GECToR) |
| Parametros totales | no disponible (base: `Geotrend/bert-base-fr-cased`, reducción francesa de mBERT) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (export publicado en ONNX fp32) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32); repositorio de 1,7 GB |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT (`Geotrend/bert-base-fr-cased`, la reducción francesa de multilingual BERT) sobre el que se montan dos cabezas, una de etiquetado con 2 214 etiquetas de edición y otra de detección de errores. En inferencia, el tagger predice una etiqueta por token, las ediciones se aplican y la frase se re-etiqueta hasta cinco veces, de modo que el modelo solo propone ediciones locales y nunca parafrasea. La exportación es a ONNX fp32 para ejecución en CPU con ONNX Runtime.

El entrenamiento es exclusivamente sintético, con 3 250 000 frases de tres fuentes: 1 500 000 de Wikipedia francesa (`wikimedia/wikipedia`, `20231101.fr`), 1 500 000 de los procedimientos del Parlamento Europeo (Europarl v10, sesiones anteriores a junio de 2011, que aportan primera y segunda persona, preguntas, argumentación y frases largas) y 250 000 de Tatoeba (francés cotidiano). Las frases se corrompen con reglas de error francesas escritas a mano, en su mayoría con un error por frase independientemente de su longitud, y cerca del 10 % se dejan limpias para que el modelo aprenda a no tocar texto correcto. Cada regla se validó contra el texto limpio y se leyó sobre frases reales antes de aplicarse; las listas de palabras se cuentan sobre el propio texto de entrenamiento (3 408 adjetivos con sus cuatro formas, 980 verbos con singular y plural, 828 más en imperfecto y pasado simple). Se tratan como adjetivos solo palabras que el texto muestra como tales, el número verbal solo se cambia contra un sujeto visible (nunca tras `qui` ni justo después de un auxiliar) y con tanta frecuencia de plural a singular como al contrario.

## Capacidades

- Corrección de concordancia sujeto-verbo, incluida la que se produce con el sujeto alejado del verbo (`Les enfants joue` → `jouent`, `Le programme doivent changer` → `doit`).
- Corrección de la persona de `être` y `avoir` tras pronombre (`Nous est arrivés` → `sommes`, `Vous a raison` → `avez`).
- Concordancia de género y número en adjetivos y participios pasados, incluidos femeninos irregulares (`La voiture était très vieux` → `vieille`).
- Corrección del género del artículo (`le voiture` → `la`, `dans la cadre` → `le`).
- Corrección del número verbal en tiempos de pasado (`Les enfants mangeait` → `mangeaient`).
- Contracción de preposiciones (`à le` → `au`, `de le` → `du`) y elisión (`le arbre` → `l'arbre`).
- Restauración y corrección de acentos (`decisions` → `décisions`, `l'hotel` → `l'hôtel`, `inquiéte` → `inquiète`, `Voila` → `Voilà`).
- Resolución de homófonos que difieren por acento o letra (`a`/`à`, `ou`/`où`, `et`/`est`, `on`/`ont`).
- Detección de palabras y artículos duplicados (`la la porte`) y capitalización al inicio de frase.
- Salida con sugerencias posicionadas por carácter (`start`, `length`, `original`, `replacement`), apta para subrayado e inserción de correcciones.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un corrector gramatical especializado.
- Capacidad multilingüe limitada al francés.

## Casos de uso

- Corrección en tiempo real dentro de un editor de texto o procesador de documentos: el modelo se ejecuta en CPU con ONNX Runtime y devuelve sugerencias con posición de carácter, de modo que la interfaz puede subrayar y ofrecer el reemplazo sin salir del dispositivo.
- Extensión de navegador para escribir en francés: al ser on-device y sin clave de API, permite corregir formularios, correos web y redes sociales sin enviar el texto a un servidor, lo que reduce el riesgo de privacidad.
- Aplicación de escritorio de asistencia a la escritura (el caso de Proofbird): integración del tagger para revisar borradores y mostrar sugerencias locales de concordancia y acentos.
- Revisión de textos administrativos y académicos en francés: el entrenamiento con Europarl aporta registro argumentativo y frases largas, útil para detectar concordancias en documentos extensos.
- Preprocesado de corpus franceses antes de tareas posteriores de NLP: limpieza de errores de concordancia y acentos en textos de usuarios antes de indexar, clasificar o traducir.
- Herramienta de aprendizaje de francés: las sugerencias con `original` y `replacement` permiten explicar el error concreto (por ejemplo, concordancia de participio) en lugar de reescribir la frase.
- Filtro de calidad en pipelines de datos: descarte o marcado de frases con errores gramaticales detectados por la cabeza de detección de errores antes de alimentar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 y está diseñado para ejecutarse sin GPU mediante ONNX Runtime.
- VRAM estimada: no aplica en el escenario objetivo (CPU); no se dispone de cifras de memoria para una ejecución en GPU.
- GPU recomendadas: no disponible; el diseño no requiere GPU.
- Cabe en GPU de consumo: sí, en principio, al ser un BERT base, aunque no se publican requisitos ni cifras de memoria.
- Opciones de despliegue: ONNX Runtime (vía `quickstart.py` del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| `proofbird/gector-bert-fr` | no disponible (base BERT) | no disponible | Apache-2.0 | GECToR ONNX on-device, francés |
| Alternativas GECToR para francés | no disponible | no disponible | no disponible | no disponible |
| Correctores gramaticales comerciales | no disponible | no disponible | propietaria | no disponible |

## Limitaciones y advertencias

- Solo corrige francés; no hay soporte multilingüe.
- Es un corrector de ediciones locales: no parafrasea ni reescribe, por lo que no corrige problemas de estilo, estructura o coherencia global.
- Entrenamiento exclusivamente sintético con reglas escritas a mano; los errores no cubiertos por esas reglas pueden no detectarse.
- Riesgo de falsos positivos en texto correcto, aunque el 10 % de frases limpias en el entrenamiento busca mitigarlo.
- Respeta las grafías que el francés admite de ambas formas desde 1990 (`connaitre`/`connaître`, `évènement`/`événement`), de modo que no señalará esas variantes.
- No se publican métricas de precisión, recall ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- No se documentan sesgos específicos; al entrenar con Wikipedia, Europarl y Tatoeba, puede heredar sesgos de registro y de dominio de esas fuentes.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar el aviso de licencia y verificar las condiciones de los datos de entrenamiento de las fuentes citadas.
- El repositorio ocupa 1,7 GB; conviene fijar la revisión `v2.1.1` para reproducibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-fr
- Versión fijada v2.1.1: https://huggingface.co/proofbird/gector-bert-fr/tree/v2.1.1
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-fr/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/Geotrend/bert-base-fr-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
