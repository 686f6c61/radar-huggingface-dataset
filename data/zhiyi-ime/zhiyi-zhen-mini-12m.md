# zhiyi-ime/zhiyi-zhen-mini-12M

## Resumen

Zhiyi Mini-E15M (zhen-mini-1203) es un modelo compacto de clasificación y generación de texto especializado en motores de entrada (IME, input method editor) para chino, inglés y cantonés. Lo desarrolla el proyecto Zhiyi IME y está construido sobre el encoder jhu-clsp/mmBERT-small. Su objetivo no es la conversación general, sino resolver tres tareas concretas de un teclado predictivo: elección de palabra entre candidatos, composición de frases a partir de sílabas tecleadas (pinyin, zhuyin, jyutping, cangjie) y predicción de la siguiente palabra.

El modelo destaca por su tamaño: unos 12,6 millones de parámetros reales en safetensors (aproximadamente 15 M efectivos según el autor, más una tabla de memoria n-gram de 16 M valores consultados sin apenas cómputo, lo que da unos 31 M en total). Usa 4 capas de ModernBERT de anchura 256 ejecutadas dos veces con los mismos pesos (encoder en bucle), una ventana de contexto de 32 tokens, vocabulario de 32.000 tokens y pesos cuantizados a 4 bits, todo empaquetado en aproximadamente 12 MB.

Es relevante porque demuestra que un IME neuronal útil cabe en un móvil con un presupuesto de memoria mínimo y latencias de decenas de milisegundos en CPU. La versión 1203 añade reordenación de frases mediante el propio decoder actuando como modelo de lenguaje, con ganancias de 1 a 5 puntos en la primera frase correcta según el conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT en bucle (4 capas, anchura 256, 2 pasadas) con decoder compartido y tabla de memoria n-gram con hashing |
| Parametros totales | 12.578.433 (safetensors); ~15 M efectivos + 16 M de tabla n-gram (~31 M en total según el autor) |
| Parametros activos | No es MoE; el autor reporta ~15 M efectivos en ejecución |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (bloques ggml Q4_0) para las 41 matrices; tabla n-gram como PQ16 (product quantization); resto en F32; variante con decoder en 8 bits en `onnx/w4-dec8` |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados de jhu-clsp/mmBERT-small y los adapta a un encoder en bucle: cuatro capas de anchura 256 que se aplican dos veces con los mismos pesos, con una normalización específica del bucle (`loop_norm.0.weight`). El vocabulario es de 32.000 tokens. La tabla de memoria n-gram tiene 250.007 filas de 64 valores, almacenada como códigos PQ16 (4 MB), y solo se consulta unas pocas filas por posición, por lo que su coste computacional es despreciable.

Sobre ese encoder se montan tres cabezas funcionales: una de elección de palabra (una puntuación por candidato), un decoder de 2 capas que compone frases a partir de sílabas y que también predice la siguiente palabra, y la reordenación de frases. La composición no usa una cabeza separada: el decoder dispone de un segundo vector de inicio y, al arrancar con él, lee las sílabas codificadas y escribe la frase token a token sobre el mismo vocabulario de 32k, restringiendo en cada paso los caracteres que permite la sílaba tecleada. La novedad de la versión 1203 es el "language-model replay": cada paso del entrenamiento conjunto también entrena el decoder sobre el texto de preentrenamiento, de modo que conserva su capacidad como modelo de lenguaje (67,0% frente al 58% de 1201 en selección de candidatos). Eso permite una segunda pasada barata que reordena las 8 frases del beam según `log p(composición) + w · log P(modelo de lenguaje)`, con w = 1,0 para simplificado y 0,5 para tradicional.

## Capacidades

- Elección de palabra: puntuación de candidatos en chino simplificado e inglés, y en tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases completas desde sílabas tecleadas: pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos y jyutping (por ejemplo `qu gong yuan san bu` → `去公园散步`, `nei hou maa` → `你好嗎`).
- Reordenación de frases: el decoder actúa como modelo de lenguaje para reordenar las 8 frases del beam.
- Predicción de siguientes palabras: palabras en chino simplificado o inglés según el modo, caracteres sueltos cuando se solicitan, y completado de una palabra china cuyos primeros caracteres ya están escritos.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también lo que hay después del cursor (`你的作业｜了吗`).
- Clasificación de texto (pipeline `text-classification`) mediante la cabeza de elección de palabra.
- Multilingüe limitado a chino, inglés y cantonés.

## Casos de uso

