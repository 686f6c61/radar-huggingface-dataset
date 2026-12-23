# zhiyi-ime/zhiyi-zhen-mini-E15M

## Resumen

Zhiyi Mini-E15M (zhen-mini-1222) es un modelo compacto de método de entrada (IME) desarrollado por zhiyi-ime para uso en teléfonos, orientado a la selección de palabras, la composición de frases y la predicción de siguientes palabras en chino y inglés. Se construye sobre jhu-clsp/mmBERT-small y emplea un codificador en bucle de 4 capas ModernBERT de anchura 256 ejecutado dos veces con los mismos pesos, junto con una tabla de memoria n-grama con hash compartida (250.007 filas x 64, almacenada como cuantización de producto de 4 bits).

El modelo ocupa aproximadamente 12 MB en disco y maneja unos 15 M de parámetros efectivos, más 16 M de valores en la tabla n-grama, para un total de unos 31 M. Lee 32 tokens de contexto y utiliza un vocabulario de 32.000 tokens. Su relevancia radica en ofrecer un IME neural desplegable en dispositivos con recursos muy limitados, cubriendo pinyin simplificado con y sin tonos, pinyin tradicional, zhuyin, jyutping, cangjie, quick, Array 30 y Dayi.

La versión 1222 añade tonos en pinyin simplificado y dos códigos de forma tradicional adicionales (Array 30 y Dayi), manteniendo la misma estructura y los mismos archivos ONNX que la versión 1212.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT en bucle (4 capas, anchura 256, ejecutado dos veces con los mismos pesos) + decodificador de 2 capas + tabla de memoria n-grama con hash |
| Parametros totales | 12.578.433 (metadatos del Hub); ~31 M en total contando la tabla n-grama (15 M efectivos + 16 M de valores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (pesos), 8 bits, tabla n-grama en cuantizacion de producto PQ16 |
| Idiomas soportados | zh, en, yue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-small y adopta un codificador ModernBERT en bucle: 4 capas de anchura 256 que se ejecutan dos veces compartiendo los mismos pesos. Sobre esta base se añade un decodificador de 2 capas que comparte el vocabulario de 32.000 tokens y dispone de un segundo vector de inicio para la composición de frases. La tabla de memoria n-grama con hash (250.007 filas x 64, almacenada como PQ16) se consulta por filas en cada posición, con un coste de cómputo mínimo. El modelo lee 32 tokens de contexto.

El entrenamiento de la versión 1222 partió de la 1212, con una ronda adicional sobre su propia mezcla más las nuevas filas (tonos en pinyin simplificado, Array 30 y Dayi), seguida de un promedio de pesos 0,7 / 0,3 con la 1212. La tabla n-grama se volvió a almacenar como PQ16. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset, ni si se empleó RLHF o DPO.

## Capacidades

- Selección de palabras (word choice): puntuación por candidato para chino simplificado con pinyin completo con o sin tonos, inglés, chino tradicional con pinyin, zhuyin, jyutping, cangjie, quick, Array 30 y Dayi.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, zhuyin con tonos, jyutping) el decodificador escribe la frase completa y luego la reordena como modelo de lenguaje.
- Predicción de siguientes palabras: propone palabras tras confirmar una palabra, caracteres individuales cuando se solicita, y signos de puntuación según el modo (chino o inglés).
- Completado de palabras chinas a partir de los primeros caracteres ya tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también el texto posterior al cursor.
- Soporte de tonos en pinyin simplificado (tonos 1-4 y 5 para el tono neutro).
- Multilingüe en zh, en y yue.
- No se menciona soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Teclado de método de entrada en teléfonos: el modelo ocupa unos 12 MB y 15 M de parámetros efectivos, lo que permite ejecutarlo en dispositivos móviles con recursos limitados para selección de palabras y predicción de siguientes palabras en chino e inglés.
- Composición de frases en pinyin: a partir de sílabas como `qu gong yuan san bu` el modelo genera `去公园散步`, útil para usuarios que teclean pinyin completo o iniciales y necesitan la frase completa.
- Entrada en chino tradicional con códigos de forma: soporta cangjie, quick, Array 30 y Dayi, cubriendo usuarios de Hong Kong, Taiwán y comunidades que emplean estos códigos.
- Entrada en cantonés con jyutping: la composición y la selección de palabras aceptan jyutping (por ejemplo `nei hou maa` → `你好嗎`), adecuado para usuarios de yue.
- Predicción de puntuación y siguientes palabras: tras confirmar una palabra china o inglesa, el modelo propone signos de puntuación y palabras siguientes, reduciendo pulsaciones en la escritura de mensajes.
- Relleno de texto en mitad de una frase: con el cursor dentro del texto, el modelo lee el contexto posterior para completar huecos, útil en edición de mensajes y notas.
- Integración en pipelines de IME personalizados: al exportarse en ONNX con entradas y salidas estables entre versiones (1201, 1212, 1222), permite sustituir versiones sin cambiar la integración.

