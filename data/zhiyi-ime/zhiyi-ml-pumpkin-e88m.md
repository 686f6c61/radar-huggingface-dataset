# zhiyi-ime/zhiyi-ml-pumpkin-E88M

## Resumen

Zhiyi pumpkin-E92M (también referido como ml-pumpkin-1214) es un modelo especializado en métodos de entrada (IME, *input method editor*) multilingüe desarrollado por Zhiyi IME. No es un modelo generativo de propósito general, sino un clasificador y predictor de secuencias diseñado para asistir la escritura en chino simplificado, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita. Se construye sobre el encoder jhu-clsp/mmBERT-small y añade una cabeza de selección de candidatos, una tabla de memoria de n-gramas compartida y un decoder de 8 capas.

El modelo resuelve tres tareas concretas de un IME: selección de palabra (*word choice*) entre candidatos, composición de frases largas a partir de sílabas tecleadas (el decoder escribe la frase token a token y luego la reordena con beam 8) y predicción de siguientes palabras o signos de puntuación. Su relevancia radica en que integra estas tres funciones en un único archivo ONNX con unos 92 M de parámetros efectivos (unos 220 M en total contando la tabla de n-gramas de 128 M de valores), lo que permite desplegarlo en dispositivos de usuario final con latencia baja.

La arquitectura combina 16 capas de ModernBERT de anchura 384, un vocabulario reducido a 100.000 tokens del tokenizador de mmBERT-small, una ventana de contexto de 256 tokens y un decoder híbrido que alterna capas con auto-atención y capas ligeras con *cross-attention* coseno. Se distribuye bajo licencia Apache 2.0 en formatos safetensors y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + cabeza de word choice + tabla de n-gramas con hash + decoder de 8 capas (4 con self-attention, 4 ligeras con cosine cross-attention) |
| Parámetros totales | ~220 M (92 M efectivos en la red + tabla de n-gramas de 128 M valores, 2.000.003 filas × 64 en product quantization, 32 MB) |
| Parámetros activos | No aplica (no es MoE); los 92 M efectivos son los que ejecutan cómputo por posición |
| Longitud de contexto | 256 tokens (word choice); 282 tokens (composición) |
| Tipos de cuantización | safetensors F16 con cuantización a Q8_0 en carga; ONNX int8 (136 MB) y slim (111 MB); tabla de n-gramas en PQ16 |
| Idiomas soportados | chino (simplificado y tradicional: pinyin, Zhuyin, Jyutping, Cangjie, Quick), inglés, japonés, coreano, vietnamita, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F16) y ONNX (int8 / slim) |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | text-classification |
| Tamaño del repo | 1,6 GB |
| Vocabulario | 100.000 tokens del tokenizador de mmBERT-small |

## Arquitectura y entrenamiento

El encoder sigue el diseño ModernBERT con 16 capas de anchura 384, lo que duplica la profundidad del modelo Flash 1213 de la misma familia. Sobre él se añade una cabeza de selección que puntúa cada candidato y una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64 valores almacenados como product quantization de 32 MB) que se consulta por posición con muy poco cómputo. El decoder tiene 8 capas: las cuatro primeras usan self-attention y las cuatro últimas son capas ligeras sin self-attention que leen el contexto y la tabla mediante *cosine cross-attention* (q y k normalizados, temperatura aprendida por cabeza limitada a 100) más un bloque feed-forward. Todo se empaqueta en un único archivo ONNX.

El entrenamiento parte de los pesos de ml-pumpkin-1202 sobre los datos de ese modelo, con el decoder reentrenado para la nueva tarea de composición. La composición funciona así: el decoder parte de un vector de composición propio, lee las sílabas tecleadas a través del encoder y escribe la frase token a token (un carácter por sílaba, o por kana en japonés); genera 8 frases con beam 8 y el mismo decoder, leído como modelo de lenguaje con un tercer vector de inicio y su propio sesgo de salida, las reordena sumando ambas puntuaciones. El coste de cómputo por fila web es de 23,7 mil millones de multiply-adds (8,1 escribiendo las 8 frases y 15,6 reordenándolas), frente a 7,6 mil millones de 1202 y 11,2 mil millones de Flash 1213.

## Capacidades

