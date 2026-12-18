# Xerv-AI/Torus-0.5

## Resumen

Torus 0.5 es un modelo de lenguaje denso de 463,8 millones de parámetros (566,8 millones contando pesos completos del repositorio) desarrollado por Xerv-AI. Su rasgo diferencial es una arquitectura de transformer circular: ocho bloques únicos con atención GQA y SwiGLU que se ejecutan dos veces en bucle, dando lugar a 16 capas efectivas con una capacidad efectiva estimada de unos 848 millones de parámetros. El modelo se entrenó desde cero sobre 20.000 millones de tokens en una única GPU AMD Instinct MI300X con ROCm.

La relevancia de esta versión radica en que es la primera de la familia entrenada íntegramente con retropropagación de gradiente completa, eliminando los mecanismos de actualización local por IPC que usaban las versiones 0.3 y 0.4. Además incorpora una salida temprana (early-exit) en la primera pasada condicionada por un umbral de confianza, lo que permite reducir la profundidad efectiva a ocho capas y obtener una aceleración de 1,76x en inferencia. El contexto máximo es de 1.024 tokens y los idiomas soportados se limitan al inglés.

Se distribuye con licencia Apache 2.0 en formato safetensors, con dos checkpoints: la versión base y una versión con ajuste supervisado (SFT) sobre Alpaca Cleaned.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso circular (8 bloques únicos GQA + SwiGLU, 2 bucles, 16 capas efectivas) |
| Parametros totales | 463.800.320 (566.822.912 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (checkpoints publicados en bf16) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo emplea un transformer denso con pesos compartidos entre bucles. La configuración concreta es `d_model=2048`, 32 cabezas de atención y 8 cabezas KV (GQA), dimensión de feed-forward de 5.632 con activación SwiGLU, `rope_theta=50000.0` y longitud máxima de secuencia de 1.024. Los ocho bloques únicos se recorren dos veces, de modo que la red efectiva tiene 16 capas pero solo 463,8 millones de parámetros únicos. La salida temprana se decide tras la primera pasada mediante un umbral de confianza configurable (`early_exit_conf`), que por defecto en los ejemplos de la model card es 0,35.

El preentrenamiento consumió 20.000 millones de tokens en 305.175 pasos, con una mezcla del 75% FineWeb-Edu, 15% Cosmopedia-v2 y 10% CodeParrot. La fase 1 (bucle 1, pasos 1 a 45.776) alcanzó unos 129,3k tokens por segundo y la fase 2 (bucle 2, pasos 45.777 a 305.175) entre 71,9k y 73,4k tokens por segundo. La mejor pérdida de validación fue 2,8794 (perplejidad 17,81 sobre `val.bin` interno). Después se aplicó un ajuste SFT de 400 pasos sobre `yahma/alpaca-cleaned`, reduciendo la pérdida de 1,9551 a 1,5550. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con contexto de hasta 1.024 tokens.
- Razonamiento básico y respuesta a preguntas de sentido común, evaluado en ARC-Easy, HellaSwag y PIQA.
- Generación de código limitada, dado que el 10% del corpus de preentrenamiento proviene de CodeParrot.
- Salida temprana adaptativa: el modelo puede terminar la inferencia tras la primera pasada si la confianza supera el umbral configurado.
- Ajuste conversacional básico en la variante SFT, entrenada sobre instrucciones de Alpaca Cleaned.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación académica con arquitecturas circulares: el modelo permite reproducir y comparar el efecto de bucles de pesos compartidos frente a transformers estándar de tamaño similar, con checkpoints base y SFT separados para aislar el efecto del ajuste.
- Investigación sobre salida temprana: el umbral `early_exit_conf` permite estudiar el compromiso entre latencia y calidad en un modelo pequeño, con telemetría de potencia y rendimiento publicada sobre MI300X.
- Prototipado de asistentes de texto en inglés sobre hardware de gama media: con 464 millones de parámetros en bf16, el modelo cabe en GPUs de consumo con 8-16 GB de VRAM.
- Evaluación comparativa de eficiencia en ROCm: sirve como caso de referencia para medir throughput en AMD Instinct MI300X (106,3 tok/s en pasada completa, 186,6 tok/s con salida temprana).
- Generación de texto de dominio general en inglés para tareas de baja exigencia: completado de frases, resúmenes cortos o preguntas de cultura general dentro de la ventana de 1.024 tokens.
- Base para ajuste fino posterior: al publicarse el checkpoint base en bf16 con licencia Apache 2.0, es apto como punto de partida para SFT o LoRA en tareas específicas en inglés.
- Banco de pruebas de infraestructura de inferencia: útil para validar pipelines con `safetensors` y código de modelado propio (`modeling_torus`) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados con `lm-eval==0.4.13`:

| Modelo | WikiText PPL ↓ | LAMBADA Acc ↑ | ARC-Easy (acc / norm) ↑ | HellaSwag (acc / norm) ↑ | PIQA (acc / norm) ↑ |
|---|---|---|---|---|---|
| Torus 0.1 (128M) | 71,52 | 17,87% | 48,61% / 43,06% | 27,75% / 28,68% | 60,94% / 59,58% |
| Torus 0.2 (360M Base) | 35,18 | 30,45% | 58,42% / 52,74% | 33,35% / 39,37% | 66,65% / 66,76% |
| GPT-2 Medium (355M) | 27,07 | 41,45% | 49,58% / 43,35% | 33,30% / 39,32% | 67,14% / 66,16% |
| Torus 0.5 (464M Base) | 35,43 | 29,90% | 56,61% / 50,34% | 32,48% / 38,25% | 65,89% / 66,16% |
| Torus 0.5 (464M SFT) | 37,05 | 30,33% | 55,01% / 48,74% | 33,13% / 38,35% | 66,81% / 66,81% |

Métricas de inferencia en MI300X (medidas con `amd-smi`):

| Modo | Throughput | Latencia | Potencia |
|---|---|---|---|
| Pasada completa (16 capas efectivas) | 106,3 tok/s | 9,41 ms/tok | 261,5 W |
| Salida temprana tras pasada 1 (8 capas, umbral 0,35) | 186,6 tok/s | 5,36 ms/tok | 261,2 W |

La salida temprana supone una aceleración de 1,76x con un consumo prácticamente idéntico.

## Requisitos de hardware

- VRAM estimada: unos 0,93 GB en bf16 para los 463,8 millones de parámetros únicos, más overhead de activaciones y caché KV; en la práctica, entre 2 y 4 GB según longitud de secuencia y lote.
- GPU recomendadas: AMD Instinct MI300X (entorno de entrenamiento y medición publicado con ROCm); cualquier GPU NVIDIA con al menos 8 GB de VRAM debería poder ejecutar inferencia en bf16 o fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070 en adelante).
- Opciones de despliegue: el repositorio incluye código de modelado propio (`modeling_torus.Torus05LM`) cargado con `safetensors` y tokenizador `tiktoken` (codificación GPT-2). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 106,3 tok/s (9,41 ms/tok) en pasada completa y 186,6 tok/s (5,36 ms/tok) con salida temprana, medidos en MI300X.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WikiText PPL | LAMBADA Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Torus 0.5 Base | 463,8M | 1.024 | 35,43 | 29,90% | Apache 2.0 | Hugging Face (safetensors) |
| Torus 0.2 Base | 360M | No disponible | 35,18 | 30,45% | No disponible | Hugging Face |
| GPT-2 Medium | 355M | 1.024 | 27,07 | 41,45% | MIT (según publicación original) | Hugging Face |

