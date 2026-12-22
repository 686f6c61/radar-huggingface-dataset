# OrneryD/Qwen4-35B-A3B-GSQ-RCO-Hybrid-TQ1-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Hybrid-TQ1-GGUF es una conversión experimental en formato GGUF de un derivado cuantizado de Qwen4-35B-A3B, un modelo de arquitectura MoE de la familia Qwen4 desarrollada por el equipo Qwen de Alibaba Cloud. El autor, OrneryD, parte de la versión Q2_K_XL de Abiray, que a su vez deriva de los trabajos de cuantización GSQ-RCO de ISTA-DASLab y de la variante sin censura de OpenUncensored. El objetivo concreto es reducir el consumo de memoria en GPU: la conversión sustituye 13 tensores de proyección descendente de expertos por codificación ternaria TQ1_0, logrando un ahorro medido de unos 1,12 GB en una Radeon VII a 8.192 tokens de contexto.

El modelo conserva íntegramente la arquitectura, el enrutado de expertos y la plantilla de chat del modelo original; no hay poda, reentrenamiento ni cambio de red. Los metadatos del Hub indican 56.376.690.560 parámetros totales, un repositorio de 36,0 GB (incluida una tabla n-gram Q8 de 21,76 GB mapeada en memoria) y licencia Apache 2.0. Se trata de un experimento comunitario sin revisión independiente, por lo que su idoneidad para producción, seguridad y equivalencia de razonamiento no están establecidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), sin cambios estructurales respecto al original |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, dato no confirmado en la información) |
| Longitud de contexto | No disponible en la model card; el benchmark se realizó a 8.192 tokens |
| Tipos de cuantizacion | Mezcla: IQ4_XS en la mayoría de tensores y TQ1_0 (ternario) en 13 tensores de expertos; tabla n-gram en Q8_0; caché KV q4_0 en la configuración probada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards, llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión de precisión mixta sobre un GGUF ya cuantizado. Concretamente, el primer shard modifica 13 tensores de proyección descendente de expertos, uno en cada capa par desde la 8 hasta la 32 inclusive, pasándolos de IQ4_XS a TQ1_0. El procedimiento de ajuste de escala, descrito por el autor, inicializa la escala en 1,5 veces la media del valor absoluto de los pesos y repite cinco veces la asignación de signos y la actualización de la escala; los pesos se almacenan como escala con signo o cero mediante el códec GGML TQ1_0. Los 13 tensores afectados representan 3.489.660.928 pesos escalares; el resto mantiene su codificación original. Los 912 nombres y formas de tensor, los metadatos del tokenizador y los ajustes de arquitectura coinciden con el modelo fuente.

No hubo entrenamiento nuevo, poda ni conversión a otra red. El autor aclara explícitamente que este GGUF no implementa el diseño recurrente de *Scalable MatMul-free Language Modeling* (arXiv:2406.02528) ni el entrenamiento de BitNet b1.58 (arXiv:2402.17764), pese a las etiquetas arxiv presentes en el repositorio. El segundo shard es la tabla n-gram Q8_0 sin modificar de ISTA-DASLab, de 21,76 GB, que se mapea en memoria durante la carga.

## Capacidades

- Generación de texto conversacional en formato chat (plantilla Jinja del modelo original).
- Razonamiento y respuestas de varios pasos: la model card menciona pruebas de "thinking" (etiquetas think) con resultados de 3/3 en el conjunto reducido.
- Resolución de preguntas cortas y tareas sintéticas de aritmética, comparación de fracciones, ordenación y estado histórico (con fallos documentados en estas tres últimas).
- Soporte de decodificación con caché KV cuantizada (q4_0) y flash attention en llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes, visión o audio: no disponibles en la información proporcionada; la model card indica "Text only".

## Casos de uso

- Inferencia local en GPU de gama alta con VRAM limitada: el ahorro de 1,12 GB permite ejecutar el modelo a 8.192 tokens de contexto en una Radeon VII de 16 GiB, un escenario donde la versión Q2_K_XL original queda al límite.
- Experimentación con cuantización ternaria en llama.cpp: sirve como banco de pruebas reproducible para evaluar el impacto de TQ1_0 en tensores de expertos MoE, con código de conversión y ajuste de escala publicado.
- Evaluación comparativa de degradación de calidad: el repositorio incluye prompts y procedimiento para medir si la conversión selectiva mantiene la precisión del original en tareas cortas.
- Servidor de chat local con `llama-server`: la configuración documentada (Vulkan, `-ngl 99`, `-fa on`, caché q4_0, un slot) permite desplegar una API compatible con endpoints en una estación de trabajo.
- Investigación sobre derivados sin censura: al partir de una variante abliterated, puede usarse para estudiar el comportamiento de rechazo en modelos abiertos, siempre con las advertencias de seguridad correspondientes.
- Reproducción de mediciones de memoria y velocidad: el protocolo detallado (muestreo cada 100 ms, tres decodificaciones en caliente de 48 tokens, muestreo greedy) permite replicar los resultados en hardware equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta únicamente mediciones de memoria y velocidad en una Radeon VII 16 GiB (Ryzen 5 3600, 16 GiB RAM, Ubuntu 24.04, Vulkan RADV, un slot):

