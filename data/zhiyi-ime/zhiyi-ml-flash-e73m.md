# zhiyi-ime/zhiyi-ml-flash-E73M

## Resumen

Zhiyi Flash-E73M es un modelo de elección de palabras y predicción de siguiente palabra diseñado específicamente para motores de entrada (IME, *input method editor*) multilingües. Lo desarrolla el proyecto Zhiyi IME y se distribuye en Hugging Face bajo licencia Apache 2.0. No es un modelo generativo de propósito general: es un clasificador y desambiguador compacto que puntúa candidatos de conversión y predice la siguiente unidad de texto mientras el usuario escribe.

El modelo parte de `jhu-clsp/mmBERT-small` como base y se reorganiza como una red de 8 capas de tipo ModernBERT de anchura 384, con un tokenizador reducido a 100.000 filas (frente a las 256.000 del vocabulario Gemma original). A esto se le añade una tabla de memoria de n-gramas compartida (2.000.003 filas × 64 valores, almacenada con cuantización de producto en 32 MB) y un decodificador de siguiente palabra de 4 capas. Todo el grafo se empaqueta en un único archivo ONNX.

La nomenclatura "E73M" sigue la convención de parámetros efectivos de Gemma 3n: la red que se ejecuta ronda los 73 millones de parámetros efectivos, mientras que la tabla de memoria n-grama solo se consulta (unas pocas filas por posición, con coste computacional despreciable), sumando unos 201 millones en total. El modelo cubre chino simplificado, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), japonés, coreano, vietnamita e inglés, y sustituye a la versión `ml-flash-next-preview-1114` en el mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (8 capas, anchura 384) + tabla de memoria n-grama hasheada compartida + decodificador de siguiente palabra de 4 capas, en un único grafo ONNX |
| Parametros totales | 104.973.628 (safetensors); ~201 M contando la tabla n-grama (73 M efectivos + 128 M de tabla) |
| Parametros activos | No es MoE; "efectivos" ~73 M (red que se ejecuta) + tabla consultada |
| Longitud de contexto | 128 tokens de contexto de lectura |
| Tipos de cuantizacion | Q8_0 (int8) para matrices; tabla n-grama en PQ16 (cuantización de producto); variante *slim* con tabla y embeddings de unidades en 4 bits |
| Idiomas soportados | Chino simplificado, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), japonés, coreano, vietnamita, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (182 MB), ONNX (`laya.one.next.w8.onnx` 115 MB, `laya.one.next.slim.onnx` 91 MB), referencia en Rust (candle) |

## Arquitectura y entrenamiento

El modelo combina tres componentes en un solo grafo. El primero es un encoder de 8 capas de tipo ModernBERT con anchura 384, que usa el tokenizador de mmBERT-small con un vocabulario reducido a 100.000 filas seleccionadas por frecuencia sobre el texto de entrenamiento de los seis idiomas, más todas las palabras de diccionario y tokens especiales. El segundo es una tabla de memoria n-grama compartida de 2.000.003 filas × 64 valores almacenada como cuantización de producto (32 MB): el encoder suma a su entrada las filas de bigramas y trigramas de cada token y las filas de cada sílaba tecleada, y el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional. El tercero es un decodificador de siguiente palabra de 4 capas.

El entrenamiento parte de la versión 1114 y añade datos de contexto largo (contextos recortados de hasta 256 tokens de texto) para siguiente palabra, texto intermedio (*mid-text*, con el cursor dentro del texto, leyendo también lo que hay tras el cursor) y caracteres sueltos en los seis idiomas, además de las filas de elección de palabras y composición de la versión 1103 con nuevos ejemplos de contexto largo. El nuevo vocabulario de 100.000 filas corrige el problema de la tabla anterior, que perdía muchas palabras vietnamitas con mayúscula inicial (`Việt`, `Hà`, `Nguyễn`): la tasa de tokens vietnamitas leídos como `<unk>` baja del 3,3% a menos del 0,3%. La model card no detalla el volumen exacto de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Elección de palabras (*word choice*): asigna una puntuación a cada candidato de conversión en chino simplificado, inglés, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), japonés, coreano y vietnamita.
- Composición: convierte una entrada larga en una frase, un carácter por sílaba tecleada (`char_logits`), en chino simplificado, chino tradicional y japonés.
- Predicción de siguiente palabra en los seis idiomas tras confirmar una palabra, para completar palabras cuyos primeros caracteres o piezas ya están escritos.
- Predicción en texto intermedio (*mid-text*): con el cursor dentro del texto, lee también lo que hay tras el cursor (por ejemplo, `你的作业｜了吗`).
- Predicción de caracteres sueltos cuando se solicita (`就`, `要`, `的` en chino, chino tradicional y japonés), al estilo de los teclados de móvil.
- Clasificación de texto (pipeline `text-classification`) como tarea declarada en Hugging Face.
- Soporte multilingüe con etiquetas de idioma (`lang_tags`) y máscaras por idioma en `next_rows.json`.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Motor de entrada en escritorio y móvil: el modelo puntúa candidatos de conversión pinyin, zhuyin, jyutping o cangjie en tiempo real, con un coste de 73 M de parámetros efectivos que permite ejecución en CPU.
- Predicción de siguiente palabra en teclados virtuales: tras confirmar una palabra, sugiere la continuación en los seis idiomas, lo que reduce pulsaciones en la escritura diaria.
- Completado en texto intermedio: al editar una frase ya escrita, el modelo lee el contexto posterior al cursor (`你的作业｜了吗`) y propone la palabra adecuada, útil en correctores y editores integrados.
- Entrada de chino tradicional en Taiwán y Hong Kong: cubre zhuyin, jyutping, cangjie y Quick con puntuación de candidatos específica por método.
- Procesamiento de vietnamita con mayúsculas: la reducción de tokens `<unk>` por debajo del 0,3% lo hace apto para teclados vietnamitas que manejan nombres propios y topónimos (`Việt`, `Hà`, `Nguyễn`).
- Integración en aplicaciones de escritorio ligeras: el archivo ONNX int8 de 115 MB y la variante *slim* de 91 MB permiten empaquetar el modelo dentro de un cliente de IME sin dependencias de GPU.
- Investigación en modelos de lenguaje pequeños para IME: la referencia en Rust (candle) y los vectores de prueba permiten validar implementaciones propias contra las salidas de PyTorch.