## Benchmarks y rendimiento

Resultados en PyTorch fp32 con la tabla como PQ16, comparando zhen-mini-1212 y zhen-mini-1222:

| Prueba | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|
| Selección de palabras, palabras y pares (4.719): sin tonos / todas las sílabas con tono | 89,6 / 89,8% | 90,0 / 90,2% |
| Selección de palabras, entrada larga (1.345): sin tonos / con tonos | 83,9 / 85,0% | 83,6 / 84,5% |
| Selección de palabras, entrada larga con filtro de lectura: sin tonos / con tonos | 87,1 / 88,4% | 87,0 / 87,5% |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todas / mitad | 50,3 / 55,9 / 52,5% | 50,2 / 57,0 / 53,5% |
| Selección de palabras, Array 30 (3.000 filas) | 82,0% | 86,5% |
| Selección de palabras, Dayi (3.000 filas) | 84,7% | 87,1% |
| Selección de palabras, Cangjie 5 (comparación) | 92,6% | 93,4% |
| Selección de palabras, Quick 3 (comparación) | 72,1% | 74,1% |
| Selección de palabras, neutral v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84% | 93,40 / 93,37 / 92,30 / 71,25% |
| Composición reordenada, web neutro / chat | 47,2 / 38,7% | 47,3 / 38,7% |

Como referencia, el orden de la tabla de códigos alcanza 54,9% en Array 30, 57,6% en Dayi, 67,4% en Cangjie 5 y 39,1% en Quick 3.

## Requisitos de hardware

- VRAM estimada: unos 12 MB de pesos en disco en 4 bits; la inferencia cabe holgadamente en cualquier GPU consumer y en dispositivos móviles.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobrada, y el modelo está pensado para ejecución en teléfonos.
- Cabe en GPU consumer: sí, en todas.
- Opciones de despliegue: ONNX (librería declarada), safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1222) | ~15 M efectivos + 16 M tabla n-grama | 32 tokens | apache-2.0 | IME chino/inglés, ONNX, 4 bits |
| zhen-mini-1212 | misma estructura | 32 tokens | apache-2.0 | Versión anterior, sin tonos en pinyin simplificado ni Array 30/Dayi |
| jhu-clsp/mmBERT-small | no disponible en la información | no disponible | no disponible | Modelo base sobre el que se construye |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy corto (32 tokens): no apto para tareas que requieran contexto extenso.
- El modelo está especializado en tareas de IME (selección de palabras, composición, predicción); no es un modelo de propósito general.
- En selección de palabras con entrada larga, la versión 1222 obtiene resultados ligeramente inferiores a la 1212 (83,6 frente a 83,9% sin tonos; 84,5 frente a 85,0% con tonos).
- La composición reordenada en chat se mantiene en 38,7%, sin mejora respecto a la 1212.
- Los tonos en pinyin simplificado aportan mejoras limitadas en selección de palabras (la 1212 nunca se entrenó con tonos en simplificado).
- No se detallan sesgos conocidos, riesgo de alucinación ni restricciones adicionales de licencia más allá de apache-2.0.
- Para producción, conviene validar el comportamiento en los códigos de forma (Array 30, Dayi) con datos propios, ya que las métricas provienen de conjuntos de prueba específicos.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Repositorio del proyecto: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: jhu-clsp/mmBERT-small (no se proporciona URL en la información disponible)
