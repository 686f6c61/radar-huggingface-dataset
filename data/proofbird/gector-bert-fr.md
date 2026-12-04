# proofbird/gector-bert-fr

## Resumen

gector-bert-fr es un modelo de correccion gramatical del frances desarrollado por Proofbird, un asistente de escritura que funciona en local. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder Geotrend/bert-base-fr-cased, la reduccion francesa de mBERT. En lugar de reescribir texto, el modelo predice para cada token una etiqueta de edicion (mantener, borrar, reemplazar, anadir, cambiar mayusculas, cambiar terminacion o restaurar acento) y aplica las ediciones de forma iterativa hasta cinco veces. Esta publicado en ONNX fp32 para ejecutarse en CPU, sin GPU ni clave de API, con el objetivo declarado de que cualquiera pueda inspeccionar lo que corre en su maquina.

El modelo forma parte de la version 2.0.0 de Proofbird (receta de noviembre de 2026) y se entrena exclusivamente con datos sinteticos: 3 250 000 frases procedentes de Wikipedia francesa, actas del Parlamento Europeo y Tatoeba, corrompidas mediante reglas de error escritas a mano, en su mayoria con un error por frase y dejando alrededor del 10 % limpias para que el modelo aprenda a no tocar texto correcto.

Su relevancia actual radica en el nicho: correccion gramatical francesa de baja latencia, ejecutable en el dispositivo, con una licencia Apache-2.0 permisiva y una salida estructurada de sugerencias (posicion, longitud, original y reemplazo) facil de integrar en interfaces de edicion. No es un modelo generativo ni un parafraseador: su alcance son las ediciones locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (Geotrend/bert-base-fr-cased) con cabeza de etiquetado de 1 995 etiquetas de edicion y cabeza de deteccion de errores, estilo GECToR |
| Parametros totales | no disponible (repo de 1,3 GB, mayoritariamente pesos ONNX fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (encoder BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (exportacion fp32 en ONNX) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT base en frances al que se anaden dos cabezas, una de etiquetado con 1 995 etiquetas de edicion y otra de deteccion de errores. La inferencia es iterativa: se etiqueta la frase, se aplican las ediciones propuestas y se vuelve a etiquetar hasta cinco veces. Las ediciones son estrictamente locales (mantener, borrar, reemplazar por una palabra, anadir una palabra, cambiar mayusculas, cambiar terminacion, restaurar acento), de modo que el modelo nunca parafrasea ni reescribe oraciones completas. El export es ONNX fp32 para CPU.

El entrenamiento usa solo datos sinteticos: 1 500 000 frases de Wikipedia francesa (20231101.fr), 1 500 000 frases de Europarl v10 (sesiones anteriores a junio de 2011, con registro oral, primera y segunda persona y frases largas) y 250 000 frases de Tatoeba. Las corrupciones se generan con reglas de error francesas escritas a mano, en su mayoria una por frase independientemente de su longitud, y cerca del 10 % de las frases quedan limpias. Las reglas se validaron contra texto limpio y se leyeron sobre frases reales: se usa un lexico de 2 314 adjetivos construido a partir del corpus para decidir cuando una palabra es adjetivo, no se cambia el numero de un verbo tras "qui", no se intercambia el genero de un articulo cuando ambos son correctos en frances y no se marca como error una grafia que el frances admite de las dos formas. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Correccion de concordancia sujeto-verbo, incluso con sujeto nominal alejado del verbo.
- Concordancia de persona en "etre" y "avoir" tras pronombre.
- Concordancia de genero y numero en adjetivos y participios pasados, incluidos femeninos irregulares.
- Correccion del genero del articulo y de preposiciones contractas ("a le" a "au", "de le" a "du").
- Elision ("le arbre" a "l'arbre").
- Acentos faltantes o incorrectos, homofonos que se distinguen por acento o letra, palabras o articulos duplicados y mayusculas al inicio de frase.
- Deteccion de errores en frases largas (40 palabras o mas) con una tasa cercana a la de frases cortas.
- Salida estructurada de sugerencias con posicion de caracter, longitud, original y reemplazo.
- Ejecucion en CPU via ONNX Runtime, sin GPU ni clave de API.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; no es un modelo generativo.

## Casos de uso

- Asistente de escritura en el navegador: el modelo se ejecuta en ONNX Runtime sobre CPU y devuelve sugerencias con posiciones de caracter, lo que permite subrayar el error y ofrecer el reemplazo directamente en un editor web sin enviar texto a un servidor.
- Revision de correos y mensajes profesionales en frances: corrige concordancias, acentos y homofonos frecuentes ("a"/"a", "ou"/"ou", "et"/"est") en textos de registro formal o semiformal.
- Procesamiento por lotes de documentacion: al ser un modelo pequeno y de CPU, puede aplicarse a grandes volumenes de texto para detectar y corregir errores locales antes de publicar o indexar contenido.
- Preprocesado para pipelines de NLP: normalizar acentos, elisiones y concordancias antes de alimentar un sistema de traduccion, busqueda o analisis, reduciendo ruido ortografico en la entrada.
- Herramienta de aprendizaje de frances: mostrar al estudiante la sugerencia concreta (original y reemplazo) sin reescribir su frase, lo que encaja con un enfoque pedagogico de correccion puntual.
- Extension de navegador o teclado movil: el formato ONNX fp32 y la ausencia de dependencia de GPU permiten integrarlo en entornos de escritorio o moviles con recursos limitados.
- Control de calidad editorial en medios: detectar errores de concordancia y acentuacion en articulos antes de su publicacion, con bajo coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU via ONNX Runtime; no requiere GPU.
- Repo de 1,3 GB en fp32, mayoritariamente pesos ONNX; la RAM necesaria para cargar el modelo es del orden de ese tamano mas el overhead de ONNX Runtime.
- Cabe en cualquier equipo de consumo actual, incluidos portatiles sin GPU dedicada.
- Despliegue recomendado: ONNX Runtime (Python, JavaScript o C++ segun plataforma); el quickstart oficial usa onnxruntime, tokenizers y huggingface_hub.
- No se documentan latencia ni throughput concretos en la informacion disponible.
- El modelo aplica hasta cinco pasadas de etiquetado por frase, lo que multiplica el coste de inferencia respecto a una sola pasada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de correccion gramatical francesa.

## Limitaciones y advertencias

- Modelo exclusivamente para frances; no soporta otros idiomas.
- Entrenado solo con datos sinteticos: los errores reales no representados por las reglas de corrupcion pueden no detectarse.
- Solo propone ediciones locales; no parafrasea ni reescribe oraciones, por lo que no corrige problemas de estilo, estructura o coherencia global.
- Respeta las grafias que el frances admite de las dos formas desde 1990, de modo que no marcara como error variantes como "connaitre"/"connaitre".
- Riesgo de falsos positivos en contextos ambiguos no cubiertos por las reglas de validacion (por ejemplo, concordancias con sujetos complejos).
- No se documentan sesgos especificos ni evaluaciones de robustez en la model card.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; conviene revisar los terminos de los corpus de origen (Wikipedia, Europarl, Tatoeba) si se redistribuyen datos derivados.
- La version 2.0.0 renumera los archivos de la 1.5.2; para produccion conviene fijar la revision con `revision="v2.0.0"`.
- No hay datos publicados de benchmarks, latencia ni consumo de memoria, lo que dificulta comparar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-fr
- Tag de la version 2.0.0: https://huggingface.co/proofbird/gector-bert-fr/tree/v2.0.0
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-fr/blob/main/quickstart.ipynb
- Sitio de Proofbird: https://proofbird.app
- Modelo base: https://huggingface.co/Geotrend/bert-base-fr-cased
- Dataset de Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
