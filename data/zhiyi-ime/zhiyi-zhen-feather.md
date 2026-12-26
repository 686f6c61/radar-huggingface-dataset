# zhiyi-ime/zhiyi-zhen-feather

## Resumen
Zhiyi Zhen Feather (versión 1222, alias Feather-E25M) es un modelo de método de entrada (IME) para chino y inglés desarrollado por zhiyi-ime, diseñado para resolver tres tareas concretas: selección de candidatos (word choice), composición de frases completas a partir de sílabas tecleadas y predicción de la siguiente palabra. Está construido sobre `jhu-clsp/mmBERT-small` y se distribuye como un único archivo ONNX de 37,5 MB con pesos también en safetensors, pensado para ejecutarse en local con muy pocos recursos.

La arquitectura combina 8 capas de tipo ModernBERT de anchura 256 que leen 128 tokens de contexto, un decodificador de 4 capas de anchura 384 y una tabla de memoria de n-gramas con hash compartida (1.000.003 filas por 64 valores, almacenada en cuantización de producto PQ16, 16 MB). En total son unos 25 M de parámetros efectivos en la red que se ejecuta más 64 M de valores de tabla consultados, aproximadamente 89 M en total (32.967.361 parámetros de pesos completos según los metadatos del Hub).

Es relevante porque sustituye a la versión 1212 dentro del mismo repositorio manteniendo las mismas entradas y salidas, y añade en esta revisión el pinyin simplificado con tonos tecleados y dos códigos de forma para chino tradicional nuevos: Array 30 (行列 30) y Dayi (大易). Ofrece además soporte de entrada en pinyin, zhuyin, jyutping, cangjie, quick, array y dayi, con licencia Apache 2.0 y tres idiomas (zh, en, yue).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador de 4 capas (anchura 384) + tabla de memoria de n-gramas con hash compartida |
| Parametros totales | 32.967.361 (metadatos del Hub); ~25 M efectivos + 64 M valores de tabla según la model card (~89 M en total) |
| Parametros activos | no disponible (no es MoE; la model card usa la nomenclatura E25M por parámetros efectivos al estilo Gemma 3n) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit en metadatos del Hub; tabla de n-gramas almacenada en cuantización de producto PQ16 |
| Idiomas soportados | zh, en, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería declarada: onnx), safetensors en los tags del repo |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de encoder y decodificador poco convencional para un IME: 8 capas ModernBERT de anchura 256 procesan hasta 128 tokens de contexto, un decodificador de 4 capas y anchura 384 genera unidades de salida y la memoria de n-gramas con hash (1.000.003 filas por 64, en PQ16) se consulta por posición con muy poco cómputo. El vocabulario tiene 32.000 tokens. La model card detalla que el modelo base es `jhu-clsp/mmBERT-small`, del que hereda el encoder.

Respecto al entrenamiento, la versión 1222 parte de la 1212 y realiza «una ronda más de entrenamiento» sobre su propia mezcla de datos más las nuevas filas (tonos del pinyin simplificado, Array 30 y Dayi), seguida de un promedio de pesos 0,7 / 0,3 entre el nuevo modelo y el 1212. No se indican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Como innovación técnica, destaca la memoria de n-gramas con hash en cuantización de producto y el uso de marcas explícitas para códigos de forma (`array:`, `dayi:`) y la lectura de tonos en pinyin mediante un identificador de unidad más 3.833 × tono (config.json `ml.tones`). Algunas pruebas descritas en la model card emplean beam search de 8 sin re-ranking para la evaluación de composición.

## Capacidades
- Selección de palabras (word choice): una puntuación por candidato para chino simplificado (pinyin completo con o sin tonos), inglés, chino tradicional con pinyin, zhuyin, jyutping, cangjie, quick, array 30 y dayi.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, zhuyin con tonos, jyutping) el decodificador escribe la frase completa y luego reordena sus propias salidas actuando como modelo de lenguaje. Ejemplos de la model card: `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`.
- Predicción de la siguiente palabra: tras confirmar una palabra, propone palabras siguientes en chino (modo chino) o inglés (modo inglés), además de caracteres individuales cuando se solicitan (`是`, `我`, `的`) y signos de puntuación (`，` `。` `？` `》` tras un commit en chino; `.` `,` `!` tras una palabra en inglés).
- Completado parcial de palabras chinas cuyo comienzo ya está tecleado.
- Relleno de huecos en mitad de texto: con el cursor dentro del texto también lee lo que hay después del cursor (ejemplo `你的作业｜了吗`).
- Soporte de tonos tecleados en pinyin completo, tanto en todas las sílabas como en algunas (`shi4 jian4` → `事件`, `shi2 jian1` → `时间`).
- Capacidades multilingües: chino (simplificado y tradicional), inglés y cantonés (yue).
- Tareas de clasificación de texto (pipeline `text-classification` en el Hub), además de la inferencia como IME.

