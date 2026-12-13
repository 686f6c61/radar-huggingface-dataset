# zhiyi-ime/zhiyi-ml-flash-0.2B

## Resumen

Zhiyi ml-flash-0.2B (nombre interno Zhiyi Flash-E73M, versión ml-flash-next-1130) es un modelo compacto de clasificación y predicción de texto especializado en métodos de entrada (IME, input method editor) multilingües. Lo desarrolla el proyecto Zhiyi IME y se distribuye bajo licencia Apache 2.0. Su función no es la generación libre de texto, sino puntuar candidatos de palabra, componer frases a partir de sílabas tecleadas y predecir la siguiente palabra o carácter en seis idiomas (chino simplificado y tradicional, inglés, japonés, coreano, vietnamita y cantonés).

El modelo parte de jhu-clsp/mmBERT-small y se compone de 8 capas ModernBERT de anchura 384, un tokenizador mmBERT reducido a 100.000 tokens y una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64 valores, almacenada como product quantization, 32 MB) que se consulta pero no se calcula. A ello se suma un decodificador de siguiente palabra de 4 capas. El conjunto suma unos 105 millones de parámetros en safetensors, aunque el autor distingue unos 73 millones de parámetros efectivos de cómputo más la memoria de n-gramas consultada.

Es relevante porque resuelve un problema muy concreto y medible: la elección de palabra y la predicción en teclados móviles y de escritorio para lenguas CJK y vietnamita, con un coste de inferencia bajo y un único grafo ONNX desplegable en local. La versión 1130 corrige el vocabulario de la 1114 (reduce los tokens desconocidos en vietnamita del 3,3% a menos del 0,3%) y añade predicción en mitad del texto y de caracteres sueltos, capacidades que la versión anterior no tenía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 384) + tabla de memoria de n-gramas con hash + decodificador de siguiente palabra de 4 capas, en un único grafo ONNX |
| Parámetros totales | 104.973.628 (safetensors); unos 73 M efectivos de cómputo más 128 M de valores de tabla consultada, ~201 M en total según el autor |
| Parámetros activos | No aplica (no es MoE); la tabla de n-gramas se consulta por filas, no se computa entera |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | Q8_0 al cargar desde safetensors; ONNX int8 (w8) y ONNX slim (tabla y embeddings de unidades en 4 bits); tabla de n-gramas en PQ16 |
| Idiomas soportados | Chino simplificado, chino tradicional, inglés, japonés, coreano, vietnamita y cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8 y slim), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer tipo ModernBERT de 8 capas y anchura 384 con un tokenizador derivado de mmBERT (vocabulario Gemma de 256.000 tokens, del que se conservan 100.000 filas mediante `vocab_remap`). La innovación principal es una tabla de memoria de n-gramas con hash única y compartida: 2.000.003 filas de 64 valores almacenadas como product quantization (32 MB). El encoder suma a su entrada las filas de bigramas y trigramas de cada token y las de cada sílaba tecleada, y el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional. Todo se ejecuta en un único grafo ONNX que incluye elección de palabra y composición con caché KV.

El entrenamiento parte de la versión 1114 y se rehace con más datos: filas de contexto largo (hasta 256 tokens de texto) para siguiente palabra, mitad de texto y caracteres sueltos en los seis idiomas, además de las filas de elección de palabra y composición de la 1103 con nuevas filas de contexto largo. El vocabulario de 100.000 filas se eligió por frecuencia sobre el texto de entrenamiento de los seis idiomas más todas las palabras de diccionario y tokens especiales. No se documentan en la información disponible detalles sobre RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Elección de palabra: una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie y Quick), japonés, coreano y vietnamita.
- Composición: escritura de entrada larga como frase, un carácter por sílaba tecleada (`char_logits`), en chino simplificado, chino tradicional y japonés.
- Predicción de siguiente palabra en los seis idiomas tras confirmar una palabra, completando una palabra cuyos primeros caracteres o piezas ya se han tecleado.
- Predicción en mitad del texto: con el cursor dentro del texto, lee también lo que hay después del cursor (por ejemplo, `你的作业｜了吗`).
- Predicción de caracteres sueltos cuando se solicita (por ejemplo, `就`, `要`, `的` en chino, chino tradicional y japonés), al estilo de los teclados móviles.
- Clasificación de texto (pipeline `text-classification`) y puntuación de candidatos.
- Multilingüe en siete variedades lingüísticas, con etiquetas de idioma y máscaras por idioma en `next_rows.json`.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Teclados móviles y de escritorio: el modelo puntúa candidatos de palabra y predice la siguiente palabra con 128 tokens de contexto, lo que permite integrarlo en un IME local sin depender de la nube.
- Entrada pinyin, Zhuyin, Jyutping, Cangjie y Quick: la elección de palabra por candidato cubre las principales transliteraciones del chino, útil para teclados de Taiwán, Hong Kong y China continental.
- Composición de frases largas en chino y japonés: convierte una secuencia de sílabas tecleadas en una frase completa mediante `char_logits`, adecuado para entradas de texto largas en móvil.
- Predicción en mitad de la edición: al colocar el cursor en medio de un texto, el modelo lee lo que hay después y sugiere la palabra o el carácter que falta, útil en correctores y editores.
- Autocompletado en vietnamita: con menos del 0,3% de tokens desconocidos, es viable para teclados vietnamitas que necesitan manejar palabras con mayúsculas y diacríticos (`Việt`, `Hà`, `Nguyễn`).
- Aplicaciones de accesibilidad: la predicción de siguiente palabra y de caracteres sueltos reduce las pulsaciones necesarias en sistemas de entrada asistida.
- Integración en pipelines de clasificación: al exponerse como `text-classification` en ONNX, puede usarse para puntuar o clasificar texto corto multilingüe en servicios locales.

