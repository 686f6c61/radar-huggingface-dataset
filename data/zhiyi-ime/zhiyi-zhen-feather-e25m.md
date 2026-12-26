# zhiyi-ime/zhiyi-zhen-feather-E25M

## Resumen

Zhiyi Zhen-Feather-E25M (nombre interno zhen-feather-1222) es un modelo compacto de método de entrada (IME) bilingüe chino-inglés desarrollado por Zhiyi IME, un proyecto abierto alojado en GitHub. Su función principal es asistir en la entrada de texto en chino simplificado y tradicional mediante pinyin (con o sin tonos), Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi, proponiendo candidatos de palabra, componiendo frases completas a partir de sílabas tecleadas y sugiriendo palabras o unidades siguientes.

El modelo parte del backbone jhu-clsp/mmBERT-small (32,97 M de parámetros) y se distribuye como un único archivo de 37,5 MB en formato ONNX cuantizado a 8 bits, junto con pesos en safetensors. Su diseño prioriza el despliegue local y de baja latencia: 8 capas transformer de ancho 256 con contexto de 128 tokens, un decodificador de 4 capas de ancho 384, un vocabulario de 32.000 tokens y una tabla de memoria n-grama compartida y hasheada de algo más de 1 millón de filas almacenada en cuantización de producto (16 MB).

La versión 1222 introdujo dos cambios destacados: lectura de tonos tecleados en pinyin simplificado (mejorando la selección de palabras con tonos al 92,6 % frente al 91,2 % de 1212) y los nuevos códigos de forma tradicional Array 30 y Dayi (88,4 % y 88,6 % de acierto en selección de palabra, frente al 84,4 % y 87,0 % de 1212). Es relevante ahora porque ofrece un rendimiento cercano al óptimo en tareas IME con menos de 37,5 MB de disco y capacidad de ejecución en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (8 capas de ancho 256, derivado de mmBERT-small) + decodificador de 4 capas de ancho 384 + tabla de memoria n-grama hasheada |
| Parametros totales | 32.967.361 (metadatos del Hub); ~89 M en total incluyendo la tabla n-grama (64 M valores) |
| Parametros activos | ~25 M efectivos según el autor (red que se ejecuta) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8 bits (ONNX), cuantizacion de producto PQ16 para la tabla n-grama (16 MB) |
| Idiomas soportados | zh (simplificado y tradicional), en, yue (cantonés vía Jyutping) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer de 8 capas y ancho 256, inicializado desde jhu-clsp/mmBERT-small, con un decodificador de 4 capas y ancho 384 y un vocabulario de 32.000 tokens. Comparte una tabla de memoria n-grama hasheada de 1.000.003 filas por 64 valores en cuantización de producto PQ16: en cada posición solo se consultan unas pocas filas, por lo que el coste computacional de la tabla es mínimo y los ~25 M de parámetros efectivos se concentran en la red neuronal.

El entrenamiento de la versión 1222 partió de zhen-feather-1212 y aplicó una ronda adicional sobre su propia mezcla más las nuevas filas de tonos en pinyin simplificado y los códigos Array 30 y Dayi; después se promediaron los pesos 0,7/0,3 con los de 1212 y se volvió a almacenar la tabla n-grama en PQ16. Los tonos se codifican como identificador de unidad silábica más 3833 × tono (tono 1-4 o 5 para neutro), con los que el modelo trata el pinyin simplificado de forma equivalente al Zhuyin. No se detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Selección de palabras (word choice): puntúa candidatos para chino simplificado con pinyin completo (con o sin tonos), inglés, chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases: a partir de sílabas tecleadas (pinyin, iniciales, Zhuyin con tonos, Jyutping) genera la frase completa y la reordena como modelo de lenguaje.
- Predicción de palabras siguientes: propone palabras chinas en modo chino, palabras inglesas en modo inglés, caracteres individuales y marcas de puntuación.
- Completado de palabras chinas parcialmente tecleadas.
- Relleno de huecos a mitad de texto: lee tanto el texto anterior como el posterior al cursor.
- Clasificación de texto (pipeline declarado en el Hub: text-classification).
- Multilingüe en zh, en y yue; sin soporte de visión ni audio.
- No se indica soporte de tool calling ni de agentes.

## Casos de uso

- Integración en teclados de smartphone y escritorio para chino: el modelo puntúa candidatos y propone palabras siguientes en menos de 37,5 MB, lo que permite incluirlo en apps sin depender de inferencia en la nube.
- Entrada de chino simplificado con tonos: usuarios que teclean pinyin con tonos obtienen desambiguación de homófonos; la selección de palabra con tonos alcanza el 92,6 % frente al 91,2 % sin tonos en las pruebas del autor.
- Entrada de chino tradicional con códigos de forma: soporte de Array 30, Dayi, Cangjie y Quick, los cuatro códigos de forma tradicional más usados, con precisión igual o superior a la tabla oficial en las pruebas del autor.
- Entrada en cantonés: Jyutping permite composición de frases (`nei hou maa` → `你好嗎`) y selección de palabra.
- Autocompletado o asistencia en editores de texto: el decodificador rellena huecos a mitad de texto leyendo el contexto posterior al cursor (`你的作业｜了吗`), útil en editores con cursor libre.
- Corrección o preferencia en teclados de escritorio: la puntuación de candidatos permite reordenar listas de sugerencias según contexto.
- Integración en aplicaciones de entrada personalizadas: los archivos ONNX y safetensors pueden cargarse con runtime ONNX o PyTorch en un pipeline de inferencia sencillo, y se pueden cuantizar a más bits o ejecutar en CPU.
- Investigación en IME: modelo pequeño y abierto (Apache-2.0) para experimentar con decodificación, tonos y memoria n-grama sin costo de entrenamiento.

