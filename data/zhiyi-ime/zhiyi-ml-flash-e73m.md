# zhiyi-ime/zhiyi-ml-flash-E73M

## Resumen

Zhiyi Flash-E73M (ml-flash-1222) es un modelo multilingue de metodo de entrada (IME) desarrollado por Zhiyi IME, disenado para puntuar candidatos de texto, componer frases y predecir la siguiente unidad en seis idiomas y sistemas de escritura. Se construye sobre jhu-clsp/mmBERT-small con 8 capas de ModernBERT, un decodificador de 6 capas y una tabla de memoria de n-gramas compartida, todo empaquetado en un unico archivo ONNX.

El modelo resuelve tres tareas propias de un motor de entrada: seleccion de palabra (word choice) para pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi en chino simplificado y tradicional, ingles, japones, coreano y vietnamita; composicion de frases largas mediante decodificacion token a token con beam search de 8 y re-ranking; y prediccion de siguiente palabra, siguiente unidad y signos de puntuacion. Su relevancia actual radica en que integra todas estas tareas en un modelo de ~73 M de parametros efectivos con una tabla de n-gramas de 128 M valores almacenada como cuantizacion de productos (32 MB), lo que permite despliegue en entornos de escritorio con requisitos de computo reducidos.

La version 1222 anade tonos tipados en pinyin simplificado y dos nuevos codigos de forma para chino tradicional (Array 30 y Dayi), manteniendo compatibilidad de entrada y salida con la version anterior ml-flash-1213.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (8 capas, ancho 384) + decodificador de 6 capas (4 con self-attention, 2 con cross-attention y feed-forward) + tabla de memoria de n-gramas con cuantizacion de productos (PQ16) |
| Parametros totales | 105.132.145 (metadatos Hub); ~73 M efectivos + 128 M valores de tabla n-grama = ~201 M en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PQ16 para la tabla de n-gramas (32 MB); el resto en fp32 en PyTorch, ONNX en el repo |
| Idiomas soportados | zh, en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo combina un codificador de 8 capas ModernBERT de ancho 384 (hereda el tokenizador de mmBERT-small con 100.000 tokens retenidos) con una tabla de memoria de n-gramas compartida de 2.000.003 filas por 64 valores, almacenada mediante cuantizacion de productos y con un peso de 32 MB. A continuacion, un decodificador de 6 capas (4 con self-attention y 2 ligeras con cross-attention y bloque feed-forward) genera la composicion token a token. Todo el grafo se exporta en un unico archivo ONNX.

El entrenamiento de la version 1222 partio de ml-flash-1213, que realizo una ronda corta adicional sobre su propia mezcla de datos mas las nuevas filas de tonos y codigos de forma, seguida de un promediado de pesos 0.7/0.3 con la version anterior. La tabla de n-gramas se volvio a almacenar como PQ16. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Seleccion de palabra (word choice): puntuacion de candidatos en chino simplificado (pinyin completo con o sin tonos), ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japones, coreano y vietnamita.
- Composicion: convierte entradas largas en frases generadas token a token, un caracter por silaba tecleada (en japones, por kana), en chino simplificado, chino tradicional y japones. Genera 8 frases con beam search y las reordena usando el mismo decodificador como modelo de lenguaje.
- Prediccion de siguiente unidad: siguiente palabra, completado de palabra, prediccion a mitad de texto (leyendo el texto posterior al cursor), caracteres individuales cuando se solicitan y signos de puntuacion como unidad propia.
- Tonos en pinyin simplificado: lectura de tonos tipados en cada silaba o solo en algunas (tono 1-4 o 5 para el neutro), con identificador de unidad de silaba + 3833 x tono.
- Codigos de forma para chino tradicional: Array 30 (行列 30) y Dayi (大易) introducidos como valores nuevos de las mismas entradas, con marcas `array:` y `dayi:`.
- Soporte multilingue en seis idiomas y variantes de escritura.
- Compatibilidad de interfaz con ml-flash-1213: las entradas y salidas del archivo son las mismas.

## Casos de uso

- Motor de metodo de entrada en escritorio: el modelo puntua candidatos de pinyin, Zhuyin, Cangjie y otros esquemas en tiempo real, con ~73 M de parametros efectivos y un grafo ONNX unico que cabe en memoria de un portatil sin GPU dedicada.
- Composicion de frases largas en chino: para entradas de pinyin extensas, el decodificador genera 8 frases candidatas con beam search y las reordena, lo que permite ofrecer frases completas en lugar de segmentaciones palabra a palabra.
- Prediccion de siguiente palabra en edicion de texto: tras confirmar una palabra, el modelo sugiere la siguiente unidad en chino, ingles, japones, coreano, vietnamita y chino tradicional, incluyendo signos de puntuacion como unidad independiente.
- Entrada de chino tradicional con esquemas de forma: usuarios de Cangjie, Quick, Array 30 y Dayi obtienen seleccion de palabra asistida por el modelo en lugar de depender unicamente del orden de la tabla de codigos (mejora de 54,9% a 88,1% en Array 30 y de 57,6% a 88,1% en Dayi).
- Correccion y desambiguacion de pinyin con tonos: el modelo distingue homofonos mediante los tonos tipados (`shi4 jian4` frente a `shi2 jian1`), util en entradas donde la ambiguedad tonal es frecuente.
- Integracion en aplicaciones de terceros: al mantener la interfaz de entrada y salida de ml-flash-1213, un cliente existente puede actualizar el archivo ONNX sin cambios en el codigo de llamada.
- Prediccion mid-text: el modelo lee el texto posterior al cursor para sugerir la siguiente unidad, lo que permite autocompletado en editores y formularios web.

