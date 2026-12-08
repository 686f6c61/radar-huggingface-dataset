# zhiyi-ime/zhiyi-zhen-feather-35M

## Resumen

Zhiyi Feather-E25M (zhen-feather-1206) es un modelo compacto orientado a motores de entrada (IME) para chino, ingles y cantonés, desarrollado por el proyecto Zhiyi IME. No es un modelo de lenguaje generativo de proposito general, sino un componente especializado que resuelve tres tareas concretas dentro de un teclado predictivo: seleccion de candidatos (word choice), composicion de frases a partir de silabas tecleadas (pinyin, zhuyin, jyutping) y prediccion de siguientes palabras. Su relevancia radica en que comprime un pipeline completo de IME en un unico archivo ONNX de 37,5 MB, apto para ejecucion local en dispositivos con recursos limitados.

Tecnicamente combina un encoder de 8 capas ModernBERT de anchura 256 con contexto de 128 tokens, un decodificador de 4 capas y anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria de n-gramas compartida y hasheada de aproximadamente un millon de filas por 64 valores, almacenada con product quantization. El autor reporta unos 25 millones de parametros efectivos en la red que se ejecuta, mas la tabla de n-gramas consultada, hasta unos 89 millones en total; los pesos en safetensors suman 32.967.361 parametros.

La version 1206 sustituye a zhen-feather-1127 e introduce un cambio estructural: la composicion de frases la escribe el decodificador token a token, en lugar de leerse un caracter por silaba, y ademas el decodificador se preentreno como modelo de lenguaje y se conserva durante el entrenamiento conjunto, lo que permite reordenar las frases generadas por beam search con una puntuacion combinada de probabilidad de composicion y de modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla de memoria de n-gramas hasheada compartida |
| Parametros totales | 32.967.361 (safetensors); ~25 M efectivos en red + tabla de 64 M valores, ~89 M en total segun el autor |
| Parametros activos | No aplica (no es MoE); ~25 M efectivos por inferencia |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Pesos del decodificador y tablas ya en 4-bit (ggml Q4_0); matrices del encoder y cabeza en F16, cuantizadas a Q8_0 al cargar; tabla n-gramas en PQ16; resto F32; exportacion ONNX de 37,5 MB |
| Idiomas soportados | Chino (simplificado y tradicional), ingles, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue una estructura hibrida de tres componentes. Un encoder de 8 capas tipo ModernBERT con anchura 256 procesa hasta 128 tokens de contexto; una cabeza de seleccion de palabras puntua candidatos; y un decodificador de 4 capas y anchura 384 escribe secuencias sobre un vocabulario de 32.000 tokens. A ello se suma una tabla de memoria de n-gramas hasheada de 1.000.003 filas por 64 valores, almacenada con product quantization (16 MB), que se consulta por las claves derivadas de los tokens del contexto y de los candidatos, con un coste computacional minimo.

El decodificador se preentreno como modelo de lenguaje con una pasada sobre 46.800 millones de tokens y se mantuvo mediante language-model replay durante el entrenamiento conjunto. Esta decision permite que, tras generar frases candidatas con beam search (beam 8), el mismo decodificador las repuntue como modelo de lenguaje y las reordene combinando `log p(composicion) + w · log P(lenguaje)`, con w = 0,5 para simplificado y 0,3 para tradicional. Respecto a la version anterior, se eliminaron las claves de silaba en la tabla de n-gramas y la composicion paso de leerse un caracter por silaba a escribirse token a token condicionada por el estado del encoder de la silaba correspondiente, restringiendo los caracteres permitidos por cada silaba. El coste computacional de composicion aumenta a unos 4.200 millones de multiply-adds por fila web neutra, frente a 1.200 millones en 1127.

## Capacidades

