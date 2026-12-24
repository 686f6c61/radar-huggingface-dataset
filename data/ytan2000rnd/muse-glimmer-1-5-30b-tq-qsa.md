# YTan2000RnD/Muse-Glimmer-1.5-30B-TQ-QSA

## Resumen

Muse-Glimmer-1.5-30B-TQ-QSA es una cuantización GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario YTan2000RnD. Se trata de una variante denominada TQ_XS (TurboQuant) que incorpora además los pesos de atención dispersa (QSA, Query Sparse Attention) procedentes del modelo tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer, todo empaquetado en un único archivo de 11,91 GB. El objetivo es acelerar la generación de texto en conversaciones y documentos de contexto muy largo mediante el runtime tqLLM.

El modelo base cuenta con 27.910.175.488 parámetros (aproximadamente 27,9 mil millones, comercializado como 30B) y está pensado para generación de texto conversacional. La cuantización TQ_XS reduce el peso del repositorio a menos de 12 GB, lo que permite ejecutarlo en GPUs de consumo como una RTX 3090 o una RTX 5060 Ti de 16 GB, manteniendo ventanas de contexto de hasta 262.144 tokens.

La relevancia de esta ficha radica en que la atención dispersa solo produce mejoras apreciables a partir de unos 100.000 tokens de contexto, y requiere tqLLM 3.8, versión que según la model card aún no estaba publicada en el momento de su creación. Con tqLLM 3.7 el archivo carga y funciona, pero con atención normal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa (QSA) opcional; detalles de la arquitectura base no disponibles |
| Parametros totales | 27.910.175.488 (aproximadamente 27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (configuración de ejemplo con `--context 262144`); rendimiento medido hasta 220K |
| Tipos de cuantizacion | TurboQuant TQ_XS (formato propietario de tqLLM); caché K/V en BF16 o Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta además a la política de uso del modelo original) |
| Formato de pesos | GGUF (archivo único `Muse-Glimmer-1.5-30B-TQ_XS-QSA.gguf`, 11,91 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, número de capas, cabezas de atención, datos de entrenamiento o si hubo RLHF/DPO). Lo que sí se documenta es la capa de optimización añadida: los pesos de un indexador de atención dispersa (QSA) entrenados por tamanekokoro y publicados bajo Apache 2.0, combinados con la cuantización TurboQuant TQ_XS. La atención dispersa actúa como una aproximación de la atención completa: el prompt se sigue leyendo con atención normal y solo la fase de generación (writing) se acelera cuando el contexto supera el umbral configurado con `--qsa-from`.

El runtime tqLLM emplea además decodificación especulativa mediante un drafter DFlash2 cuantizado a Q4_0 (archivo `Muse-Glimmer-1.5-30B-assistant-Q4_0.gguf`), lo que permite acelerar la generación con un modelo asistente. La combinación de drafter y atención dispersa solo resulta ventajosa por encima de aproximadamente 100.000 tokens; por debajo, la atención dispersa no aporta mejora cuando hay drafter activo.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Procesamiento de contexto muy largo: hasta 262.144 tokens configurados, con rendimiento medido a 220K.
- Recuperación de información en documentos largos: en las pruebas del autor se localizaron 24 de 24 hechos ocultos en el documento, tanto con atención dispersa como sin ella.
- Atención dispersa opcional (QSA) para acelerar la escritura en chats y documentos extensos a partir de un umbral configurable de tokens.
- Decodificación especulativa mediante drafter DFlash2 Q4_0.
- Caché de prompt en memoria (`--prompt-cache on`) para que las preguntas de seguimiento solo lean el texto nuevo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling, agentes, visión, audio, modo thinking o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto y atención dispersa activada a partir de 100.000 tokens, el modelo puede procesar informes, contratos o libros completos y responder preguntas sobre ellos manteniendo velocidad de generación en GPUs de consumo.
- Asistentes conversacionales de sesión larga: el caché de prompt en memoria permite mantener conversaciones de cientos de miles de tokens donde cada turno solo procesa el texto nuevo, reduciendo la latencia de las preguntas de seguimiento.
- Recuperación de hechos en corpus largos: las pruebas del autor muestran una tasa de acierto de 24/24 hechos ocultos en el documento, lo que lo hace adecuado para tareas de question answering sobre material extenso.
- Despliegue en hardware de consumo: al ocupar 11,91 GB en cuantización TQ_XS, cabe en una RTX 3090 (24 GB) o una RTX 5060 Ti de 16 GB, permitiendo servir un modelo de ~28B en estaciones de trabajo sin GPUs de datacenter.
- Servicio de inferencia local vía API: el comando de ejemplo expone un servidor en el puerto 8080 (`tqserve ... --port 8080`), apto para integrar el modelo en aplicaciones locales o pipelines internos compatibles con endpoints.
- Generación acelerada con decodificación especulativa: combinando el modelo principal con el drafter Q4_0 se alcanzan entre 52 y 74 tok/s en una RTX 3090 según el contexto y la configuración de caché K/V, útil para aplicaciones interactivas sensibles a la latencia.
- Procesamiento de chats muy largos con coste controlado: la caché K/V en Q4_0 reduce el consumo de memoria frente a BF16 con una pérdida mínima de velocidad (72,1 frente a 73,8 tok/s a 220K con atención dispersa en RTX 3090).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de velocidad de generación con el drafter DFlash2 Q4_0, un usuario, decodificación greedy, cuatro peticiones de 200 tokens y build de desarrollo de tqLLM 3.8:

