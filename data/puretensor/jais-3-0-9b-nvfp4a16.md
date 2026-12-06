# puretensor/Jais-3-0.9B-NVFP4A16

## Resumen

Jais-3-0.9B-NVFP4A16 es una cuantizacion de 4 bits (W4A16) del modelo Jais-3-0.9B de Inception, un transformer decoder-only de 1.078 millones de parametros disenado para generacion de texto bilingue arabe-ingles. La publica PureTensor a partir de los pesos BF16 oficiales, usando GPTQ con una modificacion del proceso de calibracion, y la distribuye en formato compressed-tensors compatible con vLLM. El checkpoint ocupa 0,89 GB frente a los 2,16 GB del BF16.

El interes tecnico de esta ficha no esta en el modelo base, sino en el metodo de cuantizacion. El autor documenta que una receta GPTQ estandar sobre este modelo pierde entre 11 y 25 puntos de rendimiento, o falla por completo, porque una unica posicion de token (la primera) domina mas del 99,9% de las estadisticas de calibracion de una capa MLP temprana. La solucion aplicada, un tope sobre la norma de entrada por token durante la acumulacion de estadisticas, recupera buena parte de la calidad perdida.

El resultado es un checkpoint de pruebas, no afiliado a los autores del modelo original, con perdidas medidas de 2,50 puntos en MMLU, 2,08 en ArabicMMLU y 3,03 en GSM8K respecto al BF16. Es relevante para quien necesite desplegar un modelo arabe pequeno en GPUs con poca VRAM y quiera entender los modos de fallo de GPTQ en modelos con tokenizadores que no insertan token de inicio de secuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (28 bloques), segun model card del checkpoint base |
| Parametros totales | 1.078.285.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16: valores de 4 bits E2M1, una escala FP8 E4M3 por grupo de 16, una escala FP32 por tensor; pesos 4 bits, activaciones 16 bits |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (`nvfp4-pack-quantized`), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 28 bloques con capas `Linear` cuantizadas y embeddings, cabezal de salida y normas mantenidos en BF16. La cuantizacion se aplica con GPTQ (`block_size` 128, `dampening_frac` 0,01, `actorder` estatico) sobre 2.048 muestras de calibracion de hasta 2.048 tokens: 1.024 pares instruccion-respuesta en arabe de `arbml/CIDAR` y 1.024 de `mlabonne/open-perfectblend`. La mitad de las filas se pasan como texto plano sin plantilla de chat ni token de inicio de secuencia, y la otra mitad con formato de chat.

La innovacion documentada es el tope sobre estadisticas de calibracion. En este modelo, una capa MLP temprana (bloque 1 si el prompt empieza con token de inicio de secuencia, bloque 3 si no) recibe en la primera posicion una entrada cuya norma al cuadrado es millones de veces la de cualquier otra posicion. GPTQ pondera cada entrada por su magnitud, de modo que ese token acapara mas del 99,9% de las estadisticas. El autor limita la norma de cualquier token que supere 4 veces la mediana de su secuencia; solo cambian las estadisticas, no el calculo del modelo durante la calibracion ni la inferencia. Topes entre 1 y 16 dieron el mismo resultado. No se documentan datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en arabe e ingles.
- Razonamiento basico y respuesta a instrucciones; la plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente.
- Resolucion de problemas matematicos de nivel escolar (evaluado en GSM8K).
- Conocimiento enciclopedico general y especifico de cultura arabe (evaluado en MMLU y ArabicMMLU).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el modelo es solo de texto.
- Modo thinking explicito: la plantilla de chat del modelo base incluye un campo de razonamiento, pero no se documenta un modo thinking separado.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno en dialecto y arabe estandar con un coste de VRAM inferior a 1 GB en pesos, adecuado para despliegues en GPUs pequenas o instancias compartidas.
- Clasificacion y etiquetado de texto arabe: con 1.078 millones de parametros y licencia Apache 2.0, sirve para tareas de extraccion y categorizacion donde no se requiere un modelo grande y se prioriza el coste por token.
- Generacion de resumenes y respuestas cortas en ingles: util en pipelines de procesamiento documental donde el modelo grande no es viable economicamente.
- Prototipado e investigacion sobre cuantizacion: el checkpoint documenta con detalle el fallo de GPTQ estandar y la correccion aplicada, lo que lo convierte en material de referencia para estudiar cuantizacion W4A16 en modelos con tokenizadores sin token de inicio de secuencia.
- Evaluacion comparativa de recetas de cuantizacion: el autor publica cuatro builds medidos en el mismo harness, lo que permite reproducir y contrastar el impacto de distintas estrategias de calibracion.
- Despliegue en vLLM para inferencia de bajo coste: el formato compressed-tensors `nvfp4-pack-quantized` esta pensado para vLLM, lo que facilita servir el modelo con batching continuo.
- Educacion y demos locales: el tamano de 0,89 GB permite ejecutarlo en entornos con recursos limitados para demostraciones de modelos arabes.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-evaluation-harness 0.4.13, sin plantilla de chat, comparando BF16 y este checkpoint:

