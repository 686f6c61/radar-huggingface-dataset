# staccs/QwQ-32B-lecore-GGUF

## Resumen

QwQ-32B-lecore-GGUF es una compilación de cuantizaciones GGUF del modelo Qwen/QwQ-32B, desarrollada por el usuario staccs (Jarett Dunn) y publicada bajo licencia Apache 2.0. El modelo base QwQ-32B es un transformer denso de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) creado por el equipo Qwen, orientado a razonamiento explícito y resolución de problemas matemáticos y lógicos. Esta versión no introduce reentrenamiento ni ajuste fino: solo aplica cuantización sobre los pesos originales en bf16.

El repositorio ofrece dos archivos principales: una cuantización estándar Q4_K_M de llama.cpp (19,85 GB) y una mezcla por tensor denominada "lecore-mix" (13,11 GB) que asigna a cada capa lineal el tipo K-quant GGUF correspondiente a los bits medidos por la herramienta leCore según el daño KL estimado (2→Q2_K, 3→Q3_K, 4→Q4_K, 8→Q8_0). Los embeddings y la capa de salida siguen la asignación de la exportación MLX del mismo autor.

La relevancia de esta ficha reside en que permite ejecutar un modelo de razonamiento de 32B en hardware de consumo (por ejemplo, un Mac de 36 GB) mediante llama.cpp, Ollama o LM Studio, con una pérdida de calidad medida y acotada. La model card incluye además un aparato retórico y técnico (Qwencoin, Leanify/1, QWork/1) que no forma parte de los pesos del modelo y debe tratarse como material ajeno a las capacidades reales del LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/QwQ-32B) |
| Parámetros totales | 32.763.876.352 (32,8B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (stock llama.cpp); lecore-mix con K-quants por tensor: Q2_K, Q3_K, Q4_K, Q8_0 |
| Idiomas soportados | en (según metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 36,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/QwQ-32B, un transformer denso de 32,8B parámetros publicado por el equipo Qwen. Esta compilación no modifica la arquitectura ni realiza entrenamiento adicional: la model card indica explícitamente "zero fine-tuning" y "Only quantization was done here: no retraining". Por tanto, no hay datos propios sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la información disponible; esos detalles corresponden a la model card original de Qwen/QwQ-32B, que no se incluye aquí.

La innovación técnica de esta compilación es la asignación de bits por tensor según la herramienta leCore, que mide el daño KL de cada capa lineal y elige el K-quant GGUF correspondiente (Q2_K, Q3_K, Q4_K o Q8_0). El archivo resultante pesa 13,11 GB frente a los 19,85 GB del Q4_K_M estándar. La model card advierte que algunos anchos de tensor no son múltiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible para esos tensores, y que los números del mix GGUF se acercan pero no son idénticos a los de la exportación MLX. Los pesos base permanecen sin modificar (0 bits base modificados) y son compatibles con cargadores estrictos de vLLM, SGLang y Transformers.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento explícito y resolución de problemas matemáticos y lógicos, herencia del modelo base QwQ-32B.
- Generación de código, aunque no se detalla soporte específico de tool calling en la información disponible.
- Ejecución local en llama.cpp, Ollama y LM Studio mediante GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: los metadatos solo declaran inglés (en); no se confirma soporte de otros idiomas en esta compilación.
- No se documentan capacidades de visión, audio, agentes multi-paso ni modo thinking explícito en la información proporcionada.

## Casos de uso

- Asistente de razonamiento en local: desplegar el archivo lecore-mix (13,11 GB) en un Mac de 36 GB o en una GPU con 16 GB de VRAM para resolver problemas matemáticos y lógicos sin conexión, aprovechando la reducción de tamaño frente al Q4_K_M estándar.
- Prototipado con Ollama: usar `ollama run hf.co/staccs/QwQ-32B-lecore-GGUF:Q4_K_M` para tener un endpoint conversacional listo en minutos, útil para pruebas de prompts y evaluación cualitativa antes de invertir en infraestructura mayor.
- Evaluación de cuantizaciones: comparar el rendimiento del mix lecore frente al Q4_K_M estándar en tareas propias (MMLU, GSM8K u otras) para decidir qué archivo usar en producción según el equilibrio tamaño/calidad.
- Generación de código asistida en estaciones de trabajo: integrar el modelo en LM Studio o llama.cpp para autocompletado y explicación de fragmentos en entornos sin GPU de datacenter, aceptando la latencia de un modelo de 32B cuantizado.
- Investigación en eficiencia de cuantización: usar los pesos y la metodología leCore como referencia reproducible para estudiar asignación de bits por tensor y su impacto en benchmarks de razonamiento.
- Educación y experimentación: ejecutar un modelo de razonamiento de 32B en hardware de consumo para demostraciones docentes o talleres, donde el coste de infraestructura es un factor limitante.

## Benchmarks y rendimiento

Datos de la model card, ejecutados con lm-eval-harness 0.4.9 sobre los pesos publicados dequantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 77,2% | 79,0% | 50,0% |
| stock 3-bit affine, group 64 (simulado) | 75,3% | 79,0% | 48,0% |

No se han publicado en la información disponible resultados del archivo Q4_K_M estándar ni comparaciones con el modelo base en bf16.

## Requisitos de hardware

- VRAM estimada: el archivo lecore-mix (13,11 GB) requiere al menos ~14–16 GB de memoria unificada o VRAM para cargarse con holgura; el Q4_K_M (19,85 GB) requiere ~20–22 GB.
- GPU recomendadas: RTX 4090 (24 GB) para el Q4_K_M; RTX 4080/4070 Ti Super (16 GB) o Mac con 36 GB de memoria unificada para el lecore-mix.
- Cabe en GPU de consumo: sí, en RTX 4090 para Q4_K_M y en GPUs de 16 GB o Mac de 36 GB para lecore-mix.
- Opciones de despliegue: llama.cpp (`llama-cli -hf staccs/QwQ-32B-lecore-GGUF`), Ollama (`ollama run hf.co/staccs/QwQ-32B-lecore-GGUF:Q4_K_M`), LM Studio (buscador de modelos). La model card menciona compatibilidad con vLLM, SGLang y Transformers para los pesos base sin modificar, no para los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| QwQ-32B-lecore-GGUF (este repo) | 32,8B | no disponible | Apache 2.0 | GGUF | Cuantización lecore-mix y Q4_K_M |
| Qwen/QwQ-32B (base) | 32,8B | no disponible | Apache 2.0 | safetensors (bf16) | Modelo original sin cuantizar |
| staccs/QwQ-32B-lecore-mlx | 32,8B | no disponible | Apache 2.0 | MLX | Exportación para Apple Silicon, 13,01 GB, con números de perplejidad medidos |
| staccs/QwQ-32B-lecore-hrr | 32,8B | no disponible | Apache 2.0 | gated-HRR | 2,8 MB, puertas auxiliares, no es un LLM completo |

No se dispone de datos de benchmarks del modelo base QwQ-32B ni de otras cuantizaciones comparables en la información proporcionada, por lo que la comparación de rendimiento se limita a la tabla de la sección anterior.

## Limitaciones y advertencias

- Solo se declara soporte de inglés en los metadatos; el uso en castellano u otros idiomas no está garantizado por esta compilación.
- La cuantización introduce pérdida de calidad medible: el mix lecore obtiene 77,2% en MMLU frente a un 3-bit affine simulado de 75,3%, pero no hay comparación con bf16 en la información disponible.
- Algunos tensores del mix no tienen anchos múltiplos de 256, por lo que llama.cpp puede sustituir el tipo por uno compatible, alterando el comportamiento esperado respecto a la asignación leCore original.
- La model card incluye afirmaciones sobre Qwencoin, Leanify/1, QWork/1 y "warrants" criptográficos que no forman parte de los pesos del LLM; no deben interpretarse como capacidades del modelo.
- Riesgo de alucinación inherente a un LLM de 32B, agravado por la cuantización en capas de baja precisión (Q2_K, Q3_K).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/QwQ-32B y las condiciones de atribución.
- No se documentan límites de contexto, sesgos conocidos ni restricciones adicionales en la información proporcionada.
- El repositorio tiene 0 likes y 825 descargas, por lo que la validación comunitaria es escasa; conviene evaluar los pesos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/QwQ-32B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- Licencia del modelo base: https://huggingface.co/Qwen/QwQ-32B/blob/main/LICENSE
- Exportación MLX: https://huggingface.co/staccs/QwQ-32B-lecore-mlx
- Exportación gated-HRR: https://huggingface.co/staccs/QwQ-32B-lecore-hrr
- Colección Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Leanify/1 Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Dataset de muestras: https://huggingface.co/datasets/staccs/leanify-1-samples
- Código fuente: https://github.com/staccdotsol/qwencoin
- Perfil del autor: https://huggingface.co/staccs