| GPU | Contexto | K/V | Sin atención dispersa | Con atención dispersa |
|---|---:|---|---:|---:|
| RTX 3090 | 220K | BF16 | 55,8 a 55,9 tok/s | 73,8 tok/s |
| RTX 3090 | 220K | Q4_0 | 52,6 a 52,8 tok/s | 72,1 tok/s |
| RTX 3090 | 110K | BF16 | 65,3 a 65,6 tok/s | 71,1 tok/s |
| RTX 3090 | 59K | BF16 | 73,0 a 73,1 tok/s | 70,2 tok/s |
| RTX 5060 Ti 16 GB | 220K | Q4_0 | 35,0 tok/s | 55,5 tok/s |

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 11,91 GB; a ello hay que sumar la caché K/V, configurable en BF16 o Q4_0, y el drafter Q4_0 si se usa decodificación especulativa.
- GPUs recomendadas: RTX 3090 (24 GB) y RTX 5060 Ti de 16 GB son las configuraciones medidas por el autor; no hay datos para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 y RTX 5060 Ti 16 GB con contexto de hasta 220K y caché K/V en Q4_0.
- Opciones de despliegue: tqLLM (comando `tqserve`), que es el runtime requerido para el formato TurboQuant y la atención dispersa. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: entre 52,6 y 73,8 tok/s en RTX 3090 según contexto y configuración; 35,0 a 55,5 tok/s en RTX 5060 Ti 16 GB a 220K con K/V Q4_0.
- Requisito de versión: la atención dispersa necesita tqLLM 3.8 (no publicada según la model card); con tqLLM 3.7 el archivo carga y funciona con atención normal.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación más directa posible es con el propio modelo base y su variante sin atención dispersa:

| Modelo | Parametros | Contexto | Rendimiento (RTX 3090, 220K, BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-TQ-QSA | 27,9B | 262.144 | 73,8 tok/s con QSA | Apache 2.0 | Hugging Face (GGUF) |
| Muse-Glimmer-1.5-30B-TQ (TQ_XS, sin QSA) | 27,9B | 262.144 | 55,8 a 55,9 tok/s | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | 27,9B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La atención dispersa es una aproximación: el texto generado puede diferir respecto a la atención normal, según advierte el propio autor.
- La atención dispersa solo aporta mejora por encima de aproximadamente 100.000 tokens cuando hay drafter activo; por debajo puede incluso reducir ligeramente la velocidad (70,2 frente a 73,0 tok/s a 59K en RTX 3090).
- Requiere tqLLM 3.8 para la atención dispersa, versión no publicada en el momento de la model card; con tqLLM 3.7 funciona solo con atención normal.
- El prompt se sigue procesando con atención normal; solo se acelera la fase de escritura.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar el comportamiento multilingüe.
- Licencia Apache 2.0, pero sujeta además a la política de uso del modelo original de meta-models.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card está en inglés; se trata de una publicación reciente (creada el 24 de diciembre de 2026) sin validación comunitaria.
- Los pesos de atención dispersa provienen de un tercero (tamanekokoro) y no del autor del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YTan2000RnD/Muse-Glimmer-1.5-30B-TQ-QSA
- Variante sin atención dispersa: https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQ
- Pesos del indexador QSA: https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer
- Runtime tqLLM: https://tqllm.com
