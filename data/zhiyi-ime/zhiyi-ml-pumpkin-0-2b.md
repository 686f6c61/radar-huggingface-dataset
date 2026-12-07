# zhiyi-ime/zhiyi-ml-pumpkin-0.2B

## Resumen

Zhiyi pumpkin (ml-pumpkin-1202) es un modelo especializado en motores de entrada (IME, *input method editor*) desarrollado por zhiyi-ime. No es un modelo generativo de propósito general: es un clasificador y puntuador de candidatos diseñado para resolver tres tareas concretas dentro de un teclado predictivo multilingüe: elección de palabra (word choice), composición de texto a partir de sílabas tecleadas y predicción de siguientes palabras (next words). Está pensado para integrarse en el motor Zhiyi IME y en cualquier implementación que necesite puntuar candidatos de entrada en chino simplificado y tradicional, inglés, japonés, coreano, vietnamita y cantonés.

Técnicamente es un encoder ModernBERT de 16 capas y anchura 384, derivado de jhu-clsp/mmBERT-small, con 120.315.196 parámetros reales en safetensors (el autor lo denomina "E88M" por unos 88 M de parámetros efectivos más una tabla de memoria n-grama de 128 M valores consultada por búsqueda). Lee hasta 256 tokens de contexto, incorpora una tabla n-grama compartida con hash (2.000.003 filas × 64, almacenada como product quantization, 32 MB) y un decodificador de siguientes palabras de 4 capas, todo empaquetado en un único archivo ONNX. Sustituye a ML-pumpkin-1103 en el mismo repositorio, doblando profundidad (16 frente a 12 capas) y contexto (256 frente a 128 tokens).

Su relevancia es práctica: mejora los conjuntos neutros de elección de palabra (94,90 / 94,22 / 92,03 / 76,48% en v2/v3/v4/v5 frente a 93,53 / 93,84 / 90,89 / 72,47% de 1103) y añade predicción de siguientes palabras en las seis lenguas, con soporte de contexto a mitad de texto (el cursor dentro de la frase). El coste es tamaño y latencia: el archivo w8 ocupa 131 MB y es unas 1,8 veces más lento por pulsación que su hermano menor Flash.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + tabla n-grama con hash + decodificador de siguientes palabras de 4 capas, en un único grafo ONNX |
| Parámetros totales | 120.315.196 (safetensors); el autor lo describe como ~88 M efectivos + tabla n-grama de 128 M valores (~216 M en total) |
| Parámetros activos | No aplica (no es MoE); la tabla n-grama se consulta por filas, con cómputo despreciable |
| Longitud de contexto | 256 tokens (elección de palabra); 282 tokens (composición, con prefijo) |
| Tipos de cuantización | Q8_0 (pesos cargados en Q8_0); tabla n-grama en PQ16 (product quantization de 16); archivos w8 y slim |
| Idiomas soportados | Chino simplificado, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), inglés, japonés, coreano, vietnamita, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small y conserva su tokenizador (vocabulario Gemma de 256.000 tokens, sin cambios), aunque remapea los identificadores a un vocabulario unificado de 100.000 filas mediante `vocab_remap`. El encoder tiene 16 capas de anchura 384, tomadas de un modelo de 22 capas de la misma familia (capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21) y reentrenadas para elección de palabra y composición con contextos de hasta 256 tokens. La tabla n-grama compartida (2.000.003 filas × 64, en PQ16, 32 MB) se consulta de dos formas: el encoder suma las filas de bigramas/trigramas de cada token y de cada sílaba tecleada a su entrada, y el decodificador de siguientes palabras lee cuatro filas alrededor del cursor como memoria adicional.

El decodificador de 4 capas se entrena junto con el resto del modelo sobre las filas de next-word, mid-text y caracteres individuales que ya usaba Flash 1130. El vocabulario se redujo de 126.963 a 100.000 filas para corregir la falta de palabras vietnamitas con mayúscula (`Việt`, `Hà`, `Nguyễn`). El paquete incluye `config.json` con la estructura (incluido `encoder.layer_types`, `prefix_mask`, `shared_head`, `next_word_decoder`), `next_rows.json` con las máscaras por lengua, `unified_vocab.json` con 3.805 unidades, 28 letras y 9.067 caracteres, y `test_vectors.safetensors` con 16 entradas de elección/composición y 18 de siguientes palabras con las salidas de referencia del modelo PyTorch.

## Capacidades