## Benchmarks y rendimiento

Resultados publicados en la model card (PyTorch fp32, tabla como PQ16):

| Prueba | ml-flash-1213 | ml-flash-1222 |
|---|---|---|
| Seleccion de palabra, pinyin simplificado, palabras y pares (4.719): sin tonos / todas las silabas con tono | 90,9 / 91,6% | 91,0 / 91,9% |
| Seleccion de palabra, pinyin simplificado, entrada larga (1.345): sin tonos / todas las silabas con tono | 87,2 / 88,5% | 86,8 / 88,7% |
| Composicion, pinyin largo (3.000), frase completa: sin tonos / todas / aproximadamente la mitad | 60,3 / 62,6 / 55,1% | 59,7 / 64,1 / 58,3% |
| Array 30 (3.000 filas): orden de la tabla de codigos / 1213 / 1222 | 54,9% / 86,4% / 88,1% | — |
| Dayi (3.000 filas): orden de la tabla de codigos / 1213 / 1222 | 57,6% / 88,2% / 88,1% | — |
| Cangjie 5 (comparacion): orden de la tabla / 1213 / 1222 | 67,4% / 94,5% / 94,4% | — |
| Quick 3 (comparacion): orden de la tabla / 1213 / 1222 | 39,1% / 77,8% / 78,2% | — |
| Seleccion de palabra, neutral v2 / v3 / v4 / v5 | 94,09 / 94,02 / 91,79 / 74,67% | 93,99 / 94,03 / 91,78 / 75,04% |
| Composicion reordenada, web / chat | 55,5 / 44,6% | 56,0 / 44,8% |
| Composicion reordenada, pinyin tradicional / Zhuyin / Jyutping | 53,1 / 78,2 / 49,5% | 53,5 / 78,4 / 49,2% |
| Siguiente palabra, chino, primera / en el top 5 | 14,2 / 26,6% | 14,0 / 26,4% |
| Siguiente unidad, incluyendo caracteres individuales | 19,7 / 35,4% | 19,5 / 35,3% |
| Completado en chino | 55,0 / 77,4% | 54,6 / 77,5% |
| Siguiente palabra, ingles | 22,4 / 41,8% | 22,6 / 42,0% |
| Siguiente palabra, chino tradicional | 13,5 / 24,5% | 13,9 / 24,6% |
| Siguiente palabra, japones | 14,8 / 27,0% | 14,4 / 26,7% |
| Puntuacion, vietnamita: marca primero / en el top 5 | 56,0 / 84,2% | 53,8 / 82,9% |

En los conjuntos completos de seleccion de palabra, 10 de 23 metricas mejoran y 8 empeoran, ninguna en mas de 0,5 puntos. El coste de computo por fila y la velocidad son los mismos que en 1213 (mismo grafo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo efectivo es de ~73 M de parametros y la tabla de n-gramas ocupa 32 MB, por lo que el peso total es reducido.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU mediante ONNX.
- Compatibilidad con GPU de consumo: no se especifica, pero el tamano del grafo ONNX y los ~73 M de parametros efectivos permiten ejecucion en CPU y en GPUs de gama baja.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que el coste de computo por fila y la velocidad son identicos a los de ml-flash-1213.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de IME de terceros en la informacion disponible. La unica comparacion interna es con la version anterior ml-flash-1213 del mismo repositorio, cuyos resultados figuran en la seccion de benchmarks.

## Limitaciones y advertencias

- El modelo no esta siendo utilizado por Zhiyi IME en el momento de la publicacion: el motor de la aplicacion todavia no puede ejecutar las capas ligeras del decodificador.
- La version 1213 nunca fue entrenada con tonos de pinyin simplificado y los leia solo a traves de los vectores de tono aprendidos con Zhuyin; la 1222 corrige parcialmente esta limitacion, pero los resultados con tonos siguen siendo cercanos a los de sin tonos.
- Riesgo de alucinacion en composicion de frases largas: la precision de frase completa en pinyin largo es del 59,7% sin tonos y del 64,1% con todas las silabas acentuadas, lo que implica que una parte sustancial de las composiciones no coincide con la frase esperada.
- La prediccion de siguiente palabra tiene precision baja en primera posicion (14,0% en chino, 13,9% en chino tradicional, 14,4% en japones), por lo que debe tratarse como sugerencia y no como sustitucion automatica.
- El modelo esta especializado en tareas de IME y no es un modelo de proposito general: no se documentan capacidades de generacion libre, razonamiento, codigo o matematicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el reconocimiento de autor.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Todos los modelos Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
