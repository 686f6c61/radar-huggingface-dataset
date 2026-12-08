# zhiyi-ime/zhiyi-zhen-feather

## Resumen

Zhiyi Zhen Feather (publicado como zhen-feather-1206) es un modelo compacto especializado en métodos de entrada (IME) para chino, ingles y cantonés, desarrollado por el proyecto Zhiyi IME. No es un modelo de lenguaje generativo de proposito general, sino una red de clasificacion y composicion de texto disenada para predecir elecciones de palabras, componer frases a partir de silabas escritas (pinyin, zhuyin, jyutping, cangjie) y sugerir palabras siguientes en un teclado.

El modelo parte de jhu-clsp/mmBERT-small como base y lo adapta con una arquitectura encoder-decoder: 8 capas de encoder ModernBERT de anchura 256 que leen 128 tokens de contexto, un decodificador de 4 capas y anchura 384, y una tabla de memoria n-grama compartida con hash de 1.000.003 filas por 64 valores. El autor lo denomina E25M por los aproximadamente 25 millones de parametros efectivos que se ejecutan en inferencia, aunque el recuento real de safetensors es de 32.967.361 parametros.

Su relevancia radica en que cabe en un solo archivo ONNX de 37,5 MB, lo que lo hace desplegable en dispositivos de consumo y entornos de teclado en produccion. La version 1206 sustituye a zhen-feather-1127 e introduce mejoras notables en composicion de frases (del 39,4% al 57,3% de acierto en la primera frase en texto web neutral) a costa de un mayor coste computacional y una ligera perdida en prediccion de palabras siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla n-grama compartida con hash |
| Parametros totales | 32.967.361 (recuento safetensors); ~25 M efectivos en ejecucion + tabla de 64 M valores consultados |
| Parametros activos | No aplica (no es MoE); el autor distingue ~25 M efectivos frente a ~89 M totales incluyendo la tabla |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit; pesos del decodificador y tablas en ggml Q4_0, matrices del encoder y cabeza en F16 (cuantizadas a Q8_0 al cargar), tabla n-grama en PQ16 |
| Idiomas soportados | zh (chino simplificado y tradicional), en (ingles), yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo combina un encoder ModernBERT de 8 capas y anchura 256 que procesa 128 tokens de contexto, un decodificador de 4 capas y anchura 384 que opera sobre un vocabulario de 32.000 tokens, y una tabla de memoria n-grama compartida con hash de 1.000.003 filas por 64 valores almacenada como product quantization (16 MB). La tabla se consulta por los tokens del contexto y los candidatos, y por el decodificador, sin claves de ranura explicitas (a diferencia de la version 1127). El decodificador se preentreno como modelo de lenguaje con una pasada sobre 46.800 millones de tokens y se mantuvo mediante repeticion de modelo de lenguaje durante el entrenamiento conjunto.

La innovacion principal de la version 1206 es que la composicion de frases la escribe el decodificador token a token, en lugar de leer un caracter por silaba como hacia 1127. El decodificador genera la frase sobre los 32.000 tokens, restringido a los caracteres que permite cada silaba, y despues reordena sus 8 frases del beam aplicando `log p(composicion) + w · log P(modelo de lenguaje)`, con w = 0,5 para simplificado y 0,3 para tradicional. El coste computacional sube a unos 4.200 millones de multiplicaciones-sumas por fila de texto web neutral, frente a 1.200 millones en 1127.

## Capacidades

- Eleccion de palabras: asigna una puntuacion por candidato en chino simplificado e ingles, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composicion de frases a partir de silabas escritas: pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos y jyutping. Ejemplos: `qu gong yuan san bu` produce `去公园散步`, `w m ming tian jian` produce `我们明天见`, `nei hou maa` produce `你好嗎`.
- Reordenacion de frases: el mismo decodificador actua como modelo de lenguaje para reordenar las 8 frases del beam.
- Prediccion de palabras siguientes tras confirmar una palabra, en chino o ingles segun el modo, incluyendo caracteres sueltos (`是`, `我`, `的`).
- Completado de palabras chinas cuyos primeros caracteres ya estan escritos.
- Relleno de huecos en medio del texto: con el cursor dentro del texto lee tambien lo que hay despues (`你的作业｜了吗`).
- Capacidades multilingues limitadas a chino, ingles y cantonés.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Teclados y metodos de entrada en produccion: el modelo se integra como motor de IME en aplicaciones de escritura china, inglesa y cantonesa, con un unico archivo ONNX de 37,5 MB que cabe en dispositivos moviles y de escritorio.
- Composicion de frases en pinyin: un usuario escribe silabas o iniciales y el modelo genera la frase completa, util para reducir pulsaciones en teclados tactiles.
- Entrada en chino tradicional con zhuyin, jyutping o cangjie: cubre usuarios de Taiwan y Hong Kong con estilos de escritura especificos, con aciertos del 75,8% en zhuyin y 47,4% en jyutping en la primera frase.
- Prediccion de palabras siguientes: acelera la escritura en chat y correo sugiriendo la siguiente palabra o caracter tras confirmar una, con un 13,6% de acierto en la primera sugerencia en chino.
- Completado de palabras a medio escribir: completa palabras chinas cuyos primeros caracteres ya se han tecleado, util en entradas rapidas y mensajeria.
- Relleno de huecos en edicion de texto: cuando el cursor esta en medio de una frase, el modelo lee el texto posterior y sugiere el hueco, adecuado para edicion y correccion en procesadores de texto.
- Reordenacion de candidatos en sistemas de dictado o transcripcion asistida: el decodificador como modelo de lenguaje puntua y reordena frases candidatas, aplicable a pipelines de desambiguacion de texto.

