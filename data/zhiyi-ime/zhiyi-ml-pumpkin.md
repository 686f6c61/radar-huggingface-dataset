# zhiyi-ime/zhiyi-ml-pumpkin

## Resumen

Zhiyi ml-pumpkin (denominado internamente pumpkin-E88M, versión ml-pumpkin-1202) es un modelo especializado en motores de entrada (IME, input method editor) desarrollado por zhiyi-ime. No es un modelo conversacional: es un clasificador y predictor de texto pensado para su integración dentro de un motor de teclado predictivo multilingüe. Resuelve tres tareas concretas: elección de palabra candidata (word choice), composición de texto largo a partir de sílabas tecleadas y predicción de siguientes palabras (next-word) en contexto medio del texto.

El modelo parte del encoder jhu-clsp/mmBERT-small (16 capas ModernBERT de anchura 384, vocabulario mmBERT de 256.000 tokens del que se conservan 100.000 filas) y añade una tabla de memoria de n-gramas compartida y un decodificador de 4 capas para la predicción de siguientes palabras. Todo el grafo se empaqueta en un único archivo ONNX. La nomenclatura "E88M" sigue el criterio de parámetros efectivos de Gemma 3n: unos 88 millones de parámetros efectivos (la red que se ejecuta) más una tabla de memoria de 128 millones de valores que solo se consulta, sumando unos 216 millones en total.

Cubre seis idiomas (chino simplificado y tradicional, inglés, japonés, coreano, vietnamita y cantonés) con soporte de métodos de entrada pinyin, zhuyin, jyutping, cangjie y japonés. Es relevante para desarrolladores que construyen teclados predictivos o sistemas de composición CJK, porque ofrece un modelo compacto (131 MB en cuantización w8, 106 MB en la versión slim) con contexto de 256 tokens y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + tabla de memoria n-gramas compartida + decodificador de 4 capas para next-word, en un único grafo ONNX |
| Parámetros totales | 120.315.196 (safetensors); ~88 M efectivos + tabla n-gramas de 128 M valores (~216 M en total) |
| Parámetros activos | No es MoE; ~88 M efectivos por inferencia (la tabla n-gramas solo se consulta) |
| Longitud de contexto | 256 tokens (word choice); 282 tokens (composición, incluyendo prefijo) |
| Tipos de cuantización | Q8_0 (matrices), PQ16 (tabla n-gramas); archivos w8 (131 MB) y slim (106 MB) |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo ModernBERT de 16 capas y anchura 384, con el tokenizador de mmBERT-small (vocabulario Gemma de 256.000 tokens, del que se conservan 100.000 filas mediante `vocab_remap`). Las 16 capas se tomaron de un modelo de 22 capas de la misma familia (capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21) y se reentrenaron para word choice y composición con contextos de hasta 256 tokens, frente a los 128 de la versión anterior (1103). El modelo incorpora una tabla de memoria n-gramas compartida de 2.000.003 filas × 64, almacenada como product quantization (32 MB), que el encoder consulta añadiendo filas de bigramas/trigramas de cada token y de cada sílaba tecleada a su entrada. El decodificador de 4 capas para next-word lee cuatro filas alrededor del cursor de la misma tabla como memoria adicional.

El entrenamiento cubre tres tareas conjuntas: word choice (una puntuación por candidato), composición (un carácter por sílaba tecleada, mediante `char_logits`) y next-word (predicción de siguientes palabras en contexto medio, con soporte para leer el texto posterior al cursor). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica principal es la tabla de n-gramas hasheada compartida entre encoder y decodificador, que aporta memoria léxica sin coste computacional apreciable al solo consultarse unas pocas filas por posición.

## Capacidades

- Elección de palabra candidata (word choice): una puntuación por candidato en chino simplificado y tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), inglés, japonés, coreano y vietnamita.
- Composición de texto largo: convierte una secuencia de sílabas tecleadas en una frase, un carácter por sílaba, en chino simplificado, tradicional y japonés.
- Predicción de siguientes palabras (next-word): completa una palabra cuyos primeros caracteres o piezas ya están tecleados, en los seis idiomas.
- Predicción en contexto medio (mid-text): lee también el texto que hay después del cursor para predecir la siguiente palabra.
- Predicción de caracteres sueltos cuando se solicita (por ejemplo, caracteres como los que ofrecen los teclados de móvil tras una palabra).
- Soporte multilingüe de seis idiomas con etiquetas de idioma y configuración de tono por idioma.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio; el modelo es un clasificador de texto, no un generador conversacional.

## Casos de uso

