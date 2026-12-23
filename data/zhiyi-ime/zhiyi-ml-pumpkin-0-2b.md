# zhiyi-ime/zhiyi-ml-pumpkin-0.2B

## Resumen

Zhiyi pumpkin-E92M (también identificado como ml-pumpkin-1222) es un modelo especializado en métodos de entrada (IME) desarrollado por zhiyi-ime, orientado a la selección de palabras, la composición de texto y la predicción de la siguiente palabra en seis idiomas: chino simplificado y tradicional, inglés, japonés, coreano y vietnamita. Se construye sobre el encoder multilingüe jhu-clsp/mmBERT-small y añade un decodificador de 8 capas, todo empaquetado en un único archivo ONNX.

El modelo combina 16 capas de ModernBERT de anchura 384 con una ventana de contexto de 256 tokens, una tabla de memoria de n-gramas compartida de 2.000.003 filas × 64 valores almacenada como cuantización de producto (32 MB) y un decodificador de 8 capas. El autor distingue entre unos 92 M de parámetros efectivos (la red que se ejecuta) y unos 128 M de valores de tabla de n-gramas que solo se consultan, sumando aproximadamente 220 M en total. Los metadatos del Hub indican 124.022.665 parámetros de pesos completos.

Es relevante porque cubre un nicho poco atendido por los modelos generalistas: la predicción y desambiguación a nivel de sílaba y palabra para esquemas de entrada como pinyin (con o sin tonos), Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi. La versión 1222 añade pinyin simplificado con tonos escritos y dos códigos de forma tradicional nuevos (Array 30 y Dayi), manteniendo la misma interfaz de entrada y salida que la versión anterior ml-pumpkin-1214.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + decodificador de 8 capas (4 con self-attention, 4 ligeras con cosine cross-attention) + tabla de memoria de n-gramas con cuantización de producto |
| Parametros totales | 124.022.665 (metadatos Hub); ~220 M contando la tabla de n-gramas (92 M efectivos) |
| Parametros activos | No disponible (no es MoE; los ~92 M efectivos son la red que se ejecuta) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Tabla de n-gramas almacenada como PQ16 (32 MB); pesos exportados en ONNX y safetensors |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (un único archivo) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, conservando su tokenizador (100.000 tokens) y 16 capas de ModernBERT con anchura 384. Sobre ese encoder se añade un decodificador de 8 capas: las 4 primeras emplean self-attention y las 4 restantes son capas ligeras con cosine cross-attention y un bloque feed-forward, sin self-attention. La memoria de n-gramas es una tabla compartida con hash de 2.000.003 filas × 64 valores, almacenada como cuantización de producto PQ16 (32 MB), que se consulta en unas pocas filas por posición con coste de cómputo mínimo.

El entrenamiento de la versión 1222 partió de ml-pumpkin-1214, que realizó una ronda corta adicional sobre su propia mezcla de datos más las nuevas filas (tonos en pinyin simplificado, Array 30 y Dayi), y luego se promediaron los pesos 0,7 / 0,3 con 1214. La tabla de n-gramas se volvió a almacenar como PQ16. El autor no detalla el número total de tokens de entrenamiento ni la composición completa del dataset en la información disponible. La arquitectura se describe como el mismo diseño que Flash 1222, pero con el doble de profundidad de encoder, el doble de contexto y cuatro capas ligeras de decodificador frente a las dos de Flash.

## Capacidades

- Selección de palabras (word choice): una puntuación por candidato en chino simplificado (pinyin completo con o sin tonos escritos), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición: el decodificador escribe una frase token a token, un carácter por sílaba tecleada (en japonés, por kana), en chino simplificado, chino tradicional y japonés. Genera 8 frases (beam 8) y el mismo decodificador, leído como modelo de lenguaje, las reordena.
- Predicción de siguientes palabras en los seis idiomas: completar palabra tras confirmar una, a mitad de texto (leyendo también el texto posterior al cursor), caracteres sueltos cuando se solicita y signos de puntuación (，。！., y el resto de marcas de cada idioma) como unidad propia.
- Soporte de tonos en pinyin simplificado: el tono se codifica como id de unidad + 3833 × tono (tonos 1-4 o 5 para el neutro), configurable en `config.json` (`ml.tones`).
- Marcas de código de forma para Array 30 y Dayi mediante prefijos `array:` y `dayi:` (`config.json` `ml.shape_marks`).
- Clasificación de texto (pipeline_tag: text-classification) y predicción de siguiente palabra.
- No se menciona soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Motor de IME de escritorio y móvil: el modelo puntúa candidatos por sílaba o palabra en pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi, integrándose en el motor de entrada para ordenar la lista de candidatos en tiempo real con 256 tokens de contexto.
- Composición de frases largas en chino y japonés: el decodificador convierte una secuencia larga de sílabas o kanas en una frase completa, generando 8 hipótesis con beam 8 y reordenándolas con el propio decodificador como modelo de lenguaje.
- Autocompletado de siguiente palabra en editores y formularios: tras confirmar una palabra, el modelo predice la siguiente unidad en los seis idiomas, incluyendo caracteres sueltos y signos de puntuación, leyendo también el texto posterior al cursor.
- Escritura asistida en chino tradicional con códigos de forma: usuarios de Cangjie, Quick, Array 30 o Dayi obtienen desambiguación de candidatos; en las pruebas del autor, Array 30 pasa de 54,9 % (orden de la tabla de códigos) a 88,0 % con el modelo.
- Transcripción y entrada de texto multilingüe en aplicaciones de chat: al cubrir zh, en, ja, ko, vi y yue, un mismo modelo sirve para predicción de siguiente palabra y completado en conversaciones multi-idioma.
- Integración en pipelines de corrección o normalización de texto: la salida de clasificación por candidato puede usarse para puntuar alternativas en tareas de desambiguación de entrada romanizada antes de enviar el texto a un sistema posterior.
- Despliegue en dispositivos con recursos limitados: al exportarse como un único archivo ONNX con ~92 M de parámetros efectivos y una tabla de 32 MB, es viable en entornos de escritorio y móviles sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan ml-pumpkin-1222 con ml-pumpkin-1214 en PyTorch fp32 con la tabla como PQ16:

