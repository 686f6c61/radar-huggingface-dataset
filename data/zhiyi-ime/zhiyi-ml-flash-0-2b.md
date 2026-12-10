# zhiyi-ime/zhiyi-ml-flash-0.2B

## Resumen

Zhiyi Flash-E73M (identificador interno `ml-flash-next-1130`) es un modelo compacto de clasificación de texto especializado en motores de entrada (IME, *input method editor*) multilingües, desarrollado por el proyecto Zhiyi IME. Su función no es la generación libre de texto, sino puntuar candidatos de escritura, componer frases a partir de sílabas tecleadas y predecir la siguiente palabra o carácter en seis idiomas: chino simplificado, chino tradicional (con pinyin, Zhuyin, Jyutping, Cangjie y Quick), inglés, japonés, coreano y vietnamita.

El modelo parte de `jhu-clsp/mmBERT-small` y lo extiende con una arquitectura poco habitual: 8 capas de encoder de anchura 384, una tabla de memoria de n-gramas con hash compartida entre encoder y decodificador, y un decodificador de siguiente palabra de 4 capas, todo empaquetado en un único grafo ONNX. La model card distingue entre parámetros efectivos (unos 73 M, la red que realmente se ejecuta) y parámetros totales (unos 201 M, incluyendo una tabla de 128 M valores que solo se consulta por filas). El dato real de safetensors es de 104.973.628 parámetros.

Su relevancia es práctica: sustituye a la versión `ml-flash-next-preview-1114` en el mismo repositorio con mejoras medibles en selección de palabras, composición de frases largas y predicción de siguiente palabra en contexto intermedio del texto (con el cursor dentro de la frase). Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y ONNX cuantizados (int8 y slim en 4 bits), y está pensado para integrarse en teclados y sistemas de escritura en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (8 capas, anchura 384, derivado de mmBERT-small) + tabla de memoria de n-gramas con hash (product quantization) + decodificador de siguiente palabra de 4 capas, en un único grafo ONNX |
| Parametros totales | 104.973.628 (safetensors); ~201 M contando la tabla de n-gramas (2.000.003 filas × 64 valores); ~73 M efectivos según el autor |
| Parametros activos | No es MoE; el autor distingue ~73 M "efectivos" (red que se ejecuta) frente a la tabla de 128 M valores que solo se consulta |
| Longitud de contexto | 128 tokens de contexto de lectura |
| Tipos de cuantizacion | Q8_0 (int8) para matrices; tabla de n-gramas en PQ16 (product quantization de 16 subvectores); variante slim con tabla y embeddings de unidades en 4 bits |
| Idiomas soportados | Chino simplificado (zh), chino tradicional (yue/zh), inglés (en), japonés (ja), coreano (ko), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (182 MB), ONNX (`laya.one.next.w8.onnx` 115 MB, `laya.one.next.slim.onnx` 91 MB), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes en un solo grafo. El encoder son 8 capas transformer de anchura 384 que usan el tokenizador de mmBERT-small (vocabulario Gemma de 256.000 tokens), aunque el modelo conserva solo 100.000 filas de vocabulario, elegidas por frecuencia sobre el texto de entrenamiento de los seis idiomas más las palabras de diccionario y tokens especiales. Una tabla de memoria de n-gramas compartida (2.000.003 filas × 64, almacenada como product quantization, 32 MB) alimenta tanto al encoder —sumando las filas de bigramas y trigramas de cada token y de cada sílaba tecleada a su entrada— como al decodificador de siguiente palabra, que lee cuatro filas alrededor del cursor como memoria adicional. El decodificador de siguiente palabra tiene 4 capas.

El entrenamiento parte de la versión 1114 y se reentrena con más datos: filas de contexto largo (contextos recortados de hasta 256 tokens) para siguiente palabra, contexto intermedio y caracteres sueltos en los seis idiomas, las siguientes palabras del propio texto y las filas de selección de palabras y composición de la versión 1103 con nuevos ejemplos de contexto largo. La model card no detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO; sí indica que el modelo se evalúa contra 1114 en PyTorch con la tabla tal cual y PQ16. La innovación principal es la tabla de n-gramas hasheada compartida y el decodificador que lee texto a ambos lados del cursor.

## Capacidades

- Selección de palabras (*word choice*): asigna una puntuación a cada candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición (*composition*): convierte una entrada larga escrita como frase, un carácter por sílaba tecleada (`char_logits`), en chino simplificado, tradicional y japonés.
- Predicción de siguiente palabra en los seis idiomas, incluyendo completar una palabra cuyos primeros caracteres o piezas ya están escritos.
- Predicción en contexto intermedio (*mid-text*): con el cursor dentro del texto, lee también lo que hay después del cursor (por ejemplo, `你的作业｜了吗`).
- Predicción de caracteres sueltos cuando se solicita (`就`, `要`, `的` en chino, tradicional y japonés), como ofrecen los teclados de móvil tras una palabra.
- Tokenizador multilingüe con cobertura mejorada de vietnamita: la tasa de `<unk>` baja del 3,3 % al 0,3 % respecto a 1114.
- No soporta tool calling, function calling, agentes ni visión: es un modelo de clasificación y puntuación, no un generador conversacional.

## Casos de uso