- Teclados predictivos en móvil y escritorio: el modelo puntúa candidatos de word choice en seis idiomas con un único forward pass ONNX de 131 MB, adecuado para integrarse en apps de teclado con recursos limitados.
- Composición CJK: convierte secuencias de pinyin, zhuyin, jyutping o cangjie en texto chino o japonés coherente, con contexto de 282 tokens que permite frases largas sin perder coherencia.
- Autocompletado de palabras: predice la siguiente palabra a partir de las primeras letras o caracteres tecleados, reduciendo pulsaciones en la escritura diaria.
- Predicción en contexto medio (mid-text): útil en editores donde el usuario corrige o inserta texto en medio de una frase ya escrita, ya que el modelo lee el texto posterior al cursor.
- Corrección y desambiguación de entrada: el scoring por candidato permite ordenar y filtrar opciones en motores de entrada existentes sin reentrenar el resto del pipeline.
- Sistemas de escritura asistida para vietnamita y cantonés: el vocabulario de 100.000 filas corrige la falta de palabras vietnamitas con mayúscula (Việt, Hà, Nguyễn) que tenía la versión anterior.
- Integración en pipelines de teclado de código abierto: al publicarse como ONNX con referencia en Rust (candle 0.11), puede desplegarse en clientes nativos sin dependencia de PyTorch.

## Benchmarks y rendimiento

Resultados de word choice (conjuntos neutrales v2/v3/v4/v5) y otras tareas, según la model card, comparando con la versión anterior 1103:

| Tarea / conjunto | pumpkin (1202) | 1103 |
|---|---|---|
| Word choice neutral v2 | 94,90 % | 93,53 % |
| Word choice neutral v3 | 94,22 % | 93,84 % |
| Word choice neutral v4 | 92,03 % | 90,89 % |
| Word choice neutral v5 | 76,48 % | 72,47 % |
| Chino simplificado (palabras) | 89,1 % | 88,5 % |
| Entrada larga | 85,6 % | 85,1 % |
| Pinyin tradicional | 87,8 % | 86,4 % |
| Quick 3 | 81,9 % | 79,5 % |
| Predicción japonés | 86,4 % | 85,5 % |
| Vietnamita primeras letras | 75,6 % | 73,4 % |
| Completado inglés | 85,6 % | 87,1 % |
| Texto web chino simplificado largo | 90,7 % | 91,0 % |
| Jyutping | 90,7 % | 91,0 % |
| Frase completa japonés | 93,0 % | 93,3 % |

Frente a Flash 1130 (su hermano menor): todos los conjuntos neutrales superiores (v5 +3,0), todos los conjuntos next-word superiores (chino simplificado 14,9 % frente a 14,3 %; japonés 15,2 % frente a 14,0 %), composición +1,9 a +4,3 puntos y word choice hasta 1,7 puntos superior; completado inglés inferior (29,5 % frente a 31,8 %). No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo w8 ocupa 131 MB y el slim 106 MB, de los cuales 32 MB son la tabla de n-gramas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas de gama baja e incluso puede ejecutarse en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre (RTX 3060, RTX 4090, integradas con suficiente memoria compartida).
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), referencia en Rust con candle 0.11, y exportación a otros runtimes ONNX. No se documenta soporte nativo de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card indica que el tiempo por tecla es aproximadamente 1,8 veces el de Flash 1130; no se proporcionan cifras absolutas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| zhiyi ml-pumpkin (1202) | ~88 M efectivos + tabla 128 M (~216 M total) | 256 / 282 tokens | zh, en, ja, ko, vi, yue | Apache 2.0 | IME: word choice, composición, next-word |
| zhiyi ml-flash-E73M (1130) | ~73 M efectivos (hermano menor) | 128 tokens | zh, en, ja, ko, vi, yue | Apache 2.0 | IME: mismas tareas, menor tamaño y contexto |
| zhiyi ML-pumpkin-1103 (anterior) | ~120 M (12 capas) | 128 tokens | zh, en, ja, ko, vi, yue | Apache 2.0 | IME: word choice y composición (sin next-word) |
| jhu-clsp/mmBERT-small (base) | no disponible | no disponible | multilingüe | no disponible | Encoder multilingüe base, sin tareas IME |

## Limitaciones y advertencias

- No es un modelo de propósito general: no genera texto conversacional ni responde preguntas; su uso está restringido a tareas de IME (word choice, composición, next-word).
- El completado de inglés baja respecto a la versión anterior (85,6 % frente a 87,1 %), lo que puede afectar a usuarios que escriban principalmente en inglés.
- Algunos conjuntos también empeoran ligeramente frente a 1103: texto web chino simplificado largo (90,7 % frente a 91,0 %), jyutping (90,7 % frente a 91,0 %) y frase completa japonesa (93,0 % frente a 93,3 %).
- El coste es mayor en tamaño y tiempo: 131 MB frente a 83 MB de 1103 y unas 1,8 veces el tiempo por tecla de Flash 1130.
- Contexto limitado a 256 tokens (word choice) y 282 (composición), insuficiente para documentos largos.
- No se documentan sesgos específicos ni evaluación de alucinación; al ser un clasificador, el riesgo de alucinación se manifiesta como predicciones de palabra incorrectas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base mmBERT-small y del tokenizador Gemma subyacente.
- Zhiyi IME no utiliza todavía este modelo (es una preview), por lo que su validación en producción es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release de la versión anterior 1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Modelo hermano Flash: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
