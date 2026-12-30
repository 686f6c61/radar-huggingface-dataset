# olaverse/lid-lite-608

## Resumen

lid-lite-608 es un clasificador de identificacion de idioma basado en fastText supervisado, desarrollado por olaverse y publicado bajo licencia Apache 2.0. Cubre 608 idiomas (567 codigos ISO 639-3 distintos repartidos en 36 sistemas de escritura) mas una clase de ruido (`zxx_Zxxx`), con etiquetas compuestas de idioma y escritura (por ejemplo, `yor_Latn` o `srp_Cyrl`). El modelo esta disenado para ejecutarse exclusivamente en CPU y ocupa 37 MB en disco.

Su relevancia radica en el equilibrio entre cobertura y coste computacional: declara unas 3 veces mas idiomas que el fastText LID de Meta (218 idiomas) con 1/32 de su tamano, y 1/45 del tamano de GlotLID. Ademas, el autor reporta un rendimiento especialmente fuerte en textos cortos (1-5 palabras) y en lenguas africanas, dos escenarios donde los detectores habituales degradan notablemente.

El modelo introduce dos modos de operacion sobre los mismos pesos: un modo de cobertura que trata todos los idiomas por igual (orientado a construccion de corpus y mineria de lengua de bajos recursos) y un modo de trafico calibrado con la frecuencia real de idiomas en la web (orientado a entrada de usuario y enrutamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador supervisado fastText (n-gramas de caracteres 1-5 + bigramas de palabras, `dim=108`/`dim=128` declarado como `dim=128`, cuantizado) |
| Parametros totales | No disponible (el repo ocupa 0,1 GB; el archivo `model.bin` son 37 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: admite entrada de cualquier longitud, desde 1 palabra hasta documentos completos |
| Tipos de cuantizacion | Pesos cuantizados en el propio artefacto (`model.bin`; `model.ftz` es el mismo archivo por compatibilidad) |
| Idiomas soportados | 608 idiomas (567 codigos ISO 639-3 en 36 sistemas de escritura) mas la clase de ruido `zxx_Zxxx` |
| Licencia | Apache 2.0 |
| Formato de pesos | fastText (`model.bin`, `model.ftz`) y `labels.json` con la lista completa de etiquetas |

## Arquitectura y entrenamiento

lid-lite-608 es un clasificador lineal supervisado de fastText. Representa cada texto mediante combinaciones de n-gramas de caracteres (rango 1-5) y bigramas de palabras proyectadas con `dim=128`, y aplica una capa de clasificacion de salida sobre esas representaciones. Al operar a nivel de subpalabra sobre caracteres, es resistente a errores tipograficos, variantes ortograficas y ausencia de diacriticos. Las etiquetas de salida combinan codigo ISO 639-3 e ISO 15924 (`yor_Latn`, `srp_Cyrl`), lo que permite desambiguar idiomas que se escriben en varios alfabetos.

El entrenamiento emplea 7,86 millones de ejemplos procedentes de fuentes con licencia que permite uso comercial, lo que respalda la licencia Apache 2.0 del artefacto. Segun el autor, el corpus se amplio con ruido deliberado: erratas, diacriticos faltantes, URL, emojis y frases conversacionales cotidianas, ademas de una clase especifica de ruido para numeros, URL y codigo (F1 0,961). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador supervisado.

## Capacidades

- Identificacion de idioma en textos de cualquier longitud, desde una sola palabra hasta documentos completos.
- Clasificacion con etiqueta conjunta de idioma y sistema de escritura (ISO 639-3 + ISO 15924).
- Cobertura de 608 idiomas, con enfasis declarado en lenguas africanas.
- Dos modos de calibracion: cobertura (todos los idiomas con el mismo peso) y trafico (calibrado a la frecuencia real de uso web).
- Deteccion explicita de ruido mediante la clase `zxx_Zxxx` para numeros, URL y fragmentos de codigo.
- Robustez frente a erratas, diacriticos ausentes, emojis y frases conversacionales informales.
- Inferencia exclusiva en CPU con un modelo de 37 MB.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado y enrutamiento de entrada de usuario: el modo de trafico permite decidir a que pipeline o modelo especializado enviar una peticion entrante en funcion del idioma detectado, con 0,954 de precision ponderada por frecuencia web declarada por el autor.
- Construccion de corpus de bajos recursos: el modo de cobertura trata todos los idiomas por igual, lo que lo hace adecuado para minar y etiquetar texto en lenguas africanas y desplazadas sin penalizar las clases minoritarias frente a las dominantes.
- Normalizacion de bases de datos multilingues: etiquetar millones de documentos contenidos en un repositorio de texto con su codigo ISO 639-3 y su escritura para indexado y busqueda posterior.
- Deteccion de contenido mixto o no linguistico en pipelines de scraping: la clase de ruido `zxx_Zxxx` (F1 0,961) permite descartar paginas de numeros, URL y codigo antes de pasar el contenido a etapas de analisis mas costosas.
- Modulo de preprocesamiento en model pipelines de NLP: seleccionar tokenizador, reglas de normalizacion o modelo de embedding especifico segun el idioma detectado, ya que el clasificador funciona en CPU y no compite por recursos de GPU.
- Analisis de calidad de datos de entrenamiento: auditar un dataset multilingue para detectar contaminacion cruzada entre idiomas y documentos mezclados antes de entrenar modelos generativos.
- Aplicaciones dizque on-premise sin GPU: por su tamano de 37 MB y su ejecucion en CPU, puede embeberse en servicios de bajo coste, contenedores pequenos o entornos que no disponen de acelerador hardware.

## Benchmarks y rendimiento

Los siguientes datos son los declarados por el autor en la model card; no se ha podido verificar su metodologia en la informacion disponible.

| Metrica | lid-lite-608 | GlotLID | fastText LID (Meta) |
|---|---|---|---|
| Cobertura de idiomas | 608 | No disponible | 218 |
| Tamano del modelo | 37 MB | aproximadamente 1/45 de lid-lite-608 (segun autor) | aproximadamente 1/32 de lid-lite-608 (segun autor) |
| Precisión en textos de 1-5 palabras | 0,672 | 0,486 | 0,218 |
| F1 medio en 20 lenguas africanas principales | 0,839 | 0,757 | No disponible |
| Precisión ponderada por trafico web | 0,954 | No disponible | No disponible |
| F1 de la clase de ruido | 0,961 | No disponible | No disponible |
| Throughput en CPU | aproximadamente 6.800 textos/s por hilo | No disponible | No disponible |

Se reportan mejoras especialmente notables en kinyarwanda, xhosa, wolof y lingala frente a GlotLID, aunque no se publican los valores individuales en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU ni VRAM.
- El artefacto pesa 37 MB (`model.bin`), con un repo completo de 0,1 GB.
- Debe considerarse que la memoria residente incluye el propio proceso de carga de fastText, muy inferior a los modelos neurales de la misma tarea.
- Throughput declarado: aproximadamente 6.800 textos por segundo por hilo de CPU.
- Latencia por texto: no disponible de forma explicita; es coherente con el throughput anterior.
- Cualquier GPU consumer (RTX 4090, etc.) es innecesaria para este modelo.
- Opciones de despliegue: libreria `fasttext` (pip install fasttext), API hospedada de olaverse (`POST /v1/language-id`, sin GPU), y uso desde Python con `huggingface_hub`.
- No aplica aceleracion con vLLM, llama.cpp, Ollama ni TGI: son herramientas para modelos generativos, no para clasificadores fastText.

## Comparativa con modelos similares

| Caracteristica | lid-lite-608 | GlotLID | fastText LID (Meta) | lid-neural-608 |
|---|---|---|---|---|
| Arquitectura | fastText supervisado | No disponible | fastText supervisado | mBERT/mmBERT (neural) |
| Cobertura | 608 idiomas | Declarado mayor que Meta; cifra exacta no disponible | 218 idiomas | 608 idiomas |
| Tamano | 37 MB | Aproximadamente 45 veces lid-lite-608 (segun autor) | Aproximadamente 32 veces lid-lite-608 (segun autor) | No disponible |
| Textos cortos (1-5 palabras) | 0,672 | 0,486 | 0,218 | No disponible |
| F1 medio en lenguas africanas | 0,839 | 0,757 | No disponible | No disponible |
| Etiqueta de escritura | Si (idioma + script) | No disponible | No | No disponible |
| Clase de ruido | Si (`zxx_Zxxx`) | No disponible | No | No disponible |
| Licencia | Apache 2.0 | No disponible | Licencia propia de Meta | No disponible |
| Ejecucion | CPU | CPU/GPU | CPU | GPU recomendada |

El modelo neural hermano `lid-neural-608` comparte los mismos 608 idiomas, etiquetas y modos, y el autor lo recomienda para maxima precision en entrada corta y conversacional, lo que convierte a lid-lite-608 en la opcion de alto rendimiento y bajo coste del mismo ecosistema.

## Limitaciones y advertencias

- Sesgos por distribucion de entrenamiento: aunque se ofrece un modo de cobertura, la calidad por idioma no es uniforme; el propio autor destaca mejoras especificas en lenguas africanas, lo que sugiere variabilidad entre clases.
- Riesgo de confusion en textos muy cortos: incluso en su mejor escenario, la precision en entradas de 1-5 palabras es 0,672, por lo que no debe usarse como unico criterio en decisiones irreversibles.
- Los identificadores ISO 639-3 no distinguen variantes dialectales o registros; puede confundir lenguas cercanas o dialectos del mismo idioma.
- Las cifras de benchmarks proceden de la model card y no se acompana de una descripcion completa del conjunto de evaluacion en la informacion disponible; conviene validarlas en el dominio de uso concreto.
- No es un modelo generativo: no sirve para tareas de razonamiento, resumen, traduccion ni generacion.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y aviso de licencia deben respetarse en productos derivados.
- Al estar cuantizado, existe una degradacion potencial de precision frente a un hipotetico modelo equivalente en punto flotante sin cuantizar; no se dispone de la diferencia numerica.
- Popularidad muy baja en el momento de la ficha (27 descargas, 0 likes), lo que reduce la evidencia comunitaria disponible sobre fallos y casos limite.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/lid-lite-608
- Modelo neural hermano: https://huggingface.co/olaverse/lid-neural-608
- Consola de desarrollador de Olaverse: https://console.olaverselab.com
- Documentacion de la API de identificacion de idioma: https://docs.olaverselab.com/api/language-id/
- Banner del modelo: https://cdn-uploads.huggingface.co/production/uploads/69949cbacd82af728f850c12/YOzNRwvGO_ZlTx-fpVJyl.png