| Ejecución (en orden) | Archivo principal (GB) | Pico en placa (GB) | Tokens/s | Respuestas cortas /8 | Thinking /3 |
|---|---:|---:|---:|---:|---:|
| Q2_K_XL original | 15,39 | 14,71 | 51,98 | 7 | 3 |
| Prueba TQ1 amplia (rechazada) | 8,19 | 8,53 | 33,30 | 0 | 0 |
| TQ1 selectiva (esta versión) | 14,27 | 13,59 | 50,78 | 7 | 3 |
| Q2_K_XL repetida | 15,39 | 14,71 | 55,29 | 7 | 3 |

En 16 preguntas adicionales, la versión selectiva obtuvo 13 aciertos en primera línea frente a 12 del original; leyendo las respuestas, ambas lograron 13 sustantivamente correctas. El autor advierte que son pruebas sintéticas pequeñas y que no justifican afirmaciones generales de calidad, velocidad, contexto largo ni paridad completa de benchmarks.

## Requisitos de hardware

- VRAM estimada: 13,59 GB de pico medido en placa para esta conversión a 8.192 tokens de contexto, frente a 14,71 GB del Q2_K_XL original.
- GPU probada: AMD Radeon VII 16 GiB con Vulkan RADV en Linux.
- GPU recomendadas: no disponibles en la información; por el consumo medido, se necesita al menos 16 GB de VRAM para la configuración documentada, y el autor indica que la carga del modelo, la caché de páginas del sistema operativo y contextos más largos requieren planificación de capacidad aparte.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (Radeon VII confirmada); no hay datos para otras.
- Despliegue: llama.cpp (build con soporte Qwen4exp, split files y TQ1_0; probado con b13145, commit efa8709c5), mediante `llama-server`. Solo se pasa el primer shard al servidor; este localiza el segundo por nombre.
- Latencia y throughput: 50,78 tokens/s de mediana en decodificaciones en caliente de 48 tokens con muestreo greedy; el tráfico de host, el prefill y la carga en frío quedan fuera de esa métrica.
- Almacenamiento: 36,03 GB de descarga total en unidades decimales, incluida la tabla n-gram Q8 de 21,76 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (TQ1 selectiva) | 56,4B totales | No disponible (probado a 8K) | 50,78 tok/s, 13,59 GB pico | Apache 2.0 | GGUF en HF |
| Q2_K_XL original (Abiray) | 56,4B totales | No disponible (probado a 8K) | 51,98-55,29 tok/s, 14,71 GB pico | Apache 2.0 | GGUF en HF |
| Prueba TQ1 amplia (rechazada) | 56,4B totales | No disponible | 33,30 tok/s, 8,53 GB pico, 0/8 respuestas cortas | Apache 2.0 | No publicada |
| ISTA-DASLab GSQ-RCO | No disponible | No disponible | No disponible | No disponible | GGUF en HF |

La comparativa se limita a las variantes del mismo linaje presentes en la información; no hay datos de modelos externos comparables.

## Limitaciones y advertencias

- Modelo experimental sin revisión independiente: el autor declara explícitamente que la seguridad, la idoneidad para despliegue y la equivalencia de razonamiento no están establecidas.
- Derivado "uncensored/abliterated": los autores upstream modificaron el comportamiento de rechazo, lo que implica riesgos de contenido inapropiado y de sesgos no evaluados.
- La prueba TQ1 amplia (más agresiva) degradó por completo las respuestas cortas (0/8); la selectiva conserva 7/8 pero no hay garantía de generalización.
- Decodificación ligeramente más lenta que el original (50,78 frente a 51,98-55,29 tok/s).
- Solo texto; sin capacidades multimodales ni tool calling documentadas.
- Idiomas soportados no disponibles.
- La revisión del modelo fuente de Abiray (b2c89d159ad8c9b0a93b8b33866d821332442d23) no se pudo resolver en el Hub actual y el archivo con el mismo nombre tiene un digest distinto; el autor documenta el SHA-256 del primer shard utilizado localmente.
- Requiere un build específico de llama.cpp con soporte Qwen4exp, split files y TQ1_0; no funciona con versiones antiguas.
- Licencia Apache 2.0 para la redistribución, sin aval implícito de los autores upstream.
- Errores documentados en el conjunto de prueba: comparación de fracciones, ordenación, contradicciones y preguntas de estado histórico.

## Enlaces

- Hugging Face: https://huggingface.co/OrneryD/Qwen4-35B-A3B-GSQ-RCO-Hybrid-TQ1-GGUF
- Modelo base (Abiray): https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram Q8 (shard 2): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/38e9fe264223145a2c0b52e77d569da0a1161e9f/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
- llama.cpp (commit probado): https://github.com/ggml-org/llama.cpp/tree/efa8709c5
- Códec TQ1_0: https://github.com/ggml-org/llama.cpp/blob/efa8709c5/ggml/src/ggml-quants.c
- Paper Scalable MatMul-free Language Modeling: https://arxiv.org/abs/2406.02528
- Paper BitNet b1.58: https://arxiv.org/abs/2402.17764