- Teclados predictivos en móvil: el modelo cabe en unos 12 MB y ejecuta la inferencia en CPU, por lo que puede integrarse como motor de sugerencias y composición en aplicaciones Android o iOS sin depender de la nube.
- Composición de frases en pinyin para usuarios de chino simplificado: convierte secuencias de sílabas en frases completas y reordena las candidatas con el decoder, con un 47,8% de primera frase correcta en texto web neutro.
- Entrada en chino tradicional con zhuyin, jyutping o cangjie: cubre los métodos de tecleo de Taiwán, Hong Kong y Macao con tasas de acierto de 70,5% (zhuyin) y 39,4% (jyutping) tras la reordenación.
- Predicción de siguiente palabra en aplicaciones de mensajería: sugiere palabras en chino o inglés tras confirmar una palabra, y completa palabras a medio escribir.
- Edición de texto con cursor en medio de una frase: rellena huecos leyendo el contexto posterior, útil en correctores o asistentes de escritura integrados.
- Clasificación ligera de candidatos en pipelines de NLP: la cabeza de elección de palabra puede reutilizarse para puntuar opciones en tareas de desambiguación léxica o corrección ortográfica en dominios chinos.
- Prototipado e investigación en modelos en bucle: al ser Apache 2.0 y de tamaño mínimo, sirve como banco de pruebas para técnicas de pesos compartidos, cuantización extrema y memoria n-gram.

## Benchmarks y rendimiento

Datos publicados por el autor (PyTorch, tabla como PQ16, beam 8):

| Tarea / conjunto | Composición sola | Reordenada |
|---|---|---|
| Texto web neutro (2.000 filas, cuatro estilos) | 42,6% | 47,8% |
| Chat neutro (LCCC, 1.800 filas) | 36,9% | 38,6% |
| Pinyin simplificado largo (3.000 filas) | 50,3% | 53,0% |
| Pinyin tradicional (3.000 filas, w = 0,5) | 40,2% | 43,3% |
| Zhuyin (3.000 filas, w = 0,5) | 69,5% | 70,5% |
| Jyutping (3.000 filas, w = 0,5) | 37,3% | 39,4% |

| Tarea | Resultado |
|---|---|
| Elección de palabra, neutral v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84% |
| Decoder como modelo de lenguaje (selección de candidatos) | 67,0% (1201: 58%; pesos preentrenados: 69,2%) |
| Siguientes palabras chino (top-1 / top-2) | 10,6 / 20,9% |
| Siguientes palabras inglés (top-1 / top-2) | 19,4 / 36,5% |
| Siguientes palabras chino en mitad de texto | 12,1 / 24,7% |
| Caracteres raros en composición | 12,9 / 13,3% |

Coste computacional: 1,67 miles de millones de multiply-adds por fila web neutra (0,90 en escritura de frases y 0,77 en reordenación); 22,6 ms por fila en CPU con 4 hilos frente a 13,2 ms sin reordenar. A 4 bits la composición pierde 3-5 puntos de frases completas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo pesa unos 12 MB y el repo completo 0,4 GB, por lo que la inferencia cabe en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta consumer (RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en móviles; el diseño apunta explícitamente a ejecución en teléfono.
- Opciones de despliegue: ONNX Runtime (formato principal del repo), PyTorch con safetensors, y el script `example.py` del autor con la clase `Composer.compose_lm`.
- Latencia: 22,6 ms por fila web neutra en CPU con 4 hilos (13,2 ms sin reordenación); 1,67 G multiply-adds por fila con reordenación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Zhiyi Mini-E15M (zhen-mini-1203) | 12,6 M (~15 M efectivos) | 32 tokens | IME: elección, composición, siguiente palabra | Apache 2.0 |
| zhen-mini-1201 (versión anterior, mismo repo) | ~12 M | 32 tokens | IME | Apache 2.0 |
| jhu-clsp/mmBERT-small (modelo base) | no disponible en la información | no disponible | Encoder multilingüe general | no disponible |

No se dispone de datos de benchmarks de terceros ni de modelos IME comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy corto (32 tokens): no apto para tareas de lenguaje general ni documentos largos.
- Rendimiento limitado en caracteres raros de composición (12,9 / 13,3%) y en predicción de siguiente palabra (10,6% top-1 en chino).
- La cuantización a 4 bits degrada la composición entre 3 y 5 puntos de frases completas; para máxima calidad debe usarse la variante con decoder en 8 bits (`onnx/w4-dec8`).
- El reordenamiento duplica aproximadamente el cómputo de composición (de 13,2 a 22,6 ms por fila en CPU).
- Idiomas limitados a chino, inglés y cantonés; sin soporte de otras lenguas.
- Es una vista previa: el autor indica que Zhiyi IME todavía no lo usa en producción.
- Riesgo de alucinación en la composición cuando las sílabas son ambiguas; el modelo restringe los caracteres por sílaba, pero la frase elegida puede no ser la pretendida.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base mmBERT-small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-12M
- Repositorio del IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la versión 1116: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-mini-next-preview-1116
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
