# zhiyi-ime/zhiyi-zhen-mini-12M

## Resumen
Zhiyi Mini-E15M (zhen-mini-1225) es un modelo de eleccion de palabras y composicion de frases para metodos de entrada de idioma chino e ingles, desarrollado por zhiyi-ime para su proyecto Zhiyi IME. El modelo resuelve el problema de la autocomplecion y el reconocimiento de candidatos en teclados de telefono: sustituye a un modelo ancestral de candidatos por uno que aprende a seleccionar palabras enteras, componer oraciones a partir de silabas (pinyin, zhuyin, jyutping o cangjie) y proponer palabras siguientes, todo en unos 12 MB de pesos.

Es relevante porque demuestra un diseno extremadamente compacto: cuatro capas de arquitectura ModernBERT de anchura 256 ejecutadas dos veces con los mismos pesos (un encoder en bucle), con contexto de 32 tokens, vocabulario de 32.000 tokens y pesos en 4 bits. Se publica bajo licencia Apache 2.0 en ONNX y safetensors, lo que lo hace desplegable en dispositivos moviles y entornos sin GPU, una restriccion habitual en la inferencia de metodos de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (4 capas, anchura 256) con bucle de pesos (dos pasadas), con tabla de memoria n-gram hasheada de 250.007 filas x 64 en cuantizacion de producto (PQ) |
| Parametros totales | 12.578.433 (metadatos del Hub); ~31 M incluyendo la tabla de memoria n-gram (~15 M efectivos en la red que se ejecuta) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (pesos), tabla de memoria en producto cuantizacion (PQ16/4 MB); se citan tambien etiquetas 8-bit |
| Idiomas soportados | Chino (simplificado y tradicional), ingles, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |
| Pipeline | text-classification |
| Tamano del repo | 0,6 GB |
| Modelo base | jhu-clsp/mmBERT-small |

## Arquitectura y entrenamiento
El modelo es un encoder tipo ModernBERT reducido a 4 capas de anchura 256 que se aplica dos veces con los mismos pesos (looped encoder), leyendo hasta 32 tokens de contexto con un vocabulario de 32.000 tokens. Se acompana de una tabla de memoria n-gram hasheada compartida de 250.007 filas por 64, almacenada como cuantizacion de producto (4 MB), que solo se consulta en pocas filas por posicion y apenas suma computo. El total de valores efectivos es de unos 15 M en la red mas 16 M en la tabla, aproximadamente 31 M en conjunto.

La composicion de frases se realiza mediante el mismo decodificador de palabras siguientes: el decodificador dispone de un segundo vector de inicio que le permite leer las silabas codificadas y escribir la frase token a token sobre el mismo vocabulario de 32.000 tokens, recibiendo en cada paso el estado del encoder de la silaba correspondiente; solo puede emitir los caracteres que cada silaba permite, lo que garantiza que la salida coincida con la entrada tecleada. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO. El modelo sustituye a zhen-mini-1222 manteniendo los mismos ficheros e interfaz ONNX.

## Capacidades
- Eleccion de palabras con una puntuacion por candidato: chino simplificado con pinyin completo (con o sin tonos), ingles, chino tradicional con pinyin, zhuyin, jyutping, cangjie, Quick, Array 30 y Dayi.
- Composicion de frases a partir de silabas tecleadas: pinyin completo, iniciales o pinyin tradicional, zhuyin con tonos y jyutping.
- Reordenacion de sus propias frases compuestas como modelo de lenguaje.
- Prediccion de palabras siguientes tras confirmar una palabra (chino o ingles segun el modo), con opcion de caracteres sueltos y de signos de puntuacion (， 。 ？ 》 y . , !).
- Completado de palabras chinas ya iniciadas y rellenado de huecos en mitad del texto, leyendo tanto el contexto anterior como posterior al cursor.
- Soporte multilingue en chino simplificado, chino tradicional, ingles y cantonés (yue).
- Clasificacion de texto (pipeline text-classification) y modelos cuantizados en 4 bits para ejecucion en dispositivo.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso
- Teclado de telefono inteligente en chino simplificado: el modelo puntua candidatos de pinyin con y sin tonos y compone frases completas con contexto de 32 tokens, todo en ~12 MB, encajando en aplicaciones Android o iOS sin necesidad de GPU.
- Entrada en chino tradicional con metodos alternativos: soporta zhuyin, jyutping, cangjie, Quick, Array 30 y Dayi, util para usuarios de Taiwan, Hong Kong y Macao mediante una unica red pequena.
- Autocompletado de frases en ingles: tras confirmar una palabra, el decodificador propone palabras siguiente y signos de puntuacion, con tasas de acierto en primera propuesta del 19,1 % y en las cinco primeras del 36,0 % (conjunto propio de desarrollo).
- Rellenado de texto con el cursor en medio: puede leer el texto a continuacion del cursor para completar palabras ya iniciadas, util en editores de notas o mensajeria.
- Clasificacion ligera de texto: al declararse como pipeline de text-classification, puede usarse para tareas de puntuacion o etiquetado sobre entradas cortas en linea.
- Integracion en entornos sin conectividad: los pesos ONNX en 4 bits permiten despliegue local en dispositivos con memoria limitada, sin depender de servicios en la nube.
- Composicion asistida por iniciales: convierte secuencias como "w m ming tian jian" en "我们明天见" y luego reordena sus propias hipotesis de frase como LM.

