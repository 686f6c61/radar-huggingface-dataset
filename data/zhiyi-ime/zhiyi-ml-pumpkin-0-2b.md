# zhiyi-ime/zhiyi-ml-pumpkin-0.2B

## Resumen

Zhiyi pumpkin (ml-pumpkin-1202) es un modelo neuronal disenado especificamente para motores de entrada (IME, input method editor) multilingues. Lo desarrolla el proyecto Zhiyi IME y se distribuye bajo licencia Apache 2.0. Resuelve tres tareas dentro de un teclado predictivo: eleccion de palabra entre candidatos (word choice), composicion de texto a partir de silabas tecleadas y prediccion de palabras siguientes (next words) en el idioma que se esta escribiendo.

El modelo parte de jhu-clsp/mmBERT-small como base y anade una tabla de memoria de n-gramas con hash compartida y un decodificador de 4 capas para prediccion. Segun la model card, el autor distingue entre parametros efectivos (unos 88 M, la red que realmente se ejecuta) y parametros totales (unos 216 M contando la tabla de 128 M valores que solo se consulta). El safetensors real declara 120.315.196 parametros. La longitud de contexto de trabajo es de 256 tokens para eleccion de palabra y 282 para composicion (incluyendo prefijo).

Es relevante porque cubre seis idiomas (chino simplificado y tradicional, ingles, japones, coreano, vietnamita y cantonés) en un unico archivo ONNX de 131 MB en w8, con soporte de pinyin, zhuyin, jyutping, cangjie y Quick, y porque mejora a su predecesor ML-pumpkin-1103 en casi todas las metricas publicadas manteniendo un tamano contenido para ejecucion en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (16 capas, ancho 384) + tabla de memoria de n-gramas con hash + decodificador de 4 capas para next-word |
| Parametros totales | 120.315.196 (safetensors); el autor declara ~88 M efectivos + 128 M valores de tabla (~216 M en total) |
| Parametros activos | No es MoE; el autor usa "E88M" al estilo de parametros efectivos de Gemma 3n |
| Longitud de contexto | 256 tokens (eleccion de palabra), 282 tokens (composicion, con prefijo) |
| Tipos de cuantizacion | Q8_0 (matrices), tabla n-gram en PQ16 (product quantization); archivos w8 y slim |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 16 capas y ancho 384 derivado de mmBERT-small, con tokenizer mmBERT (vocabulario Gemma de 256.000 tokens) remapeado a 100.000 filas propias. Las 16 capas se tomaron de un modelo de 22 capas de la misma familia (capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21) y se reentrenaron para eleccion de palabra y composicion con contextos de hasta 256 tokens. Incorpora una tabla de memoria de n-gramas compartida de 2.000.003 filas por 64 valores, almacenada como product quantization (32 MB), que el encoder suma a su entrada mediante filas de bigrama/trigrama y filas de silaba tecleada. El decodificador de next-word lee cuatro filas alrededor del cursor como memoria adicional.

El entrenamiento cubre tres tareas (word choice, composition y next words) e incluye filas de next-word, mid-text y caracteres sueltos. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO. La innovacion principal es la integracion de la tabla de n-gramas como memoria consultada (pocas filas por posicion, casi sin computo) junto con el encoder, todo en un unico grafo ONNX, mas un decodificador que puede leer texto a ambos lados del cursor.

## Capacidades

- Eleccion de palabra: asigna una puntuacion a cada candidato en chino simplificado y tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), japones, coreano y vietnamita.
- Composicion: convierte entrada larga escrita como frase, un caracter por silaba tecleada, mediante `char_logits`, en chino simplificado, tradicional y japones.
- Next words: completa palabras tras confirmar una palabra, incluyendo prediccion mid-text (lee el texto despues del cursor, por ejemplo `你的作业｜了吗`).
- Prediccion de caracteres sueltos (`就`, `要`, `的`) en chino, tradicional y japones, como ofrecen los teclados de movil.
- Soporte multilingue en seis idiomas con etiquetas de idioma (`lang_tags`) y mascaras por idioma en `next_rows.json`.
- No se documenta soporte de tool calling ni de agentes multi-paso; es un modelo de clasificacion y prediccion para IME, no un modelo generativo de proposito general.
- Incluye vectores de prueba (`test_vectors.safetensors`) y una referencia en Rust (candle) para validar implementaciones.

## Casos de uso