- Selección de palabra (*word choice*): puntúa cada candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición de frases: convierte una secuencia larga de sílabas tecleadas en una frase completa, un carácter por sílaba (o por kana en japonés), en chino simplificado, chino tradicional y japonés.
- Reordenación de hipótesis: el mismo decoder actúa como modelo de lenguaje para reordenar las 8 frases generadas.
- Predicción de siguientes palabras en los seis idiomas, incluyendo finalización de palabra, predicción a mitad de texto (leyendo también el texto posterior al cursor) y caracteres sueltos cuando se solicita.
- Predicción de signos de puntuación: `，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma pueden ser la siguiente unidad completa.
- Listas de palabras: el decoder incluye un vector de inicio específico (`dec_word`) para palabras chinas y japonesas de dos o más caracteres.
- Procesamiento multilingüe con etiquetas de idioma, longitud de texto tecleado y *tone stride* configurables.
- No es un modelo conversacional ni generativo de propósito general: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Motor de IME en escritorio y móvil: el modelo puntúa candidatos y predice la siguiente palabra en tiempo real con 256 tokens de contexto, adecuado para teclados de chino simplificado y tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick.
- Composición de frases largas en chino y japonés: convierte una secuencia de sílabas o kanas en una frase completa, útil en entradas de texto donde el usuario teclea una oración entera antes de confirmar.
- Autocompletado de texto en vietnamita y coreano: la predicción de siguientes palabras y la finalización de palabras a mitad de texto permiten sugerir la continuación sin que el usuario cambie de idioma.
- Predicción de puntuación en editores de texto: el modelo propone la marca correcta como siguiente unidad, lo que permite a un IME insertar comas y puntos de forma asistida.
- Integración en aplicaciones de transcripción o dictado: al recibir sílabas o fonemas ya segmentados, el modelo compone la frase y selecciona la palabra correcta según el contexto previo y posterior al cursor.
- Despliegue en dispositivos con recursos limitados: el formato ONNX int8 (136 MB) y slim (111 MB) permite ejecutar el modelo en portátiles y móviles sin GPU dedicada, con una ventana de contexto de 256-282 tokens suficiente para una frase o dos.
- Sistemas de escritura aumentativa o accesibilidad: la predicción de siguientes palabras y caracteres sueltos reduce el número de pulsaciones necesarias para usuarios con dificultades motoras.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan pumpkin-E92M con ml-pumpkin-1202 y Flash 1213 en conjuntos de prueba propios:

| Tarea / conjunto | pumpkin-E92M | ml-pumpkin-1202 | Flash 1213 |
|---|---|---|---|
| Composición chino tradicional (pinyin), frase completa correcta | 56,1 % | 49,4 % | no disponible |
| Composición Zhuyin, frase completa correcta | 79,8 % | 76,2 % | no disponible |
| Composición Jyutping, frase completa correcta | 51,2 % | 43,0 % | no disponible |
| Composición japonés (kana), frase completa correcta | 77,8 % | 71,4 % | no disponible |
| Composición neutra simplificado, web / chat | 58,6 % / 46,5 % | 47,9 % / 41,6 % | 55,5 % / 44,6 % |
| Word choice neutro v2 / v3 / v4 / v5 | 94,97 % / 94,53 % / 91,92 % / 76,88 % | 94,90 % / 94,22 % / 92,03 % / 76,48 % | no disponible |
| Vietnamese first letters | 76,7 % | 75,6 % | no disponible |
| Next word chino simplificado (primero) | 15,6 % | 14,9 % | no disponible |
| Korean completion (primero) | 31,4 % | 27,5 % | no disponible |
| Vietnamese mid-text (primero) | 38,2 % | 36,4 % | no disponible |
| English word completion (primero) | 27,9 % | 29,5 % | no disponible |
| Japanese completion top-5 | 75,2 % | 76,5 % | no disponible |
| Puntuación correcta en primera posición (simplificado / inglés / coreano) | 39,2 % / 62,2 % / 68,7 % | no disponible | no disponible |
| Puntuación en top-5 | 71-89 % | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa unos 220 MB en safetensors F16 (cuantizado a Q8_0 en carga); las variantes ONNX int8 y slim pesan 136 MB y 111 MB respectivamente, más 32 MB de tabla de n-gramas en product quantization.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o baja latencia, cualquier GPU consumer reciente (RTX 3060 o superior) es suficiente dado el tamaño reducido.
- Cabe en cualquier GPU consumer y en dispositivos móviles o portátiles sin GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), llama.cpp no aplica (no es un modelo GGUF), vLLM no aplica (no es un modelo autoregresivo estándar), TGI no aplica. La librería declarada en el Hub es `onnx`.
- Latencia y throughput: no disponibles en la información proporcionada. El coste de cómputo por fila web es de 23,7 mil millones de multiply-adds para la tarea de composición y 8,1 mil millones para escribir las 8 frases.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi pumpkin-E92M | ~220 M (92 M efectivos) | 256 / 282 tokens | IME multilingüe (word choice, composición, next word) | Apache 2.0 | Hugging Face, ONNX + safetensors |
| Zhiyi ml-pumpkin-1202 | no disponible | no disponible | IME multilingüe (versión anterior) | Apache 2.0 | Hugging Face (historial del repo) |
| Zhiyi Flash 1213 | ~73 M efectivos | no disponible | IME multilingüe (versión ligera) | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Encoder multilingüe de propósito general | no disponible | Hugging Face (modelo base) |

La comparativa con modelos de IME de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo de propósito general: no responde preguntas, no genera código ni realiza razonamiento; solo ejecuta las tareas de IME descritas.
- La composición por decoder tiene un coste de cómputo elevado (23,7 mil millones de multiply-adds por fila web), lo que puede ser limitante en dispositivos muy restringidos.
- El motor de Zhiyi IME todavía no puede ejecutar las capas ligeras del decoder, por lo que el modelo se distribuye como preview y no está integrado en producción.
- Dos conjuntos empeoran respecto a 1202: finalización de palabras en inglés (27,9 % frente a 29,5 % en primera posición) y finalización en japonés en top-5 (75,2 % frente a 76,5 %).
- La puntuación se predice sin penalización: el IME debe ponderarla frente a palabras según su propio criterio.
- El modelo está especializado en seis idiomas (zh, en, ja, ko, vi, yue); no se ha evaluado en otros.
- La tabla de n-gramas con hash puede introducir colisiones; el rendimiento depende de la calidad de la cuantización PQ16.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales, pero el modelo base jhu-clsp/mmBERT-small tiene su propia licencia que debe verificarse.
- Riesgo de alucinación en la composición: el decoder puede generar frases plausibles pero incorrectas cuando la entrada es ambigua; los porcentajes de frase completa correcta (51-80 %) reflejan este riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E92M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Modelo Flash 1213: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
