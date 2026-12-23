# zhiyi-ime/zhiyi-zhen-feather-E25M

## Resumen

Zhiyi Feather-E25M (zhen-feather-1222) es un modelo compacto de método de entrada (IME) para chino y inglés, desarrollado por el proyecto Zhiyi IME y publicado en Hugging Face bajo el identificador `zhiyi-ime/zhiyi-zhen-feather-E25M`. Resuelve tres tareas propias de un teclado predictivo: selección de palabras candidatas a partir de la entrada del usuario, composición de frases completas a partir de sílabas tecleadas y predicción de la siguiente palabra o carácter. Está diseñado para ejecutarse localmente en el propio dispositivo, con un único archivo de 37,5 MB.

El modelo se construye sobre `jhu-clsp/mmBERT-small` y combina 8 capas ModernBERT de anchura 256 que leen 128 tokens de contexto con un decodificador de 4 capas y anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria n-gram con hash compartida (1.000.003 filas x 64, almacenada en cuantización de producto PQ16). El autor denomina "E25M" a sus aproximadamente 25 millones de parámetros efectivos, a los que se suman los 64 millones de valores de la tabla de memoria consultada, para un total de unos 89 millones.

Es relevante porque demuestra que un modelo de menos de 100 millones de parámetros puede cubrir pinyin simplificado (con y sin tonos), pinyin tradicional, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi en un único archivo ONNX/Safetensors, con licencia Apache 2.0, lo que facilita su integración en teclados de escritorio y móviles sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador de 4 capas (anchura 384) + tabla de memoria n-gram con hash compartida |
| Parametros totales | 32.967.361 (metadatos del Hub); ~89 M contando los 64 M valores de la tabla n-gram; ~25 M efectivos |
| Parametros activos | No es MoE; la tabla n-gram solo se consulta (unas pocas filas por posición) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit (etiqueta del Hub), cuantización de producto PQ16 para la tabla n-gram; pesos en fp32 en PyTorch |
| Idiomas soportados | Chino (simplificado y tradicional), inglés y cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y Safetensors |

## Arquitectura y entrenamiento

La red sigue un esquema encoder-decoder asimétrico: un encoder ModernBERT de 8 capas y anchura 256 procesa hasta 128 tokens de contexto, y un decodificador de 4 capas y anchura 384 genera las salidas. La tabla de memoria n-gram (1.000.003 filas x 64 valores, 16 MB en PQ16) se consulta mediante hash por posición, aportando memoria léxica con un coste computacional mínimo. El vocabulario es de 32.000 tokens y el modelo base es `jhu-clsp/mmBERT-small`.

El entrenamiento de la versión 1222 partió de zhen-feather-1212, que se entrenó una ronda adicional sobre su propia mezcla más las nuevas filas (tonos en pinyin simplificado y los códigos Array 30 y Dayi), y después se promediaron los pesos 0,7 / 0,3 con 1212. La tabla n-gram se volvió a almacenar como PQ16. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Selección de palabras (word choice): puntúa candidatos para pinyin simplificado con y sin tonos, inglés, chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases (sentence composition): a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) genera la frase completa; por ejemplo, `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`.
- Reordenación de frases candidatas como modelo de lenguaje tras la composición.
- Predicción de la siguiente palabra (next word) en chino y en inglés, incluyendo caracteres individuales cuando se solicita.
- Predicción de signos de puntuación cuando se solicita (`，`, `。`, `？`, `》` tras un commit en chino; `.`, `,`, `!` tras una palabra en inglés).
- Completado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también lo que sigue al cursor.
- Lectura de tonos tecleados en pinyin simplificado (unidad de sílaba + 3833 x tono; tonos 1-4 o 5 para el neutro).
- Marcas de código para Array 30 y Dayi (`array:`, `dayi:`), análogas a Cangjie y Quick.

## Casos de uso

- Teclado predictivo de escritorio en Linux, Windows o macOS: el modelo puede integrarse en un IME local que puntúe candidatos y componga frases sin conexión, gracias a su tamaño de 37,5 MB y a su formato ONNX.
- Teclado móvil de bajo consumo: al ejecutarse en 8 bits y con ~25 M parámetros efectivos, es viable en dispositivos con recursos limitados, ofreciendo predicción de siguiente palabra y puntuación en chino e inglés.
- Entrada de chino tradicional con códigos de forma: usuarios de Cangjie, Quick, Array 30 o Dayi obtienen selección de candidatos con precisión superior a la del orden de la tabla de códigos (88,4 % en Array 30 y 88,6 % en Dayi frente a 54,9 % y 57,6 %).
- Entrada de cantonés con Jyutping: composición de frases y selección de palabras para usuarios de cantonés, con soporte de tonos en Zhuyin y pinyin.
- Autocompletado de texto en editores y formularios: la capacidad de rellenar huecos en mitad del texto permite sugerir palabras cuando el cursor está dentro de una frase ya escrita.
- Corrección y desambiguación de homófonos en pinyin: la lectura de tonos tecleados mejora la selección de palabras (`shi4 jian4` → `事件` frente a `shi2 jian1` → `时间`), útil en herramientas de transcripción o entrada asistida.
- Integración en pipelines de procesamiento de texto chino: la tarea `text-classification` del Hub permite reutilizar el encoder para puntuar candidatos en aplicaciones de normalización o desambiguación léxica.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan zhen-feather-1222 con zhen-feather-1212 en PyTorch fp32 con la tabla en PQ16:

