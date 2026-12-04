# zhiyi-ime/zhiyi-ml-pumpkin-0.2B

## Resumen

Zhiyi ml-pumpkin-0.2B (también referido en la model card como ml-pumpkin-1202) es un modelo encoder-only de tipo ModernBERT desarrollado por zhiyi-ime para su motor de entrada (IME) Zhiyi. No es un modelo generativo de propósito general: es un clasificador y puntuador especializado en tres tareas de escritura —elección de palabra candidata, composición de frases a partir de sílabas tecleadas y predicción de la siguiente palabra— sobre seis idiomas asiáticos y el inglés.

El modelo parte de `jhu-clsp/mmBERT-small` y lo reconfigura: 16 capas de ModernBERT con anchura 384, un vocabulario reducido a 100.000 filas (de las 256.000 del tokenizador Gemma original), una ventana de contexto de 256 tokens para elección de palabra y hasta 282 para composición, y una tabla de memoria de n-gramas hasheada compartida entre encoder y decoder. Todo el grafo (encoder, tabla y decoder de siguiente palabra) se exporta como un único ONNX de 131 MB en cuantización w8.

Su relevancia es práctica: sustituye a ML-pumpkin-1103 con 16 capas en lugar de 12, contexto duplicado (256 frente a 128 tokens) y un decoder de siguiente palabra de 4 capas nuevo. Frente a su hermano pequeño Flash 1130, mejora en todos los conjuntos de elección neutra y predicción, a costa de aproximadamente 1,8 veces el tiempo por pulsación. Está pensado para ejecutarse en local dentro de un IME, no como servicio en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder-only (16 capas, anchura 384) + tabla de n-gramas hasheada + decoder de siguiente palabra de 4 capas |
| Parametros totales | 120.315.196 (213 MB en safetensors, matrices F16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (elección de palabra); 282 tokens (composición, con prefijo) |
| Tipos de cuantizacion | Q8_0 (w8, 131 MB); 4 bits para tabla y embeddings de unidad (slim, 106 MB); tabla de n-gramas en PQ16 |
| Idiomas soportados | chino (simplificado y tradicional: pinyin, zhuyin, jyutping, cangjie, quick), inglés, japonés, coreano, vietnamita, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8 y slim), referencia en Rust (candle 0.11) |
| Modelo base | jhu-clsp/mmBERT-small |
| Vocabulario | 100.000 filas (remap desde el tokenizador Gemma de 256.000) |
| Tabla de n-gramas | 2.000.003 filas × 64, product quantization, 32 MB |
| Pipeline | text-classification |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 16 capas y anchura 384, construido a partir de un modelo de 22 capas de la misma familia del que se seleccionan las capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21, y se reentrena para elección de palabra y composición con contextos de hasta 256 tokens. Comparte tokenizador, vocabulario, entradas, tabla, decoder y grafo con Flash 1130, pero con el doble de profundidad de encoder y el doble de contexto. La configuración incluye `encoder.layer_types`, `prefix_mask`, `shared_head`, `next_word_decoder` y ajustes de secuencia (`choice_context_tokens` 256, `composition_context_tokens` 282).

La innovación principal es la tabla de memoria de n-gramas hasheada compartida: el encoder suma a su entrada las filas de bigramas y trigramas de cada token y las filas de cada sílaba tecleada, y el decoder de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional, todo desde la misma tabla de 2.000.003 filas × 64 almacenada como códigos PQ16 más codebooks. El decoder de 4 capas se entrena con las filas de siguiente palabra, mid-text y carácter único que usó Flash 1130. No se detallan en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Elección de palabra: asigna una puntuación a cada candidato en chino simplificado, inglés, chino tradicional (pinyin, zhuyin, jyutping, cangjie, quick), japonés, coreano y vietnamita.
- Composición: convierte entrada larga escrita como frase, un carácter por sílaba tecleada (`char_logits`), en chino simplificado, tradicional y japonés.
- Predicción de siguiente palabra en los seis idiomas tras confirmar una palabra, completando palabras cuyos primeros caracteres o piezas están tecleados.
- Predicción mid-text: con el cursor dentro del texto, lee también lo que hay después del cursor (ejemplo de la model card: `你的作业｜了吗`).
- Predicción de caracteres únicos cuando se solicita (por ejemplo `就`, `要`, `的` en chino, tradicional y japonés).
- Soporte de múltiples métodos de entrada por fonética y por forma (pinyin, zhuyin, jyutping, cangjie, quick).
- No es un modelo generativo conversacional: no soporta tool calling, function calling ni razonamiento multi-paso de agentes.
- Capacidad multilingüe limitada a las seis lenguas del IME más inglés.

## Casos de uso

