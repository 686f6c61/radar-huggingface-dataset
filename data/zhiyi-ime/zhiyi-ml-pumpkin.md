# zhiyi-ime/zhiyi-ml-pumpkin

## Resumen

Zhiyi pumpkin-E88M (identificador `zhiyi-ime/zhiyi-ml-pumpkin`) es un modelo de clasificación de texto especializado en motores de entrada (IME, *input method editor*) desarrollado por el proyecto Zhiyi IME. No es un modelo generativo de propósito general: es el componente neuronal que decide qué palabra o carácter elige un teclado predictivo cuando el usuario escribe pinyin, zhuyin, jyutping, cangjie o japonés, y que además ofrece predicción de siguiente palabra. Deriva del encoder `jhu-clsp/mmBERT-small` mediante destilación de profundidad y entrenamiento específico sobre datos de tecleo.

La arquitectura combina un encoder transformer tipo ModernBERT de 16 capas y anchura 384 que lee hasta 256 tokens de contexto, una tabla de memoria de n-gramas compartida (2.000.003 filas × 64 valores, almacenada como product quantization de 32 MB) y un decodificador de siguiente palabra de 4 capas, todo empaquetado en un único grafo ONNX. El autor distingue entre parámetros efectivos (unos 88 M, la red que se ejecuta) y parámetros totales (unos 216 M, incluyendo la tabla que solo se consulta por filas). El fichero safetensors declara 120.315.196 parámetros.