- Teclados moviles multilingues: el modelo puntua candidatos y predice palabras siguientes en seis idiomas dentro de un unico archivo ONNX de 131 MB, adecuado para ejecucion en dispositivo con memoria limitada.
- IME de escritorio en chino: la composicion con contexto de 282 tokens permite convertir frases largas tecleadas por silaba en texto simplificado o tradicional con mayor precision que modelos de contexto corto.
- Entrada en cantonés y japones: cubre jyutping, cangjie y Quick, ademas de prediccion japonesa, para usuarios que alternan metodos de entrada en el mismo teclado.
- Prediccion mid-text en editores: al leer texto a ambos lados del cursor, puede sugerir la palabra que falta en medio de una frase ya escrita, util en correccion o edicion.
- Autocompletado de caracteres sueltos: ofrece los caracteres frecuentes tras una palabra (`就`, `要`, `的`), replicando el comportamiento de teclados de movil.
- Integracion en pipelines de NLP ligera: como clasificador de texto (pipeline `text-classification`) puede puntuar candidatos en tareas de desambiguacion o normalizacion de texto CJK y vietnamita.
- Prototipado e investigacion de IME: los vectores de prueba y la referencia en Rust permiten validar portes a otros runtimes sin depender del ONNX original.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparacion con ML-pumpkin-1103 y con Flash 1130). No se han publicado resultados de benchmarks estandar como MMLU o HumanEval; las cifras son de las tareas propias del IME.

| Conjunto | pumpkin 1202 | 1103 | Flash 1130 |
|---|---|---|---|
| Word choice neutro v2 | 94,90% | 93,53% | inferior |
| Word choice neutro v3 | 94,22% | 93,84% | inferior |
| Word choice neutro v4 | 92,03% | 90,89% | inferior |
| Word choice neutro v5 | 76,48% | 72,47% | +3,0 pts sobre Flash |
| Chino simplificado (palabras) | 89,1% | 88,5% | no disponible |
| Entrada larga | 85,6% | 85,1% | no disponible |
| Pinyin tradicional | 87,8% | 86,4% | no disponible |
| Quick 3 | 81,9% | 79,5% | no disponible |
| Prediccion japonesa | 86,4% | 85,5% | no disponible |
| Vietnamita primeras letras | 75,6% | 73,4% | no disponible |
| Composicion | +0,7 a +2,9 pts | referencia | +1,9 a +4,3 pts sobre Flash |
| Next-word chino simplificado | 14,9% | no disponible | 14,3% |
| Next-word japones | 15,2% | no disponible | 14,0% |
| Completado ingles | 85,6% | 87,1% | 29,5% (Flash: 31,8%) |
| Texto web chino simplificado largo | 90,7% | 91,0% | no disponible |
| Jyutping | 90,7% | 91,0% | no disponible |
| Frase japonesa completa | 93,0% | 93,3% | no disponible |

## Requisitos de hardware

- VRAM estimada: muy baja; el archivo w8 ocupa 131 MB y el slim 106 MB, de los cuales 32 MB son la tabla. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en GPUs integradas y en moviles. Una RTX 4090 o A100 no aportan ventaja significativa por el tamano.
- Cabe en consumer GPU: si, en cualquier GPU con al menos ~150 MB de memoria libre; tambien en CPU y en dispositivos moviles.
- Opciones de despliegue: ONNX Runtime (formato principal), referencia en Rust con candle 0.11; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo de texto).
- Latencia y throughput: la model card indica que tarda aproximadamente 1,8 veces el tiempo por tecla de Flash 1130; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Zhiyi pumpkin 1202 | ~88 M efectivos / 120 M safetensors | 256 (choice) / 282 (composicion) | 6 | Apache 2.0 | safetensors, ONNX |
| Zhiyi ML-pumpkin-1103 | no disponible | 128 | 6 | Apache 2.0 | PyTorch, ONNX int8 |
| Zhiyi ML-flash-E73M (1130) | ~73 M efectivos | no disponible | 6 | Apache 2.0 | ONNX |
| jhu-clsp/mmBERT-small (base) | no disponible | no disponible | multilingue | no disponible | safetensors |

No se dispone de comparacion con IME neuronales de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en tareas de IME; no es un modelo generativo de proposito general ni sirve para chat, codigo o razonamiento abierto.
- El completado en ingles empeora respecto a 1103 (85,6% frente a 87,1%) y tambien bajan ligeramente texto web chino largo, jyutping y la frase japonesa completa.
- El contexto es corto (256-282 tokens); entradas mas largas deben truncarse o dividirse.
- La tabla de n-gramas ocupa 32 MB y su consulta anade latencia; el modelo es unas 1,8 veces mas lento por tecla que Flash 1130.
- No se detallan sesgos conocidos ni tasas de alucinacion en la model card; al ser un clasificador, el riesgo principal es la eleccion incorrecta de candidato, no la generacion libre.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base mmBERT-small y del tokenizer Gemma subyacente antes de redistribuir.
- La model card indica que Zhiyi IME no usa aun este modelo (es una preview), por lo que su validacion en produccion es limitada.
- El vocabulario se reduce a 100.000 filas; palabras capitalizadas vietnamitas que faltaban en 1103 se corrigen, pero puede haber otras coberturas incompletas.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-0.2B
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de ML-pumpkin-1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo hermano Flash: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
