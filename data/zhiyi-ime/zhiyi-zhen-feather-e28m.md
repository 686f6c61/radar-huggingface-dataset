# zhiyi-ime/zhiyi-zhen-feather-E28M

## Resumen

Zhiyi Zhen Feather E28M es un modelo compacto de método de entrada (IME) para chino y cantonés, desarrollado por zhiyi-ime como parte del proyecto Zhiyi IME. Resuelve tres tareas dentro de un teclado predictivo: elección de palabra entre candidatos, composición de frases completas a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) y predicción de la siguiente palabra. Su relevancia radica en que empaqueta estas tres funciones en un único archivo ONNX de 37,5 MB con unos 25 millones de parámetros efectivos, lo que permite ejecución local en dispositivos de consumo sin depender de servicios en la nube.

El modelo parte de jhu-clsp/mmBERT-small como base y lo extiende con un decodificador propio de 4 capas y 384 de anchura, además de una tabla de memoria n-grama con hash compartida de 1.000.003 filas por 64 valores almacenada en cuantización de producto. La arquitectura combina 8 capas de encoder ModernBERT de anchura 256 que leen 128 tokens de contexto, un vocabulario de 32.000 tokens y el decodificador que genera frases token a token.

Esta versión 1206 sustituye a zhen-feather-1127 e introduce mejoras notables en composición de frases (del 39,4% al 57,3% en texto web neutro) a costa de un ligero retroceso en predicción de siguiente palabra (alrededor de un punto porcentual) y un mayor coste computacional en la composición. Está publicada bajo licencia Apache 2.0 y soporta chino, inglés y cantonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla n-grama con hash compartida |
| Parametros totales | 32.967.361 (según safetensors); ~25 M efectivos + 64 M en tabla n-grama (consulta, casi sin cómputo); ~89 M en total |
| Parametros activos | No es MoE; ~25 M efectivos en el paso hacia delante |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 4-bit (ggml Q4_0) en tablas de tokens/unidades y decodificador; F16 en encoder y cabeza (cuantizado a Q8_0 al cargar); PQ16 en tabla n-grama; F32 en el resto |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue una estructura híbrida encoder-decoder. El encoder son 8 capas ModernBERT de anchura 256 que procesan hasta 128 tokens de contexto y alimentan dos cabezas: una de elección de palabra (un score por candidato) y el decodificador. Este decodificador de 4 capas y anchura 384 escribe la frase token a token sobre el vocabulario de 32.000 tokens, condicionado por el estado del encoder correspondiente a la sílaba en curso, restringiendo la generación a los caracteres que esa sílaba admite. La tabla n-grama con hash (1.000.003 filas × 64, en cuantización de producto de 16 MB) se consulta por los tokens del contexto y los candidatos, y por el decodificador.

El decodificador se preentrenó como modelo de lenguaje con una pasada sobre 46.800 millones de tokens y conservó esa capacidad durante el entrenamiento conjunto mediante repetición de datos de lenguaje (language-model replay). Esto permite reordenar las 8 frases del beam con una segunda pasada que combina `log p(composición) + w · log P(modelo de lenguaje)`, con w = 0,5 para simplificado y 0,3 para tradicional. La tabla n-grama ya no indexa las sílabas tecleadas como en 1127; en esta versión se lee solo por tokens, como en zhen-mini-1203. El coste computacional de la composición es de unos 4.200 millones de multiplicaciones-suma por fila web neutra, frente a 1.200 millones en 1127.

## Capacidades

