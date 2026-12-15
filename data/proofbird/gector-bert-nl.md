# proofbird/gector-bert-nl

## Resumen
gector-bert-nl es un modelo de corrección gramatical del neerlandés desarrollado por Proofbird, pensado para ejecutarse en el dispositivo del usuario (on-device) sobre CPU. Se basa en BERTje (GroNLP/bert-base-dutch-cased) y sigue el enfoque GECToR de etiquetado de secuencias: en lugar de reescribir texto, predice una etiqueta de edición por token (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar terminación, restaurar diéresis) y aplica las ediciones en hasta cinco pasadas. El modelo se exporta a ONNX en fp32 y se publica para que cualquiera pueda inspeccionar qué se ejecuta en su máquina.

El modelo está orientado a la corrección de errores locales del neerlandés cotidiano y escrito: terminaciones d/t, concordancia sujeto-verbo, artículos de/het, demostrativos, pronombres relativos, adjetivos flexionados, als/dan tras comparativo, pronombres personales, jou/jouw y u/uw, compuestos escritos separados, diéresis, palabras duplicadas y mayúscula inicial. No parafrasea ni reescribe: solo propone ediciones puntuales.

Es relevante ahora porque muestra un patrón de corrección gramatical compacto, ejecutable sin GPU ni API, con datos sintéticos controlados y un ciclo de versionado explícito (v2.1.3, run 2026-11-30-1509), además de reconocer abiertamente errores pendientes que planea corregir en la siguiente versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTje, GroNLP/bert-base-dutch-cased) con cabeza de etiquetado de ediciones (665 etiquetas) y cabeza de detección de errores |
| Parametros totales | no disponible (no se indica el recuento exacto en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportación ONNX fp32; el repo ocupa 0,9 GB) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |
| Pipeline | token-classification |
| Modelo base | GroNLP/bert-base-dutch-cased |
| Version | v2.1.3 (run 2026-11-30-1509) |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento
El modelo es un etiquetador de secuencias estilo GECToR construido sobre el encoder BERTje. Sobre el encoder se sitúan dos cabezas: una de etiquetado con 665 etiquetas de edición y otra de detección de errores. El proceso de corrección es iterativo: para cada token se predice una etiqueta (mantener, borrar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas/minúsculas, cambiar la terminación de una palabra o restaurar una diéresis), se aplican las ediciones y se vuelve a etiquetar la frase hasta un máximo de cinco veces. El modelo nunca parafrasea; solo propone ediciones locales.

El entrenamiento utilizó exclusivamente datos sintéticos: 2 159 747 frases procedentes de tres fuentes (1 000 000 de frases de Wikipedia en neerlandés, wikimedia/wikipedia 20231101.nl; 1 000 000 de frases de los procedimientos del Parlamento Europeo, Europarl v7, sesiones de 1996 a mayo de 2011; y 159 747 frases de Tatoeba). El texto se corrompió con reglas de error escritas a mano para el neerlandés, normalmente un error por frase independientemente de su longitud, dejando alrededor del 10 % de las frases sin corromper para que el modelo aprenda a no tocar texto correcto. Cada regla se validó sobre texto real y se comprobó que no hubiera contradicciones en los datos de entrenamiento. Se aplicaron restricciones específicas: el número de un verbo solo se cambia cuando el sujeto aparece en posición de sujeto (nunca el objeto de una subordinada que termina en verbo, como en "omdat zij de kinderen helpen"), con frecuencia similar en ambas direcciones; de/het solo se corrige ante sustantivos cuyo género muestra el corpus; la diéresis solo se aplica a palabras de uso común; y nunca se edita un nombre propio. No se menciona en la información disponible el uso de RLHF, DPO ni datos reales anotados.

