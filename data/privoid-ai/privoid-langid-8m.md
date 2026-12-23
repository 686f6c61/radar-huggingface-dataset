# Privoid-ai/Privoid-LangID-8M

## Resumen

Privoid-LangID-8M es un detector de idioma estático desarrollado por Privoid-ai que cubre 123 idiomas en sus escrituras nativas más 13 etiquetas adicionales para lenguas del sur de Asia escritas en alfabeto latino (banglish, hinglish, roman urdu, tanglish, manglish, singlish, entre otras). El modelo resuelve un problema concreto: los detectores habituales no tienen etiqueta para estas variantes romanizadas y devuelven un idioma no relacionado cuando el usuario escribe en caracteres latinos.

Técnicamente no es un transformer en inferencia: sigue el enfoque model2vec, de modo que los tokens se buscan en una tabla, se promedian y se puntúan con una única capa lineal. Con 8,19 millones de parámetros y un repositorio de 0,1 GB, el artefacto int8 ONNX ocupa 7,88 MB y puede etiquetar miles de textos por segundo en una CPU convencional. Las etiquetas emplean códigos FLORES-200 (`hin_Deva`, `hin_Latn`, etc.), el mismo esquema que fastText LID-218 y SIB-200, lo que facilita su integración en pipelines existentes.