| Prueba (PyTorch, tabla PQ16) | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Selección de palabras, pinyin completo simplificado, sin tonos / con todos los tonos (4.719) | 91,5 / 92,2 % | 91,6 / 92,9 % |
| Selección de palabras, entrada larga (1.345), sin tonos / con todos los tonos | 86,4 / 89,6 % | 86,5 / 90,0 % |
| Composición, pinyin largo (3.000), frase completa, sin tonos / todos / mitad | 62,8 / 66,3 / 62,3 % | 62,7 / 67,1 / 63,3 % |
| Array 30 (3.000 filas) | 83,2 % | 88,0 % |
| Dayi (3.000 filas) | 85,0 % | 88,6 % |
| Cangjie 5 (comparación) | 95,5 % | 95,4 % |
| Quick 3 (comparación) | 79,4 % | 79,3 % |
| Selección de palabras, neutral v2 / v3 / v4 / v5 | 94,97 / 94,53 / 91,92 / 76,88 % | 94,82 / 94,50 / 92,08 / 76,86 % |
| Composición reordenada, web / chat | 58,6 / 46,5 % | 57,8 / 46,3 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 56,1 / 79,8 / 51,2 % | 56,1 / 79,3 / 52,0 % |
| Composición reordenada, kana japonés | 77,8 % | 77,6 % |
| Siguiente palabra, chino, primera / en el top 5 | 15,6 / 27,8 % | 15,7 / 28,0 % |
| Siguiente unidad, incluyendo caracteres sueltos | 20,8 / 36,8 % | 20,4 / 36,9 % |
| Siguiente palabra, inglés | 24,0 / 43,9 % | 24,5 / 44,1 % |
| Completado en inglés | 27,9 / 38,0 % | 26,4 / 39,5 % |
| Completado en japonés | 53,0 / 75,2 % | 52,0 / 75,2 % |

En los conjuntos completos de selección de palabras, el autor indica que 10 de 23 métricas suben y 12 bajan. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~92 M de parámetros efectivos en fp32 serían unos 0,4 GB de pesos, más la tabla PQ16 de 32 MB y las activaciones para 256 tokens de contexto.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada para fp32.
- Cabe en GPU consumer: sí, con amplio margen; también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (formato principal, un único archivo), y safetensors para PyTorch. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin-1222 | 124.022.665 (Hub); ~92 M efectivos + tabla de 128 M valores | 256 tokens | IME multilingüe: selección de palabras, composición, siguiente palabra | apache-2.0 | Hugging Face (ONNX, safetensors) |
| zhiyi-ml-pumpkin-1214 | No disponible | No disponible | IME multilingüe (versión anterior) | apache-2.0 | Historial del repositorio |
| zhiyi-ml-flash-E73M | ~73 M efectivos (según el nombre) | No disponible | IME multilingüe (versión más ligera) | apache-2.0 | Hugging Face (zhiyi-ime) |
| jhu-clsp/mmBERT-small | No disponible | No disponible | Encoder multilingüe base | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una vista previa: el propio autor indica que Zhiyi IME no lo usa todavía porque su motor no puede ejecutar las capas ligeras del decodificador.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado; en composición de frases largas la precisión de frase completa ronda el 62-67 %, por lo que puede producir secuencias incorrectas.
- Limitación de contexto: 256 tokens, insuficiente para documentos largos.
- Restricción de idioma: entrenado para seis idiomas concretos; no se garantiza comportamiento fuera de ellos.
- Licencia apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- En los conjuntos completos de selección de palabras, 12 de 23 métricas empeoran respecto a 1214, por lo que conviene validar en el caso de uso concreto antes de sustituir la versión anterior.
- El rendimiento en predicción de siguiente palabra es bajo en términos absolutos (15,7 % en chino para la primera opción, 24,5 % en inglés), adecuado solo como sugerencia y no como predicción determinista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-0.2B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo Flash 1222: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Colección de modelos Zhiyi: https://huggingface.co/zhiyi-ime