## Benchmarks y rendimiento

Los datos publicados corresponden a los propios conjuntos de desarrollo del autor (no son benchmarks independientes) y se comparan con zhen-mini-1222 en PyTorch fp32 con la tabla en PQ16:

| Prueba (conjunto propio del autor) | zhen-mini-1222 | zhen-mini-1225 |
|---|---|---|
| Eleccion de palabras, neutral v2 | 93,40 % | 93,19 % |
| Eleccion de palabras, neutral v3 | 93,37 % | 93,24 % |
| Eleccion de palabras, neutral v4 | 92,30 % | 92,21 % |
| Eleccion de palabras, neutral v5 | 71,25 % | 73,43 % |
| Candidatos largos (frase completa), simplificado | 78,5 % | 78,5 % |
| Candidatos largos (frase completa), tradicional | 60,0 % | 80,6 % |
| Candidatos largos (frase completa), ingles | 63,2 % | 71,8 % |
| Composicion reordenada, web neutro / chat | 47,3 % / 38,7 % | 47,7 % / 38,4 % |
| Composicion reordenada, pinyin tradicional / zhuyin / jyutping | 42,5 % / 70,1 % / 39,4 % | 43,0 % / 70,3 % / 38,8 % |
| Siguiente palabra china, primera / en las 5 | 10,4 % / 20,0 % | 10,6 % / 20,0 % |
| Siguiente unidad (incluyendo caracteres sueltos) | 16,4 % / 31,4 % | 16,3 % / 30,8 % |
| Completado chino | 45,7 % / 68,1 % | 45,2 % / 67,6 % |
| Siguiente palabra inglesa | 19,3 % / 36,4 % | 19,1 % / 36,0 % |
| Puntuacion, siguiente unidad es signo, primera / en las 5 | 49,0 % / 82,2 % | 48,7 % / 81,3 % |

El autor advierte que en los conjuntos completos de eleccion de palabras, 3 de 17 subconjuntos mejoran y 13 empeoran, ninguno en mas de 0,7 puntos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware
- Inferencia muy ligera: ~12,6 M parametros en 4 bits, aproximadamente 12 MB de pesos mas 4 MB de tabla PQ, apto para CPU de telefono y dispositivos con poca memoria.
- No requiere GPU; cualquier CPU moderna sirve. No se especifican GPU recomendadas en la informacion disponible.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.), aunque no es un caso de uso plantenado para estas.
- Opciones de despliegue: ONNX Runtime (formato principal del repo) y modelos safetensors; llama.cpp, Ollama o vLLM no se documentan en la informacion disponible.
- Latencia y throughput no disponibles en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1225) | 12,6 M (sin tabla); ~31 M con tabla | 32 tokens | Apache 2.0 | IME chino/ingles, eleccion de palabras |
| zhen-mini-1222 | Mismo diseno (~12 M) | 32 tokens | Apache 2.0 | Version anterior, mismos ficheros |
| jhu-clsp/mmBERT-small | ~107 M (modelo base) | 8.192 tokens | MIT (segun el modelo base) | Encoder multilingue generico |

No se dispone de otros modelos comparables de IME en la informacion proporcionada; los datos de mmBERT-small corresponden solo a su identidad como modelo base y no a resultados medidos en esta ficha.

## Limitaciones y advertencias
- Los benchmarks publicados son conjuntos de desarrollo propios, no independientes; el autor indica que en ~20 % de filas tradicionales, ~19 % inglesas y ~40 % simplificadas el final del contexto y la respuesta aparecen literalmente en su texto de entrenamiento.
- Ventana de contexto muy corta (32 tokens), insuficiente para tareas generales de lenguaje o documentos largos.
- El modelo esta especializado en estructuras de teclado y no en generacion libre ni razonamiento general.
- Riesgo de alucinacion: como decodificador de caracteres, solo emite caracteres permitidos por cada silaba, pero puede elegir candidatos incorrectos en contextos ambiguos.
- Licencia Apache 2.0: uso comercial permitido con atribucion y aviso de cambios; no hay restricciones conocidas adicionales.
- Algunos ficheros y etiquetas proceden de la version 1222; la interfaz ONNX es la misma, pero conviene verificar las entradas y salidas al integrar.
- No se documentan sesgos conocidos ni advertencias sobre cantonés o variantes dialectales mas alla de la cobertura yue.

## Enlaces
- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-12M
- Repositorio del proyecto: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
