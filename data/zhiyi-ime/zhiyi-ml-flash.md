# zhiyi-ime/zhiyi-ml-flash

## Resumen

Zhiyi Flash-E73M (ml-flash-1213) es un modelo de método de entrada (IME, input method editor) multilingüe desarrollado por Zhiyi IME para su propio motor de teclado predictivo. Resuelve tres tareas dentro de un único archivo ONNX: elección de palabra (word choice) a partir de candidatos tipados en pinyin, Zhuyin, Jyutping, Cangjie o Quick; composición de frases largas token a token; y predicción de siguientes palabras, completado de palabras y signos de puntuación. Está orientado a chino simplificado, chino tradicional, japonés, coreano, vietnamita y cantonés (yue).

La arquitectura parte de jhu-clsp/mmBERT-small: 8 capas de encoder de anchura 384 con el tokenizador de mmBERT (100.000 tokens conservados de los 256.000 originales), una tabla de memoria de n-gramas compartida y con hash (2.000.003 filas × 64, almacenada en cuantización de producto, 32 MB) y un decoder de 6 capas (4 con self-attention y 2 ligeras con cross-attention y bloque feed-forward). El nombre "E73M" indica unos 73 M de parámetros efectivos en cómputo, más 128 M de valores en la tabla de n-gramas que solo se consultan; en total unos 201 M.

Es relevante porque demuestra que un modelo de IME de ~116 MB (w8) puede resolver composición de frases completas mediante un decoder pequeño con re-ranking tipo language model, superando a la versión anterior (ml-flash-next-1130) en composición de chino tradicional, Zhuyin, Jyutping y kana japonés, con un coste de cómputo de 11,2 G multiply-adds por fila en composición (frente a 3,5 G de 1130).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder mmBERT-small (8 capas, anchura 384) + tabla de n-gramas con hash (2.000.003 × 64, PQ16) + decoder de 6 capas (4 con self-attention, 2 ligeras con cross-attention + FFN) |
| Parámetros totales | ~201 M (73 M efectivos en cómputo + 128 M de valores en tabla de n-gramas); metadatos del Hub: 105.132.145 |
| Parámetros activos | ~73 M efectivos (el resto es memoria de n-gramas consultada por filas) |
| Longitud de contexto | No disponible como cifra explícita; el modelo lee texto tras el cursor y contexto de composición (config.json expone `context_tokens` y ajustes de secuencia) |
| Tipos de cuantización | Q8_0 al cargar (desde pesos F16); tabla de n-gramas en PQ16; variantes de archivo w8 (116 MB) y slim (92 MB) |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 182 MB) y ONNX (un único archivo) |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer (8 capas, anchura 384) heredado de jhu-clsp/mmBERT-small con un tokenizador mmBERT de vocabulario Gemma (256.000 tokens, reducido a 100.000 filas mediante `vocab_remap`). Sobre el encoder se añade una tabla de memoria de n-gramas compartida y con hash (2.000.003 filas × 64 valores, almacenada como códigos PQ16 más codebooks, 32 MB) que se consulta por posición sin apenas cómputo. El decoder tiene 6 capas: 4 con self-attention y 2 "ligeras" con cross-attention y bloque feed-forward únicamente, porque el autor comprobó que la self-attention en esas capas no aportaba tras el entrenamiento.

El modelo se entrenó de nuevo desde los pesos de ml-flash-next-1130 sobre los datos de 1130, en dos ejecuciones de entrenamiento. La innovación principal de esta versión es la composición mediante el decoder: el decoder parte de un vector de composición propio, lee las sílabas tipadas a través del encoder y escribe la frase token a token (un carácter por sílaba, o un kana en japonés); genera 8 frases con beam 8 y el mismo decoder, leído como language model con un tercer vector de inicio y su propio sesgo de salida, las re-ordena; las dos puntuaciones se suman. Se eliminó la lectura por slot `char_logits` de 1130. El decoder incluye además un vector de inicio para listas de palabras (`dec_word`, palabras chinas y japonesas de dos o más caracteres).

## Capacidades