## Benchmarks y rendimiento

Los datos disponibles son comparativas del autor frente a la versión 1114 (PyTorch, tabla tal cual, PQ16). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Tarea | 1130 | 1114 |
|---|---|---|
| Elección de palabra neutra v2 | 93,78% | 93,46% |
| Elección de palabra neutra v3 | 93,67% | 93,58% |
| Elección de palabra neutra v4 | 91,70% | 90,78% |
| Elección de palabra neutra v5 | 73,43% | 72,32% |
| Chino simplificado, entrada larga | 84,5% | 83,0% |
| Siguiente palabra, chino simplificado (palabra del texto primero) | 14,3% | 12,5% |
| Siguiente palabra, japonés | 14,0% | 10,9% |
| Siguiente palabra, vietnamita | 19,3% | 14,1% |
| Mitad de texto, chino simplificado | 20,2% | 3,5% |
| Caracteres sueltos, chino simplificado | 30,4% | 2,8% |
| Elección de palabra, inglés (tres conjuntos) | 89,3% / 87,1% / 85,8% | 89,9% / 87,3% / 86,1% |
| Zhuyin (bopomofo_tw) | 91,5% | 92,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el grafo ONNX int8 ocupa 115 MB y el slim 91 MB, más el estado de ejecución, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPUs de gama baja. Una RTX 4090 o A100 no aportan ventaja significativa por el tamaño del modelo.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, integradas) e incluso en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (grafos `onnx/int8` y `onnx/slim`), referencia en Rust con candle 0.11, y carga desde safetensors con cuantización Q8_0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el autor indica que el coste por fila es el de la versión 1114 más las consultas a la tabla y dos proyecciones pequeñas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Zhiyi ml-flash-0.2B (1130) | ~105 M (73 M efectivos + tabla) | 128 tokens | IME multilingüe, elección de palabra, siguiente palabra | Apache 2.0 |
| Zhiyi ml-flash-next-preview-1114 | ~94 MB en ONNX | 128 tokens | IME multilingüe (versión anterior) | Apache 2.0 |
| jhu-clsp/mmBERT-small | Modelo base, ~100 M aprox. | No disponible | Codificación multilingüe general | No disponible en la información |

No se dispone de comparativas con otros modelos de IME en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de solo 128 tokens, insuficiente para documentos largos o conversaciones extensas.
- El modelo es de clasificación y predicción, no un generador de texto libre; no debe usarse para generación abierta, razonamiento o código.
- La precisión en elección de palabra inglesa bajó entre 0,1 y 0,6 puntos respecto a la 1114, y el Zhuyin también retrocedió ligeramente.
- Con caracteres sueltos permitidos, las posiciones chinas cuyo siguiente elemento es una palabra de dos o más caracteres bajan al 12,2% (frente al 14,2%): los caracteres sueltos compiten por el primer puesto.
- El autor indica que es una versión preliminar y que Zhiyi IME todavía no la utiliza; puede haber cambios de API o de comportamiento.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de robustez fuera de los conjuntos de prueba del autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las dependencias del modelo base mmBERT-small y del tokenizador Gemma.
- El rendimiento se midió con cuantización Q8_0 y tabla PQ16; otras configuraciones pueden degradar la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-0.2B
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la versión 1114: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
