# nvelkur/qwen3-stem-f16.gguf

## Resumen

Qwen3-Stem es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario nvelkur en Hugging Face y distribuido en formato GGUF F16. El modelo ha sido adaptado mediante LoRA para actuar como tutor de STEM paso a paso, explicando conceptos de matemáticas y ciencias a nivel de secundaria y bachillerato en un estilo accesible para estudiantes, e incluyendo siempre un diagrama ASCII dentro de un bloque de código.

La adaptación se realizó sobre un corpus sintético de diálogos de tutoría estilo Khan Academy, generado a partir del corpus HuggingFaceTB/cosmopedia (configuración `khanacademy`) y destilado con el propio modelo base. Tras el ajuste fino, los adaptadores LoRA se fusionaron en el modelo base y el resultado se convirtió a GGUF v3 con tensores F16 (8,05 GB), lo que permite ejecutarlo localmente con llama.cpp, Ollama y runtimes compatibles.

Es relevante ahora porque ofrece una alternativa ligera (~4.000 millones de parámetros), de licencia Apache 2.0 y ejecutable en hardware de consumo, especializada en tutoría educativa con salida estructurada (explicación más diagrama). No obstante, carece de benchmarks formales y su contexto de entrenamiento se limitó a 1.024 tokens, por lo que su uso debe validarse antes de llevarlo a producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso), 36 capas, hidden size 2560, feed-forward 9728, 32 cabezas de atención con 8 cabezas KV, head dim 128 |
| Parametros totales | ~4,0B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en arquitectura; entrenado y evaluado solo hasta 1.024 tokens |
| Tipos de cuantizacion | F16 (release principal); no se publican cuantizaciones Q4/Q8 en esta ficha |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF v3, tensores F16 (normas F32), 398 tensores; 8,05 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507: un transformer denso de 36 capas con atención de 32 cabezas (grupos KV de 8 cabezas), hidden size de 2560, dimensión de feed-forward de 9728 y RoPE base de 5.000.000, con vocabulario de 151.936 tokens (tokenizador Qwen2 BPE) y tokens especiales BOS/PAD 151643 y EOS 151645. No es un modelo MoE ni híbrido: todos los ~4.000 millones de parámetros están activos en cada paso.

El entrenamiento consta de dos fases. Primero, destilación sintética: extractos de lecciones (primeros 1.200 caracteres) de cosmopedia `khanacademy` se pasaron al modelo base Qwen3-4B-Instruct-2507 (cuantizado a 4 bits en MLX) en lotes de 8, con temperatura 0,3 y máximo de 420 tokens nuevos, para generar una pregunta de estudiante y una respuesta paso a paso con diagrama ASCII. Se descartaron las salidas sin `QUESTION:`, `ANSWER:` o bloque de código, obteniendo 2.000 conversaciones de entrenamiento y 200 de validación. Segundo, ajuste LoRA con `mlx_lm.lora` sobre base MLX a 4 bits: rango 8, dropout 0,0, escala 20,0, 16 capas adaptadas, 400 iteraciones, batch size 1, learning rate 1e-4 con Adam, longitud máxima de secuencia 1.024, seed 0 y checkpoints en los pasos 200 y 400. Finalmente, los adaptadores se fusionaron en el modelo base (checkpoint `qwen3-stem-fused-fp16`, config en bfloat16) y se convirtieron a GGUF F16. No se empleó RLHF ni DPO; la calidad depende de la destilación sintética del modelo base. La model card indica que no se usan etiquetas think.

## Capacidades

