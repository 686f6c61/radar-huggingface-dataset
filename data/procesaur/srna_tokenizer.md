# procesaur/Srna_tokenizer

## Resumen

Srna Tokenizer es un tokenizador especializado para el serbio, desarrollado por Mihailo Škorić (usuario `procesaur` en Hugging Face) en coautoría con Nikola Janković y Tanja Samardžić. No es un modelo de lenguaje completo, sino un componente de tokenización que aplica varias capas de normalización para igualar los alfabetos cirílico y latino del serbio, reduciendo la duplicación de tokens en el vocabulario y mejorando la compresión efectiva del texto.

El tokenizador cubre tres transformaciones principales: compresión de alfabeto (marcando fragmentos en cirílico con etiquetas `boc`/`eoc`), compresión de capitalización (etiqueta `cap` para la inicial mayúscula) y compresión de mayúsculas sostenidas (etiqueta `up`). Estas etiquetas permiten reconstruir el texto original durante la decodificación, de modo que una misma palabra en cirílico o latino, en minúscula o con mayúsculas, comparte representación base en el vocabulario.

El proyecto es relevante para quien entrene o adapte modelos de lenguaje en serbio, ya que reduce el tamaño efectivo del vocabulario necesario y facilita el aprendizaje al unificar variantes ortográficas. La licencia es Apache 2.0 y el repositorio ocupa 0.0 GB, lo que indica que solo contiene código y configuración del tokenizador, no pesos de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador de subpalabras con capas de normalización personalizadas (custom_code) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | serbio (sr) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de código; tamaño 0.0 GB) |

## Arquitectura y entrenamiento

Srna Tokenizer se implementa como un tokenizador de tipo `SrnaTokenizer` con código personalizado (`custom_code`), cargable mediante `AutoTokenizer` de Transformers con `trust_remote_code=True`. Su funcionamiento se basa en aplicar capas de normalización antes de la segmentación en subpalabras: compresión de alfabeto (etiquetas `boc`/`eoc` para delimitar fragmentos en cirílico), compresión de capitalización (etiqueta `cap`) y compresión de mayúsculas (etiqueta `up`). Estas capas preservan la información necesaria para reconstruir el texto original en la decodificación, evitando tokens separados para variantes como `Tekst` y `tekst`.

El tokenizador incluye listas de excepciones para dígrafos del serbio (`dž`, `lj`, `nj` y en casos especiales `dj`) con el fin de restaurar correctamente el cirílico, listas adoptadas del software Cirilizator. El repositorio declara el dataset `procesaur/sr-tokenizer-test` como referencia de pruebas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO, ya que no se trata de un modelo generativo.

## Capacidades

- Tokenización y detokenización del serbio en alfabeto cirílico y latino con reconstrucción exacta del texto original (la model card muestra `text==decoded` como `True`).
- Compresión de alfabeto: unifica cirílico y latino en el vocabulario marcando el fragmento con etiquetas `boc`/`eoc`.
- Compresión de capitalización: representa `Tekst` como etiqueta `cap` más `tekst`, evitando tokens duplicados.
- Compresión de mayúsculas sostenidas: representa `TEKST` como etiqueta `up` más `tekst`, evitando la fragmentación en caracteres sueltos.
- Opciones de configuración: `case_compression`, `script_compression` y `omit_tags` permiten desactivar capas o eliminar las etiquetas de la salida.
- Restauración de cirílico con listas de excepciones para dígrafos del serbio.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en serbio: el tokenizador reduce la duplicación de tokens entre cirílico y latino, liberando espacio en el vocabulario para vocabulario específico del dominio y mejorando la compresión del corpus.
- Adaptación de modelos existentes al serbio: la model card indica que se puede adaptar un tokenizador o modelo existente; en ese caso recomienda desactivar la compresión de capitalización y mayúsculas si no se va a hacer fine-tuning del modelo.
- Normalización de corpus mixtos cirílico-latino: útil en pipelines de preprocesamiento de textos serbios que mezclan ambos alfabetos, ya que unifica la representación sin perder la información de alfabeto.
- Sistemas de búsqueda y recuperación de información en serbio: al compartir representación entre variantes ortográficas, mejora la coincidencia de términos entre documentos escritos en cirílico y en latino.
- Análisis de textos con mayúsculas sostenidas: la compresión `up` evita la fragmentación en caracteres de titulares o énfasis, manteniendo la capacidad de reconstruir el original.
- Evaluación y pruebas de tokenización: el dataset `procesaur/sr-tokenizer-test` sirve como referencia para validar la reconstrucción exacta (`text==decoded`) en pipelines de control de calidad.
- Preprocesamiento para clasificación de texto o etiquetado en serbio: la reducción de redundancia en el vocabulario puede simplificar el espacio de características en tareas supervisadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un tokenizador basado en código Python, ejecutable en CPU.
- VRAM estimada para inferencia: no aplica (0 GB de pesos; el repositorio ocupa 0.0 GB).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin acelerador.
- Opciones de despliegue: biblioteca Transformers de Hugging Face con `AutoTokenizer` y `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Idioma | Normalización de alfabeto | Compresión de mayúsculas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Srna Tokenizer | serbio | sí (cirílico/latino con etiquetas) | sí (`cap`, `up`) | Apache 2.0 | Hugging Face |
| Tokenizadores BPE genéricos (p. ej. los de modelos multilingües) | multilingüe | no específica para serbio | no | variable según modelo | Hugging Face |
| Tokenizadores específicos para serbio de modelos locales | serbio | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros tokenizadores específicos para serbio en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- La restauración del cirílico es una tarea compleja y depende de listas de excepciones para dígrafos (`dž`, `lj`, `nj` y en casos especiales `dj`); errores en esas listas pueden producir reconstrucciones incorrectas.
- La model card advierte que, al adaptar tokenizadores o modelos existentes, se recomienda desactivar la compresión de capitalización y mayúsculas si no se realiza fine-tuning del modelo.
- Solo cubre el serbio; no está pensado para otros idiomas ni para texto multilingüe.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- El uso de `trust_remote_code=True` implica ejecutar código del autor del repositorio; conviene revisar el código antes de desplegarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte.
- No se han publicado métricas de compresión, cobertura de vocabulario ni evaluaciones comparativas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/procesaur/Srna_tokenizer
- Perfil del autor: https://huggingface.co/procesaur
- Dataset de pruebas: https://huggingface.co/datasets/procesaur/sr-tokenizer-test
- Software Cirilizator (listas de excepciones para dígrafos): https://github.com/turanjanin/cirilizator/
- Cita académica (BibTeX en la model card): Škorić, Mihailo; Janković, Nikola; Samardžić, Tanja (2026), entrada `skoric2026:llmtokenizers` (el texto de la cita está truncado en la información disponible).