Frente a GPT-2 Medium, Torus 0.5 obtiene peor perplejidad en WikiText (35,43 frente a 27,07) y peor precisión en LAMBADA (29,90% frente a 41,45%), aunque mejora claramente en ARC-Easy (56,61% frente a 49,58%). Frente a Torus 0.2, el rendimiento es muy similar pese al mayor número de parámetros, lo que sugiere que el bucle adicional no se traduce en ganancias claras en estas métricas. No se dispone de comparativas con otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (1.024 tokens), insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de alucinación propio de un modelo de 464 millones de parámetros entrenado con 20.000 millones de tokens; su perplejidad en WikiText (35,43) indica una calidad de modelado del lenguaje inferior a GPT-2 Medium.
- El ajuste SFT empeora ligeramente la perplejidad (35,43 a 37,05) y algunas métricas de sentido común (ARC-Easy baja de 56,61% a 55,01%), por lo que la variante SFT no es estrictamente superior en todas las tareas.
- La salida temprana con umbral bajo puede degradar la calidad de las respuestas; el umbral debe calibrarse por caso de uso.
- No se documenta compatibilidad con frameworks de inferencia estándar (vLLM, llama.cpp, TGI), lo que limita su integración en producción sin trabajo adicional de portabilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (FineWeb-Edu, Cosmopedia-v2, CodeParrot, Alpaca Cleaned) si se requiere trazabilidad legal completa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.5
- Repositorio de código de modelado: `modeling_torus` (incluido en el repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