- Teclados móviles y de escritorio: el modelo puntúa candidatos de selección de palabras por pulsación en chino, japonés, coreano y vietnamita; su tamaño (91-115 MB en ONNX) permite ejecución local en el dispositivo.
- Composición de frases en chino y japonés: convierte la secuencia de sílabas tecleadas en una frase completa con `char_logits`, adecuado para entradas largas donde los IME tradicionales pierden precisión.
- Predicción de siguiente palabra en editores de texto: tras confirmar una palabra, el decodificador propone la siguiente en el idioma activo, incluyendo el caso de cursor en medio de una frase ya escrita.
- Autocompletado de caracteres sueltos: en teclados de móvil que ofrecen caracteres individuales tras una palabra, el modelo genera candidatos como `就`, `要` o `的` en chino y japonés.
- Procesamiento por lotes de texto multilingüe: la cabeza de clasificación y las puntuaciones por candidato permiten filtrar o desambiguar entradas en pipelines de normalización de texto en seis idiomas.
- Integración en sistemas de escritura para vietnamita: con la tasa de `<unk>` por debajo del 0,3 %, es viable para teclados vietnamitas donde la versión anterior fallaba en palabras con mayúsculas (`Việt`, `Hà`, `Nguyễn`).
- Verificación de implementaciones: el repositorio incluye `test_vectors.safetensors` con 16 entradas de selección/composición y 18 de siguiente palabra con las salidas de referencia en PyTorch, útil para validar portes a otros runtimes.

## Benchmarks y rendimiento

Los datos de la model card comparan esta versión con la 1114 (PyTorch, tabla tal cual, PQ16). No son benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas internas de precisión del IME:

| Tarea | Esta versión | 1114 |
|---|---|---|
| Selección de palabras, conjunto neutro v2 | 93,78 % | 93,46 % |
| Selección de palabras, conjunto neutro v3 | 93,67 % | 93,58 % |
| Selección de palabras, conjunto neutro v4 | 91,70 % | 90,78 % |
| Selección de palabras, conjunto neutro v5 | 73,43 % | 72,32 % |
| Chino simplificado, entrada larga | 84,5 % | 83,0 % |
| Siguiente palabra (texto propio), chino simplificado | 14,3 % | 12,5 % |
| Siguiente palabra (texto propio), japonés | 14,0 % | 10,9 % |
| Siguiente palabra (texto propio), vietnamita | 19,3 % | 14,1 % |
| Contexto intermedio, chino simplificado | 20,2 % | 3,5 % |
| Caracteres sueltos, chino simplificado | 30,4 % | 2,8 % |
| Selección de palabras, inglés (3 conjuntos) | 89,3 % / 87,1 % / 85,8 % | 89,9 % / 87,3 % / 86,1 % |
| Zhuyin (bopomofo_tw) | 91,5 % | 92,0 % |
| Posiciones chinas cuya siguiente unidad es palabra de 2+ caracteres (con caracteres sueltos permitidos) | 12,2 % | 14,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX int8 ocupa 115 MB y el slim 91 MB; en FP16 los pesos safetensors son 182 MB. Cabe holgadamente en cualquier GPU de consumo y en muchos dispositivos móviles.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPUs de gama baja. Para lotes grandes o baja latencia, cualquier GPU moderna (RTX 3060 en adelante) es más que suficiente.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso iGPU) y en hardware móvil, dado el tamaño del grafo.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), referencia en Rust con candle 0.11 (`candle_ref/`), y carga de safetensors en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la model card indica que el coste de cómputo por fila es el de 1114 más las consultas a la tabla y dos proyecciones pequeñas, pero no publica cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M (este) | ~105 M safetensors (~73 M efectivos, ~201 M con tabla) | 128 tokens | IME multilingüe: selección, composición, siguiente palabra | Apache 2.0 | Hugging Face, ONNX + safetensors |
| Zhiyi ml-flash-next-preview-1114 | ~94 MB int8 (64 MB slim) | 128 tokens | IME multilingüe (versión anterior) | Apache 2.0 | Hugging Face (historial), GitHub release |
| jhu-clsp/mmBERT-small | Modelo base (no disponible el detalle en la información) | No disponible | Codificación multilingüe general | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros IME o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni conversación; solo puntúa candidatos, compone y predice la siguiente unidad.
- Contexto limitado a 128 tokens; aunque el entrenamiento usó contextos de hasta 256 tokens, la lectura en inferencia es de 128.
- Regresiones documentadas frente a 1114: los tres conjuntos de selección de palabras en inglés bajan 0,1-0,6 puntos, Zhuyin baja de 92,0 % a 91,5 %, y las posiciones chinas cuya siguiente unidad es una palabra de dos o más caracteres bajan de 14,2 % a 12,2 % cuando se permiten caracteres sueltos.
- El aumento de tamaño (115 MB frente a 94 MB en int8) puede ser relevante en despliegues con restricciones estrictas de almacenamiento.
- La model card no documenta sesgos conocidos ni tasas de alucinación; al ser un modelo de clasificación, el riesgo de alucinación se limita a candidatos incorrectos en la predicción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `jhu-clsp/mmBERT-small` si se redistribuye.
- El autor indica que Zhiyi IME todavía no lo usa (es una preview); su integración en producción no está confirmada.
- No se han publicado métricas de latencia ni throughput, por lo que el rendimiento en dispositivos concretos debe medirse.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-0.2B
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la versión 1114: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114
- Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
