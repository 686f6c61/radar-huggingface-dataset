# unmukto/obadh-lm

## Resumen

obadh-lm es un modelo de lenguaje a nivel de palabra desarrollado por unmukto para el teclado Bangla Obadh. Se trata de un transformer decoder-only de 20,9 millones de parametros (12,9M en el transformer y 8,0M en las tablas de palabras) que opera sobre palabras completas de Bangla en lugar de subpalabras. Su proposito es doble: puntuar como de bien encaja una palabra escrita en la frase en curso (autocorreccion) y predecir la siguiente palabra (sugerencias). El modelo esta pensado para ejecutarse en el dispositivo, sin acceso a red, bajo las restricciones de memoria de una extension de teclado en iOS.

La relevancia del modelo reside en su diseno para un caso de uso muy concreto: usuarios que escriben Bangla en un teclado latino mediante transliteracion fonetica. El motor genera varios candidatos por palabra y el modelo decide cual encaja mejor segun el contexto de la frase. Frente al modelo n-gram anterior, que acertaba la palabra correcta en primera posicion entre el 6% y el 11% de los casos, obadh-lm alcanza entre el 14% y el 17% sin ninguna letra escrita, y tras dos letras la palabra correcta aparece entre las tres primeras en el 67-72% de los casos.

El modelo se publica con licencia MIT, un unico idioma soportado (bangla) y un contexto de 64 palabras. El archivo para dispositivo ocupa 31,1 MB y en un iPad Pro (M4) anadir una palabra al contexto cuesta aproximadamente 1 ms. La model card lo marca como borrador en revision, con la seccion de evaluacion de autocorreccion pendiente de completar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de palabra |
| Parametros totales | 20.885.480 (transformer 12,9M, tablas de palabras 8,0M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 palabras |
| Tipos de cuantizacion | no disponible (formato de dispositivo de 31,1 MB, sin detalle de esquema) |
| Idiomas soportados | bangla (bn) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos PyTorch); formato de dispositivo propio de 31,1 MB |
| Capas y anchura | 12 capas, d = 320 |
| Atencion | 5 cabezas de query, 1 cabeza de clave/valor (grouped-query attention), posiciones rotatorias |
| Feed-forward | SwiGLU, 864 unidades ocultas |
| Normalizacion | RMSNorm, pre-norm, sin sesgos |
| Vocabulario | 200.000 palabras mas `<s>` y `<unk>` |
| Embeddings | adaptive input y softmax atados, tres bandas de frecuencia |

## Arquitectura y entrenamiento

obadh-lm es un transformer decoder-only a nivel de palabra con 12 capas y anchura 320. Usa grouped-query attention con 5 cabezas de query y una sola cabeza de clave/valor, posiciones rotatorias, feed-forward SwiGLU de 864 unidades, RMSNorm en pre-norm y ausencia de sesgos. La innovacion principal es el uso de embeddings adaptativos atados: el vocabulario se ordena por frecuencia y se corta en bandas de 8.000 y 32.000 palabras, con anchura 320 para las 8.000 mas frecuentes, 80 para las siguientes 24.000 y 20 para las 168.002 restantes. Las mismas tablas sirven como input y como softmax de salida, de modo que una tabla de anchura completa habria requerido 64M de parametros y esta requiere 8,0M, liberando presupuesto para profundidad. La cabeza puntua la banda 0 directamente y emite un logit por cada banda de cola, de forma que la probabilidad de una palabra rara es la probabilidad de su banda multiplicada por la probabilidad dentro de la banda.

El entrenamiento utilizo 39,0 millones de frases (431 millones de tokens incluyendo inicios de frase) procedentes de cuatro fuentes: una coleccion privada de literatura bangla (25.745.945 frases), 408.471 articulos de noticias (8.881.834 frases), Wikipedia en bangla (4.265.862 frases) y fuentes conversacionales como BanglaTLit, comentarios de YouTube y Tatoeba (81.098 frases, con peso 5). La coleccion literaria se dividio por documento en train, desarrollo y test (75.448 / 927 / 913 documentos) para evitar fugas. Un segundo flujo de 3,3 millones de frases conversacionales (31,0 millones de tokens) se uso solo durante el ultimo 20% del entrenamiento. Se aplico descontaminacion eliminando 46.746 frases de entrenamiento que compartian un 5-grama con las 13.948 frases de benchmark. La model card no detalla si hubo RLHF o DPO.

## Capacidades

