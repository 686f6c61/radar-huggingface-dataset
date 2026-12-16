# touati-kamel/darja-tokenizer-50m

## Resumen

Darja-Tokenizer-50M es un tokenizador byte-level BPE entrenado desde cero sobre el corpus Algerian Darja Corpus por el autor touati-kamel. No es un modelo de lenguaje generativo, sino un artefacto de tokenizacion especializado en darja argelina (dziri), la variante dialectal del arabe hablada en Argelia, que mezcla escritura arabe, arabizi (transliteracion latina con digitos como 3, 7, 9) y code-switching con frances e ingles. Su vocabulario es de 24.000 tokens y su proposito es eliminar la fragmentacion excesiva que sufren los tokenizadores multilingues genericos (LLaMA-3, Qwen2.5, Mistral) cuando se aplican a este dialecto.

El tokenizador es el companero oficial del modelo Darja-GPT-50M y esta disenado para reducir la "fertilidad" (tokens por palabra) en un 38,6% frente a Qwen2.5, segun los datos de la model card. Al emplear byte-level BPE sobre bytes UTF-8 crudos, garantiza cero tokens desconocidos (`<unk>`) en cualquier mezcla de escrituras, lo que resulta critico para conversaciones reales en darja donde el cambio de alfabeto es constante.

Es relevante porque los dialectos arabes de bajos recursos suelen quedar mal cubiertos por los tokenizadores de los grandes modelos, inflando las secuencias entre un 50% y un 100% y desperdiciando ventana de contexto. Un tokenizador especifico como este permite a modelos compactos (como el propio Darja-GPT-50M) aprovechar mucho mejor un presupuesto de contexto reducido, como 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de red neuronal) |
| Parametros totales | No aplica (tokenizador; el modelo asociado Darja-GPT-50M tiene 50M) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica al tokenizador (el modelo asociado usa 1.024 tokens) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Arabe (ar), con foco en darja argelina, arabizi y code-switching frances/ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de Hugging Face `transformers` (vocabulario y merges BPE); no son pesos safetensors ni GGUF |
| Tamano de vocabulario | 24.000 tokens |
| Pipeline | feature-extraction |
| Libreria | transformers |
| Dataset de entrenamiento | touati-kamel/algerian-darja-corpus |

## Arquitectura y entrenamiento

El tokenizador emplea byte-level Byte-Pair Encoding (BPE), una variante que opera sobre bytes UTF-8 en lugar de caracteres Unicode. Esto le permite representar cualquier secuencia de texto sin tokens desconocidos, algo especialmente util en darja, donde coexisten caracteres arabes, digitos arabizi y letras latinas con diacriticos del frances. El vocabulario final es de 24.000 tokens, un tamano compacto pensado para acompanar a un modelo de 50M de parametros.

El entrenamiento se realizo sobre el Algerian Darja Corpus, que segun la model card contiene 11.151 documentos y 34.336.366 palabras (186.106.376 caracteres), distribuidos en dominios etiquetados como `<cooking>`, `<general>`, `<podcast>`, `<sports>`, `<story>` y `<tech>`. La model card describe un proceso de validacion con 5 folds estratificados por dominio (`StratifiedGroupKFold`) y proteccion contra duplicados cercanos, de modo que la familia de tokenizadores personalizados se evaluo estrictamente out-of-fold, sin solapamiento entre entrenamiento y prueba. El artefacto publicado se verifico ademas sobre 335 documentos estrictamente reservados (1.013.800 palabras), obteniendo una fertilidad de 1,474 (6,625 bytes por token, 0,00% UNK), coherente con la media out-of-fold de 1,476.

La model card menciona tambien etiquetas de control de dominio y un proceso de `TemplateProcessing` para el manejo automatizado de fronteras, ademas de una justificacion de fusion de tokens orientada a preservar prefijos coloquiales como `غادي`, `رانا` o la construccion `ما...ش`.

## Capacidades