- Seleccion de palabras (word choice): asigna una puntuacion a cada candidato en chino simplificado, ingles y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composicion de frases: a partir de silabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) el decodificador escribe la frase completa, por ejemplo `qu gong yuan san bu` → `去公园散步` o `nei hou maa` → `你好嗎`.
- Reordenacion por modelo de lenguaje de las frases generadas con beam search.
- Prediccion de siguientes palabras tras confirmar una palabra, tanto en chino como en ingles, incluidos caracteres sueltos.
- Completado de palabras chinas con los primeros caracteres ya tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto tambien lee lo que hay despues del cursor.
- Clasificacion de texto (pipeline declarado: text-classification) y puntuacion de candidatos.
- Soporte multilingue para chino, ingles y cantonés.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Teclados predictivos en movil y escritorio: el modelo cabe en 37,5 MB y se ejecuta via ONNX, por lo que puede integrarse en un IME local sin conexion, ofreciendo seleccion de candidatos y prediccion de siguiente palabra con latencia baja.
- Entrada de chino para usuarios de pinyin: la composicion por decodificador convierte secuencias de silabas en frases completas, util en editores de texto y aplicaciones de mensajeria donde el usuario teclea solo iniciales.
- Entrada de chino tradicional con zhuyin, jyutping y cangjie: cubre metodos de entrada regionales (Taiwan, Hong Kong) con composicion y seleccion de candidatos adaptadas a cada estilo de tecleo.
- Entrada de cantonés: la composicion desde jyutping permite escribir cantonés escrito a partir de silabas romanizadas, un nicho poco cubierto por IMEs genericos.
- Autocompletado en campos de busqueda o formularios: la prediccion de siguientes palabras y el completado de palabras chinas con prefijo ya tecleado reducen pulsaciones en cajas de texto.
- Relleno contextual en edicion de texto: la capacidad de leer el texto posterior al cursor permite sugerir palabras que encajan en un hueco, util en correctores o asistentes de redaccion integrados.
- Clasificacion y puntuacion de candidatos en pipelines propios: al exponerse como text-classification, puede reutilizarse para rankear opciones de texto en herramientas de transcripcion o dictado.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, comparando con zhen-feather-1127:

| Tarea | zhen-feather-1127 | zhen-feather-1206 |
|---|---|---|
| Composicion, texto web neutro (2.000 filas, cuatro estilos), primera frase correcta | 39,4% | 57,3% (53,4% antes de reordenar) |
| Composicion, chat neutro (LCCC, 1.800 filas) | 34,7% | 46,8% (44,4%) |
| Composicion, pinyin tradicional / zhuyin / jyutping (3.000 filas cada uno) | 41,5 / 71,9 / 37,2% | 50,8 / 75,8 / 47,4% (49,0 / 74,6 / 45,1%) |
| Word choice, neutro v2 / v3 / v4 / v5 | 93,61 / 93,99 / 92,22 / 72,36% | 94,38 / 94,31 / 92,56 / 72,49% |
| Siguiente palabra, chino, primera / en el top 5 | 14,6 / 26,5% | 13,6 / 25,8% |
| Siguiente palabra, ingles, primera / en el top 5 | 22,5 / 41,4% | 21,9 / 41,3% |
| Completado chino, primera / en el top 5 | 55,7 / 78,3% | 53,3 / 75,4% |
| Tamano del archivo ONNX | 39,8 MB | 37,5 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas del dominio IME.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo ONNX pesa 37,5 MB y los pesos safetensors 39,5 MB, con la tabla de n-gramas en 16 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es sobrada para este modelo.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles o embebidos.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), llama.cpp no aplica por no ser un modelo de lenguaje generativo estandar; el autor proporciona `example.py` con la clase `Composer` para composicion y reordenacion.
- Latencia y throughput: no disponibles de forma numerica; el autor indica un coste de unos 4.200 millones de multiply-adds por fila web neutra en composicion (frente a 1.200 millones en 1127), lo que sugiere inferencia en decenas de milisegundos en CPU moderna, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Feather-E25M (1206) | ~25 M efectivos (~89 M con tabla) | 128 tokens | IME especializado (encoder + decodificador + n-gramas) | Apache 2.0 | Hugging Face, ONNX |
| Zhiyi zhen-feather-1127 | no disponible | no disponible | IME especializado, version anterior | Apache 2.0 | Historial del repositorio |
| Zhiyi zhen-mini-E15M | ~15 M efectivos | no disponible | IME especializado, estructura con bucle | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de proposito general de tamano similar en la informacion proporcionada; la comparacion directa mas relevante es con las versiones anteriores del propio proyecto.

## Limitaciones y advertencias

- Modelo de dominio especifico: no es un LLM generativo de proposito general; no debe esperarse razonamiento abierto, codigo ni matematicas.
- Contexto limitado a 128 tokens, suficiente para IME pero insuficiente para documentos largos.
- Regresion en prediccion de siguientes palabras: pierde alrededor de un punto en chino (palabras, caracteres sueltos, completado) y en ingles a mitad de texto (33,5% frente a 36,3% en primera posicion).
- Algunos conjuntos de word choice bajan hasta medio punto, en particular zhuyin y jyutping tradicionales con los candidatos reales del IME.
- Incompatibilidad de API con 1127: la version 1206 cambia entradas y salidas de composicion, por lo que un cliente escrito para 1127 no funciona directamente.
- Riesgo de alucinacion en las frases compuestas: el decodificador puede generar frases gramaticales pero no deseadas; la reordenacion mitiga pero no elimina el problema.
- Sesgos: no documentados en la informacion disponible; al entrenarse con texto web y de chat (LCCC) puede heredar sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-small debe verificarse por separado.
- El modelo no incluye mecanismos de seguridad ni filtrado de contenido; en produccion conviene validar las sugerencias antes de aplicarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-35M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de zhen-feather-preview-1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Version anterior zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