## Capacidades
- Corrección de terminaciones d/t en presente ("Ik vindt" → "vind", "Zij vind" → "vindt") y en participio pasado ("verstuurt" → "verstuurd").
- Corrección del sufijo de pretérito ("praate" → "praatte", "werkde" → "werkte").
- Concordancia sujeto-verbo en persona y número, en presente y pasado ("Hij werken" → "werkt", "De kinderen speelt" → "spelen", "Mijn ouders woonde" → "woonden", "Er is veel mensen" → "Er zijn").
- Artículos de/het ("het stoel" → "de stoel"), demostrativos ("Deze huis" → "Dit huis") y pronombres relativos ("het huis die" → "dat").
- Adjetivos flexionados ("een lief hond" → "een lieve hond", "het beslissend debat" → "het beslissende debat").
- als/dan tras comparativo ("groter als" → "dan") y pronombres personales ("Hun wonen" → "Zij wonen").
- Distinción jou/jouw y u/uw.
- Compuestos escritos separados ("tand arts" → "tandarts"), diéresis ("ideeen" → "ideeën"), palabras duplicadas y mayúscula al inicio de frase.
- Cobertura léxica amplia: cerca de 2 000 verbos, 6 000 sustantivos y 3 000 adjetivos contados en el texto de entrenamiento.
- Salida con sugerencias estructuradas: para cada edición devuelve posición de carácter en el texto original (start, length), texto original y reemplazo.
- Inferencia en CPU mediante ONNX Runtime, sin GPU ni clave de API.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido (no disponibles en la información proporcionada).

## Casos de uso
- Corrección ortográfica y gramatical en editores de texto o extensiones de navegador: el modelo devuelve sugerencias con posición y reemplazo, lo que permite subrayar el error y ofrecer la corrección al usuario sin reescribir el texto completo.
- Asistentes de escritura on-device: al ejecutarse en CPU con ONNX, puede integrarse en aplicaciones de escritorio o móviles que necesitan corrección en neerlandés sin enviar el texto a un servidor, lo que es relevante para privacidad.
- Revisión de textos administrativos o académicos en neerlandés: corrige concordancia, artículos y adjetivos flexionados, errores frecuentes en textos formales.
- Preprocesado de corpus neerlandeses: antes de alimentar un corpus a un sistema de búsqueda o análisis, el modelo puede normalizar errores locales (d/t, diéresis, compuestos separados) para mejorar la calidad del índice.
- Herramientas de aprendizaje de neerlandés para estudiantes: las sugerencias explican el cambio (original y reemplazo), lo que permite mostrar al estudiante por qué se corrige una forma verbal o un artículo.
- Integración en pipelines de revisión editorial: al ser un etiquetador local que no parafrasea, puede ejecutarse como paso previo a un revisor humano, marcando solo ediciones puntuales sin alterar el estilo del autor.
- Corrección de mensajes en aplicaciones de mensajería o formularios: la inferencia en CPU y el modelo compacto permiten corregir texto en tiempo real mientras el usuario escribe.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el modelo está exportado en ONNX fp32 y el repositorio ocupa 0,9 GB, por lo que la inferencia es en CPU y no requiere VRAM.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- Cabe en GPU consumer: no aplica para el despliegue previsto; en cualquier caso, el tamaño del repo (0,9 GB) es compatible con GPUs consumer si se ejecutara en ellas, aunque no es el escenario documentado.
- Opciones de despliegue: ONNX Runtime (documentado en el quickstart); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Dependencias del quickstart: onnxruntime, tokenizers y huggingface_hub.

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de corrección gramatical del neerlandés, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-nl | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Errores conocidos pendientes de corrección: la model card indica que esta versión falla en confusiones de palabras pequeñas que no vio en entrenamiento: die/dat, hun/hen, als/dan, na/naar, ons/onze, elk/elke y ander/andere.
- Maneja peor de lo debido la duplicación de una palabra al inicio de frase ("De de").
- Solo cubre neerlandés; no hay soporte multilingüe.
- Solo propone ediciones locales: no parafrasea ni reescribe, por lo que no corrige problemas de estilo, estructura o coherencia global.
- Entrenado exclusivamente con datos sintéticos generados por reglas; su cobertura depende de las reglas y del corpus utilizado (Wikipedia, Europarl, Tatoeba), lo que puede dejar fuera registros o dominios no representados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede proponer ediciones incorrectas en contextos ambiguos; la model card recomienda mostrar las sugerencias al usuario en lugar de aplicar cambios automáticamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base BERTje también es Apache 2.0 según la model card.
- La versión está fijada por tag (v2.1.3); versiones anteriores siguen disponibles bajo sus etiquetas, y se recomienda fijar la revisión con revision="v2.1.3".
- No se documentan sesgos específicos más allá de los derivados de las fuentes de entrenamiento (Wikipedia, Europarl, Tatoeba).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-nl
- Versión v2.1.3: https://huggingface.co/proofbird/gector-bert-nl/tree/v2.1.3
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-nl/blob/main/quickstart.ipynb
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTje: https://huggingface.co/GroNLP/bert-base-dutch-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Paper de referencia GECToR (arXiv 1912.09582): https://arxiv.org/abs/1912.09582