Su relevancia actual radica en la combinación de cobertura (136 etiquetas), coste de despliegue mínimo y un rendimiento en detección de texto romanizado que los detectores clásicos no ofrecen, con licencia Apache 2.0 y pesos en safetensors y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | model2vec (static embeddings: lookup de tokens, promedio y capa lineal) |
| Parámetros totales | 8.192.000 (8,19 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo estático sin atención; la entrada se reduce a promedio de embeddings) |
| Tipos de cuantización | int8 ONNX y fp16 (ambos publicados) |
| Idiomas soportados | 123 idiomas en escritura nativa (códigos FLORES-200) + 13 etiquetas romanizadas del sur de Asia: bangla/banglish, gujarati, hindi/hinglish, kannada, malayalam/manglish, marathi, nepalí, punyabí, cingalés/singlish, sindhi, tamil/tanglish, telugu, urdu/roman urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (int8 y fp16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura model2vec, una destilación de representaciones estáticas: no ejecuta ninguna capa de atención en inferencia. Cada token se resuelve mediante una búsqueda en tabla de embeddings, los vectores resultantes se promedian y una única capa lineal produce la distribución sobre las 136 etiquetas. Esto elimina el coste cuadrático del contexto y permite procesar lotes grandes en CPU sin GPU.

Los datos de entrenamiento citados en la model card incluyen SIB-200 (`Davlan/sib200`), corpus romanizados como `cidcodes/dakshina-romanized-bitext`, `chhatramani/romanized-nepali-corpus-50k`, `Ayon128/Banglish-English`, `findnitai/english-to-hinglish`, `Mavkif/Roman-Urdu-Parl-split` y `vishnu-n/Tanglish-Corpus-185k`, además de `wikimedia/wikipedia`. El autor indica que ninguna frase de SIB-200, en ningún split, se incluyó en el entrenamiento, y que en la evaluación sobre fuentes romanizadas nunca vistas se descartaron las filas compuestas mayoritariamente por palabras inglesas. No se detalla el número total de tokens de entrenamiento ni si hubo fases de ajuste con RLHF o DPO, datos que figuran como no disponibles.

## Capacidades

- Identificación de idioma sobre texto en 123 idiomas con escritura nativa, con etiquetas en formato FLORES-200.
- Detección específica de 13 variantes romanizadas del sur de Asia (banglish, hinglish, roman urdu, tanglish, manglish, singlish, etc.), con etiqueta exacta de escritura (`hin_Latn` frente a `hin_Deva`).
- Clasificación de textos muy cortos: el autor evalúa explícitamente el escenario de "primeras 3 palabras" (10 caracteres en escrituras sin espacios), orientado a consultas de búsqueda y mensajes de chat.
- Inferencia puramente estática sin transformer: búsqueda en tabla, promedio y capa lineal.
- Ejecución en CPU con alto rendimiento (miles de textos por segundo según el autor) y despliegue en entornos edge mediante ONNX int8 de 7,88 MB.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades multimodales: es un clasificador de una sola etiqueta por texto.

## Casos de uso

- Enrutamiento de idioma en atención al cliente: antes de invocar un modelo generativo, el sistema etiqueta el mensaje entrante con una de las 136 clases y selecciona el prompt o el modelo adecuado; el coste es despreciable al correr en CPU y permite decidir en milisegundos.
- Moderación y análisis de redes sociales: detección de idioma en publicaciones y comentarios muy cortos, donde la evaluación de "primeras 3 palabras" (0,8417 de accuracy en SIB-200 completo) refleja el régimen real de entrada; útil para separar contenido en hinglish o roman urdu del inglés.
- Preprocesado de corpus multilingües: etiquetado masivo de datasets de scraping o de conversaciones para filtrar por idioma antes de entrenar otros modelos, aprovechando el throughput en CPU y el tamaño de 7,88 MB.
- Búsqueda multilingüe: asignar el idioma de la consulta para activar analizadores, stemmers o índices separados por lengua, incluyendo consultas escritas en caracteres latinos para idiomas que normalmente usan otros alfabetos.
- Clasificación previa en pipelines de traducción: decidir si un texto ya está en el idioma destino o si requiere traducción, con la ventaja de distinguir `hin_Latn` de `hin_Deva` para no tratar como inglés una frase en hinglish.
- Despliegue en dispositivos edge o navegador: el artefacto ONNX int8 de 7,88 MB cabe en aplicaciones móviles y entornos sin GPU; se usaría para etiquetar localmente sin enviar texto a servidores, un caso alineado con el nombre "Privoid".
- Normalización de datos para entrenamiento de modelos de voz o ASR: etiquetar transcripciones romanizadas del sur de Asia para construir conjuntos de evaluación o para auditar la cobertura lingüística de un corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (métrica: accuracy, artefacto int8 ONNX; `verified: false`). La tabla comparativa de la model card añade fastText LID-218 y papluca XLM-R como referencias.

| Test | Privoid-LangID int8 ONNX | Privoid-LangID fp16 | fastText LID-218 | papluca XLM-R |
|---|---:|---:|---:|---:|
| SIB-200 · 123 idiomas · frases completas (n=25.092) | 0,9662 | 0,966 | 0,979 | — |
| SIB-200 · 123 idiomas · primeras 3 palabras (n=25.092) | 0,8417 | 0,842 | 0,861 | — |
| SIB-200 · los 20 idiomas de papluca · frases completas (n=4.080) | 0,9998 | 1,000 | 0,998 | 1,000 |
| SIB-200 · los 20 idiomas de papluca · primeras 3 palabras (n=4.080) | 0,9412 | 0,941 | 0,948 | 0,957 |
| Romanizado · held-out (Dakshina + corpus nepalí) (n=6.500) | 0,9317 | 0,931 | 0,000* | — |
| Romanizado · fuentes nunca usadas en entrenamiento (n=2.618) | 0,8140 | 0,814 | 0,000* | — |

Notas del autor sobre la comparación: en las filas SIB-200 fastText solo puede responder con uno de los 123 idiomas evaluados, mientras que Privoid-LangID int8 ONNX responde entre sus 136 etiquetas; en las filas de romanizado el modelo debe acertar la etiqueta exacta (`hin_Latn`, no `hin_Deva`), mientras que fastText no tiene etiquetas romanizadas del sur de Asia y se le cuenta como acierto cuando nombra el idioma correcto en cualquier escritura. Las fuentes nunca usadas en entrenamiento son `sifat-febo/banglish_bench`, `Abhishekcr448/Hinglish-Everyday-Conversations-1M` y `community-datasets/roman_urdu`. No se han publicado otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en CPU; en GPU el artefacto int8 ONNX (7,88 MB) o fp16 ocupan menos de 20 MB de memoria, por lo que cualquier GPU sirve.
- GPU recomendadas: no requiere GPU; funciona en CPU convencional. Cualquier GPU consumer (RTX 3060, RTX 4090) o de centro de datos (A100, H100) ejecutaría el modelo sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (móvil, Raspberry Pi, navegador mediante ONNX Runtime Web).
- Opciones de despliegue: biblioteca `model2vec`, ONNX Runtime (int8 y fp16), y cualquier runtime compatible con ONNX; no se mencionan integraciones específicas con vLLM, llama.cpp ni TGI, que no aplican a un clasificador estático.
- Latencia y throughput estimados: el autor afirma "miles de textos por segundo en una CPU normal"; no se publican cifras concretas de latencia ni de hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas / etiquetas | SIB-200 123 idiomas (frases) | Romanizado sur de Asia | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Privoid-LangID-8M | 8,19 M | 136 (123 + 13 romanizadas) | 0,966 | 0,932 / 0,814 | Apache 2.0 | safetensors, ONNX |
| fastText LID-218 | no disponible | 218 | 0,979 | 0,000* (sin etiquetas) | no disponible en la información | no disponible |
| papluca XLM-R | no disponible | 20 | no aplica (solo 20 idiomas) | no disponible | no disponible | no disponible |

La comparativa se limita a los tres sistemas presentes en la tabla de la model card. Privoid-LangID-8M pierde ligeramente frente a fastText en SIB-200 (0,966 frente a 0,979 en frases completas; 0,842 frente a 0,861 en tres palabras) y empata con papluca XLM-R en el subconjunto de 20 idiomas (0,9998 frente a 1,000), pero es el único de los tres con etiquetas romanizadas del sur de Asia. No se dispone de datos de parámetros, licencia ni formato de los modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: el rendimiento cae de 0,966 a 0,842 al recortar a las primeras tres palabras en SIB-200, de modo que las entradas muy cortas (una o dos palabras) son el punto débil del modelo.
- Generalización romanizada: en fuentes nunca vistas en entrenamiento la accuracy baja a 0,814, frente a 0,932 en el held-out de Dakshina y el corpus nepalí; conviene validar con datos propios antes de producción.
- Granularidad de etiquetas: distingue escritura (`hin_Latn` frente a `hin_Deva`), lo que exige mapear las etiquetas FLORES-200 a los códigos internos del sistema; un consumidor que espere códigos ISO 639-1 necesitará una tabla de conversión.
- Alcance limitado: solo clasificación de idioma; no genera texto, no razona, no soporta tool calling ni multimodalidad.
- Idiomas romanizados fuera de la lista de 13 etiquetas (por ejemplo, árabe dialectal en caracteres latinos) no están cubiertos y caerán en etiquetas no relacionadas, el mismo problema que el modelo pretende resolver para el sur de Asia.
- Riesgo de confusión entre lenguas cercanas en escritura latina (hinglish frente a roman urdu, o banglish frente a inglés) en textos muy cortos o con abundantes préstamos del inglés; el autor indica que descartó filas mayoritariamente inglesas en la evaluación romanizada.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se indican restricciones adicionales en la información disponible.
- Los resultados de los benchmarks están marcados como `verified: false` y proceden del propio autor; no hay evaluación independiente publicada en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-LangID-8M
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Dakshina romanizado: https://huggingface.co/datasets/cidcodes/dakshina-romanized-bitext
- Corpus nepalí romanizado: https://huggingface.co/datasets/chhatramani/romanized-nepali-corpus-50k
- Banglish-English: https://huggingface.co/datasets/Ayon128/Banglish-English
- English-to-Hinglish: https://huggingface.co/datasets/findnitai/english-to-hinglish
- Roman-Urdu-Parl-split: https://huggingface.co/datasets/Mavkif/Roman-Urdu-Parl-split
- Tanglish-Corpus-185k: https://huggingface.co/datasets/vishnu-n/Tanglish-Corpus-185k
- Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Banglish bench (evaluación fuera de entrenamiento): https://huggingface.co/datasets/sifat-febo/banglish_bench
- Hinglish Everyday Conversations 1M: https://huggingface.co/datasets/Abhishekcr448/Hinglish-Everyday-Conversations-1M
- Roman Urdu (evaluación fuera de entrenamiento): https://huggingface.co/datasets/community-datasets/roman_urdu
