# zhiyi-ime/zhiyi-ml-flash

## Resumen

Zhiyi Flash-E73M (identificador interno ml-flash-next-1130) es un modelo especializado en métodos de entrada (IME, input method editor) multilingüe desarrollado por el proyecto Zhiyi IME. No es un modelo generativo de propósito general, sino un clasificador y predictor de texto diseñado para resolver tres tareas concretas dentro de un teclado virtual: selección de candidatos (word choice), composición de texto a partir de sílabas tecleadas y predicción de la siguiente palabra o carácter. Está construido sobre el encoder jhu-clsp/mmBERT-small y se distribuye principalmente en formato ONNX para su integración en aplicaciones de escritura.

La arquitectura combina ocho capas ModernBERT de anchura 384 (con el tokenizador de mmBERT reducido a 100.000 tokens) con una tabla de memoria de n-gramas compartida y un decodificador de cuatro capas para la predicción de siguientes palabras. El autor describe el modelo como de "73 M parámetros efectivos" (los que se ejecutan en cómputo) más una tabla de 128 M valores que solo se consulta, sumando unos 201 M en total; el recuento real de pesos en safetensors es de 104.973.628 parámetros. La ventana de contexto es de 128 tokens.

Es relevante para desarrolladores que construyen teclados o sistemas de entrada multilingües (chino simplificado y tradicional, inglés, japonés, coreano, vietnamita y cantonés) porque ofrece una única red ONNX que cubre selección de candidatos, composición y predicción, con licencia Apache 2.0 y tamaños de fichero de 91-115 MB aptos para despliegue en dispositivo. Esta versión sustituye a ml-flash-next-preview-1114 y añade soporte de predicción en mitad del texto y de caracteres sueltos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 384) + tabla de memoria de n-gramas con hash (product quantization) + decodificador de siguiente palabra de 4 capas, todo en un grafo ONNX |
| Parametros totales | 104.973.628 (pesos en safetensors); el autor declara ~201 M contando la tabla de n-gramas (73 M efectivos + 128 M de tabla consultada) |
| Parametros activos | No es MoE; "efectivos" ~73 M segun el autor |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Q8_0 (int8, fichero w8 de 115 MB); 4 bits en tabla y embeddings de unidades (fichero slim de 91 MB); tabla de n-gramas en PQ16 |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8 y slim), referencia en Rust (candle) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT-small modificado. Sobre el tokenizador de mmBERT (vocabulario Gemma de 256.000 tokens) se conservan 100.000 filas elegidas por frecuencia sobre el texto de entrenamiento de los seis idiomas, más palabras de diccionario y tokens especiales. La innovación principal es una tabla de memoria de n-gramas compartida de 2.000.003 filas por 64 dimensiones (32 MB, almacenada como product quantization PQ16): el encoder suma a su entrada las filas de bigramas y trigramas de cada token y las de cada sílaba tecleada, y el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional. Todo ello se empaqueta en un único grafo ONNX con caché KV.

El entrenamiento parte de la versión 1114 y añade datos de contexto largo (hasta 256 tokens de texto) para predicción de siguiente palabra, predicción en mitad del texto y caracteres sueltos en los seis idiomas, además de las filas de word choice y composición de la versión 1103 con nuevos ejemplos de contexto largo. La model card no detalla el número total de tokens de entrenamiento ni si se emplearon RLHF o DPO; el modelo es un clasificador y predictor, no un generador autoregresivo de texto libre. El autor reporta mejoras en la tasa de tokens desconocidos en vietnamita (de 3,3 % a menos de 0,3 %) gracias al nuevo vocabulario.

## Capacidades

- Selección de candidatos (word choice): asigna una puntuación a cada candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición: convierte una entrada larga escrita como frase, un carácter por sílaba tecleada, en texto (`char_logits`), en chino simplificado, tradicional y japonés.
- Predicción de siguiente palabra en los seis idiomas tras confirmar una palabra, incluyendo completado de palabras cuyo inicio ya se ha tecleado.
- Predicción en mitad del texto: lee también el texto posterior al cursor (por ejemplo, "你的作业｜了吗").
- Predicción de caracteres sueltos cuando se solicita (por ejemplo, 就, 要, 的 en chino y japonés).
- Clasificación de texto (pipeline `text-classification` en Hugging Face).
- Salida en formato ONNX con caché KV, más una implementación de referencia en Rust (candle 0.11) para verificar implementaciones.
- No dispone de tool calling, capacidades de agente, visión ni audio: es un modelo especializado en IME.

## Casos de uso