Su relevancia práctica está en que cubre seis idiomas (chino simplificado y tradicional, inglés, japonés, coreano, vietnamita y cantonés) con un modelo de 106-131 MB que corre en CPU, algo poco habitual en IMEs multilingües de calidad. Sustituye a la versión 1103 del mismo repositorio y se alinea con el modelo hermano más pequeño, Zhiyi Flash-E73M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con product quantization + decodificador de siguiente palabra de 4 capas, en un grafo ONNX unico |
| Parametros totales | 120.315.196 (safetensors); el autor declara ~88 M efectivos + 128 M de tabla de n-gramas (~216 M en total) |
| Parametros activos | No aplica (no es MoE); ~88 M efectivos por inferencia |
| Longitud de contexto | 256 tokens para eleccion de palabra; 282 tokens para composicion (incluye prefijo) |
| Tipos de cuantizacion | Q8_0 (w8), version slim, tabla como PQ16; pesos en F16 en el safetensors original |
| Idiomas soportados | Chino simplificado, chino tradicional, ingles, japones, coreano, vietnamita, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), con tokenizer.json y vocabulario unificado en JSON |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small` y conserva su tokenizer (vocabulario Gemma de 256.000 tokens), aunque remapea los identificadores a un vocabulario propio de 100.000 filas. El encoder se construye tomando 16 de las 22 capas de un modelo de la misma familia (capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21) y reentrenándolas para elección de palabra y composición con contextos de hasta 256 tokens, el doble que la versión 1103. La tabla de n-gramas es compartida: el encoder suma las filas de bigramas y trigramas de cada token y las filas de cada sílaba tecleada a su entrada, mientras que el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional.

El entrenamiento cubre tres tareas simultáneas: puntuación de candidatos (una puntuación por candidato), composición (logits por carácter a partir de sílabas tecleadas) y predicción de siguiente palabra en las seis lenguas, incluyendo modo *mid-text* (el modelo lee también el texto posterior al cursor) y modo de caracteres sueltos. El autor reporta mejoras frente a 1103 en la mayoría de conjuntos de evaluación y retrocesos puntuales en completado de inglés (85,6 % frente a 87,1 %), texto web chino largo (90,7 % frente a 91,0 %), jyutping (90,7 % frente a 91,0 %) y frase completa japonesa (93,0 % frente a 93,3 %). No se detalla la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Elección de palabra (word choice) con una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), japonés, coreano y vietnamita.
- Composición de texto largo: convierte una secuencia de sílabas tecleadas en una frase, un carácter por sílaba, mediante `char_logits`, en chino simplificado, tradicional y japonés.
- Predicción de siguiente palabra en las seis lenguas tras confirmar una palabra.
- Completado de palabra a partir de los primeros caracteres o piezas ya tecleados.
- Predicción en modo *mid-text*: con el cursor en medio del texto, el modelo lee también lo que hay después del cursor.
- Sugerencia de caracteres sueltos (por ejemplo `就`, `要`, `的`) en chino, tradicional y japonés, como ofrecen los teclados de móvil.
- Clasificación de texto (pipeline `text-classification`) sobre secuencias de hasta 256 tokens.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo, no generativo.

## Casos de uso

- Teclado predictivo multilingüe en escritorio: integrar el ONNX en un IME de Linux, Windows o macOS para resolver la elección entre candidatos pinyin, zhuyin o cangjie con 256 tokens de contexto, suficiente para desambiguar frases de una o dos oraciones.
- IME en dispositivos móviles de gama baja: con 106-131 MB y cuantización Q8_0, el modelo cabe en memoria de un teléfono de gama media y puede ejecutarse en CPU sin GPU dedicada.
- Entrada de vietnamita y cantonés en aplicaciones de mensajería: el vocabulario de 100.000 filas corrige la falta de palabras capitalizadas vietnamitas (`Việt`, `Hà`, `Nguyễn`) que tenía la versión 1103, lo que mejora la escritura de nombres propios.
- Predicción de siguiente palabra en procesadores de texto: usar el decodificador de 4 capas para sugerir la continuación tras confirmar una palabra, incluyendo el modo *mid-text* cuando el usuario edita en medio de un párrafo.
- Composición de frases largas en japonés y chino: convertir una ristra de sílabas tecleadas en una oración completa mediante `char_logits`, útil en interfaces de dictado por teclado o en terminales.
- Investigación en IMEs y modelos discriminativos multilingües: el repositorio incluye `test_vectors.safetensors` con 16 entradas de elección/composición y 18 de siguiente palabra con las salidas de referencia en PyTorch, además de `candle_ref/` con un forward de referencia en Rust, lo que facilita validar implementaciones propias.
- Servicio de autocompletado para aplicaciones de chat: desplegar el ONNX detrás de un endpoint HTTP que reciba el contexto tecleado y devuelva los candidatos ordenados, con latencia adecuada para uso interactivo.

## Benchmarks y rendimiento

El autor publica porcentajes de acierto en sus propios conjuntos de evaluación, no benchmarks estándar (MMLU, HumanEval, GSM8K). La tabla siguiente recoge los datos disponibles comparando con la versión 1103 y con Flash 1130 cuando la model card los menciona.

| Conjunto | pumpkin (este modelo) | 1103 | Flash 1130 |
|---|---|---|---|
| Elección neutral v2 | 94,90 % | 93,53 % | no disponible |
| Elección neutral v3 | 94,22 % | 93,84 % | no disponible |
| Elección neutral v4 | 92,03 % | 90,89 % | no disponible |
| Elección neutral v5 | 76,48 % | 72,47 % | +3,0 puntos |
| Chino simplificado (palabras) | 89,1 % | 88,5 % | no disponible |
| Entrada larga | 85,6 % | 85,1 % | no disponible |
| Pinyin tradicional | 87,8 % | 86,4 % | no disponible |
| Quick 3 | 81,9 % | 79,5 % | no disponible |
| Predicción japonesa | 86,4 % | 85,5 % | no disponible |
| Vietnamita primeras letras | 75,6 % | 73,4 % | no disponible |
| Completado inglés | 85,6 % | 87,1 % | 29,5 % (frente a 31,8 %) |
| Texto web chino simplificado largo | 90,7 % | 91,0 % | no disponible |
| Jyutping | 90,7 % | 91,0 % | no disponible |
| Frase completa japonesa | 93,0 % | 93,3 % | no disponible |
| Siguiente palabra chino simplificado | no disponible | no disponible | 14,9 % (frente a 14,3 %) |
| Siguiente palabra japonés | no disponible | no disponible | 15,2 % (frente a 14,0 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero w8 ocupa 131 MB y el slim 106 MB, de los cuales 32 MB son la tabla de n-gramas. Cabe holgadamente en cualquier GPU consumer con 4 GB o más, y en la práctica se ejecuta en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Si se despliega en GPU, cualquier tarjeta con 2 GB o más es suficiente (RTX 3050, RTX 4060, A100, H100), aunque no aporta ventaja frente a CPU por el tamaño del modelo.
- Cabe en GPU consumer: sí, en todas las tarjetas actuales, y también en dispositivos móviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), llama.cpp no aplica (no es un modelo generativo), vLLM y TGI no son adecuados para este tipo de modelo discriminativo. El repositorio incluye `candle_ref/` con un forward de referencia en Rust (candle 0.11) para implementaciones propias.
- Latencia y throughput: el autor indica que es aproximadamente 1,8 veces más lento por pulsación que Flash 1130. No se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi pumpkin-E88M | ~88 M efectivos, ~216 M totales | 256 (282 en composición) | zh, en, ja, ko, vi, yue | Apache 2.0 | Hugging Face, ONNX |
| Zhiyi Flash-E73M | ~73 M efectivos (según nomenclatura) | no disponible | zh, en, ja, ko, vi, yue | Apache 2.0 | Hugging Face |
| Zhiyi ML-pumpkin-1103 | ~88 M efectivos (versión anterior) | 128 | zh, en, ja, ko, vi, yue | Apache 2.0 | Historial del repositorio y release en GitHub |
| mmBERT-small (modelo base) | no disponible | no disponible | multilingüe | no disponible | Hugging Face (jhu-clsp) |

La comparación se limita a la propia familia Zhiyi porque no se han identificado en la información disponible modelos de IME multilingüe comparables de otros autores.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no razona y no soporta tool calling ni agentes. Su uso está acotado a elección de candidatos, composición y predicción de siguiente palabra.
- El autor reconoce retrocesos frente a 1103 en completado de inglés (85,6 % frente a 87,1 %), texto web chino largo (90,7 % frente a 91,0 %), jyutping (90,7 % frente a 91,0 %) y frase completa japonesa (93,0 % frente a 93,3 %).
- El conjunto de evaluación v5 muestra un rendimiento notablemente inferior al resto de conjuntos neutrales (76,48 %), lo que sugiere dificultad en ese tipo de casos.
- Los porcentajes publicados proceden de conjuntos propios del autor, no de benchmarks estándar, por lo que no son directamente comparables con métricas de MMLU, HumanEval o GSM8K.
- El modelo es más grande y lento que su predecesor: 131 MB frente a 83 MB y unas 1,8 veces más tiempo por pulsación, lo que puede notarse en dispositivos muy limitados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `jhu-clsp/mmBERT-small` por si impusieran restricciones adicionales.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo lingüístico o cultural.
- Riesgo de alucinación bajo en sentido estricto (es un clasificador), pero puede producir sugerencias erróneas en contextos ambiguos o con vocabulario fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin
- Modelo hermano Flash-E73M: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la versión 1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
