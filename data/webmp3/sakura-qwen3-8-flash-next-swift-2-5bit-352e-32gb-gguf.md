# webmp3/Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF

## Resumen

Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF es una compilación comunitaria experimental en formato GGUF de un fine-tune de Qwen3.8-Flash-Next (arquitectura `qwen4exp`, tipo MoE con 48 capas, 512 expertos y 10 activos) publicado por el usuario webmp3. Se trata de una poda de expertos (expert pruning) sobre la cuantización IQ2_XS de ukisai/Swift-1.5, en la que se conservan 352 de los 512 expertos enrutados por capa, seleccionados según estadísticas del router sobre una mezcla de calibración en alemán e inglés. El resultado pesa 53,08 GiB en dos shards y está pensado para caber en una GPU de 32 GB (concretamente una AMD Strix Halo con 64 GB de memoria unificada y partición dedicada de 32 GiB).

La relevancia de esta ficha radica en que ilustra una técnica de compresión agresiva (poda de expertos combinada con cuantización de ~2,5 bits) que permite ejecutar un modelo MoE de 139.175.502.720 parámetros totales en hardware de consumo o semi-profesional, sacrificando cobertura de expertos a cambio de encaje en memoria. El modelo está orientado a alemán e inglés, declara soporte de razonamiento con presupuesto de tokens de pensamiento y se distribuye bajo la licencia `swift-open-license-v1.0` (etiquetada como `other`), no siendo una release oficial ni de Qwen ni de UkisAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4exp` (48 capas, 512 expertos enrutados por capa, 10 activos) |
| Parametros totales | 139.175.502.720 (metadatos del Hub, antes de la poda) |
| Parametros activos | No disponible de forma explícita; 10 expertos activos de 512 por capa según la model card |
| Longitud de contexto | 32.000 tokens en las pruebas del autor (no se indica el máximo nativo) |
| Tipos de cuantizacion | IQ2_XS (~2,5 bits, esquema GSQ-RCO) con poda de expertos a 352/512 por capa; KV cache q8_0 en las pruebas |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | `swift-open-license-v1.0` (etiqueta `other`) |
| Formato de pesos | GGUF en dos shards (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`), más `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura MoE denominada `qwen4exp` con 48 capas, 512 expertos enrutados por capa y 10 expertos activos por token. Sobre esa base, UkisAI realizó un fine-tune denominado Swift 1.5 y lo cuantizó al nivel IQ2_XS con el esquema GSQ-RCO. La model card indica que el motivo de usar Swift es que consume claramente menos tokens de pensamiento que el modelo base, lo que reduce el coste de generación en tareas de razonamiento.

La innovación específica de esta compilación es la poda de expertos sin recuantización: se conservan 352 de los 512 expertos por capa y se eliminan los 160 restantes directamente del GGUF ya cuantizado. La selección se hizo con estadísticas del router (masa de enrutamiento) del Qwen3.8-Flash-Next cuantizado en ISTA sobre una mezcla de calibración en alemán e inglés; un experto se conserva si resulta "caliente" en cualquiera de los dos idiomas. La misma medición sobre el propio modelo Swift produce un conjunto de conservación con un 98 % de solapamiento. La herramienta empleada es `llama-expert-stats`, que ejecuta el modelo y cuenta el uso del router, más rápido que `llama-imatrix`. El conjunto de expertos conservados está documentado en `kept_experts_K352.json` y los cambios respecto al modelo original en `NOTICE.md`. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en alemán e inglés, con etiquetas think para razonamiento con presupuesto de tokens de pensamiento (la model card menciona un "thinking budget" de 10.000 tokens en las pruebas de código).
- Razonamiento de múltiples pasos y resolución de tareas de programación: en las pruebas del autor aprueba 7/8 tareas tipo LeetCode/AtCoder y 10/12 de un conjunto congelado de 32 tareas consideradas más difíciles.
- Capacidad multilingüe limitada a los dos idiomas objetivo (de y en), con una puerta de calidad de idioma medida (0,005 de palabras en idioma incorrecto en alemán y 0,01 en inglés, sobre 14 prompts por idioma).
- Soporte de decodificación especulativa mediante una cabeza MTP compartida (`mtp-Qwen3.8-Flash-Next-shared-Q4_K_M.gguf`, 1,78 GiB) que requiere un fork de llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Asistente conversacional local en alemán e inglés: el modelo puede mantener diálogos multi-turno con hasta 32.000 tokens de contexto en una única GPU de 32 GB, gracias a la poda de expertos que reduce los pesos residentes a unos 26 GiB.
- Generación de código en un entorno de desarrollo local: las pruebas del autor muestran 7/8 tareas de programación resueltas, por lo que es adecuado como asistente de código offline en máquinas con Strix Halo o GPU de 32 GB, sin depender de API externa.
- Evaluación de técnicas de compresión de MoE: el modelo sirve como banco de pruebas para investigar poda de expertos guiada por router, ya que el autor publica el conjunto de expertos conservados y las métricas de perplejidad frente a variantes de 512 expertos y de 3 bits.
- Despliegue en estaciones de trabajo con memoria unificada AMD: con `-lm dio --lazy-mode on` la tabla de tokens por capa (26,8 GiB) permanece en disco o RAM y solo los pesos (unos 26 GiB) ocupan la GPU, lo que permite servir el modelo en un Ryzen AI Max con 64 GB.
- Procesamiento de textos técnicos y documentación en alemán e inglés con perplejidad medida de 2,0681 (alemán) y 1,8229 (inglés) en textos retenidos, adecuado para tareas de resumen o extracción donde la calidad lingüística importa.
- Razonamiento con coste controlado: al estar basado en el fine-tune Swift, que genera menos tokens de pensamiento que el modelo base, es útil en pipelines donde el presupuesto de generación es una restricción (por ejemplo, agentes con límite de tokens por paso).
- Experimentación con decodificación especulativa: la cabeza MTP compartida permite medir ganancias de velocidad (37,6 tok/s frente a ~24 tok/s sin especulación) en entornos Vulkan.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Puerta de idioma (14 prompts DE + 14 EN) | DE 0,005 / EN 0,01 de palabras en idioma incorrecto (umbral <= 0,06) |
| Bucles / respuestas en CJK | 0 / 0 |
| Perplejidad retenida (mezcla DE / EN) | 2,0681 / 1,8229 (`llama-perplexity`, contexto 512, 40 chunks) |
| Tareas de código propias (8 tareas LeetCode/AtCoder) | 7/8 aprobadas (33.430 tokens generados, ~18,0 min) |
| Tareas 9-20 del conjunto congelado de 32 tareas | 10/12 aprobadas (85.714 tokens generados) |
| Velocidad de decodificación / prefill | 37,6 tok/s decode, 238,0 tok/s prefill con especulación MTP n-max 2 (Vulkan, Strix Halo) |
| Velocidad sin especulación | ~24 tok/s decode en llama.cpp oficial (Vulkan, b11259 y b11297) |
| Velocidad en ROCm (sin especulación) | 322 tok/s prefill, 21,6 tok/s decode |

Como referencia, en los mismos textos de perplejidad el Swift de 512 expertos IQ2_XS obtiene 2,0605 / 1,8245 y el hermano de 3 bits de esta compilación 2,0514 / 1,8231; el autor indica que las diferencias entre compilaciones están dentro de ±1 % y que la perplejidad no las separa.

## Requisitos de hardware

- VRAM estimada: unos 26 GiB de pesos en GPU; con contexto de 32k, KV cache q8_0, cabeza MTP y `-ub 2048`, el servidor usó 29,9 GiB de memoria GPU dedicada más 5,7 GiB de memoria compartida. Sin la cabeza MTP necesita aproximadamente 1,8 GiB menos.
- GPU recomendadas: AMD Radeon 8060S con partición dedicada de 32 GiB (Strix Halo, 64 GB de memoria unificada), que es el hardware donde se midió. El autor no probó una tarjeta discreta de 32 GB.
- Cabe en GPU de consumo: sí, en GPUs con 32 GB de VRAM o memoria unificada equivalente; el hermano de 3 bits necesita unos 31,4 GiB de pesos y no cabe en una tarjeta de 32 GB.
- Opciones de despliegue: llama.cpp (build oficial b11259/b11297 para Vulkan; fork `github.com/danielhanchen/llama.cpp`, rama `qwen4exp/mtp`, commit `6fcaa16`, necesario para la cabeza MTP); en ROCm se usó una build comunitaria `halo-box`. Opciones obligatorias: `-lm dio --lazy-mode on` para carga perezosa de la tabla de tokens.
- Latencia y throughput: 37,6 tok/s decode y 238,0 tok/s prefill con MTP n-max 2; 35,2 tok/s decode y 253,3 tok/s prefill con MTP n-max 3; ~24 tok/s decode sin especulación en Vulkan; 21,6 tok/s decode y 322 tok/s prefill en ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (perplejidad DE/EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura K352 IQ2_XS (este) | 139.175.502.720 totales (metadatos), 352/512 expertos | 32k en pruebas | 2,0681 / 1,8229 | swift-open-license-v1.0 | GGUF, 2 shards, 53,08 GiB |
| Swift 512 expertos IQ2_XS | Mismo base, 512/512 expertos | No disponible | 2,0605 / 1,8245 | No disponible | GGUF (modelo base de este build) |
| Sakura K352 3 bits (ya no disponible) | Mismo base, 352/512 expertos, ~3 bits | No disponible | 2,0514 / 1,8231 | No disponible | GGUF, ~31,4 GiB de pesos, no cabe en 32 GB |

La comparativa se limita a las variantes del mismo linaje documentadas en la model card; no se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una compilación comunitaria experimental, no una release oficial de Qwen ni de UkisAI; el autor la etiqueta explícitamente como "experimental".
- La poda de expertos elimina 160 de 512 expertos por capa; la selección se calibró solo en alemán e inglés, por lo que el rendimiento en otros idiomas puede degradarse de forma no medida.
- La cuantización a ~2,5 bits (IQ2_XS) implica pérdida de precisión; el autor señala que la perplejidad no permite separar esta compilación de las otras variantes (±1 %).
- Riesgo de alucinación no evaluado en la información disponible; las pruebas publicadas se limitan a puerta de idioma, perplejidad y tareas de código.
- La licencia `swift-open-license-v1.0` está etiquetada como `other`; no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el archivo `LICENSE` antes de un despliegue en producción.
- Requiere un fork específico de llama.cpp para la cabeza MTP; sin él, la velocidad cae a ~24 tok/s en Vulkan.
- Necesita `-lm dio --lazy-mode on` para no cargar en memoria la tabla de tokens por capa de 26,8 GiB; sin esa opción el requisito de memoria aumenta.
- En ROCm el modelo cabe en la memoria dedicada (unos 26 GiB), pero el hermano de 3 bits "colapsa" en esa configuración según el autor.
- El modelo solo declara alemán e inglés; no hay evidencia de capacidades multilingües adicionales ni de soporte de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF
- Colección Sakura Micro: https://huggingface.co/collections/webmp3/sakura-micro-6aba74331f2e996ba1268a92
- Overview de todas las builds Sakura Flash-Next: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Overview
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fine-tune y cuantización (UkisAI): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Fork de llama.cpp con soporte MTP: https://github.com/danielhanchen/llama.cpp (rama `qwen4exp/mtp`, commit `6fcaa16`)
