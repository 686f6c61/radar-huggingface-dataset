# zhiyi-ime/zhiyi-zhen-feather

## Resumen

Zhiyi Zhen Feather es un modelo especializado en métodos de entrada (IME, *input method editor*) para chino y otros idiomas CJK, desarrollado por zhiyi-ime como componente del proyecto de código abierto Zhiyi IME. No es un modelo generativo de propósito general: es un clasificador y predictor diseñado para tres tareas concretas de un teclado predictivo: elección de palabra entre candidatos, composición de pinyin/zhuyin/jyutping/cangjie en caracteres y predicción de siguientes palabras. Su relevancia radica en que resuelve estas tareas en CPU con latencias de milisegundos, lo que lo hace desplegable en un IME de escritorio real.

La arquitectura es un encoder ModernBERT reducido a 8 capas y anchura 256 (27,6 M de parámetros de red) sobre el que se monta una tabla de memoria n-gram con hashing compartida entre las tres tareas (64 M de valores almacenados como códigos de cuantización de producto de 16 MB). El contexto de lectura es de 128 tokens y el vocabulario de 32.000 tokens. El modelo se distribuye principalmente en ONNX (39,8 MB, un único fichero para las tres tareas) y en safetensors con pesos ya cuantizados a 4 bits (Q4_0) y F16.

