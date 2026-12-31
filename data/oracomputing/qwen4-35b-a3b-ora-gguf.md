# oracomputing/Qwen4-35B-A3B-Ora-GGUF

## Resumen

Qwen4-35B-A3B-Ora-GGUF es una cuantización en formato GGUF del modelo multimodal Qwen4-35B-A3B, publicada por Ora Computing para su uso con llama.cpp. El modelo base es una arquitectura MoE (mixture of experts) de Qwen con 35.900 millones de parámetros totales y aproximadamente 3.000 millones activos, capaz de procesar entradas de texto e imagen (pipeline image-text-to-text) y entrenada para razonamiento y uso de herramientas.

Su relevancia radica en la eficiencia de compresión: Ora Computing publica dos variantes cuantizadas mediante imatrix que reducen el peso del modelo original en BF16 (71,79 GB) a 15,47 GB (3,45 bits por peso, retención del 100,5 % en nueve benchmarks) y a 11,87 GB (2,64 bits por peso, retención del 96,6 %). Esto permite ejecutar un modelo MoE de 35,9B en hardware de consumo y en entornos donde cargar la versión BF16 sería inviable. Requiere un segundo archivo con la tabla n-gram de decodificación especulativa (11,52 GB, IQ4_NL) compartida entre ambas variantes.

La licencia es Apache 2.0 y el repositorio acumula más de 237.000 descargas y 325 likes desde su creación el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35,9B (56.376.690.560 según metadatos del Hub) |
| Parametros activos | ~3B (indicado por el sufijo A3B; no se detalla en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 3,45 bits/peso (3.5bpw v2) y 2,64 bits/peso (2.6bpw v2), con imatrix; tabla n-gram IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dos archivos: pesos cuantizados + tabla n-gram |
| Tamano del repo | 67,1 GB |
| Pipeline | image-text-to-text |
| Cuantizador | Ora Computing |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base Qwen4-35B-A3B, un transformer MoE con 35,9B de parámetros totales y aproximadamente 3B activos por token, diseñado para razonamiento y uso de herramientas (tool-use). La cuantización emplea técnica imatrix (importance matrix) con calibración, y los benchmarks se ejecutaron con una tabla n-gram IQ4_NL de 11,52 GB procedente de unsloth/Qwen4-35B-A3B-GGUF para decodificación especulativa basada en n-gramas (una consulta por token). El autor indica que emparejar la tabla n-gram BF16 original puede mejorar aún más la precisión.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiquetas think gestionadas por llama.cpp).
- Entrada multimodal texto e imagen (pipeline image-text-to-text).
- Uso de herramientas (tool calling / function calling), según los tags del repositorio.
- Resolución de problemas matemáticos y de razonamiento (AIME25, HMMT25, MATH-500).
- Generación de código en Python (MBPP+ pass@1).
- Conversación multi-turno, con soporte de modo thinking y modo sin think (los benchmarks evalúan ambos).
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local de un MoE de 35,9B en una única GPU de consumo: la variante 3.5bpw (15,47 GB) cabe en una RTX 4090 de 24 GB, permitiendo razonamiento y generación de texto con calidad casi BF16 sin servidor.
- Asistente multimodal de análisis de documentos: entrada image-text-to-text permite procesar capturas, diagramas o figuras junto con preguntas en un flujo local.
- Resolución de problemas matemáticos y de competición: la variante 3.5bpw iguala al BF16 en AIME25 (93,8) y HMMT25 (89,4), adecuada para pipelines de razonamiento con modo thinking activado.
- Generación de código asistida en entornos sin conectividad: con tool calling y modo sin think (MBPP+ 89,2 en 3.5bpw), integrable en editores locales mediante llama.cpp.
- Agentes multi-paso con tool use: el modelo base está etiquetado para tool-use y razonamiento; puede orquestar llamadas a funciones en despliegues llama.cpp con endpoints compatibles.
- Evaluación comparativa de hardware limitado: la variante 2.6bpw (11,87 GB) cabe en GPUs de 12–16 GB y sirve para validar aplicaciones de investigación antes de invertir en hardware mayor.
- Fine-tuning o destilación sobre cuantizaciones como referencia de calidad: la tabla de nueve benchmarks permite comparar el impacto de la cuantización en distintos dominios (matemáticas, código, QA científico).

## Benchmarks y rendimiento

Resultados publicados por Ora Computing (mayor es mejor). Todas las cuantizaciones ejecutadas con la misma tabla n-gram IQ4_NL de 11,52 GB.