- Tokenizacion eficiente de texto en darja argelina escrita en caracteres arabes.
- Manejo nativo de arabizi (transliteracion latina con digitos como 3, 7, 9) sin tokens desconocidos.
- Soporte de code-switching entre arabe, frances e ingles en una misma frase.
- Cero tokens `<unk>` gracias a la codificacion a nivel de byte.
- Reduccion de la fertilidad (tokens por palabra) frente a tokenizadores multilingues genericos, segun la model card un 38,6% menos que Qwen2.5.
- Etiquetas de control de dominio para segmentar el texto por tematica (`<cooking>`, `<general>`, `<podcast>`, `<sports>`, `<story>`, `<tech>`).
- Compatible con la libreria `transformers` y con el pipeline `feature-extraction`.
- No genera texto, no razona, no hace tool calling ni soporta agentes: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en darja: usar este tokenizador como base para modelos compactos (como Darja-GPT-50M) que necesitan exprimir al maximo una ventana de contexto reducida, evitando la fragmentacion excesiva que imponen los tokenizadores multilingues.
- Preprocesamiento de corpus dialectales: tokenizar grandes volumenes de texto argelino mixto (arabe, arabizi, frances) para tareas de analisis, indexacion o clasificacion sin perder informacion por tokens desconocidos.
- Sistemas de atencion al cliente en dialecto argelino: tokenizar conversaciones reales donde el usuario alterna alfabetos, garantizando que el texto llegue integro al modelo y no se fragmente en exceso.
- Clasificacion de textos por dominio: aprovechar las etiquetas de control de dominio para segmentar y categorizar documentos del corpus en cocina, deportes, tecnologia, relatos, podcasts o general.
- Investigacion en eficiencia de tokenizacion: emplear el tokenizador como referencia en estudios comparativos de fertilidad y bytes por token frente a otros tokenizadores arabes y multilingues.
- Pipelines de extraccion de caracteristicas: integrar el tokenizador en flujos de `feature-extraction` para alimentar modelos encoder o clasificadores sobre texto en darja.
- Normalizacion y analisis de arabizi: procesar publicaciones en redes sociales donde el argelino se escribe en alfabeto latino con digitos, sin perder cobertura por caracteres fuera de vocabulario.

## Benchmarks y rendimiento

La model card incluye una comparativa de fertilidad sobre el corpus completo (11.151 documentos, sin fuga de datos) frente a 30 tokenizadores de pesos abiertos. La tabla mostrada en la informacion proporcionada esta truncada, por lo que solo se reproducen las filas disponibles:

| Tokenizador | Rol / Arquitectura | Vocab | Fertilidad (menor mejor) | Bytes/token | UNK % | Diferencia vs. el nuestro (IC 95%) | Tie Tier |
|---|---|---|---|---|---|---|---|
| alger-ia/dziribert | Encoder (WordPiece darija) | 50.000 | 1,448 | 6,68 | 0,01% | -0,8% [-1,0%, -0,6%] | T1 |
| SI2M-Lab/DarijaBERT | Encoder (WordPiece darija) | 80.000 | 1,450 | 6,67 | 0,00% | -0,7% [-0,9%, -0,5%] | T1 |
| Custom Darja 24K BPE (5-fold OOF) | Decoder BPE personalizado | 24.000 | 1,459 | 6,62 | 0,00% | Baseline (5-fold OOF) | T2 |
| UBC-NLP/MARBERT | Encoder (WordPiece dialectal) | 100.000 | 1,464 | 6,60 | 0,09% | (truncado) | (truncado) |

