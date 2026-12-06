# RolanDorisTech/Qwen3.8-2B-Distill-MLX-4bit

## Resumen

Qwen3.8-2B-Distill-MLX-4bit es una versión cuantizada en formato MLX del modelo empero-ai/Qwen3.8-2B-Distill, un destilado comunitario de Qwen/Qwen3.8-2.4T-A95B adaptado a la arquitectura Qwen3.5. Lo publica RolanDorisTech, un creador de contenido centrado en inferencia local en Apple Silicon, y está pensado exclusivamente para ejecutarse con el framework MLX de Apple (mlx-lm, oMLX, LM Studio, mlx-swift). No es un modelo oficial de Alibaba ni de Qwen: es una destilación de terceros sobre la que se ha aplicado una cuantización de 4 bits con asignación dinámica de precisión por capa.

El modelo cuenta con 1.881.825.088 parámetros reales (aproximadamente 1,88 mil millones), un tamaño de repositorio de 1,1 GB y una ventana de contexto nativa de 262.144 tokens, según la model card del autor. La cuantización empleada es oQ4e (oQ con ponderación de importancia de activaciones, tipo imatrix), que asigna más bits a las capas sensibles (embeddings, lm_head, primeros y últimos bloques) y menos a las tolerantes, en lugar de aplicar un presupuesto uniforme de 4 bits.

Su relevancia es práctica: permite ejecutar un modelo de razonamiento con etiquetas think y contexto largo en un Mac con memoria unificada modesta. El autor reporta 118,6 tokens por segundo y un pico de 1,241 GB de memoria en un M1 Max de 64 GB. La licencia es Apache-2.0, lo que facilita el uso comercial, aunque la procedencia del destilado conviene verificarla antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3.5 (arquitectura Qwen/Qwen3.5-2B) |
| Parámetros totales | 1.881.825.088 (~1,88 mil millones) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | oQ4e (4 bits mixto con ponderación de importancia de activaciones); la familia incluye también oQ5e, oQ6e y oQ8e en otras tallas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (compatible con mlx-lm, oMLX, LM Studio y mlx-swift) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-2B, un transformer denso de aproximadamente 1,88 mil millones de parámetros. El modelo base, empero-ai/Qwen3.8-2B-Distill, es una destilación comunitaria de Qwen/Qwen3.8-2.4T-A95B (un modelo MoE de gran escala) hacia esa arquitectura pequeña, entrenada con aproximadamente 30.000 trazas de razonamiento según la tabla de la familia publicada por el autor. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla si el destilado conserva el modo thinking del modelo profesor.

La innovación técnica de esta publicación no está en el entrenamiento sino en la cuantización. El método oQ mide la sensibilidad real de cada capa al error de cuantización con datos de calibración y reparte el presupuesto de bits de forma no uniforme; oQe añade una pasada de calibración de importancia de activaciones (imatrix) que pondera el error por canal según su relevancia durante la calibración. El autor documenta que, en una prueba MMLU de 300 muestras sobre Qwen3.5-35B-A3B, oQ a 2 bits alcanzó un 64,0 % frente al 14,0 % de la cuantización uniforme de mlx-lm, y a 3 bits un 85,0 % frente al 76,3 %. Esos números documentan el método, no la calidad de este modelo concreto, y el propio autor lo advierte.

## Capacidades

- Generación de texto y razonamiento con etiquetas think, heredadas de la plantilla de chat de Qwen3 incluida en el repositorio (chat_template.jinja).
- Razonamiento multi-paso orientado a trazas de destilación: el modelo base se entrenó sobre aproximadamente 30.000 trazas de razonamiento.
- Generación de código y matemáticas: capacidad esperable por la familia Qwen3.5, aunque no hay evaluaciones publicadas que la cuantifiquen para este destilado.
- Contexto largo: hasta 262.144 tokens nativos, útil para documentos extensos y conversaciones multi-turno prolongadas.
- Compatibilidad con el ecosistema MLX: mlx-lm, oMLX, LM Studio y mlx-swift.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor no declara idiomas soportados.
- Visión y audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con mlx-lm o LM Studio en un portátil Apple Silicon para tareas de redacción, resumen y preguntas y respuestas sin conexión, aprovechando el pico de 1,241 GB reportado en M1 Max.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden analizar contratos, informes o bases de código completas en una sola pasada, algo inviable en modelos de 2B con ventanas de 8K o 32K.
- Razonamiento paso a paso en local: usar las etiquetas think para obtener cadenas de razonamiento en tareas de lógica, matemáticas básicas o depuración, útil cuando no se puede enviar datos a la nube.
- Prototipado de agentes y pipelines: servir el modelo con mlx-lm como backend ligero para probar flujos multi-paso antes de escalar a modelos mayores, gracias a su baja huella de memoria.
- Educación y experimentación: estudiar el efecto de la cuantización dinámica comparando esta variante oQ4e con la oQ8e de la misma familia (1,9 GB) sobre las mismas preguntas.
- Generación de código asistida en el editor: integrar el modelo mediante mlx-swift en una aplicación macOS nativa para autocompletado y explicación de fragmentos, con latencia baja gracias a los 118,6 tok/s medidos.
- Filtrado y clasificación de texto a gran escala: procesar lotes de documentos en local con un modelo de 1,1 GB que cabe holgadamente en memoria unificada, reduciendo costes frente a APIs.

