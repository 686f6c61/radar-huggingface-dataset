# puihl481723/nanbeige4-3-3b-token-efficient

## Resumen

Nanbeige4.3-3B Token Efficient es un ajuste fino mediante LoRA del modelo Nanbeige4.3-3B, desarrollado por un autor de la comunidad (puihl481723) y no por el equipo oficial de Nanbeige. Su objetivo es concreto: producir respuestas cortas y correctas para tareas de programación y terminal, reduciendo el consumo de tokens frente al modelo base, que tiende a extenderse en prosa. El adaptador tiene rango 32 y ocupa aproximadamente 192 MB en safetensors.

El modelo resuelve un problema práctico en flujos agénticos y de asistencia en línea de comandos: el modelo base consume todo el presupuesto de generación en explicaciones largas, lo que encarece la inferencia y ralentiza la respuesta. Según la model card, en una comprobación de 5 prompts reservados el ajuste usa un 76% menos de palabras (36,2 frente a 148,2) y responde unas 5 veces más rápido (19,7 s frente a 101,9 s en una T4).

Es relevante para quien despliegue asistentes de shell o de depuración de Python con requisitos estrictos de latencia y coste por token. El modelo base tiene 3B parámetros, licencia Apache-2.0 y está entrenado únicamente en inglés y en modo sin razonamiento explícito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Nanbeige4.3-3B; rango 32, alpha 64 |
| Parametros totales | 3B en el modelo base; 47.939.584 parámetros entrenables en el adaptador (1,14%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 1.024 tokens) |
| Tipos de cuantizacion | el adaptador se distribuye en safetensors fp16; el modelo base admite cuantización (el entrenamiento usó 4-bit NF4) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones q, k, v, o, gate, up y down del modelo base Nanbeige4.3-3B. El entrenamiento fue un SFT con QLoRA y PEFT: cuantización 4-bit NF4 con doble cuantización y cómputo en fp16, batch de 1 por dispositivo con acumulación de gradiente de 8, longitud máxima de 1.024 tokens, learning rate 1e-4 con scheduler coseno y 20 pasos de warmup. Se ejecutó durante 3 épocas (825 pasos) en una única GPU T4 de Kaggle con 6,74 GB de VRAM, en 2 h 40 min.

El conjunto de datos es una colección escrita a mano de 2.258 filas centradas en tareas de terminal y shell, Python y depuración, SQL, git y pequeñas ejecuciones de agente; 63 filas (3%) se reservaron para evaluación. La pérdida de entrenamiento bajó de 2,5061 a 0,3433, pero la pérdida de evaluación fue mínima tras la primera época (0,7964 en el paso 275) y empeoró después (0,8313 en el paso 550, 0,9536 en el paso 825). El adaptador publicado corresponde al checkpoint 275; las épocas posteriores memorizan las filas de entrenamiento. No se aplicó RLHF ni DPO.

## Capacidades

- Generación de texto breve y orientada a tareas de programación: comandos de terminal, scripts de Python, correcciones y depuración.
- Respuestas concisas por diseño: usa muchos menos tokens que el modelo base para el mismo tipo de consulta.
- Soporte de tareas de shell y línea de comandos, incluyendo ejemplos de salida.
- Consultas SQL y operaciones de git dentro de su conjunto de entrenamiento.
- Tareas pequeñas de agente, aunque sin emisión nativa de JSON `tool_calls`: las filas de herramientas se aplanaron en un único turno de asistente.
- Capacidad multilingüe: únicamente inglés.
- Sin modo de razonamiento: entrenado solo en modo sin thinking; el chat template debe usarse con `enable_thinking=False`.

## Casos de uso