La versión zhen-feather-1127 sustituye a zhen-feather-preview-1121 e incorpora mejoras medibles en elección de palabra y composición, además de unificar los grafos en un solo fichero ONNX. Está integrado en Zhiyi IME desde la versión 1.7.3 y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + tabla de memoria n-gram con hashing compartida + cabeza de composición + decoder de 4 capas para siguientes palabras |
| Parametros totales | 91,6 M (red de 27,6 M + tabla n-gram de 64,0 M); el recuento de safetensors de Hugging Face es 35,3 M |
| Parametros activos | No es MoE; "E28M" se refiere a ~28 M de parámetros efectivos de red, más la tabla n-gram consultada por filas |
| Longitud de contexto | 128 tokens (elección de palabra y siguientes palabras); 160 tokens para composición |
| Tipos de cuantizacion | Q4_0 (tabla de tokens, tabla de unidades y decoder), Q8_0 al cargar (encoder, cabeza, read-out de composición y proyecciones de la tabla), F16 y F32; tabla n-gram como códigos PQ16; ONNX con 8 bits (rama de elección/composición/contexto) y 4 bits (paso de siguientes palabras y tabla de tokens) |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (opset 21 con `com.microsoft` `MatMulNBits` / `GatherBlockQuantized`) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small` como modelo base y lo reduce a 8 capas de anchura 256 con un vocabulario Unigram de 32.000 tokens. Sobre el encoder se montan tres cabezas que comparten una única tabla de memoria n-gram: una cabeza de puntuación de candidatos (elección de palabra), un read-out de composición que produce `char_logits` por sílaba tecleada, y un decoder de 4 capas que propone siguientes palabras tras confirmar un término. La tabla n-gram tiene 1.000.003 filas de 64 valores, almacenada como códigos de cuantización de producto (16 MB), y se consulta por hash: pocas filas por posición y casi sin cómputo.

La innovación principal es ese diseño de memoria compartida: una sola tabla alimenta las tres tareas, lo que permite un único fichero ONNX de 39,8 MB que sustituye a los grafos separados de la versión anterior. El modelo soporta lectura bidireccional del contexto en la predicción de siguientes palabras: con el cursor en medio del texto también lee lo que hay después (`你的作业｜了吗`). El repositorio incluye `test_vectors.safetensors` con salidas fp32 del modelo PyTorch para validar implementaciones, y una referencia de forward pass en Rust (candle 0.11). No se detallan en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Elección de palabra: una puntuación por candidato en chino simplificado e inglés, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición: pinyin, zhuyin o jyutping largos escritos como frase, un carácter por sílaba tecleada, mediante `char_logits`.
- Predicción de siguientes palabras: decoder de 4 capas que propone palabras tras confirmar un término, en chino o inglés según el modo, incluidos caracteres sueltos.
- Completado de palabras chinas cuyos primeros caracteres ya están escritos.
- Relleno de huecos en mitad del texto: lee el texto posterior al cursor.
- Soporte multilingüe en chino simplificado, chino tradicional, inglés y cantonés.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; es un modelo de clasificación y predicción para IME.

## Casos de uso

- Teclado predictivo de escritorio: el modelo se integra como motor de un IME (ya ocurre en Zhiyi IME desde 1.7.3) y resuelve elección de candidatos y siguientes palabras en CPU con latencias de ~4,2 ms por tecla y ~32 ms por predicción.
- Entrada de chino simplificado en producción ofimática: con 128 tokens de contexto, mantiene coherencia de candidatos en frases largas; en pruebas end-to-end del IME alcanza 88,2% en simplificado y 75,3% en entrada larga.
- Entrada de chino tradicional con múltiples métodos: cubre pinyin, zhuyin, jyutping, cangjie y Quick con una media de 90,0% en elección de palabra sobre ocho conjuntos de prueba.
- Escritura en cantonés: el soporte de jyutping y yue permite teclear cantonés con composición por sílabas (37,2% en composición jyutping) y predicción de palabras.
- Completado inteligente en mitad de frase: útil en editores donde el usuario corrige texto ya escrito; el modelo lee el contexto posterior al cursor para rellenar huecos.
- Despliegue embebido o de bajo consumo: al ejecutarse en CPU con un ONNX de 39,8 MB, encaja en portátiles, equipos sin GPU y entornos de escritorio con recursos limitados.
- Investigación en IME y modelos compactos: los test vectors y la referencia en Rust permiten validar nuevas implementaciones y comparar variantes del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando con zhen-feather-preview-1121 (modelo de Zhiyi IME 1.7.2):

| Metrica | zhen-feather-1127 | preview-1121 |
|---|---|---|
| Eleccion de palabra v2 / v3 / v4 / v5 (PyTorch) | 93,61 / 93,99 / 92,22 / 72,36% | 93,07 / 93,57 / 91,93 / 70,67% |
| Eleccion de palabra v5, contexto 1-16 caracteres | 72,8% | 70,5% |
| Eleccion de palabra en tradicional (media de 8 conjuntos) | 90,0% | 89,0% |
| Composicion pinyin simplificado largo (frases) | 58,7% | 53,0% |
| Composicion tradicional pinyin / zhuyin / jyutping | 41,5 / 71,9 / 37,2% | 35,4 / 65,9 / 33,3% |
| Siguientes palabras chino, primer acierto | 14,6 | 15,1 |
| Siguientes palabras, caracteres sueltos | 29,6 | 32,3 |
| Siguientes palabras ingles en mitad de texto | 36,3 | 41,4 |
| Latencia por prediccion | 12,6 ms | 38,6 ms |
| Latencia por tecla (eleccion de palabra, int8) | 4,2 ms | 1,9 ms |

Resultados end-to-end en el IME (CPU, entradas rápidas desactivadas): simplificado 88,2% (1121: 87,4%), entrada larga 75,3% (72,4%), inglés 89,4% (89,0%); siguientes palabras con página de 10: en página 28,8% (28,0%), primer acierto 12,9% (14,0%), ~32 ms por predicción (35 ms).

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU; el ONNX de 39,8 MB y las latencias de ~4,2 ms por tecla y ~32 ms por predicción lo confirman.
- VRAM estimada: no aplica en el caso de uso principal; en GPU, los pesos en safetensors ocupan 44,3 MB (Q4_0/F16/F32/PQ16), por lo que cabría en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime podría ejecutarlo, pero el diseño apunta a CPU.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño de pesos.
- Opciones de despliegue: ONNX Runtime (formato principal), candle 0.11 (referencia en Rust incluida), safetensors con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput: ~4,2 ms por tecla en elección de palabra, ~12,6 ms por predicción de siguientes palabras y ~32 ms por predicción end-to-end en el IME.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Zhen Feather (este) | 91,6 M (28 M efectivos) | 128 tokens | IME: eleccion, composicion, siguientes palabras | Apache 2.0 | Hugging Face, ONNX + safetensors |
| zhen-feather-preview-1121 | No disponible (grafos separados, set 4-bit de 56 MB) | No disponible | IME: eleccion y siguientes palabras | Apache 2.0 | Historial del repo y release en GitHub |
| Modelos de IME comerciales (p. ej. motores de teclados CJK) | No disponible | No disponible | IME | Propietaria | No disponible |

No se dispone de datos públicos de benchmarks de otros modelos de IME de código abierto comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo generativo de propósito general; no sirve para chat, código, matemáticas ni razonamiento abierto.
- Cobertura de idiomas limitada a chino (simplificado y tradicional), inglés y cantonés; no hay soporte de otras lenguas.
- Contexto corto: 128 tokens (160 en composición), insuficiente para documentos largos.
- Rendimiento en composición tradicional y jyutping todavía moderado (41,5% y 37,2%), lo que puede generar correcciones frecuentes en esos flujos.
- La predicción de siguientes palabras baja respecto a la versión anterior en varios conjuntos (primer acierto chino 14,6 frente a 15,1), aunque gana en latencia.
- La elección de palabra es aproximadamente el doble de lenta por tecla que la versión 1121 (4,2 ms frente a 1,9 ms).
- Riesgo de alucinación en el sentido de candidatos o predicciones incorrectas; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias del ecosistema (ONNX Runtime, candle) y el modelo base mmBERT-small.
- El recuento de parámetros de Hugging Face (35,3 M) difiere del declarado por el autor (91,6 M) porque el primero solo lee el fichero safetensors; tenerlo en cuenta al comparar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather
- Repositorio del IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos: https://github.com/dd1000001000/zhiyi_models
- Release de la versión anterior: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