## Benchmarks y rendimiento

Los siguientes datos son los publicados en la model card, comparando zhen-feather-1222 con zhen-feather-1212 (ejecución en PyTorch fp32, tabla en PQ16). El autor indica que en los conjuntos completos de selección de palabras, 13 de 17 métricas mejoran y ninguna empeora más de 0,3 puntos.

| Tarea (PyTorch, tabla PQ16) | 1212 | 1222 |
|---|---|---|
| Selección de palabra, palabras y pares (4.719): sin tonos / cada sílaba con tono | 90,8 / 91,2 % | 90,7 / 92,6 % |
| Selección de palabra, entrada larga (1.345): sin tonos / con tonos | 85,2 / 86,9 % | 85,8 / 88,2 % |
| Selección de palabra, entrada larga con filtro de lectura: sin tonos / con tonos | 88,9 / 91,0 % | 89,1 / 91,4 % |
| Composición, pinyin largo (3.000): frase completa, sin tonos / todos los tonos / mitad | 59,3 / 64,9 / 62,3 % | 60,0 / 65,9 / 62,7 % |
| Selección de palabra, 3.000 filas: Array 30 (tabla oficial: 54,9 %) | 84,4 % | 88,4 % |
| Selección de palabra, 3.000 filas: Dayi (tabla oficial: 57,6 %) | 87,0 % | 88,6 % |
| Selección de palabra, 3.000 filas: Cangjie 5 (tabla oficial: 67,4 %) | 94,3 % | 94,2 % |
| Selección de palabra, 3.000 filas: Quick 3 (tabla oficial: 39,1 %) | 76,3 % | 77,4 % |
| Selección de palabra, neutral v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | 94,30 / 94,38 / 92,58 / 72,80 % |
| Composición reordenada, web / chat | 56,7 / 46,3 % | 57,4 / 46,2 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 50,5 / 75,7 / 47,1 % | 50,6 / 75,1 / 46,2 % |
| Palabra siguiente china (modo palabra), primera / en el top-5 | 13,9 / 25,9 % | 14,2 / 25,7 % |
| Unidad siguiente, incluidos caracteres individuales (3.548) | 20,3 / 35,5 % | 20,4 / 35,3 % |
| Completado chino | 53,5 / 75,2 % | 53,4 / 75,2 % |
| Palabra siguiente inglesa | 22,0 / 41,4 % | 21,9 / 41,2 % |
| Puntuación: texto web, la unidad siguiente es un signo (2.191), primera / top-5 | 51,8 / 83,5 % | 52,5 / 83,6 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Artefacto de disco: 37,5 MB (ONNX cuantizado a 8 bits) o 0,8 GB para el repositorio completo con safetensors fp32.
- VRAM estimada: por debajo de 1 GB en 8 bits; unos 130 MB en fp32 para los 33 M de parámetros del backbone, más la tabla n-grama de 16 MB.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060/4060/4090) es sobrada; no se requiere A100 ni H100.
- Ejecución en CPU: viable, dado el tamaño de la red (~25 M de parámetros efectivos) y la consulta discontinua de la tabla n-grama.
- Despliegue: runtime ONNX por defecto (library_name onnx), PyTorch con safetensors; no hay soporte publicado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables directos (IME especializados de este tamaño) en la información disponible. Como referencia del backbone:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zhiyi Zhen-Feather-E25M | 32,97 M (Hub) / ~25 M efectivos / ~89 M con tabla | 128 tokens | Apache-2.0 | ONNX y safetensors en Hugging Face |
| jhu-clsp/mmBERT-small (base) | 32,97 M | 8.192 tokens | MIT (según publicación de mmBERT) | Hugging Face |
| zhen-feather-1212 (versión anterior) | Misma arquitectura | 128 tokens | Apache-2.0 | Sustituido en este repositorio |

## Limitaciones y advertencias

- Contexto muy corto (128 tokens): no apto para tareas de diálogo largo ni para reescritura de textos extensos.
- Orientado exclusivamente a IME: el pipeline es text-classification, no generación de texto libre.
- Riesgo de alucinación en composición de frases: la generación de frases a partir de sílabas puede producir frases gramaticales pero no deseadas; el reordenado como modelo de lenguaje reduce, pero no elimina, este riesgo.
- Exactitud moderada en algunas tareas: la palabra siguiente en inglés solo alcanza el 21,9 % en primera posición; el completado chino queda en 53,4 %.
- Soporte de cantonés (yue) limitado a Jyutping, sin tonos en la entrada simplificada ni códigos de forma.
- Los tonos en pinyin simplificado son nuevos en 1222 y no existían en 1212; modelos anteriores no los procesan.
- Licencia Apache-2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- Tamaño de la tabla n-grama (64 M valores) puede afectar a la memoria en despliegues con múltiples instancias concurrentes.
- La model card indica compatibilidad binaria de entradas/salidas con 1212, pero los códigos Array 30 y Dayi requieren marcas (`array:`, `dayi:`) además del código.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E25M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