- Motor de entrada local en escritorio: el modelo puntúa candidatos de pinyin, zhuyin, jyutping o cangjie en tiempo de pulsación, con un ONNX de 131 MB que cabe en el disco de un portátil y se ejecuta en CPU.
- Autocompletado de palabras en aplicaciones de chat: tras confirmar una palabra, el decoder de 4 capas propone la siguiente en el idioma que se está escribiendo, útil para reducir pulsaciones en conversaciones multi-turno.
- Predicción mid-text en editores de texto: al colocar el cursor en medio de una frase, el modelo lee el contexto posterior y sugiere la palabra que encaja, adecuado para corrección y edición sobre texto ya escrito.
- Teclados móviles con sugerencia de caracteres únicos: la capacidad de proponer caracteres sueltos (`就`, `要`, `的`) replica lo que ofrecen los teclados de teléfono tras una palabra.
- Soporte de chino tradicional y cantonés en herramientas de productividad: cubre pinyin tradicional, quick 3 y jyutping con precisión medida (87,8 % y 90,7 % respectivamente), para usuarios de Hong Kong y Taiwán.
- Entrada de vietnamita con palabras capitalizadas: el vocabulario de 100.000 filas corrige la carencia de 1103, que perdía palabras como `Việt`, `Hà` o `Nguyễn`, lo que lo hace apto para teclados vietnamitas.
- Integración en pipelines de edición asistida: al ser un clasificador con salidas deterministas y vectores de prueba incluidos (`test_vectors.safetensors`), se puede validar una implementación propia contra las salidas de referencia de PyTorch.

## Benchmarks y rendimiento

Resultados de precisión reportados en la model card (modelo exportado, tabla PQ16, vocabulario de 100.000 filas):

| Conjunto | pumpkin 1202 | 1103 | Flash 1130 |
|---|---|---|---|
| Elección neutra v2 | 94,90 % | 93,53 % | inferior |
| Elección neutra v3 | 94,22 % | 93,84 % | inferior |
| Elección neutra v4 | 92,03 % | 90,89 % | inferior |
| Elección neutra v5 | 76,48 % | 72,47 % | +3,0 puntos por debajo |
| Chino simplificado (palabras) | 89,1 % | 88,5 % | hasta 1,7 puntos menos |
| Entrada larga | 85,6 % | 85,1 % | no disponible |
| Pinyin tradicional | 87,8 % | 86,4 % | no disponible |
| Quick 3 | 81,9 % | 79,5 % | no disponible |
| Predicción japonés | 86,4 % | 85,5 % | no disponible |
| Vietnamita primeras letras | 75,6 % | 73,4 % | no disponible |
| Composición (4 conjuntos) | +0,7 a +2,9 puntos | referencia | +1,9 a +4,3 puntos por debajo |
| Siguiente palabra chino simplificado | 14,9 % | no disponible | 14,3 % |
| Siguiente palabra japonés | 15,2 % | no disponible | 14,0 % |
| Completado inglés | 85,6 % | 87,1 % | 29,5 % (frente a 31,8 %) |
| Texto web chino simplificado largo | 90,7 % | 91,0 % | no disponible |
| Jyutping | 90,7 % | 91,0 % | no disponible |
| Frase completa japonesa | 93,0 % | 93,3 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son métricas internas del IME.

## Requisitos de hardware

- VRAM estimada: el ONNX w8 ocupa 131 MB y el slim 106 MB (32 MB de cada uno son la tabla); la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) es sobrada, y el modelo está diseñado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en CPU de portátil; el factor limitante es la latencia por pulsación, no la memoria.
- Opciones de despliegue: ONNX Runtime (archivo `onnx/int8/laya.one.next.w8.onnx` o `onnx/slim/`), referencia en Rust con candle 0.11 (`candle_ref/`), y carga de safetensors cuantizando a Q8_0 al cargar.
- Latencia y throughput: la model card indica aproximadamente 1,8 veces el tiempo por pulsación de Flash 1130; no se publican valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zhiyi ml-pumpkin-0.2B (1202) | 120,3 M | 256 / 282 tokens | Apache 2.0 | 16 capas, decoder de siguiente palabra, ONNX 131 MB |
| zhiyi ML-pumpkin-1103 | no disponible | 128 tokens | Apache 2.0 | 12 capas, sin decoder de siguiente palabra, ONNX int8 83 MB |
| zhiyi ml-flash-0.2B (1130) | no disponible | no disponible | Apache 2.0 | 8 capas, mismo grafo, ONNX 115 MB, más rápido pero menos preciso |
| jhu-clsp/mmBERT-small | no disponible | no disponible | no disponible | Modelo base multilingüe del que deriva |

No se dispone de comparación con IMEs comerciales ni con otros modelos de puntuación de candidatos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; su salida son puntuaciones y logits sobre candidatos.
- El contexto está acotado a 256 tokens (elección) y 282 (composición), insuficiente para documentos largos.
- Rendimiento inferior a 1103 en varios conjuntos: completado de palabras en inglés (85,6 % frente a 87,1 %), texto web chino simplificado largo (90,7 % frente a 91,0 %), jyutping (90,7 % frente a 91,0 %) y frase completa japonesa (93,0 % frente a 93,3 %).
- El conjunto de elección neutra v5 cae al 76,48 %, muy por debajo de los demás; conviene evaluar el caso de uso concreto antes de desplegar.
- La model card indica que Zhiyi IME no usa este modelo todavía ("A preview: Zhiyi IME does not use it"), por lo que es una versión de previsualización.
- El vocabulario reducido a 100.000 filas puede perder cobertura respecto al tokenizador Gemma completo de 256.000; la model card solo documenta la corrección de palabras vietnamitas capitalizadas.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un clasificador, el riesgo se traslada a sugerencias incorrectas de candidatos.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución.
- El repositorio tiene 74 descargas y 0 likes en el momento de la consulta, lo que indica poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-0.2B
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de ML-pumpkin-1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Modelo hermano Flash: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-0.2B
- Motor Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