## Benchmarks y rendimiento

La model card incluye comparativas frente a la versión 1114 (PyTorch, tabla tal cual, PQ16) en conjuntos de elección de palabras y composición. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Tarea / conjunto | Flash-E73M | 1114 |
|---|---|---|
| Elección de palabras neutra v2 | 93,78% | 93,46% |
| Elección de palabras neutra v3 | 93,67% | 93,58% |
| Elección de palabras neutra v4 | 91,70% | 90,78% |
| Elección de palabras neutra v5 | 73,43% | 72,32% |
| Chino simplificado, entrada larga | 84,5% | 83,0% |
| Inglés (3 conjuntos) | 89,3% | 89,9% |
| Inglés, texto web | 87,1% | 87,3% |
| Inglés, completado | 85,8% | 86,1% |
| Zhuyin (bopomofo_tw) | 91,5% | 92,0% |
| Siguiente palabra, chino simplificado (palabra del texto primero) | 14,3% | 12,5% |
| Siguiente palabra, japonés | 14,0% | 10,9% |
| Siguiente palabra, vietnamita | 19,3% | 14,1% |
| Texto intermedio, chino simplificado | 20,2% | 3,5% |
| Caracteres sueltos, chino simplificado | 30,4% | 2,8% |
| Posiciones chinas con siguiente unidad de 2+ caracteres (permitiendo caracteres sueltos) | 12,2% | 14,2% |

## Requisitos de hardware

- VRAM estimada: el archivo ONNX int8 ocupa 115 MB y el *slim* 91 MB; la inferencia cabe holgadamente en memoria de CPU y en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta moderna (RTX 4090, A100, H100) lo ejecuta con latencia despreciable, pero no es el escenario de despliegue previsto.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles, dado su tamaño.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), referencia en Rust con candle 0.11, y carga de `model.safetensors` con cuantización Q8_0 al cargar. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card menciona que el coste por fila es el de 1114 más las consultas a la tabla y dos proyecciones pequeñas, pero no publica cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Zhiyi Flash-E73M | ~73 M efectivos (~201 M con tabla) | 128 tokens | Elección de palabras y siguiente palabra para IME | Apache 2.0 |
| jhu-clsp/mmBERT-small (base) | ~107 M | No disponible en esta ficha | Encoder multilingüe de propósito general | No disponible en esta ficha |
| Zhiyi ml-flash-next-preview-1114 (predecesor) | No disponible | 128 tokens | Elección de palabras y siguiente palabra para IME | Apache 2.0 |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría (modelos de IME) más allá del predecesor 1114.

## Limitaciones y advertencias

- El contexto de lectura está limitado a 128 tokens, insuficiente para documentos largos.
- El modelo está especializado en tareas de IME (puntuación de candidatos, composición y siguiente palabra); no es un modelo generativo de propósito general y no debe usarse como tal.
- La model card reconoce retrocesos respecto a 1114: los tres conjuntos de elección de palabras en inglés bajan 0,1-0,6 puntos, zhuyin baja a 91,5%, y con caracteres sueltos permitidos las posiciones chinas cuyo siguiente unidad es una palabra de dos o más caracteres caen al 12,2%.
- La tabla n-grama se consulta por hash; colisiones o claves fuera de vocabulario pueden degradar la predicción.
- El modelo es una versión preliminar: la propia model card indica que Zhiyi IME no lo utiliza todavía.
- No se documentan sesgos específicos ni evaluación de alucinación; al ser un clasificador, el riesgo de alucinación es bajo, pero puede producir candidatos incorrectos en contextos ambiguos.
- Licencia Apache 2.0, que permite uso comercial con atribución y conservación del aviso de licencia.
- El rendimiento medido corresponde a la cuantización Q8_0 al cargar; otras cuantizaciones pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release del predecesor 1114: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