- Teclados virtuales en móvil: integración del grafo ONNX de 91-115 MB directamente en la app para selección de candidatos y predicción sin conexión, con latencia apta para escritura interactiva.
- Entrada de chino mediante pinyin, Zhuyin, Jyutping, Cangjie o Quick: puntuación de candidatos por sílaba tecleada en simplificado y tradicional.
- Entrada de japonés, coreano y vietnamita: selección de candidatos y predicción de siguiente palabra en el idioma activo, con cobertura de vocabulario mejorada en vietnamita (menos de 0,3 % de tokens desconocidos).
- Autocompletado en mitad de frase: cuando el usuario edita dentro de un texto ya escrito, el modelo lee el contexto posterior al cursor y propone la palabra o el carácter que encaja.
- Composición de frases largas: conversión de una secuencia larga de sílabas en una frase completa de chino o japonés mediante `char_logits`.
- Escritura asistida en cantonés (yue): selección de candidatos y predicción en un idioma con pocos recursos dentro de los teclados comerciales.
- Verificación de implementaciones propias: uso de `test_vectors.safetensors` (16 entradas de word choice/composición y 18 de siguiente palabra) y de la referencia en Rust para validar portes a otras plataformas.

## Benchmarks y rendimiento

Los datos publicados en la model card son comparaciones contra la versión anterior (1114), no frente a otros modelos:

| Tarea | Version 1130 | Version 1114 |
|---|---|---|
| Word choice neutral v2 / v3 / v4 / v5 | 93,78 / 93,67 / 91,70 / 73,43 % | 93,46 / 93,58 / 90,78 / 72,32 % |
| Chino simplificado, entrada larga | 84,5 % | 83,0 % |
| Ingles word choice (3 conjuntos) | 89,3 / 87,1 / 85,8 % | 89,9 / 87,3 / 86,1 % |
| Zhuyin (bopomofo_tw) | 91,5 % | 92,0 % |
| Siguiente palabra, chino simplificado (la palabra del texto primero) | 14,3 % | 12,5 % |
| Siguiente palabra, japones | 14,0 % | 10,9 % |
| Siguiente palabra, vietnamita | 19,3 % | 14,1 % |
| Mitad del texto, chino simplificado | 20,2 % | 3,5 % |
| Caracteres sueltos, chino simplificado | 30,4 % | 2,8 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no es de propósito general.

## Requisitos de hardware

- Inferencia en CPU es viable: el grafo ONNX int8 ocupa 115 MB y el slim 91 MB, con 32 MB correspondientes a la tabla de n-gramas.
- VRAM/RAM estimada: unos 115 MB para el fichero w8 y 91 MB para el slim, más el overhead del runtime ONNX; cabe holgadamente en cualquier dispositivo móvil o equipo de escritorio.
- GPU: no requiere GPU; puede ejecutarse en CPU. No se especifican GPU recomendadas porque el modelo está pensado para despliegue en dispositivo.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) e incluso en hardware embebido, aunque su uso típico es CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo), candle 0.11 mediante la referencia en Rust, o el propio runtime de Zhiyi IME. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor menciona que el coste por fila es el de 1114 más las consultas a la tabla y dos proyecciones pequeñas, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M | 104,97 M en safetensors (~201 M con tabla) | 128 tokens | IME multilingüe (word choice, composición, siguiente palabra) | Apache 2.0 | Hugging Face, ONNX |
| ml-flash-next-preview-1114 | No disponible | 128 tokens | IME multilingüe | Apache 2.0 | Historial del repo y release en GitHub |
| jhu-clsp/mmBERT-small (modelo base) | No disponible | No disponible | Encoder multilingüe general | No disponible | Hugging Face |

No se dispone de datos de otros modelos de IME comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo de propósito general: no responde preguntas ni mantiene conversaciones; solo puntúa candidatos, compone y predice.
- Ventana de contexto de 128 tokens, insuficiente para documentos largos.
- El autor reporta retrocesos de 0,1-0,6 puntos en los tres conjuntos de word choice en inglés, Zhuyin, Quick 3, el conjunto de frases completas en japonés y coreano respecto a 1114.
- Con caracteres sueltos permitidos, las posiciones chinas cuyo siguiente elemento es una palabra de dos o más caracteres bajan al 12,2 % (frente al 14,2 %).
- El modelo es una versión preview: Zhiyi IME no lo utiliza todavía en producción.
- Riesgo de alucinación en el sentido de predicciones incorrectas de siguiente palabra; las tasas de acierto absolutas son modestas (14-30 % en varias tareas).
- Sesgos: no documentados en la informacion proporcionada; el vocabulario se eligió por frecuencia sobre el corpus de entrenamiento, lo que puede infrarepresentar términos poco frecuentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base mmBERT-small.
- El rendimiento depende de una implementación correcta de la tabla de n-gramas y del `vocab_remap`; se recomienda validar con `test_vectors.safetensors` y la referencia en Rust.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la versión anterior 1114: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