## Benchmarks y rendimiento

La model card indica explícitamente que los benchmarks de precisión (MMLU, GSM8K, HumanEval, etc.) se publicarán en una futura actualización y que aún no están disponibles. Los únicos datos medidos son de rendimiento de inferencia, obtenidos por el autor en un M1 Max de 64 GB:

| Métrica | Valor | Condiciones |
|---|---|---|
| Throughput | 118,6 tok/s | M1 Max 64 GB, 4 bits oQe |
| Pico de memoria | 1,241 GB | M1 Max 64 GB, 4 bits oQe |
| Tamaño en disco | 1,1 GB | Repositorio completo |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,24 GB de pico en inferencia según la medición del autor, más el overhead del runtime MLX; el repositorio ocupa 1,1 GB en disco.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4 y sus variantes Pro, Max y Ultra), ya que MLX no soporta GPU NVIDIA ni AMD de forma nativa.
- Cabe en cualquier Mac con Apple Silicon: incluso los modelos con 8 GB de memoria unificada pueden ejecutarlo con holgura.
- Opciones de despliegue: mlx-lm (CLI y API de Python), oMLX, LM Studio y mlx-swift. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión previa a otro formato.
- Latencia y throughput: 118,6 tok/s medidos en M1 Max de 64 GB; no hay datos para otros chips.
- Parámetros de muestreo sugeridos por el autor: temperatura 0,6, top-p 0,95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-2B-Distill-MLX-4bit (este) | ~1,88B | 262.144 | oQ4e, 1,1 GB | Apache-2.0 | MLX safetensors | Hugging Face, 82 descargas |
| Qwen3.8-2B-Distill-MLX-8bit (misma familia) | ~1,88B | 262.144 | oQ8e, 1,9 GB | Apache-2.0 | MLX safetensors | Hugging Face |
| empero-ai/Qwen3.8-2B-Distill (base) | ~1,88B | no disponible | pesos completos | no disponible | safetensors | Hugging Face |
| Qwen3.8-4B-Distill-MLX-4bit (misma familia) | ~4B | no disponible | oQ4e, 2,3 GB | Apache-2.0 | MLX safetensors | Hugging Face |

La comparación más directa es con la variante oQ8e de la misma familia: duplica el tamaño (1,9 GB) a cambio de mayor fidelidad de pesos, sin cambiar contexto ni licencia. Frente al modelo base sin cuantizar, esta versión sacrifica precisión a cambio de un tercio del espacio y de la posibilidad de ejecutarse en Macs básicos. No hay datos públicos de calidad que permitan comparar el rendimiento real frente a alternativas de otros formatos.

## Limitaciones y advertencias

- No es un modelo oficial de Alibaba ni de Qwen: es una destilación comunitaria de terceros, con el riesgo de fidelidad que ello implica respecto al modelo profesor.
- No se han publicado benchmarks de calidad (MMLU, GSM8K, HumanEval); no hay evidencia cuantitativa de su rendimiento más allá de la velocidad.
- La cuantización a 4 bits introduce pérdida de precisión inevitable, especialmente en tareas de razonamiento matemático y código; el propio autor reconoce que capas como lm_head y los embeddings son sensibles.
- Riesgo de alucinación: un modelo de 1,88B parámetros destilado tiende a inventar hechos con más frecuencia que modelos mayores; conviene verificar sus salidas en aplicaciones críticas.
- Idiomas soportados no declarados: no hay garantía de calidad en castellano ni en otros idiomas distintos del inglés o el chino.
- Dependencia total del ecosistema Apple: no se puede ejecutar en GPU NVIDIA, AMD ni en CPU x86 sin conversión, lo que limita su uso en servidores.
- El contexto de 262.144 tokens es el nativo del modelo base; no se ha verificado que la cuantización preserve la calidad en ventanas extremas, y el coste de atención crece con la longitud.
- La licencia Apache-2.0 se hereda del modelo base declarado, pero la cadena de procedencia del destilado (empero-ai) no está verificada en la información disponible; conviene revisarla antes de uso comercial.
- El repositorio tiene solo 82 descargas y 0 likes: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolanDorisTech/Qwen3.8-2B-Distill-MLX-4bit
- Modelo base del destilado: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
- Documentación del método oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Paper de SqueezeLLM (arXiv:2306.07629): https://arxiv.org/abs/2306.07629
- Documentación de imatrix en LLM Compressor (vLLM): https://docs.vllm.ai/projects/llm-compressor/en/latest/examples/imatrix/
- Canal del autor en YouTube: https://www.youtube.com/@RolanDorisTech
