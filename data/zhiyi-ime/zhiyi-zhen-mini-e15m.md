# zhiyi-ime/zhiyi-zhen-mini-E15M

## Resumen

Zhiyi Mini-E15M (zhen-mini-1203) es un modelo compacto de clasificación de texto disenado especificamente para la eleccion de palabras, la composicion de frases y la prediccion de palabras siguientes en un motor de entrada (IME) para chino, ingles y cantonés. Lo desarrolla el proyecto Zhiyi IME, una iniciativa de teclado para telefonos moviles, y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que consigue un rendimiento util en tareas de IME con un coste computacional y de almacenamiento extremadamente bajos: unos 12 MB de pesos en 4 bits y 15 millones de parametros efectivos, lo que lo hace viable en dispositivos moviles sin conexion.

La arquitectura es un encoder ModernBERT de solo 4 capas y anchura 256 que se ejecuta dos veces con los mismos pesos (encoder en bucle), con una ventana de contexto de solo 32 tokens y un vocabulario de 32.000 tokens. Se complementa con una tabla de memoria n-grama compartida y con hash (250.007 filas x 64, almacenada como product quantization de 4 MB) que se consulta sin apenas computo. El modelo base es jhu-clsp/mmBERT-small y el modelo usa un decodificador de 2 capas que, ademas de predecir palabras siguientes, compone frases completas a partir de silabas escritas (pinyin, zhuyin, jyutping) y luego reordena sus propias frases como modelo de lenguaje.

La novedad de la version 1203 frente a la 1201 es que el decodificador conserva su capacidad de modelo de lenguaje mediante "replay" de texto de preentrenamiento durante el entrenamiento conjunto, lo que permite una segunda pasada de reordenacion de las frases compuestas y mejora la precision de la primera frase correcta entre 1,5 y 3 puntos porcentuales en los conjuntos evaluados. Es un modelo de investigacion y previsualizacion: el IME Zhiyi todavia no lo integra en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT de 4 capas y anchura 256, ejecutado dos veces con los mismos pesos (looped encoder); decodificador de 2 capas; tabla de memoria n-grama compartida y con hash |
| Parametros totales | 12.578.433 (segun safetensors); aproximadamente 15 M efectivos en la red que se ejecuta, mas 16 M valores de tabla n-grama consultados, unos 31 M en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | Pesos en 4 bits (bloques ggml Q4_0); tabla n-grama como PQ16; resto en F32; variante con decodificador en 8 bits (carpeta `onnx/w4-dec8`); soporte de 8-bit |
| Idiomas soportados | Chino (zh), ingles (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer tipo ModernBERT de 4 capas y anchura 256 que se aplica dos veces con los mismos pesos (un encoder en bucle), lo que duplica la profundidad efectiva sin aumentar el numero de parametros. La entrada se limita a 32 tokens de contexto y el vocabulario es de 32.000 tokens. Ademas del encoder, hay una tabla de memoria n-grama compartida y con hash de 250.007 filas por 64 dimensiones, almacenada como product quantization de 16 (PQ16) y que solo se consulta (unas pocas filas por posicion), por lo que apenas anade computo. El decodificador de 2 capas comparte pesos con el resto y dispone de un segundo vector de inicio que le permite leer las silabas codificadas y escribir la frase token a token sobre el mismo vocabulario de 32k, restringiendo los caracteres permitidos por cada silaba para que la salida siempre coincida con la entrada escrita.

El entrenamiento parte de los pesos preentrenados del modelo de lenguaje y de la base jhu-clsp/mmBERT-small. En la version 1203, cada paso de la etapa conjunta entrena tambien el decodificador con texto de preentrenamiento ("language-model replay"), lo que recupera la capacidad de modelo de lenguaje que la version 1201 habia perdido. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, ni si se emplearon RLHF o DPO. La innovacion principal es la reordenacion de las frases compuestas por el propio decodificador en modo palabra siguiente, combinando `log p(composition) + w · log P(language model)` con w = 1.0 para simplificado y 0.5 para tradicional.

## Capacidades

- Eleccion de palabras: asigna una puntuacion por candidato para chino simplificado e ingles, y para chino tradicional con pinyin, zhuyin, jyutping, cangjie y modo rapido.
- Composicion de frases: a partir de silabas escritas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) el decodificador escribe la frase completa, por ejemplo `qu gong yuan san bu` produce `去公园散步` y `nei hou maa` produce `你好嗎`.
- Reordenacion de frases: el decodificador, en modo palabra siguiente, puntua cada una de las 8 frases del beam y las reordena como modelo de lenguaje (novedad de la version 1203).
- Prediccion de palabras siguientes: propone las palabras siguientes tras confirmar una palabra, tanto en chino como en ingles, y tambien caracteres sueltos cuando se le pide.
- Completado de palabras: completa una palabra china cuyos primeros caracteres ya estan escritos.
- Relleno en medio del texto: con el cursor dentro del texto, lee tambien el texto posterior al cursor para rellenar un hueco.
- Capacidades multilingues limitadas a chino, ingles y cantonés.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Teclado movil sin conexion: el modelo cabe en unos 12 MB y se ejecuta en CPU, por lo que puede integrarse en un IME de telefono que funcione completamente offline sin enviar pulsaciones a la nube.
- Eleccion de palabras en chino simplificado: dado un contexto de hasta 32 tokens, puntua los candidatos y selecciona el caracter o palabra mas probable, con precision del 93,32 % en el conjunto neutral v2 segun la model card.
- Composicion de frases en pinyin: el usuario escribe silabas abreviadas o completas y el modelo genera la frase entera, util para teclados de chino simplificado con entrada rapida.
- Entrada en chino tradicional: soporta pinyin tradicional, zhuyin con tonos, jyutping y cangjie, lo que cubre usuarios de Taiwan, Hong Kong y Macao con una sola red.
- Prediccion de palabras siguientes en ingles: tras confirmar una palabra, propone la siguiente palabra inglesa, adecuado para teclados bilingues chino-ingles.
- Relleno de huecos en medio del texto: cuando el usuario coloca el cursor en medio de una frase, el modelo lee el texto posterior y sugiere el caracter o palabra que falta, util para edicion sobre la marcha.
- Investigacion en modelos de lenguaje ultrapequenos: sirve como banco de pruebas para tecnicas de encoder en bucle, cuantizacion agresiva a 4 bits y memorias n-grama con hash en entornos con recursos muy limitados.

