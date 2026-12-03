# Recension/Coatl-1

## Resumen

Coatl-1 es un modelo de lenguaje decoder-only de 2.891.317.760 parametros (aproximadamente 2,89 mil millones) desarrollado por Recension y entrenado desde cero sobre texto natural y datos biologicos. Su particularidad principal es que unifica todas las modalidades (lenguaje, ADN, ARN, proteinas, estructuras proteicas, expresion genica de celula unica y perturbaciones celulares) en una unica representacion de texto plano con un vocabulario compartido de 16.384 tokens, sin etiquetas de modalidad.

El modelo emplea una columna vertebral estilo Llama modificada con innovaciones orientadas a estabilidad y contexto largo, entre las que destacan Wall Attention (puertas de olvido aprendidas por canal que sustituyen a los codificadores posicionales), QK-Norm, puertas de salida por cabeza de atencion y Peri-LN. Se entreno sobre 160.000 millones de tokens repartidos en nueve modalidades, seguido de aprendizaje por refuerzo en linea.

Es relevante ahora porque propone un enfoque unificado para modelos de fundacion en biologia computacional: en lugar de modelos especializados por tarea, un solo transformer maneja secuencias biologicas y lenguaje con la misma arquitectura y tokenizador. Su licencia Apache 2.0 y su tamano contenido (cabe en una GPU de 8 GB en bfloat16) lo hacen accesible para investigacion y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama con Wall Attention, QK-Norm, puertas de salida y Peri-LN |
| Parametros totales | 2.891.317.760 (~2,89B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin limite fijo de contexto (Wall Attention sustituye codificadores posicionales por puertas de olvido aprendidas) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, ~5,8 GB en disco) |

Otros parametros tecnicos: 40 capas, anchura de modelo 2.560, anchura feed-forward 6.912 (SwiGLU), 20 cabezas de query, 4 cabezas key/value (GQA 5:1), dimension de cabeza 128, vocabulario de 16.384 tokens, embeddings de entrada y salida no atados, formato de chat OpenAI Harmony (`analysis`, `commentary`, `final`).

## Arquitectura y entrenamiento

Coatl-1 es un transformer decoder-only con columna vertebral estilo Llama modificada. La innovacion central es Wall Attention: en lugar de codificadores posicionales, el modelo aprende puertas de olvido por canal, y el producto acumulado de esas puertas entre dos posiciones escala la puntuacion de atencion por canal de cabeza key/value, lo que elimina el limite fijo de contexto. Ademas incorpora QK-Norm (normalizacion de queries y keys por cabeza con ganancia aprendida por canal antes de la atencion), puertas de salida sigmoides por cabeza de query, Peri-LN (RMSNorm tanto en la entrada como en la salida de cada subcapa de atencion y feed-forward SwiGLU) y un tokenizador agnostico a mayusculas/minusculas que usa marcadores `<shift>`, `<caps>`, `<bow>` y `<eow>` antes de las fusiones BPE, de modo que texto y secuencias biologicas comparten las mismas fusiones. Los numeros usan tokens fijos de 1, 2 y 3 digitos.

El preentrenamiento consumio 160.000 millones de tokens en nueve modalidades: texto de internet (43,0B), ADN (32,3B), proteinas (17,7B), articulos de investigacion (14,9B), perfiles de expresion genica de celula unica (14,2B), perturbaciones celulares (12,1B), ARN (10,0B), conversaciones usuario-asistente (9,5B) y estructuras proteicas (6,4B). Los conjuntos de entrenamiento, validacion y evaluacion se agruparon por familia biologica (y por donante en los datos de celula unica) para evitar filtraciones entre modalidades. Tras el preentrenamiento se aplico aprendizaje por refuerzo en linea.

## Capacidades

- Generacion de texto en ingles con formato de chat OpenAI Harmony, separando razonamiento (`analysis`), comentarios (`commentary`) y respuesta final (`final`).
- Razonamiento multi-paso con modo de pensamiento activable o desactivable (`reasoning_effort="none"` o `enable_thinking=False`).
- Puntuacion de verosimilitud de secuencias biologicas (ADN, ARN, proteinas) mediante log-probabilidades token a token.
- Continuacion de secuencias biologicas crudas de ADN y proteinas con `encode_sequence_continuation`.
- Procesamiento de estructuras proteicas y perfiles de expresion genica de celula unica representados como texto.
- Soporte de conversaciones usuario-asistente multi-turno.
- Formateo de conversaciones y declaraciones de herramientas mediante `apply_chat_template`, con separacion de razonamiento y respuesta mediante `parse_completion`.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Anotacion y analisis de secuencias de ADN: el modelo puede puntuar la verosimilitud de variantes o regiones genomicas usando log-probabilidades, util para priorizar candidatos en estudios de genetica.
- Prediccion y analisis de estructuras proteicas: al haberse entrenado con estructuras proteicas y proteinas, puede asistir en la interpretacion de motivos estructurales y relaciones secuencia-funcion.
- Analisis de expresion genica de celula unica: dado que se entreno con 14,2B tokens de perfiles de celula unica, puede ayudar a interpretar patrones de expresion y perturbaciones celulares en texto.
- Asistente de investigacion en biologia molecular: responde preguntas tecnicas combinando conocimiento de articulos cientificos (14,9B tokens) con secuencias biologicas, por ejemplo explicar la funcion de un peptido senal.
- Generacion asistida de hipotesis en diseno de proteinas: continuacion de secuencias crudas de proteinas para proponer extensiones o variantes que luego se validan experimentalmente.
- Prototipado en GPU de consumo: con 2,89B parametros en bfloat16 cabe en una GPU de 8 GB, lo que permite experimentar con modelos de fundacion biologicos en estaciones de trabajo locales.
- Evaluacion de modelos biologicos: servir como linea base unificada para comparar tareas de lenguaje y biologia bajo una misma arquitectura y tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB en bfloat16 (pesos); cabe en una GPU de 8 GB segun la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16.
- Opciones de despliegue: Hugging Face `transformers` con `trust_remote_code=True`; el repositorio incluye un motor de inferencia por lotes propio en `engine/` con cache KV paginada en bloques de 64 posiciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de fundacion para biologia con lenguaje unificado).

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Al ser un modelo de 2,89B parametros, su capacidad de razonamiento general es limitada en comparacion con modelos mucho mayores; los resultados en tareas complejas de lenguaje pueden ser inferiores.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente critico en contextos biologicos donde una secuencia o afirmacion incorrecta puede tener consecuencias experimentales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni limitaciones de responsabilidad especificas mas alla de la licencia.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible verificar su rendimiento frente a alternativas.
- El tokenizador agnostico a mayusculas/minusculas y el formato de chat OpenAI Harmony requieren usar las utilidades del tokenizador (`apply_chat_template`, `parse_completion`) para un funcionamiento correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Recension/Coatl-1
- Anuncio tecnico de Coatl-1: https://recension.ai/posts/coatl-1/
- README del motor de inferencia: https://huggingface.co/Recension/Coatl-1/blob/main/engine/README.md