## Casos de uso
- Integración directa en el IME Zhiyi: el propio autor publica el proyecto como cliente de método de entrada; el modelo se ejecuta en un único archivo ONNX de 37,5 MB, lo que permite incrustarlo en aplicaciones de escritorio o móviles con poca memoria y sin GPU.
- Selección de candidatos en pinyin simplificado con tonos: en un editor de texto para usuarios que teclean con tonos, el modelo desambigua homófonos (`shi4 jian4` frente a `shi2 jian1`) usando la puntuación por candidato y un filtro de lectura opcional (los candidatos cuyos tonos no coinciden se colocan al final).
- Escritura en chino tradicional por códigos de forma: los usuarios de cangjie, quick, array 30 o dayi pueden teclear el código y el modelo puntúa los candidatos del diccionario del código, mejorando el orden por defecto del diccionario (la model card muestra 88,4% y 88,6% de precisión top-1 en array 30 y dayi frente a 54,9% y 57,6% del propio orden del diccionario).
- Composición de frases completas en chino y cantonés: tecleando solo pinyin o iniciales el modelo propone la frase entera, útil para dictado rápido y para entradas cortas en teclados de móvil; la evaluación reporta 60,0% de frase completa correcta sin tonos y 65,9% con tonos tecleados en los ejemplos de la card.
- Predicción de siguiente palabra o carácter: reduce las pulsaciones en conversaciones y en la redacción de texto en inglés o chino, con propuestas contextuales que leen también el texto posterior al cursor para huecos a mitad de redacción.
- Predicción de puntuación: los desarrolladores de teclados pueden ofrecer signos de puntuación como unidades siguientes (precisión en el top-5 de 83,6% en los datos de la card) para acelerar la escritura en chino e inglés.
- Investigación en modelos compactos de IME: el modelo y sus evaluaciones sirven como línea base reproducible para comparar técnicas de cuantización (PQ16), memoria de n-gramas con hash y encoders ligeros como ModernBERT en tareas de composición de texto.

## Benchmarks y rendimiento
La model card proporciona resultados en PyTorch fp32 con la tabla de n-gramas en PQ16, comparando la versión 1212 y la 1222:

| Prueba (PyTorch fp32, tabla PQ16) | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Word choice, palabras y pares (4.719), sin tonos / todas las sílabas con tono | 90,8% / 91,2% | 90,7% / 92,6% |
| Word choice, entrada larga (1.345), sin tonos / con tonos | 85,2% / 86,9% | 85,8% / 88,2% |
| Word choice, entrada larga con filtro de lectura, sin tonos / con tonos | 88,9% / 91,0% | 89,1% / 91,4% |
| Composición, pinyin largo (3.000), frase completa, sin tonos / todas / cerca de la mitad | 59,3 / 64,9 / 62,3% | 60,0 / 65,9 / 62,7% |
| Array 30 (3.000 filas), orden de tabla vs modelo | 84,4% | 88,4% |
| Dayi (3.000 filas), orden de tabla vs modelo | 87,0% | 88,6% |
| Cangjie 5 (comparación) | 94,3% | 94,2% |
| Quick 3 (comparación) | 76,3% | 77,4% |
| Word choice neutral v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49% | 94,30 / 94,38 / 92,58 / 72,80% |
| Composición re-rankada, web / chat | 56,7% / 46,3% | 57,4% / 46,2% |
| Composición re-rankada, pinyin tradicional / zhuyin / jyutping | 50,5 / 75,7 / 47,1% | 50,6 / 75,1 / 46,2% |
| Siguiente palabra, chino (modo palabra), primera / en top-5 | 13,9 / 25,9% | 14,2 / 25,7% |
| Siguiente unidad, incluyendo caracteres individuales (3.548) | 20,3 / 35,5% | 20,4 / 35,3% |
| Completado chino | 53,5 / 75,2% | 53,4 / 75,2% |
| Siguiente palabra, inglés | 22,0 / 41,4% | 21,9 / 41,2% |
| Puntuación (web, 2.191), primera / en top-5 | 51,8 / 83,5% | 52,5 / 83,6% |