El artefacto publicado (`touati-kamel/darja-tokenizer-50m-conditioned`) obtuvo 1,474 de fertilidad, 6,625 bytes por token y 0,00% de UNK sobre los 335 documentos reservados. La model card cita ademas una reduccion de fertilidad del 38,6% frente a Qwen2.5, aunque la fila correspondiente no aparece en el fragmento disponible.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; un tokenizador no requiere GPU y se ejecuta en CPU con consumo de memoria del orden de decenas de megabytes (vocabulario de 24.000 tokens y tabla de merges).
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: libreria `transformers` (clase de tokenizador rapida), integrable en pipelines de entrenamiento e inferencia; tambien puede exportarse a formatos compatibles con otros frameworks segun necesidad.
- Latencia y throughput: no se han publicado mediciones especificas en la informacion disponible; al ser un tokenizador byte-level rapido, el coste dominante sera el del modelo que lo utilice, no el del tokenizador.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocab | Fertilidad en darja | UNK % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Darja-Tokenizer-50M | BPE byte-level personalizado | 24.000 | 1,459 (OOF) / 1,474 (reservado) | 0,00% | Apache 2.0 | Abierto en Hugging Face |
| alger-ia/dziribert | WordPiece encoder darija | 50.000 | 1,448 | 0,01% | No disponible en la informacion | Abierto en Hugging Face |
| SI2M-Lab/DarijaBERT | WordPiece encoder darija | 80.000 | 1,450 | 0,00% | No disponible en la informacion | Abierto en Hugging Face |
| UBC-NLP/MARBERT | WordPiece encoder dialectal | 100.000 | 1,464 | 0,09% | No disponible en la informacion | Abierto en Hugging Face |
| Tokenizadores multilingues genericos (LLaMA-3, Qwen2.5, Mistral) | BPE/SentencePiece | Variable | Peor fertilidad segun la model card (38,6% mas tokens que el nuestro frente a Qwen2.5) | No disponible | Segun cada modelo | Abiertos |

La comparativa completa con los 30 tokenizadores no esta disponible en el fragmento proporcionado. Los dos tokenizadores WordPiece especificos de darija (dziribert y DarijaBERT) logran una fertilidad ligeramente inferior (1,448 y 1,450) con vocabularios mucho mayores (50.000 y 80.000), mientras que este tokenizador alcanza 1,459 con solo 24.000 tokens, lo que supone una ventaja de eficiencia en tamano de vocabulario.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona ni responde preguntas; solo tokeniza.
- Su cobertura esta orientada a darja argelina; el rendimiento en arabe estandar moderno u otros dialectos (marroqui, tunecino, egipcio) no esta documentado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento (`touati-kamel/algerian-darja-corpus`) por si impone restricciones adicionales.
- El vocabulario compacto de 24.000 tokens puede penalizar ligeramente la fertilidad frente a tokenizadores especificos de darija con vocabularios de 50.000 a 80.000 tokens, como muestran los datos (1,459 frente a 1,448 y 1,450).
- La model card menciona etiquetas de control de dominio y `TemplateProcessing`; su comportamiento exacto en produccion debe validarse con el modelo asociado, ya que la documentacion disponible esta parcialmente truncada.
- No se han publicado mediciones de latencia, throughput ni evaluaciones en tareas posteriores (downstream) en la informacion disponible.
- El numero de descargas y likes es cero en el momento de la consulta, lo que indica un artefacto muy reciente o poco adoptado; conviene validar su estabilidad antes de usarlo en produccion.

## Enlaces

- Hugging Face del tokenizador: https://huggingface.co/touati-kamel/darja-tokenizer-50m
- Dataset asociado: https://huggingface.co/datasets/touati-kamel/algerian-darja-corpus
- Modelo asociado Darja-GPT-50M: https://huggingface.co/touati-kamel/darja-gpt-50m
- Tokenizador condicionado (artefacto verificado): https://huggingface.co/touati-kamel/darja-tokenizer-50m-conditioned
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Tokenizador comparado alger-ia/dziribert: https://huggingface.co/alger-ia/dziribert
- Tokenizador comparado SI2M-Lab/DarijaBERT: https://huggingface.co/SI2M-Lab/DarijaBERT
- Tokenizador comparado UBC-NLP/MARBERT: https://huggingface.co/UBC-NLP/MARBERT
