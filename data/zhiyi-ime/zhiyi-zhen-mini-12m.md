# zhiyi-ime/zhiyi-zhen-mini-12M

## Resumen

Zhiyi Mini-E15M (zhen-mini-1203) es un modelo compacto de clasificación de texto disenado especificamente para motores de entrada (IME, input method editor) en telefonos. Lo desarrolla el proyecto Zhiyi IME y se distribuye bajo licencia Apache 2.0. Resuelve tres tareas concretas dentro de un teclado predictivo: eleccion de palabra entre candidatos, composicion de frases completas a partir de silabas escritas (pinyin, zhuyin, jyutping) y prediccion de la siguiente palabra.

El modelo parte de jhu-clsp/mmBERT-small y emplea una arquitectura ModernBERT de 4 capas con anchura 256 que se ejecuta dos veces con los mismos pesos (encoder en bucle o looped encoder), leyendo 32 tokens de contexto y manejando un vocabulario de 32.000 tokens. Los pesos ocupan unos 12 MB en cuantizacion de 4 bits, lo que lo hace viable en dispositivos moviles sin acelerador dedicado.

Su relevancia actual radica en la eficiencia: unos 15 millones de parametros efectivos de red mas una tabla de memoria n-grama de 16 millones de valores que solo se consulta, sumando unos 31 millones en total. La version 1203 introduce el reordenado de frases compuestas mediante el propio decoder como modelo de lenguaje, con ganancias medibles de varios puntos en la tasa de primera frase correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder en bucle, 4 capas x 2 pasadas, anchura 256) + decoder de 2 capas + tabla n-grama hasheada compartida |
| Parametros totales | 12.578.433 (pesos safetensors); ~15 M efectivos de red + 16 M de tabla n-grama (~31 M en total) |
| Parametros activos | no disponible (no es MoE; la tabla n-grama solo se consulta) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (ggml Q4_0 en matrices), 8 bits (variante `onnx/w4-dec8` con tabla de tokens en 8 bits), tabla n-grama en PQ16 |
| Idiomas soportados | zh (chino simplificado y tradicional), en (ingles), yue (cantonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo combina un encoder ModernBERT de 4 capas y anchura 256 que se ejecuta dos veces reutilizando los mismos pesos (looped encoder), con una ventana de contexto de 32 tokens y un vocabulario de 32.000 tokens. Comparte una tabla de memoria n-grama hasheada de 250.007 filas por 64 valores, almacenada como product quantization (PQ16) y de unos 4 MB, que solo se consulta (unas pocas filas por posicion, con coste computacional casi nulo). La composicion de frases no usa una cabeza separada: el decoder de 2 capas dispone de un segundo vector de inicio y, al arrancar con el, lee las silabas codificadas y escribe la frase token a token sobre el mismo vocabulario de 32k, restringiendo los caracteres permitidos por cada silaba para garantizar que la salida coincide con la entrada tecleada.

El entrenamiento parte de los pesos preentrenados como modelo de lenguaje de mmBERT-small. En la version 1203, cada paso de la etapa conjunta entrena tambien el decoder sobre el texto de preentrenamiento (language-model replay), lo que recupera capacidad de modelado linguistico perdida en 1201: usado en solitario para elegir entre candidatos, el decoder pasa de ~58% a 67,0% (los pesos preentrenados darian 69,2%). La innovacion clave de 1203 es el reordenado de las 8 frases del beam mediante el decoder en modo siguiente-palabra, puntuando cada frase como modelo de lenguaje y ordenandolas por `log p(composition) + w · log P(language model)` (w = 1,0 para simplificado, 0,5 para tradicional). El coste es aproximadamente el doble de computo que la composicion sola: 1,67 miles de millones de multiply-adds por fila de texto web neutral (0,90 en escritura de frases y 0,77 en reordenado).

## Capacidades

- Eleccion de palabra: una puntuacion por candidato para chino simplificado e ingles, y para chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composicion de frases a partir de silabas tecleadas: pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos y jyutping (por ejemplo, `qu gong yuan san bu` produce `去公园散步`).
- Reordenado de frases compuestas mediante el decoder como modelo de lenguaje (nuevo en 1203).
- Prediccion de siguientes palabras tras confirmar una palabra: palabras en chino simplificado en modo chino e ingles en modo ingles, y tambien caracteres sueltos cuando se solicitan.
- Completado de palabras chinas cuyos primeros caracteres ya estan escritos.
- Relleno de huecos en medio del texto: con el cursor dentro del texto, el modelo tambien lee lo que hay despues del cursor.
- Capacidades multilingues limitadas a chino (simplificado y tradicional), ingles y cantonés.
- Clasificacion de texto (pipeline `text-classification`) mediante puntuacion de candidatos.

## Casos de uso

- Teclados predictivos en movil: el modelo cabe en unos 12 MB en 4 bits y lee 32 tokens de contexto, por lo que puede ejecutarse en el propio dispositivo para elegir la palabra correcta entre los candidatos de un teclado pinyin o zhuyin sin conexion a red.
- Composicion de frases en pinyin para usuarios de chino simplificado: a partir de silabas como `w m ming tian jian`, el decoder escribe `我们明天见`, y el reordenado por modelo de lenguaje eleva la tasa de primera frase correcta del 50,3% al 53,0% en pinyin simplificado largo.
- Entrada en chino tradicional con metodos foneticos y de formas: soporta zhuyin con tonos, jyutping y cangjie, con tasas de primera frase correcta tras reordenado del 70,5% (zhuyin), 43,3% (pinyin tradicional) y 39,4% (jyutping).
- Prediccion de siguiente palabra en chats y mensajeria: tras confirmar una palabra, el decoder propone las siguientes palabras chinas o inglesas, util para acelerar la escritura en aplicaciones de mensajeria con vocabulario cotidiano (evaluado sobre LCCC).
- Autocompletado en mitad de una frase: con el cursor dentro del texto, el modelo lee lo que hay despues del cursor y rellena el hueco, lo que sirve para edicion y correccion sobre texto ya escrito.
- Escritura en cantonés en telefonos: el soporte de jyutping y yue permite a usuarios de Hong Kong y Guangdong componer frases en su variedad linguistica sin cambiar de teclado.
- Integracion en pipelines de clasificacion ligera: al exponerse como `text-classification` en ONNX, puede puntuar candidatos en aplicaciones de autocompletado o desambiguacion en entornos con recursos muy limitados.

## Benchmarks y rendimiento

Datos de la model card (PyTorch, tabla como PQ16, beam 8). La tabla compara la composicion sola frente al reordenado por modelo de lenguaje en la tasa de primera frase correcta:

| Conjunto de evaluacion | Composicion sola | Reordenada |
|---|---|---|
| Texto web neutral (2.000 filas, cuatro estilos de tecleo) | 42,6% | 47,8% |
| Chat neutral (LCCC, 1.800 filas) | 36,9% | 38,6% |
| Pinyin simplificado largo (3.000 filas) | 50,3% | 53,0% |
| Pinyin tradicional (3.000 filas, w = 0,5) | 40,2% | 43,3% |
| Zhuyin (3.000 filas, w = 0,5) | 69,5% | 70,5% |
| Jyutping (3.000 filas, w = 0,5) | 37,3% | 39,4% |

Eleccion de palabra (neutral v2-v5): 93,32 / 93,39 / 92,33 / 70,84% (1201: 92,98 / 93,31 / 92,30 / 70,98%). Decoder en solitario como modelo de lenguaje para elegir entre candidatos: 67,0% (1201: ~58%; pesos preentrenados: 69,2%). Siguientes palabras: chino 10,6 / 20,9% (1201: 11,2 / 21,6%), ingles 19,4 / 36,5% (1201: 19,9 / 37,1%), chino en mitad de texto 12,1 / 24,7% (1201: 13,5 / 26,0%). Filas de caracteres raros en composicion: 12,9 / 13,3% (1201: 17,1 / 19,2%).

## Requisitos de hardware

- VRAM estimada: minima; los pesos ocupan unos 12 MB en 4 bits y unos 12,9 MB el fichero safetensors completo, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU de telefono. En servidor, cualquier GPU (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en todas; tambien en dispositivos moviles.
- Opciones de despliegue: ONNX Runtime (formato principal del repo), llama.cpp no aplica por ser un modelo de clasificacion/composicion especifico, y ejecucion directa en PyTorch segun `example.py` del proyecto Zhiyi IME.
- Latencia y throughput: en CPU con 4 hilos, 22,6 ms por fila de texto web neutral con reordenado, frente a 13,2 ms con composicion sola. Coste computacional de 1,67 miles de millones de multiply-adds por fila (0,90 en escritura y 0,77 en reordenado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1203) | ~15 M efectivos + 16 M tabla n-grama | 32 tokens | IME: eleccion de palabra, composicion, siguiente palabra | apache-2.0 | Hugging Face (ONNX, safetensors) |
| zhen-mini-1201 (version anterior, mismo repo) | misma estructura | 32 tokens | IME | apache-2.0 | Historial del repositorio |
| jhu-clsp/mmBERT-small (modelo base) | no disponible en la informacion | no disponible | modelo de lenguaje multilingue | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de modelos de IME comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (32 tokens), insuficiente para tareas de lenguaje general o documentos largos.
- El modelo esta especializado en IME: no es un modelo conversacional ni de generacion abierta; su uso fuera de eleccion de palabra, composicion y prediccion no esta soportado.
- A 4 bits, la composicion pierde 3-5 puntos de frases completas (la eleccion de palabra y las siguientes palabras pierden mucho menos); la carpeta `onnx/w4-dec8` mantiene la tabla de tokens en 8 bits para mitigarlo.
- Las siguientes palabras y la composicion de caracteres raros empeoran ligeramente respecto a 1201 (por ejemplo, caracteres raros en composicion: 12,9 / 13,3% frente a 17,1 / 19,2%).
- Idiomas limitados a chino simplificado, chino tradicional, ingles y cantonés; no cubre otras lenguas.
- Es una vista previa: Zhiyi IME todavia no lo utiliza en produccion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al ser un modelo de puntuacion restringido por las silabas tecleadas, el riesgo de salidas fuera de la entrada es bajo en composicion, pero la eleccion de palabra puede reflejar sesgos del corpus de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del modelo base mmBERT-small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-12M
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la version 1116: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-mini-next-preview-1116
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