| Benchmark | BF16 | Este checkpoint | Cambio |
|---|---:|---:|---:|
| ArabicMMLU, accuracy (14.455 preguntas) | 47,00 | 44,92 | -2,08 |
| GSM8K, exact match (1.319 problemas) | 45,49 | 42,46 | -3,03 |
| MMLU, accuracy (14.042 preguntas) | 47,24 | 44,74 | -2,50 |
| WikiText-2, perplejidad (131.072 tokens) | 15,37 | 16,08 | +0,71 |

Divergencia KL respecto a BF16 (ventanas de 1.024 tokens, teacher-forced):

| Texto | Tokens | KL media | Percentil 99 KL | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (ingles) | 131.072 | 0,079 | 0,60 | 85,8% |
| Chat ultrachat_200k (ingles) | 243.954 | 0,070 | 0,62 | 88,0% |
| Arabe CIDAR | 72.413 | 0,101 | 0,93 | 84,2% |
| WikiText-2 sin token de inicio | 130.944 | 0,083 | 0,68 | 85,4% |

Comparativa interna de recetas de cuantizacion del mismo autor:

| Calibracion | MMLU | ArabicMMLU | GSM8K | KL sin token de inicio |
|---|---:|---:|---:|---:|
| BF16 referencia | 47,24 | 47,00 | 45,49 | 0 |
| GPTQ estandar, todo con formato chat | 23,74 | 30,80 | 0,08 | 2,07 |
| GPTQ estandar, mitad texto plano | 33,88 | 36,01 | 20,92 | 0,136 |
| Round-to-nearest, sin calibracion | 43,63 | 40,97 | 31,99 | 0,141 |
| Estadisticas con tope, mitad texto plano (este checkpoint) | 44,74 | 44,92 | 42,46 | 0,083 |

Una segunda construccion con filas de calibracion distintas obtuvo 44,86 en MMLU, 44,01 en ArabicMMLU y 43,37 en GSM8K, lo que indica que los resultados no dependen de una unica eleccion de calibracion.

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB para los pesos en 4 bits, mas overhead de activaciones y cache KV; con contexto corto cabe en GPUs de 4-8 GB.
- GPUs recomendadas: cualquier GPU con soporte de vLLM y operaciones de 4 bits; para produccion, A100 o H100 si se necesita throughput alto y batching continuo.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas.
- Opciones de despliegue: vLLM es la via documentada por el formato compressed-tensors; llama.cpp y Ollama no estan confirmados para este formato NVFP4A16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jais-3-0.9B-NVFP4A16 (este) | 1.078 M | no disponible | Apache 2.0 | Hugging Face, vLLM | Cuantizado W4A16, perdida de 2,5 puntos en MMLU |
| inception42/Jais-3-0.9B (BF16) | 1.078 M | no disponible | Apache 2.0 | Hugging Face | Referencia de calidad, 2,16 GB |
| Otros modelos arabes de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint de pruebas publicado por un tercero, no afiliado ni respaldado por los autores del modelo base.
- Perdida de calidad medible frente a BF16: 2,50 puntos en MMLU, 2,08 en ArabicMMLU y 3,03 en GSM8K.
- El tokenizador no inserta token de inicio de secuencia, lo que cambia el regimen de cuantizacion y afecta a la reproducibilidad de benchmarks estandar.
- La plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente; omitirlo puede degradar las respuestas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; es esperable en un modelo de 1B.
- Limitaciones de idioma: solo arabe e ingles; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- El formato NVFP4A16 requiere hardware y software con soporte de operaciones de 4 bits; no es portable a todos los runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/Jais-3-0.9B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-0.9B
- Paper Jais-3 (arxiv:2506.07900): https://arxiv.org/abs/2506.07900
- Paper GPTQ (arxiv:2402.17762): https://arxiv.org/abs/2402.17762
- Dataset de calibracion arabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibracion ingles: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
- Formato compressed-tensors: https://github.com/neuralmagic/compressed-tensors