- Elección de palabra: puntúa candidatos en chino simplificado e inglés, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie y modo rápido.
- Composición de frases completas a partir de sílabas: pinyin completo o iniciales (`w m ming tian jian` → `我们明天见`), pinyin tradicional, zhuyin con tonos y jyutping (`nei hou maa` → `你好嗎`).
- Reordenación de frases generadas mediante el propio decodificador como modelo de lenguaje.
- Predicción de siguientes palabras tras confirmar una palabra, en chino o inglés según el modo, incluyendo caracteres sueltos.
- Completado de palabras chinas con los primeros caracteres ya tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto lee también lo que hay después (`你的作业｜了吗`).
- Soporte multilingüe en chino simplificado, chino tradicional, inglés y cantonés.
- No se ha documentado soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Teclados predictivos en móvil y escritorio: el modelo se ejecuta como archivo ONNX de 37,5 MB en local, ofreciendo elección de palabra y predicción de siguiente palabra sin conexión ni latencia de red.
- Entrada de chino tradicional con zhuyin: usuarios de Taiwán pueden teclear con tonos y obtener composición de frases completas con una precisión del 75,8% en primera frase correcta.
- Entrada de cantonés con jyutping: hablantes de cantonés obtienen composición (`nei hou maa` → `你好嗎`) y predicción de palabras adaptadas a su variedad.
- Completado inteligente de palabras: cuando el usuario ha tecleado los primeros caracteres de una palabra china, el modelo propone la palabra completa, útil en entradas rápidas o con teclados físicos.
- Corrección y desambiguación en mitad de frase: el modelo lee el contexto posterior al cursor para rellenar huecos, útil en edición de textos ya escritos.
- Integración en pipelines de procesamiento de texto chino: la cabeza de clasificación y la elección de palabra pueden emplearse para puntuar candidatos en tareas de normalización o desambiguación léxica.
- Aplicaciones de accesibilidad: composición desde iniciales (`w m` → `我们`) reduce pulsaciones para usuarios con movilidad limitada.

## Benchmarks y rendimiento

| Tarea | zhen-feather-1127 | zhen-feather-1206 |
|---|---|---|
| Composición, texto web neutro (2.000 filas, cuatro estilos), primera frase correcta | 39,4% | 57,3% (53,4% antes de reordenar) |
| Composición, chat neutro (LCCC, 1.800 filas) | 34,7% | 46,8% (44,4%) |
| Composición, pinyin tradicional | 41,5% | 50,8% (49,0%) |
| Composición, zhuyin | 71,9% | 75,8% (74,6%) |
| Composición, jyutping | 37,2% | 47,4% (45,1%) |
| Elección de palabra, neutro v2 / v3 / v4 / v5 | 93,61 / 93,99 / 92,22 / 72,36% | 94,38 / 94,31 / 92,56 / 72,49% |
| Siguiente palabra, chino, primera / en las 5 | 14,6 / 26,5% | 13,6 / 25,8% |
| Siguiente palabra, inglés, primera / en las 5 | 22,5 / 41,4% | 21,9 / 41,3% |
| Completado chino, primera / en las 5 | 55,7 / 78,3% | 53,3 / 75,4% |
| Tamaño del archivo ONNX | 39,8 MB | 37,5 MB |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia; el archivo ONNX ocupa 37,5 MB y los pesos en safetensors 39,5 MB, con la tabla n-grama de 16 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en iGPU y NPU de móvil.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4090, así como en CPU y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (formato nativo), y conversión a otros runtimes si se requiere; el repositorio incluye `example.py` con la API `Composer.compose_lm`.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; el coste por fila web neutra en composición es de unos 4.200 millones de multiplicaciones-suma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Composición (web neutro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhen-feather-1206 (este) | ~25 M efectivos + 64 M tabla (~89 M total) | 128 tokens | 57,3% | Apache 2.0 | Hugging Face, ONNX |
| zhen-feather-1127 | ~25 M efectivos + tabla | 128 tokens | 39,4% | Apache 2.0 | Hugging Face (histórico del repo) |
| zhen-mini-1203 | ~15 M efectivos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| zhen-feather-preview-1121 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, GitHub release |

No se dispone de comparación con modelos de IME de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre chino (simplificado y tradicional), inglés y cantonés; no soporta otras lenguas.
- Ventana de contexto de 128 tokens, insuficiente para documentos largos o conversaciones extensas.
- Retroceso de aproximadamente un punto en predicción de siguiente palabra respecto a 1127 (chino, inglés y completado).
- Retroceso de hasta medio punto en algunos conjuntos de elección de palabra (zhuyin y jyutping tradicionales, los candidatos reales del IME).
- Mayor coste computacional en composición: 4.200 millones de multiplicaciones-suma por fila frente a 1.200 millones en 1127, por el beam del decodificador y la segunda pasada de reordenación.
- La API de composición cambió respecto a 1127: un llamador escrito para 1127 no funciona con 1206, y Zhiyi IME sigue distribuyendo 1127 en su versión 1.7.3.
- Riesgo de alucinación en la generación de frases: el decodificador restringe los caracteres por sílaba, pero la reordenación puede favorecer frases gramaticales no deseadas.
- Sesgos no documentados en la información disponible; al entrenarse sobre texto web y LCCC, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base mmBERT-small.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E28M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de zhen-feather-preview-1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