Según la model card, sobre los conjuntos completos de word choice mejoran 13 de 17 y bajan 4, ninguna en más de 0,3 puntos. Para Array 30 y Dayi el orden del diccionario del código obtiene 54,9% y 57,6% respectivamente, y Cangjie 5 pesa 67,4% con Quick 3 en 39,1% (siempre respecto al orden de la tabla). En la información disponible no figuran benchmarks generalistas de LLM (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada para inferencia: el artefacto principal es un ONNX de 37,5 MB y el repositorio completo ocupa 0,8 GB; la tabla de n-gramas pesa 16 MB en PQ16. Con un peso de ~25 M de parámetros efectivos y 8-bit, la inferencia cabe holgadamente en menos de 1 GB de memoria, aunque no cómputo exacto se da en la información disponible.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) o incluso CPU puede ejecutar el modelo; la model card no menciona GPU de referencia ni benchmarks de latencia.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU y en dispositivos móviles, ya que el fichero es de 37,5 MB y el modelo se distribuye como ONNX.
- Opciones de despliegue: librería ONNX (`onnxruntime`), arquitectura compatible con safetensors; integración como librería del proyecto Zhiyi IME. No se mencionan en la información disponible soportes específicos de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zhiyi-zhen-feather (1222) | ~25 M efectivos + 64 M tabla (~89 M) | 128 tokens | Apache 2.0 | ONNX / safetensors | IME chino/inglés/cantonés; versiones 1212 y 1222 en el mismo repositorio |
| zhen-feather-1212 | ~25 M efectivos + tabla similar | 128 tokens | Apache 2.0 | ONNX / safetensors | Versión anterior, sustituida por 1222 en el mismo repo; la 1222 conserva sus entradas y salidas |
| jhu-clsp/mmBERT-small | no disponible en la información | no disponible | no disponible | safetensors | Modelo base del que hereda el encoder |
| Métodos de diccionario (orden de tabla de cangjie, quick, array, dayi) | n/a | n/a | n/a | n/a | Líneas base de la propia model card: 54,9-67,4% top-1 según código, frente a 77-94% del modelo |

No se dispone de otros modelos de IME comparables en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación: como modelo generativo de composición de frases, puede producir frases gramaticalmente válidas pero semánticamente incorrectas; en la evaluación de composición de pinyin largo la precisión de frase completa ronda el 60-66%.
- Limitación de contexto: la ventana es de 128 tokens, por lo que el contexto disponible para re-ranking de frases largas y relleno de huecos es acotado.
- Rendimiento desigual por idioma y modo de escritura: jyutping obtiene valores más bajos (46,2% en composición re-rankada) que zhuyin (75,1%) o pinyin tradicional (50,6%). El modelo fue entrenado originalmente sin tonos en pinyin simplificado y los tonos se aprenden indirectamente desde zhuyin.
- La tabla de n-gramas con hash puede introducir colisiones y sesgos en el vocabulario cubierto; solo se consultan unas pocas filas por posición.
- Los datos de evaluación son propios del autor (conjuntos creados por el desarrollador) y no están validados de forma independiente; no se han publicado comparaciones con benchmarks estándar.
- La licencia Apache 2.0 permite uso comercial sin restricciones declaradas, pero el modelo hereda lo que corresponda al modelo base `jhu-clsp/mmBERT-small`, cuya licencia no se detalla en la información proporcionada.
- No se describen datos de entrenamiento ni procedimiento de alineación (RLHF/DPO), por lo que no es posible evaluar sesgos conocidos con los datos disponibles.
- Para uso en producción conviene validar los escenarios de selección de candidatos y predicción de palabras con datos propios del usuario final, ya que los resultados reportados dependen del modo de entrada y del conjunto de pruebas.

## Enlaces
- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs o demos) adicionales en la información proporcionada.
