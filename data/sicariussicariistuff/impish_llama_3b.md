# SicariusSicariiStuff/Impish_LLAMA_3B

## Resumen

Impish_LLAMA_3B es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario independiente SicariusSicariiStuff y publicado en Hugging Face en octubre de 2024. Está orientado principalmente a role-play, escritura creativa y generación de ficción, con un nivel de censura declarado por el autor como "medio-bajo" (5,5 sobre 10). No es un modelo de propósito general de nueva generación, sino un derivado especializado de un modelo base de 3.200 millones de parámetros.

El modelo parte de la arquitectura Llama 3.2 de Meta (transformer decoder-only denso) y hereda su ventana de contexto, aunque la model card no detalla explícitamente este dato. Su relevancia radica en que demuestra hasta dónde se puede llevar un modelo pequeño de 3B mediante un proceso de ajuste en tres fases con datasets diferenciados, obteniendo resultados que, según el autor, en ocasiones engañan a observadores haciéndoles creer que se trata de un modelo mucho mayor.

Se distribuye en formato safetensors en bfloat16, con un tamaño de repositorio de 6,4 GB, y existen cuantizaciones GGUF publicadas por el mismo autor. Es un modelo de nicho, con 173 descargas y 33 likes en el momento de la consulta, pensado para entusiastas del role-play más que para producción empresarial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 3.212.749.824 (3,2B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 3.2-3B-Instruct) |
| Tipos de cuantización | Original en FP16/BF16; GGUF estáticas publicadas por el autor |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (bfloat16); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Llama-3.2-3B-Instruct de Meta, por lo que conserva su arquitectura transformer decoder-only densa de 3.200 millones de parámetros. El entrenamiento se realizó en tres fases sobre aproximadamente 25 millones de tokens en total, según detalla el autor en la model card.

La primera fase consistió en un ajuste completo (FFT, full fine-tuning), la más larga, con un dataset cuyo objetivo declarado era doble: enseñar al modelo material nuevo y, deliberadamente, "confundirlo" para reducir su tendencia a reproducir "GPTismos" (giros lingüísticos característicos de modelos entrenados con RLHF de estilo asistente). La segunda fase empleó un QLoRA profundo con rango R=512 sobre un dataset completamente distinto, para "desconfundir" al modelo y evitar sobreajuste. La tercera y última fase aplicó otro QLoRA con R=128 sobre un tercer dataset, con el fin de cohesionar el comportamiento y conectar los conocimientos adquiridos. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto creativo: ficción, relatos y escritura creativa en inglés.
- Role-play multi-turno: es el uso principal declarado por el autor, con énfasis en personajes y narrativa inmersiva.
- Escritura de ficción y generación de historias (story generation).
- Tareas generales de asistente, según la etiqueta "all use cases" de la model card.
- Nivel de censura medio-bajo, lo que permite contenido que modelos más alineados rechazarían.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Role-play conversacional: el modelo está entrenado específicamente para mantener personajes y narrativa multi-turno, lo que lo hace adecuado para aplicaciones de entretenimiento conversacional y chatbots de personajes.
- Escritura creativa asistida: generación de relatos, diálogos y ficción en inglés, aprovechando el ajuste orientado a ficción y la reducción de "GPTismos" que el autor buscó deliberadamente.
- Generación de historias interactivas: motores de ficción interactiva o juegos de texto donde el modelo encarna un narrador o personaje con continuidad narrativa.
- Prototipado rápido en local: al ser un modelo de 3B, cabe en hardware de consumo, lo que permite experimentar con fine-tunes creativos sin infraestructura de servidor.
- Generación de contenido para juegos de rol de mesa: asistencia a narradores (game masters) para improvisar tramas, PNJ y descripciones.
- Investigación sobre ajuste fino: caso de estudio de un pipeline de tres fases (FFT + QLoRA R=512 + QLoRA R=128) sobre datasets diferenciados para modificar el estilo de un modelo pequeño.
- Experimentación con contenido menos censurado: para proyectos que requieren ficción adulta o temas que los modelos alineados estándar rechazan, dentro de los límites de la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una puntuación UGI (representada como imagen) y dos capturas de reseñas de usuarios, pero no se proporcionan valores numéricos de MMLU, HumanEval, GSM8K ni métricas comparables en formato texto.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 6,4 GB solo para pesos, más overhead de contexto y KV cache; en la práctica, en torno a 8 GB.
- Cuantizaciones GGUF: permiten ejecución en GPUs de consumo con 4-6 GB de VRAM según el nivel de cuantización (Q4, Q5, Q8).
- GPU recomendadas: cualquier GPU de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para BF16; GPUs profesionales (A100, H100) no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, y en configuraciones con menos VRAM usando GGUF cuantizado.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en BF16; también transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Impish_LLAMA_3B | 3,2B | No disponible | Inglés | llama3.2 | Role-play y ficción |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (según Meta) | Multilingüe | llama3.2 | Asistente general |
| Fine-tunes de rol de la comunidad sobre Llama 3.2 3B | 3,2B | Variable | Variable | llama3.2 | Role-play |

La comparación directa con alternativas específicas de la misma categoría (fine-tunes de rol sobre Llama 3.2 3B) no está disponible en la información proporcionada. El modelo base Llama-3.2-3B-Instruct es la referencia natural: Impish modifica el estilo y reduce la censura, a costa de un comportamiento menos predecible en tareas de asistente general.

## Limitaciones y advertencias

- Modelo de 3B parámetros: el propio autor advierte que "a veces se comporta justo como se esperaría de un modelo de 3B", con capacidad de razonamiento limitada frente a modelos mayores.
- Riesgo de alucinación: inherente a los modelos de este tamaño, especialmente en tareas factuales; no está orientado a precisión.
- Idiomas: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Censura reducida: el nivel declarado es medio-bajo (5,5/10), lo que implica que puede generar contenido sensible; requiere moderación en aplicaciones públicas.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de desplegarlo en producción.
- Entrenamiento con datasets no documentados en detalle: la model card no especifica la composición de los tres datasets, lo que dificulta evaluar sesgos.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Llama 3.2, hereda los sesgos del modelo base.
- Estabilidad: el proceso de entrenamiento por fases descrito por el autor (incluida una fase deliberada de "confusión") sugiere un comportamiento irregular en tareas fuera del role-play.
- Soporte y mantenimiento: proyecto individual, sin garantías de actualizaciones ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Impish_LLAMA_3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Cuantizaciones GGUF (referenciadas en la model card): https://huggingface.co/SicariusSicariiStuff/Im (enlace truncado en la información disponible)
- Página de apoyo del autor: https://ko-fi.com/sicarius