- Asistente de terminal en el editor o la shell: el modelo responde con el comando exacto y una línea de ejemplo de salida, lo que encaja en flujos donde el usuario quiere la orden sin explicaciones largas.
- Depuración rápida de errores de Python: ante trazas como `ModuleNotFoundError`, devuelve la causa probable y el comando de instalación en pocas palabras, reduciendo la latencia en comparación con el modelo base.
- Automatización de pipelines de CI/CD: al generar respuestas de menos de 70 tokens de media, el coste por llamada es bajo y permite integrar el modelo en pasos de diagnóstico automático de fallos.
- Generación de scripts cortos de administración de sistemas: creación de comandos de shell para tareas repetitivas, con la advertencia de revisar cada comando antes de ejecutarlo.
- Ayuda contextual en herramientas de línea de comandos basadas en LLM: su brevedad y su velocidad (19,7 s por respuesta en T4) lo hacen adecuado para interfaces interactivas donde el usuario espera una contestación inmediata.
- Consultas de SQL y git en asistentes de desarrollo: puede resolver dudas puntuales sobre sintaxis o comandos de git dentro de su dominio de entrenamiento, siempre que la tarea sea corta.

## Benchmarks y rendimiento

La model card solo publica una comprobación interna con 5 prompts reservados y deja HumanEval como `PENDING_RUN` (sin resultados).

| Medida | Modelo base | Este adaptador |
|---|---|---|
| Palabras por respuesta | 148,2 | 36,2 |
| Tokens nuevos por respuesta | 256 (tope alcanzado en los 5 prompts) | 69,8 |
| Segundos por respuesta (T4) | 101,9 | 19,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparación de palabras y tokens mide en parte el presupuesto de generación del modelo base, que agotó el tope de 256 tokens en los cinco prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa unos 192 MB en fp16; el modelo base de 3B en fp16 requiere aproximadamente 6-7 GB, y en cuantización 4-bit alrededor de 2-3 GB (estimación a partir del tamaño, no publicada en la model card).
- GPU recomendadas: T4 (usada en el entrenamiento, con 6,74 GB de VRAM), A100, H100 para mayor throughput; RTX 4090 y RTX 3090 son suficientes en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: transformers + PEFT (procedimiento documentado en la model card), vLLM, TGI y llama.cpp para el modelo base fusionado; el adaptador debe fusionarse o cargarse con PEFT.
- Latencia y throughput estimados: 19,7 s por respuesta en una T4 con 69,8 tokens de media, según la comprobación interna; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B Token Efficient | 3B + LoRA r32 | no disponible (entrenado a 1.024) | Respuestas cortas para código y terminal | Apache-2.0 | Hugging Face (comunidad) |
| Nanbeige4.3-3B (base) | 3B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face (oficial) |
| Qwen2.5-Coder-3B | 3B | 32.768 tokens (según su model card) | Código | Apache-2.0 | Hugging Face (oficial) |

La comparación de rendimiento con alternativas no está disponible: la model card no publica HumanEval ni otros benchmarks que permitan contrastar calidad frente al modelo base o frente a otros modelos de 3B orientados a código.

## Limitaciones y advertencias

- Es un ajuste fino de la comunidad, no una versión oficial de Nanbeige; no hay garantía de mantenimiento ni de soporte.
- El modelo tiene 3B parámetros y comete errores en tareas largas y en APIs que no vio durante el entrenamiento.
- Escribe comandos como texto y a menudo añade una línea de salida de ejemplo; hay que revisar cada comando antes de ejecutarlo.
- No emite JSON nativo de `tool_calls`, porque las filas de herramientas se aplanaron en un único turno de asistente; esto limita su uso directo en frameworks de agentes que esperan ese formato.
- Entrenado solo en modo sin razonamiento: no produce traza de pensamiento y el chat template debe usarse con `enable_thinking=False`.
- Las respuestas son breves por diseño; para explicaciones largas hay que pedirlas explícitamente.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Riesgo de memorización: los checkpoints posteriores al 275 memorizan las filas de entrenamiento, y el publicado es el de la primera época.
- Riesgo de alucinación en APIs y comandos no vistos; el conjunto de entrenamiento es pequeño (2.258 filas).
- Licencia Apache-2.0 heredada del modelo base; se debe conservar la model card y la licencia en cualquier copia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/puihl481723/nanbeige4-3-3b-token-efficient
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