- Generación de texto en inglés con estilo de tutoría paso a paso para preguntas de matemáticas, ciencias y temáticas STEM afines.
- Explicación estructurada de conceptos y respuestas para estudiantes de secundaria y primeros cursos de bachillerato.
- Generación obligatoria de un diagrama ASCII dentro de un bloque de código ```` ```text ```` para visualizar el concepto.
- Conversación de un solo turno o multi-turno corto mediante plantilla de chat ChatML de Qwen3 (`<|im_start|>` / `<|im_end|>`).
- Adherencia a un prompt de sistema fijo de tutor de Khan Academy, con el que se entrenó.
- Capacidades multilingües: solo inglés; no se reportan capacidades multilingües.
- Soporte de tool calling / function calling: no disponible (la model card lo incluye explícitamente en usos fuera de alcance).
- Soporte de agentes y razonamiento multi-paso: no disponible; se limita a explicaciones paso a paso dentro de una respuesta.
- Visión, audio y modo thinking: no disponibles.

## Casos de uso

- Tutorización matemática local en el aula: el modelo explica operaciones como sumas con recta numérica en pasos y añade un diagrama ASCII, lo que permite proyectar o distribuir respuestas sin conexión y sin costes de API.
- Generación de material didáctico para profesores: a partir de un enunciado, produce una explicación graduada y un esquema ASCII que puede reutilizarse en hojas de ejercicios o apuntes.
- Asistente de estudio de ciencias en escritorio: desplegado con llama-server u Ollama, responde dudas de nivel medio sobre lecciones de cosmopedia con las que fue entrenado, manteniendo un formato consistente de pregunta/respuesta.
- Prototipos de aplicación educativa en portátil: al ocupar solo 8,05 GB en F16 y poder cuantizarse para GPU de consumo, sirve para validar UX de tutoría, prompts y formatos antes de invertir en modelos mayores.
- Banco de pruebas de destilación sintética: investigadores pueden evaluar hasta dónde llega la imitación de un modelo base por LoRA con 2.000 ejemplos y qué errores se amplifican, por ejemplo fallos confidentes en diagramas.
- Evaluación comparativa de cuantizaciones en llama.cpp: la variante F16 sirve como referencia de precisión para estudiar pérdida de calidad al convertir a Q4/Q8 en tareas de tutoría estructurada.
- Filtro de formateo de respuestas: al estar entrenado para incluir siempre un bloque de código, puede usarse como generador de salidas con separación clara entre explicación y esquema visual en pipelines de contenido educativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ejecutaron evaluaciones en MMLU, GSM8K ni otros benchmarks estándar de STEM, y que el conjunto de validación (200 ejemplos) solo se usó para monitorizar la pérdida durante el entrenamiento. No se reportan cifras de pérdida ni de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 8,05 GB de pesos más memoria para el contexto (la ventana de trabajo recomendada es de 1.024 a 2.048 tokens). En cuantizaciones Q4 o Q8, no publicadas en esta ficha, el espacio bajaría a unos 2,5–4,5 GB aproximadamente según el tipo.
- GPU recomendadas: A100, H100, L40S o RTX A6000 para servidores; el modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 10–16 GB o más en F16 (p. ej., RTX 3080 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); en 8 GB exactos habría que recurrir a cuantizaciones menores no publicadas aquí.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama mediante Modelfile, y runtimes compatibles con GGUF v3. TGI y vLLM no se mencionan en la información disponible para formato GGUF de este release.
- Parámetros de muestreo sugeridos en los metadatos GGUF: `top_k = 20`, `top_p = 0,8`, `temperature = 0,7`; los scripts de referencia usaron temperaturas más bajas (0,2–0,3).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-Stem (nvelkur) | ~4,0B | 262.144 en arquitectura; entrenado a 1.024 | Apache 2.0 | GGUF F16 (8,05 GB) | Ajuste LoRA para tutoría STEM en inglés con diagramas ASCII; sin benchmarks publicados |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,0B | 262.144 | Apache 2.0 | safetensors (y GGUF de terceros) | Modelo instructivo generalista; no especializado en tutoría ni en formato diagrama ASCII; no disponible comparación cuantitativa con el derivado |
| Modelos gratuitos de STEM de otros autores | no disponible | no disponible | no disponible | no disponible | No se dispone de resultados verificables en la información proporcionada |

Comparar rendimiento numérico con alternativas no es posible porque el modelo no publica evaluaciones y la búsqueda web no devolvió información relevante sobre modelos comparables (los resultados obtenidos no guardan relación con el tema).

## Limitaciones y advertencias

- Datos de entrenamiento sintéticos: las respuestas objetivo las generó el propio modelo base a partir de extractos de lecciones, por lo que hereda sus errores y sesgos y puede reforzar explicaciones confiadas pero incorrectas, incluidos diagramas erróneos.
- Conjunto de datos pequeño y estrecho: 2.000 ejemplos de lecciones de Khan Academy; la cobertura fuera de esa distribución y de material avanzado es limitada.
- Contexto real de trabajo corto: aunque la arquitectura soporta 262.144 tokens, el ajuste se hizo con secuencias de 1.024 tokens; usos de contexto largo no están soportados y deben evitarse.
- Solo inglés: no hay capacidades multilingües; las consultas en castellano quedan fuera de la distribución de entrenamiento.
- Diagramas ASCII potencialmente toscos o incorrectos: la model card advierte de que pueden ser rudos; conviene verificarlos antes de usarlos en material educativo.
- Sin soporte de tool calling ni de agentes: la model card lo engloba en usos fuera de alcance.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y aviso de licencia; hereda restricciones del modelo base.
- Fuera de alcance: asesoramiento médico, legal o financiero de alto impacto y cálculos de ingeniería profesional sin verificación.
- Ausencia de validación formal: al no haber benchmarks ni métricas de retención, la calidad debe validarse con prompts propios antes de cualquier despliegue en producción; el número de descargas y likes registrado era 0 en el momento de la publicación.
- Prompt de sistema fijo: el modelo fue ajustado con un mensaje de sistema concreto de tutor de Khan Academy; desviarse de él reduce la adherencia al formato esperado.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/nvelkur/qwen3-stem-f16.gguf
- Modelo base Qwen/Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Conjunto de datos de cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Referencia arXiv asociada al tag del modelo: https://arxiv.org/abs/2505.09388
- Proyecto padre mencionado en la model card (`llm-trainer-poc`): sin URL disponible en la información proporcionada
- Paper, blog, demo o repositorio adicionales: no disponible (la búsqueda web no devolvió resultados relevantes sobre este modelo)