- Prediccion de la siguiente palabra en bangla a nivel de palabra completa, con una unica consulta a la distribucion de salida.
- Puntuacion de candidatos para autocorreccion: evalua como encaja una palabra escrita en la frase en curso.
- Generacion de texto a nivel de palabra (pipeline text-generation), limitada al vocabulario conocido de 200.000 palabras.
- Manejo de contexto de hasta 64 palabras previas.
- Inferencia en dispositivo sin acceso a red, con lectura desde archivo mapeado en memoria.
- Soporte de frases de inicio mediante el token `<s>` y de palabras desconocidas mediante `<unk>`.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Autocorreccion en teclado movil: el modelo puntua los candidatos que genera el motor de transliteracion para cada palabra escrita y elige el que mejor encaja con la frase previa, sustituyendo la lista de frecuencias estatica por una decision dependiente del contexto.
- Sugerencia de siguiente palabra: tras cada palabra confirmada, el modelo consulta su distribucion de salida y llena la barra de sugerencias del teclado; con dos letras escritas, la palabra correcta aparece entre las tres primeras en el 67-72% de los casos.
- Escritura conversacional en bangla: el flujo conversacional anadido en el ultimo 20% del entrenamiento permite manejar formas coloquiales y regionales frecuentes en mensajeria.
- Procesamiento de texto en el dispositivo: al ocupar 31,1 MB y ejecutarse en CPU sin red, puede integrarse en aplicaciones iOS con restricciones de memoria estrictas.
- Filtrado y ranking de candidatos en pipelines de transliteracion: cualquier sistema que genere varias transcripciones por palabra puede usar el modelo como reranker contextual.
- Prototipado de modelos de lenguaje de bajo coste: con 20,9M de parametros y licencia MIT, sirve como base para experimentos de embeddings adaptativos y vocabularios a nivel de palabra en otras lenguas de recursos limitados.

## Benchmarks y rendimiento

| Metrica | obadh-lm | Modelo n-gram anterior |
|---|---|---|
| Top-1 sin letras escritas (media de cuatro conjuntos de test) | 14-17% | 6-11% |
| Palabra correcta entre las tres primeras tras dos letras | 67-72% | no disponible |
| Top-1 en test Dakshina de siguiente palabra (setup reducido, 9M parametros) | 14,3% | 13,1% (diseno anterior de 18M) |
| Latencia por palabra anadida al contexto (iPad Pro M4) | ~1 ms | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica que la evaluacion de autocorreccion (seccion 5.5) esta pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en el formato de dispositivo de 31,1 MB; los pesos safetensors completos ocupan aproximadamente 0,1 GB.
- GPU recomendadas: no requiere GPU; el caso de uso objetivo es CPU movil (iPad Pro M4 medido a ~1 ms por palabra).
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles; no necesita A100 ni H100.
- Opciones de despliegue: inferencia PyTorch directa y el motor propio Obadh (repositorio obadh_engine); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ~1 ms por palabra anadida al contexto en iPad Pro (M4); no se publican cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| obadh-lm | 20,9M | 64 palabras | bangla | MIT | Nivel de palabra, en dispositivo |
| Modelo n-gram previo de Obadh | no disponible | no disponible | bangla | no disponible | N-gram, en dispositivo |
| Diseno anterior de 18M (referencia interna) | 18M | no disponible | bangla | no disponible | Embedding de anchura completa, LayerNorm |
| Modelos de lenguaje bangla de gran escala | no disponible | no disponible | bangla | no disponible | Subpalabras, servidor |

No se dispone de datos publicos de modelos comparables de la misma categoria (modelos de lenguaje a nivel de palabra para teclados en bangla) en la informacion proporcionada.

## Limitaciones y advertencias

- Vocabulario cerrado de 200.000 palabras: las palabras fuera de el se mapean a `<unk>`, lo que limita la cobertura de neologismos, nombres propios y variantes ortograficas.
- Contexto corto de 64 palabras, suficiente para sugerencias de teclado pero insuficiente para tareas de comprension de documentos.
- Un unico idioma (bangla); no hay capacidades multilingues.
- Riesgo de alucinacion y de sugerencias gramaticalmente plausibles pero semanticamente incorrectas, inherente a un modelo de lenguaje pequeno.
- La model card esta marcada como borrador en revision y la evaluacion de autocorreccion esta pendiente, por lo que las cifras de rendimiento deben tomarse con cautela.
- Parte de los datos de entrenamiento son de licencia no registrada (noticias) o privada (literatura), lo que puede afectar a la reproducibilidad y a la trazabilidad legal del corpus, aunque los pesos se publican bajo MIT.
- La descontaminacion aplicada dejo pasar solapamientos mas debiles que la regla de 5-gramas no detecta, segun admite la propia model card.
- No se documenta esquema de cuantizacion ni soporte en frameworks de despliegue estandar, lo que dificulta su integracion fuera del motor Obadh.

## Enlaces

- Hugging Face: https://huggingface.co/unmukto/obadh-lm
- Repositorio del modelo: https://github.com/unmukto-org/obadh-lm
- Motor Obadh: https://github.com/unmukto-org/obadh_engine
- Referencia de embeddings adaptativos (Baevski y Auli, 2019): no disponible en la informacion proporcionada
- Referencia sobre modelos profundos y estrechos (Liu et al., 2024): no disponible en la informacion proporcionada
- BanglaTLit (Fahim et al., 2024): no disponible en la informacion proporcionada
- Comentarios de YouTube en bangla (Sazzed, 2020): no disponible en la informacion proporcionada
