# Xiaoyangyangmiao/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Xiaoyangyangmiao y derivada del trabajo de cuantización y modificación de AtomicChat. Se trata de una variante "uncensored" obtenida mediante técnicas de abliteration (eliminación de las direcciones de rechazo en el espacio de activaciones), orientada a eliminar las negativas del modelo original a responder determinadas peticiones. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

El modelo base es un Qwen4 de 35B con arquitectura Mixture of Experts (MoE) y aproximadamente 3B de parámetros activos por token (de ahí el sufijo A3B), lo que lo sitúa en la gama de modelos eficientes en inferencia pese a su tamaño total. La ficha de Hugging Face reporta 26.817.024 parámetros en safetensors, un dato que entra en contradicción con la nomenclatura 35B del nombre y que debe tratarse con cautela; el repositorio ocupa 517,5 GB, coherente con múltiples builds GGUF de un modelo de decenas de miles de millones de parámetros.

La relevancia de esta publicación radica en que ofrece builds GGUF con cuantizaciones que van de 23 GB a 60 GB, pensadas para ejecución local en llama.cpp y en Atomic Chat, con una actualización v6 que incorpora una LoRA de reparación opcional. No obstante, el repositorio registra cero descargas y cero likes en el momento de la consulta, y el autor de la ficha no es el mismo que el autor original de la cuantización (AtomicChat), lo que conviene tener presente al evaluar su fiabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo base Qwen4 |
| Parámetros totales | 35B nominales (nombre); 26.817.024 reportados en safetensors (dato inconsistente) |
| Parámetros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0; además BF16, NVFP4 y FP8 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con aproximadamente 35B de parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso equivalente. El pipeline image-text-to-text indica que el modelo acepta entradas multimodales de imagen y texto, aunque la información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron fases de RLHF o DPO.

Sobre el modelo base, AtomicChat aplicó un proceso de abliteration para eliminar las respuestas de rechazo, generando la variante Uncensored. La versión v6 de los builds GGUF incorpora una actualización de los shared experts y una LoRA de reparación de rango 8, opcional, que se carga en tiempo de ejecución mediante el parámetro `--lora` de llama-server. Según la model card, esta combinación redujo el número de tokens de salida en un 19,1 % y el tiempo de finalización en un 17,1 % en 2.400 comparaciones pareadas; la precisión pasó de 2.025/2.400 (84,38 %) a 2.067/2.400 (86,13 %), y las generaciones que alcanzaban el límite de 2.048 tokens cayeron de 272 a 146. No se dispone de información sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Generación de código y resolución de problemas matemáticos, presumiblemente por herencia del modelo base; no confirmado con benchmarks en la información disponible.
- Modo sin censura: responde a peticiones que el modelo original rechazaría, según la prueba citada en la model card (el original rechazó 19 de 20 prompts dañinos; AD-IQ4_XS no rechazó ninguno).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Carga de una LoRA de reparación opcional para mejorar la calidad de salida y reducir la verbosidad.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterado frente a uno alineado, comparando tasas de rechazo y calidad de respuesta en conjuntos de prompts controlados.
- Evaluación de técnicas de abliteration: sirve como banco de pruebas para medir el impacto de la eliminación de direcciones de rechazo en la coherencia, la precisión y la verbosidad del modelo.
- Generación de texto creativo sin restricciones temáticas: útil en entornos de escritura donde el modelo base impondría negativas, con la salvedad de que la salida debe revisarse por posibles sesgos o contenido problemático.
- Inferencia local en llama.cpp: los builds GGUF de 23 a 60 GB permiten desplegar el modelo en estaciones de trabajo con GPU de gran memoria, sin depender de servicios en la nube.
- Procesamiento de documentos con imágenes: gracias al pipeline image-text-to-text, puede emplearse para extraer y describir información de capturas, diagramas o documentos escaneados, siempre que se valide su calidad multimodal.
- Experimentación con cuantizaciones extremas: los formatos IQ2 e IQ3 permiten estudiar el compromiso entre tamaño, velocidad y precisión en un MoE de 35B, con métricas de tokens generados y tiempo de finalización ya publicadas.
- Despliegue vía API: la model card menciona una vía de ejecución mediante API en aimlapi.com, útil para prototipado sin infraestructura propia.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos similares. Sí se publican métricas internas de la actualización v6 con la LoRA de reparación sobre 300 preguntas por formato:

| Formato | Tokens medios (antes → después) | Ahorro | Segundos medios (antes → después) | Ahorro | Correctas / 300 |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 765,7 → 601,9 | 21,4 % | 7,80 → 6,28 | 19,4 % | 243 → 251 |
| AD-IQ2_XS | 747,6 → 595,9 | 20,3 % | 7,59 → 6,21 | 18,2 % | 242 → 244 |
| AD-IQ3_S | 675,0 → 521,2 | 22,8 % | 6,87 → 5,44 | 20,8 % | 258 → 267 |
| AD-IQ4_XS | 646,7 → 523,2 | 19,1 % | 6,45 → 5,35 | 17,1 % | 256 → 259 |
| AD-Q4_K_M | 637,4 → 565,5 | 11,3 % | 6,31 → 5,73 | 9,3 % | 260 → 260 |
| AD-Q5_K_M | 655,2 → 517,0 | 21,1 % | 6,68 → 5,41 | 19,0 % | 256 → 264 |
| AD-Q6_K | 646,7 → 510,9 | 21,0 % | 6,58 → 5,33 | 18,9 % | 256 → 263 |
| Q8_0 | 648,5 → 553,5 | 14,7 % | 6,38 → 5,58 | 12,5 % | 254 → 259 |

## Requisitos de hardware

- VRAM estimada: entre 23 GB y 60 GB según la cuantización GGUF elegida, según la model card.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, un MoE de 35B en IQ4_XS requiere del orden de 20-25 GB de VRAM, lo que encaja en A100 40 GB, H100 80 GB o RTX 4090 24 GB en las cuantizaciones más pequeñas.
- GPU de consumo: las cuantizaciones IQ2 e IQ3 podrían caber en tarjetas de 24 GB como la RTX 4090, siempre que el modelo completo quepa en memoria o se use offloading a RAM; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (llama-server), Atomic Chat y API externa en aimlapi.com; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: la model card reporta tiempos medios de finalización de 5,3 a 6,3 segundos por respuesta en los distintos formatos, con una media de 510 a 602 tokens de salida; no se especifica el hardware empleado en esas mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF y safetensors en HF | Variante abliterada, builds de 23 a 60 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | HF oficial | Modelo original con alineación y rechazos |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo: según la prueba citada, AD-IQ4_XS no rechazó ninguno de 20 prompts dañinos, lo que supone un riesgo directo si se despliega sin filtros externos.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto; no debe usarse en aplicaciones de cara al público sin moderación adicional.
- El dato de parámetros en safetensors (26.817.024) contradice el nombre del modelo (35B) y el tamaño del repositorio (517,5 GB); conviene verificar la integridad de los pesos antes de usarlos en producción.
- El autor de esta ficha (Xiaoyangyangmiao) no coincide con el autor original de la cuantización (AtomicChat); el repositorio tiene cero descargas y cero likes, lo que reduce la trazabilidad y el soporte.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni benchmarks estándar, lo que dificulta evaluar su calidad frente a alternativas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Las métricas de rendimiento publicadas proceden del autor de la cuantización y no han sido verificadas de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xiaoyangyangmiao/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de la cuantización (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados públicos de la prueba de rechazos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Repositorio de Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- Ejecución vía API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