- Elección de palabra (word choice): una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición: escritura de entrada larga como frase, un carácter por sílaba tecleada (`char_logits`), en chino simplificado, tradicional y japonés.
- Predicción de siguientes palabras en las seis lenguas: completar una palabra cuyos primeros caracteres o piezas ya se han tecleado.
- Predicción a mitad de texto: con el cursor dentro de la frase lee también el texto posterior al cursor (por ejemplo, `你的作业｜了吗`).
- Predicción de caracteres individuales cuando se solicita (`就`, `要`, `的` en chino, tradicional y japonés).
- Soporte multilingüe con etiquetas de lengua (`lang_tags`) y máscaras por lengua (`allow_*`, `first_*`, `cont_*`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de clasificación/puntuación, no generativo.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Teclados predictivos en móvil y escritorio: el modelo puntúa candidatos de entrada en tiempo real para pinyin, Zhuyin, Jyutping, Cangjie y Quick, con 256 tokens de contexto para desambiguar frases largas.
- Composición de frases en chino y japonés: convierte una secuencia de sílabas tecleadas en una frase completa mediante `char_logits`, útil en IME de escritorio donde el usuario escribe frases enteras de una vez.
- Predicción de siguientes palabras en aplicaciones de mensajería: tras confirmar una palabra, el decodificador de 4 capas propone la siguiente en la lengua activa, incluyendo contexto a mitad de texto cuando el usuario corrige en medio de la frase.
- Autocompletado en editores de texto multilingües: completa palabras a partir de sus primeras letras o piezas en inglés, vietnamita, coreano y cantonés, con máscaras por lengua para evitar mezclas.
- Corrección y normalización de texto introducido por IME: la puntuación por candidato permite reordenar y filtrar salidas antes de commitearlas, reduciendo errores en nombres propios y palabras con mayúscula (caso vietnamita corregido con el nuevo vocabulario).
- Integración en pipelines de teclado con restricciones de latencia: al ser un único archivo ONNX int8 de 131 MB (106 MB en la versión slim, 32 MB de tabla), puede desplegarse en dispositivos con recursos limitados sin GPU dedicada.
- Investigación en IME y modelado de lenguaje para entrada: los `test_vectors.safetensors` y la referencia en Rust (candle 0.11) permiten validar implementaciones propias contra las salidas del modelo PyTorch.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparación con ML-pumpkin-1103 y con Flash 1130):

| Conjunto | pumpkin 1202 | 1103 | Flash 1130 |
|---|---|---|---|
| Elección neutra v2 | 94,90% | 93,53% | inferior |
| Elección neutra v3 | 94,22% | 93,84% | inferior |
| Elección neutra v4 | 92,03% | 90,89% | inferior |
| Elección neutra v5 | 76,48% | 72,47% | +3,0 puntos |
| Chino simplificado (palabras) | 89,1% | 88,5% | — |
| Entrada larga | 85,6% | 85,1% | — |
| Pinyin tradicional | 87,8% | 86,4% | — |
| Quick 3 | 81,9% | 79,5% | — |
| Predicción japonés | 86,4% | 85,5% | — |
| Vietnamita primeras letras | 75,6% | 73,4% | — |
| Completado inglés | 85,6% | 87,1% | 29,5% (frente a 31,8% de Flash) |
| Texto web chino simplificado largo | 90,7% | 91,0% | — |
| Jyutping | 90,7% | 91,0% | — |
| Frase completa japonesa | 93,0% | 93,3% | — |
| Next-word chino simplificado | 14,9% | — | 14,3% |
| Next-word japonés | 15,2% | — | 14,0% |

La composición mejora entre 0,7 y 2,9 puntos en los cuatro conjuntos frente a 1103, y entre 1,9 y 4,3 puntos frente a Flash. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo w8 ocupa 131 MB y el slim 106 MB (32 MB de tabla en ambos); la inferencia en int8 puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer (RTX 3060 en adelante) o incluso iGPU es suficiente.
- Cabe en GPU consumer: sí, con holgura; el modelo está pensado para ejecución en dispositivo.
- Opciones de despliegue: ONNX Runtime (formato principal), referencia en Rust con candle 0.11; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el autor indica que es aproximadamente 1,8 veces más lento por pulsación que Flash 1130; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi pumpkin 1202 | 120,3 M (88 M efectivos + tabla 128 M) | 256 tokens (282 composición) | Elección, composición, next-word | Apache 2.0 | Hugging Face, ONNX |
| Zhiyi ML-pumpkin-1103 | no disponible | 128 tokens | Elección y composición | Apache 2.0 | Historial del repo y release en GitHub |
| Zhiyi ML-flash-E73M (1130) | ~73 M efectivos | no disponible | Elección, composición, next-word | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Modelo base multilingüe | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no razona y no soporta tool calling ni agentes; su uso está acotado a puntuación y predicción de candidatos de IME.
- El autor reporta retrocesos frente a 1103 en completado inglés (85,6% frente a 87,1%), texto web chino simplificado largo (90,7% frente a 91,0%), Jyutping (90,7% frente a 91,0%) y frase completa japonesa (93,0% frente a 93,3%).
- El rendimiento en next-word es bajo en términos absolutos (14,9% en chino simplificado, 15,2% en japonés): es una función de sugerencia, no de generación fiable.
- Mayor coste que su predecesor y que Flash: 131 MB w8 frente a 83 MB de 1103 y 115 MB de Flash, y ~1,8 veces más lento por pulsación.
- El vocabulario se redujo a 100.000 filas; aunque corrige el caso vietnamita, puede afectar a coberturas previas no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos específicos ni evaluación de robustez frente a entradas adversarias.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de sugerencias incorrectas en next-word y composición, especialmente en contextos ambiguos o lenguas con menos datos.
- Es un preview: el autor indica que Zhiyi IME no lo utiliza todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-0.2B
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de ML-pumpkin-1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Motor Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo hermano Flash: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