- Elección de palabra (word choice): una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición de frases largas token a token mediante decoder con beam 8 y re-ranking tipo language model, en chino simplificado, chino tradicional y japonés.
- Predicción de siguientes palabras en los seis idiomas: completado de palabra, predicción a mitad de texto (leyendo el texto posterior al cursor), caracteres sueltos cuando se solicita.
- Predicción de signos de puntuación como unidad propia (por ejemplo `，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma).
- Clasificación de texto (pipeline_tag: text-classification) para puntuar candidatos.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso tipo agente.
- Capacidades multilingües limitadas a los seis idiomas del IME; no es un modelo de chat ni de generación abierta.

## Casos de uso

- Motor de teclado predictivo en escritorio y móvil: el modelo puntúa candidatos de pinyin, Zhuyin, Jyutping, Cangjie o Quick y predice la siguiente palabra en el idioma activo, con archivos de 92-116 MB aptos para ejecución local.
- Composición de frases largas en chino y japonés: convierte una secuencia de sílabas o kanas en una frase completa mediante el decoder con beam 8, útil cuando el usuario escribe de corrido sin elegir candidato a candidato.
- Autocompletado de texto en editores y campos de formulario: predice la continuación de una palabra o la siguiente palabra leyendo el texto posterior al cursor.
- Asistencia a la puntuación: sugiere la marca de puntuación correcta como siguiente unidad (primera posición en el 50-71 % de los lugares con marca; top 5 en el 83-88 %).
- Aplicaciones de accesibilidad: reduce pulsaciones en usuarios con movilidad reducida al combinar composición de frases y predicción de siguientes palabras.
- Procesamiento de entrada multilingüe en entornos con varios idiomas activos (chino, inglés, japonés, coreano, vietnamita, cantonés) sin cambiar de modelo.
- Integración en pipelines de teclado personalizados que consuman el archivo ONNX directamente, ya que el modelo se distribuye como un único ONNX.

## Benchmarks y rendimiento

Resultados reportados por el autor (comparación con ml-flash-next-1130):

| Tarea / conjunto | Flash 1213 | ml-flash-next-1130 |
|---|---|---|
| Composición, pinyin tradicional (frases completas correctas) | 53,1 % | 45,1 % |
| Composición, Zhuyin | 78,2 % | 73,5 % |
| Composición, Jyutping | 49,5 % | 41,1 % |
| Composición, kana japonés | 76,7 % | 68,1 % |
| Composición neutra (simplificado, web / chat) | 55,5 % / 44,6 % | 44,0 % / 38,6 % |
| Word choice, conjuntos neutros v2-v5 | 94,09 / 94,02 / 91,79 / 74,67 % | 93,78 / 93,67 / 91,70 / 73,43 % |
| Puntuación, primera posición | 50-71 % (simplificado 50,3 %, japonés 69,4 %) | no disponible |
| Puntuación, top 5 | 83-88 % | no disponible |
| Siguiente palabra, japonés (primera) | 14,8 % | 14,0 % |
| Completado, coreano | 29,8 % | 25,2 % |
| Completado de palabra en inglés (primera) | 24,8 % | 31,8 % |
| Completado de palabra en inglés (top 5) | 35,7 % | 38,8 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo w8 ocupa 116 MB (slim 92 MB); la carga en memoria es de unos cientos de MB, apta para cualquier GPU consumer o incluso CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPU integradas y en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) sin limitaciones de VRAM.
- Cabe en GPU consumer: sí, en todas las actuales y en hardware móvil.
- Opciones de despliegue: ONNX Runtime (formato principal, un único archivo ONNX); los pesos safetensors permiten conversión a otros runtimes. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor indica un coste de 11,2 G multiply-adds por fila en composición (4,2 G escribiendo las 8 frases y 7,0 G reordenándolas), frente a 3,5 G en 1130.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M (ml-flash-1213) | ~201 M (~73 M efectivos) | no disponible | IME: word choice, composición, siguiente palabra | Apache-2.0 | Hugging Face, ONNX + safetensors |
| ml-flash-next-1130 | no disponible | no disponible | IME: word choice, composición (lectura por slot), siguiente palabra | no disponible | Historial del mismo repositorio |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Encoder multilingüe de propósito general | no disponible | Hugging Face (modelo base) |

No se han encontrado otros modelos de IME multilingüe comparables en la información disponible.

## Limitaciones y advertencias

- Regresión conocida: el completado de palabra en inglés cae de 31,8 % a 24,8 % en primera posición (y de 38,8 % a 35,7 % en top 5); el autor no ha identificado la causa.
- Es un modelo de IME, no un modelo de chat ni de generación abierta: no debe usarse para diálogo, razonamiento general ni generación de código.
- La composición solo cubre chino simplificado, chino tradicional y japonés; la predicción de siguientes palabras cubre los seis idiomas.
- El motor de Zhiyi IME todavía no ejecuta las capas ligeras del decoder, por lo que esta versión es una preview no integrada en el producto.
- La precisión medida se obtiene cuantizando a Q8_0 al cargar desde pesos F16; otros esquemas de cuantización pueden degradar los resultados.
- La tabla de n-gramas se almacena en PQ16; el autor señala que el cambio a PQ16 afectó ligeramente al completado en inglés.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Riesgo de alucinación en predicciones de siguiente palabra y puntuación: son sugerencias estadísticas, no verificaciones semánticas.
- Sesgos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash
- Repositorio del IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