## Benchmarks y rendimiento

Resultados de la model card (PyTorch, tabla como PQ16, beam 8). La columna "solo composicion" es la version 1203 antes de reordenar; "reordenado" aplica la segunda pasada del decodificador.

| Conjunto | Solo composicion | Reordenado |
|---|---|---|
| Texto web neutral (2.000 filas, cuatro estilos de escritura) | 42,6 % | 47,8 % |
| Chat neutral (LCCC, 1.800 filas) | 36,9 % | 38,6 % |
| Pinyin simplificado largo (3.000 filas) | 50,3 % | 53,0 % |
| Pinyin tradicional (3.000 filas, w = 0,5) | 40,2 % | 43,3 % |
| Zhuyin (3.000 filas, w = 0,5) | 69,5 % | 70,5 % |
| Jyutping (3.000 filas, w = 0,5) | 37,3 % | 39,4 % |

Eleccion de palabras (neutral v2-v5): 93,32 / 93,39 / 92,33 / 70,84 % (la version 1201 obtenia 92,98 / 93,31 / 92,30 / 70,98 %). Prediccion de palabras siguientes: chino 10,6 / 20,9 % (1201: 11,2 / 21,6 %), ingles 19,4 / 36,5 % (1201: 19,9 / 37,1 %), chino en medio del texto 12,1 / 24,7 % (1201: 13,5 / 26,0 %). Filas de caracteres raros en composicion: 12,9 / 13,3 % (1201: 17,1 / 19,2 %). A 4 bits la composicion pierde entre 3 y 5 puntos de frases completas. El coste de la reordenacion es de aproximadamente el doble de computo que la composicion sola: 1,67 mil millones de multiplicaciones-suma por fila web neutral (0,90 para escribir las frases y 0,77 para reordenar), y 22,6 ms por fila en CPU con 4 hilos frente a 13,2 ms sin reordenar.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni pruebas de razonamiento general, ya que el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en inferencia en 4 bits; el repositorio completo ocupa 0,4 GB y los pesos principales 12,9 MB.
- GPU recomendadas: no requiere GPU; el modelo esta pensado para CPU de telefono movil. Cualquier GPU consumer moderna (por ejemplo, RTX 4090) lo ejecutaria con enorme holgura, pero no es su objetivo.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos moviles; el cuello de botella es la CPU y la memoria, no la VRAM.
- Opciones de despliegue: ONNX Runtime (formato principal), PyTorch con safetensors; se menciona `example.py` con la clase `Composer` para la composicion y reordenacion.
- Latencia y throughput estimados: 22,6 ms por fila web neutral en CPU con 4 hilos (con reordenacion) y 13,2 ms sin reordenar; 1,67 mil millones de multiplicaciones-suma por fila en el modo con reordenacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1203) | 12,6 M totales, ~15 M efectivos | 32 tokens | IME: eleccion de palabras, composicion, palabra siguiente | Apache 2.0 | Hugging Face, ONNX y safetensors |
| Zhiyi zhen-mini-1201 (mismo repositorio) | Igual estructura | 32 tokens | Igual, sin reordenacion por modelo de lenguaje | Apache 2.0 | Historial del repositorio |
| jhu-clsp/mmBERT-small (modelo base) | No disponible en la informacion | No disponible | Modelo de lenguaje multilingue | No disponible en la informacion | Hugging Face |
| zhen-mini-next-preview-1116 | No disponible en la informacion | No disponible | Prediccion de palabras siguientes | No disponible en la informacion | GitHub release |

No se dispone de datos de benchmarks de modelos de IME comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (32 tokens), insuficiente para conversaciones largas o documentos; el modelo solo ve un fragmento local.
- Precision limitada: la prediccion de palabras siguientes ronda el 10-20 % en chino y el 19-36 % en ingles, y la composicion de frases completas se queda en el 37-53 % segun el conjunto.
- La cuantizacion a 4 bits degrada la composicion entre 3 y 5 puntos de frases completas; para preservar precision hay que usar la variante de decodificador en 8 bits (`onnx/w4-dec8`).
- Peor rendimiento en caracteres raros (12,9-13,3 % frente a 17,1-19,2 % de la version 1201).
- Solo cubre chino, ingles y cantonés; no es un modelo multilingue general.
- Es una previsualizacion: el IME Zhiyi todavia no lo integra en produccion.
- Riesgo de alucinacion en la composicion cuando la entrada es ambigua; el modelo restringe los caracteres por silaba, pero puede elegir palabras incorrectas.
- No se documentan sesgos especificos en la informacion disponible; al entrenarse con texto web y de chat (LCCC) puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la informacion disponible.
- No apto para tareas de razonamiento, codigo o matematicas; su diseno es exclusivamente para IME.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release del modelo zhen-mini-next-preview-1116: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-mini-next-preview-1116
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