| Benchmark | BF16 (original) | Unsloth v3.5 UD-IQ2_XXS | Ora 2.6bpw (v2) | Ora 3.5bpw (v2) |
|---|---|---|---|---|
| Primer archivo GGUF | 71,79 GB | 12,40 GB | 11,87 GB | 15,47 GB |
| GPQA Diamond (avg@8) | 83,1 | 77,1 | 80,7 | 83,3 |
| AIME25 (avg@16, tope 64K) | 93,8 | 91,7 | 88,5 | 93,8 |
| HMMT25 (avg@16, tope 64K) | 89,8 | 82,5 | 83,3 | 89,4 |
| Media multi-seed reasoning | 88,9 | 83,8 | 84,2 | 88,8 |
| MATH-500 (single pass) | 90,2 | 86,0 | 86,8 | 91,8 |
| MBPP+ (pass@1, sin think) | 87,0 | 85,2 | 84,1 | 89,2 |
| MBPP+ (pass@1, con thinking) | 65,3 | 68,8 | 67,5 | (truncado en la información) |

Resumen del autor: 3.5bpw (v2) retiene el 100,5 % en nueve benchmarks (+0,5 ± 0,5 puntos frente a BF16) y 88,8 % frente a 88,9 % en multi-seed reasoning (−0,1 ± 0,8). 2.6bpw (v2) retiene 96,6 % en los nueve benchmarks, gana +3,7 ± 1,2 puntos en GPQA Diamond frente a Unsloth v3.5 UD-IQ2_XXS (80,7 vs 77,1) y usa entre un 27 % y un 41 % menos de tokens de salida que esa cuantización, pese a ser 0,53 GB más pequeño. La tabla completa de nueve benchmarks se trunca en la información proporcionada (faltan las filas finales).

## Requisitos de hardware

- VRAM estimada para los pesos: 15,47 GB (3.5bpw) más 11,52 GB de la tabla n-gram IQ4_NL compartida; 11,87 GB (2.6bpw) más los mismos 11,52 GB. El total del repo es 67,1 GB.
- La decodificación especulativa depende de la tabla n-gram de 11,52 GB, por lo que el presupuesto real de memoria supera el tamaño del archivo de pesos.
- GPU recomendadas: no disponible información específica del autor; por tamaño, las variantes pueden caber en GPUs de 24 GB o superiores (RTX 4090, A100 40/80 GB) si se dispone de memoria para la tabla n-gram; la variante 2.6bpw es candidata para GPUs de 16–24 GB con la tabla en memoria del sistema.
- Despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles según los tags del Hub (endpoints_compatible).
- Latencia y throughput: no disponibles.
- Nota: los 35,9B parámetros totales de un MoE con ~3B activos implican que el cuello de botella es la memoria para cargar todos los expertos, no el cómputo por token.

## Comparativa con modelos similares

| Modelo | Formato | Primer archivo | Bits/peso | Retención 9 benchmarks | Multi-seed reasoning | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | BF16 | 71,79 GB | 16,00 | 100,0 % | 88,9 % | Apache 2.0 (según repo) |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ2_XXS v3.5) | GGUF | 12,40 GB | no disponible | ~96,9 % (paridad con 2.6bpw −0,3 ± 0,6) | 83,8 % | Apache 2.0 (según repo) |
| Ora 2.6bpw (v2) | GGUF | 11,87 GB | 2,64 | 96,6 % | 84,2 % | Apache 2.0 |
| Ora 3.5bpw (v2) | GGUF | 15,47 GB | 3,45 | 100,5 % | 88,8 % | Apache 2.0 |

No se dispone de datos de benchmarks para comparar con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,64 y 3,45 bits/peso puede degradar capacidades no cubiertas por los nueve benchmarks (idiomas, tareas de visión, tool calling); la evaluación publicada no las cubre.
- El uso de la tabla n-gram IQ4_NL de 11,52 GB añade dependencia de un segundo archivo; sin ella, la decodificación especulativa no se aplica y el rendimiento puede diferir.
- El tamaño total de 35,9B parámetros exige memoria para todos los expertos; no cabe en GPUs de consumo pequeñas a pesar de los pocos parámetros activos.
- Licencia Apache 2.0: permite uso comercial, pero las licencias del modelo base y de la tabla n-gram de terceros deben verificarse por separado.
- No hay información disponible sobre sesgos, idiomas soportados ni longitud de contexto; verificar antes de producción.
- Riesgo de alucinación: como todo modelo de lenguaje, puede emitir contenido incorrecto; los benchmarks de razonamiento no lo eliminan.
- Faltan datos en la información de la model card (fila final de MBPP+ con thinking para 3.5bpw, medias exactas de latencia); no deben extrapolarse.

## Enlaces

- Hugging Face: https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth del mismo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Web de Ora Computing: https://www.oracomputing.com/en
- Blog de Ora Computing: https://www.oracomputing.com/en/blog
- Contacto: https://www.oracomputing.com/en/contact