## Benchmarks y rendimiento

| Tarea | zhen-feather-1127 | zhen-feather-1206 |
|---|---|---|
| Composicion, texto web neutral (2.000 filas, cuatro estilos), primera frase correcta | 39,4% | 57,3% (53,4% antes de reordenar) |
| Composicion, chat neutral (LCCC, 1.800 filas) | 34,7% | 46,8% (44,4%) |
| Composicion, pinyin tradicional / zhuyin / jyutping (3.000 filas cada uno) | 41,5 / 71,9 / 37,2% | 50,8 / 75,8 / 47,4% (49,0 / 74,6 / 45,1%) |
| Eleccion de palabras, neutral v2 / v3 / v4 / v5 | 93,61 / 93,99 / 92,22 / 72,36% | 94,38 / 94,31 / 92,56 / 72,49% |
| Palabra siguiente, chino, primera / en el top 5 | 14,6 / 26,5% | 13,6 / 25,8% |
| Palabra siguiente, ingles, primera / en el top 5 | 22,5 / 41,4% | 21,9 / 41,3% |
| Completado chino, primera / en el top 5 | 55,7 / 78,3% | 53,3 / 75,4% |
| Tamano del archivo ONNX | 39,8 MB | 37,5 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el archivo ONNX pesa 37,5 MB y los pesos en safetensors 39,5 MB; la tabla n-grama ocupa 16 MB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU en dispositivos moviles y de escritorio. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobradamente suficiente.
- Cabe en cualquier GPU consumer, incluida la gama integrada.
- Opciones de despliegue: ONNX Runtime (formato principal), y posiblemente llama.cpp u Ollama si se convierte el formato, aunque el modelo esta pensado para inferencia ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor indica un coste de ~4.200 millones de multiplicaciones-sumas por fila de texto web neutral en composicion, frente a 1.200 millones en 1127.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| zhen-feather-1206 | 32,9 M (25 M efectivos) | 128 tokens | Apache 2.0 | IME chino/ingles/cantonés, ONNX |
| zhen-feather-1127 | No disponible | 128 tokens | Apache 2.0 | IME, predecesor directo; mejor en prediccion de palabras siguientes, peor en composicion |
| zhen-mini-1203 | ~15 M efectivos | No disponible | No disponible | IME con bucle en el encoder; base estructural de 1206 |

## Limitaciones y advertencias

- Ventana de contexto muy corta (128 tokens), insuficiente para tareas de comprension de texto largo.
- Prediccion de palabras siguientes ligeramente peor que la version 1127: pierde aproximadamente un punto en chino e ingles, y el ingles a mitad de texto baja al 33,5% frente al 36,3% en primera posicion.
- Algunos conjuntos de prueba de eleccion de palabras empeoran hasta medio punto (zhuyin y jyutping tradicionales, candidatos reales del IME).
- Mayor coste computacional en composicion: el decodificador escribe con beam y la reordenacion supone una segunda pasada.
- No es compatible a nivel de API con 1127: los llamadores escritos para 1127 no funcionan con 1206, ya que cambian las entradas y salidas de composicion. Zhiyi IME sigue distribuyendo 1127.
- Ambito limitado a chino, ingles y cantonés; no soporta otros idiomas.
- No dispone de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion en composicion de frases: el modelo genera frases plausibles que pueden no coincidir con la intencion del usuario.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento (LCCC y otros corpus web) para cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release zhen-feather-preview-1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo predecesor zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