| Prueba (pinyin simplificado completo, PyTorch) | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Selección de palabras y pares (4.719): sin tonos / con todos los tonos | 90,8 / 91,2 % | 90,7 / 92,6 % |
| Selección de palabras, entrada larga (1.345): sin tonos / con tonos | 85,2 / 86,9 % | 85,8 / 88,2 % |
| Con filtro de lectura (candidatos con tonos discordantes al final): sin tonos / con tonos | 88,9 / 91,0 % | 89,1 / 91,4 % |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todos / mitad | 59,3 / 64,9 / 62,3 % | 60,0 / 65,9 / 62,7 % |

| Selección de palabras, 3.000 filas cada una, PyTorch | Orden de la tabla de códigos | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9 % | 84,4 % | 88,4 % |
| Dayi (大易) | 57,6 % | 87,0 % | 88,6 % |
| Cangjie 5 (comparación) | 67,4 % | 94,3 % | 94,2 % |
| Quick 3 (comparación) | 39,1 % | 76,3 % | 77,4 % |

| Otras métricas (PyTorch, tabla en PQ16) | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Selección de palabras, neutro v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | 94,30 / 94,38 / 92,58 / 72,80 % |
| Composición reordenada, web neutro / chat | 56,7 / 46,3 % | 57,4 / 46,2 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 50,5 / 75,7 / 47,1 % | 50,6 / 75,1 / 46,2 % |
| Siguiente palabra, chino (modo palabra), primera / en las 5 | 13,9 / 25,9 % | 14,2 / 25,7 % |
| Siguiente unidad, caracteres individuales incluidos (3.548) | 20,3 / 35,5 % | 20,4 / 35,3 % |
| Completado en chino | 53,5 / 75,2 % | 53,4 / 75,2 % |
| Siguiente palabra, inglés | 22,0 / 41,4 % | 21,9 / 41,2 % |
| Puntuación: texto web, la siguiente unidad es un signo (2.191), primera / en las 5 | 51,8 / 83,5 % | 52,5 / 83,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 37,5 MB en un único archivo y el repositorio completo 0,8 GB; la inferencia cabe holgadamente en cualquier GPU con más de 1 GB de VRAM, y también en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sin presión de memoria.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en dispositivos móviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), integración en el proyecto Zhiyi IME, y conversión a otros runtimes si se dispone de los pesos Safetensors.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Feather-E25M | ~25 M efectivos (~89 M con tabla n-gram) | 128 tokens | IME chino/inglés/cantonés, selección de palabras, composición y siguiente palabra | Apache 2.0 | Hugging Face, ONNX y Safetensors |
| zhen-feather-1212 | Misma arquitectura que 1222 | 128 tokens | Versión anterior, sin tonos en pinyin simplificado ni Array 30/Dayi | Apache 2.0 | Publicado en el mismo repositorio |
| jhu-clsp/mmBERT-small | Modelo base multilingüe | No disponible | Encoder multilingüe generalista | No disponible | Hugging Face |

No se dispone de datos de otros modelos de IME comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tareas de IME (selección de palabras, composición y predicción); no es un modelo de propósito general para generación de texto libre, razonamiento o código.
- La ventana de contexto es de 128 tokens, suficiente para una frase o un párrafo corto, pero no para documentos largos.
- La precisión en composición de frases largas es moderada (60,0 % sin tonos y 65,9 % con todos los tonos en pinyin largo), por lo que conviene reordenar candidatos o combinar con un modelo de lenguaje adicional.
- La predicción de la siguiente palabra en inglés es baja (21,9 % en la primera posición y 41,2 % entre las cinco), inferior a la del chino.
- La versión 1222 todavía no está integrada en Zhiyi IME: el proyecto distribuye zhen-feather-1212 desde la versión 1.8.2, por lo que los usuarios de la aplicación no se benefician aún de las mejoras.
- Los resultados publicados corresponden a PyTorch fp32 con la tabla en PQ16; el rendimiento en ONNX 8-bit puede diferir y no se detalla en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de aviso de licencia en productos derivados.
- No se detallan sesgos conocidos ni tasas de alucinación en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E25M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.2 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
