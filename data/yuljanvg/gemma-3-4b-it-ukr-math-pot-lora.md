# yuljanvg/gemma-3-4b-it-ukr-math-pot-lora

## Resumen

`yuljanvg/gemma-3-4b-it-ukr-math-pot-lora` es un adaptador LoRA (QLoRA) sobre el modelo base `google/gemma-3-4b-it` de Google DeepMind, especializado en la resolución de problemas de matemáticas de quinto de primaria en ucraniano mediante la técnica de program-of-thought (PoT). El adaptador no devuelve la respuesta directamente: genera un breve programa en Python que, al ejecutarse, imprime el valor final. Está entrenado por el usuario yuljanvg como trabajo de la competición Kaggle "Ukrainian School Math with Small LLMs (UCU AI 2026, HW4)".

El modelo resuelve un problema muy concreto y acotado: dado un enunciado matemático en ucraniano, produce código ejecutable cuya salida es la respuesta numérica. La innovación principal no está en el adaptador en sí, sino en la metodología de destilación: los datos de entrenamiento se generaron con el propio modelo base mediante muestreo con rechazo (self-distillation), filtrando únicamente programas cuya ejecución coincidía exactamente con la respuesta de referencia.

El adaptador tiene 29,8 millones de parámetros entrenables (r=16, alpha=32) sobre un Gemma 3 de 4B parámetros, con licencia Gemma y un tamaño de repositorio de 0,2 GB. Es relevante por su enfoque de bajo coste (entrenado en una única GPU RTX 5070 Laptop de 8 GB) y por demostrar que un adaptador pequeño puede superar al modelo base en una tarea vertical concreta (0,963 frente a 0,800 en validación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Gemma 3 |
| Parametros totales | 29,8 M entrenables (adaptador); base Gemma 3 de 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de entrenamiento (contexto del modelo base Gemma 3: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Base en 4-bit NF4 con computo bf16 (QLoRA); adaptador en safetensors |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only multimodal (incluye torre de visión, que aquí se deja intacta). El entrenamiento usa QLoRA: modelo base en 4-bit NF4 con cómputo en bf16, LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje. La pérdida se calcula únicamente sobre el turno del asistente (el programa Python generado). Se entrenaron 2 épocas con batch efectivo de 16, learning rate 1e-4, schedule coseno con 5% de warmup, paged AdamW de 8 bits y longitud máxima de 1024 tokens, en una sola RTX 5070 Laptop de 8 GB, alcanzando una pérdida final de entrenamiento de 0,106.

Los datos de entrenamiento proceden de 1.226 problemas del split de entrenamiento de la competición (Kmit Math 5, CC BY 4.0). Las soluciones se generaron por autodestilación: el propio Gemma-3-4B-it, con el prompt PoT v4, muestreó 4 programas por problema a temperatura 0,7; se ejecutaron todos y se conservaron solo aquellos cuya salida coincidía exactamente con la respuesta de referencia (máximo 2 programas distintos por problema). El resultado fueron 2.206 ejemplos verificados para 1.177 problemas (96% de cobertura), sin modelo profesor ni datos externos. La innovación técnica clave es el uso de program-of-thought con verificación por ejecución y muestreo con rechazo para generar datos de alta calidad a bajo coste.

## Capacidades

- Generación de programas Python cortos a partir de enunciados matemáticos en ucraniano (program-of-thought).
- Resolución de problemas aritméticos de quinto de primaria: operaciones básicas, fracciones, redondeo escolar (helper `round_to`), divisiones con resto.
- Ejecución verificada: la respuesta se obtiene ejecutando el código generado, no de la generación directa de texto.
- Fallback a chain-of-thought (CoT) combinado con PoT para mejorar la precisión (0,970 en validación).
- Soporte de tool calling / function calling: no disponible de forma nativa en el adaptador; el "tool" es la ejecución de código externa.
- Soporte de agentes y razonamiento multi-paso: limitado al pipeline PoT (generar código, ejecutar, devolver resultado).
- Capacidades multilingües: solo ucraniano para la tarea entrenada; el modelo base conserva sus capacidades originales pero el adaptador no las refuerza.
- Capacidad especial: requiere el prompt PoT v5 y el preludio de ejecución (`PRELUDE_V4`) del repositorio del autor para funcionar correctamente.

## Casos de uso

- Corrección automática de ejercicios de matemáticas de primaria en ucraniano: el adaptador genera un programa cuya ejecución da la respuesta, lo que permite validar soluciones de alumnos comparando con la salida del código.
- Generación de soluciones paso a paso para plataformas educativas: el programa Python generado sirve como explicación ejecutable y verificable del razonamiento, útil para mostrar al estudiante cómo se llega al resultado.
- Tutores automáticos de matemáticas en ucraniano: integrado en un pipeline que recibe el enunciado, genera el programa, lo ejecuta en sandbox y devuelve la respuesta con el código como justificación.
- Evaluación de modelos pequeños en tareas STEM verticales: sirve como referencia de adaptador de bajo coste (29,8 M parámetros, 8 GB de VRAM) para experimentos de fine-tuning en dominios acotados.
- Investigación en program-of-thought y autodestilación: el método de muestreo con rechazo y verificación por ejecución es replicable en otros dominios matemáticos o idiomas de bajos recursos.
- Procesamiento por lotes de bancos de problemas: al ser un adaptador pequeño sobre un base de 4B, puede desplegarse en GPUs de consumo para clasificar o resolver grandes volúmenes de enunciados sin infraestructura pesada.
- Sandbox de generación de código educativo: el modelo produce código Python sencillo que puede ejecutarse en entornos aislados para generar pistas o soluciones parciales.

## Benchmarks y rendimiento

| Modelo y prompt | Precisión (validación, 300 problemas) |
|---|---|
| Gemma-3-4B-it, prompt PoT corto | 0,800 |
| Gemma-3-4B-it, mejor prompting (voto mayoritario PoT + CoT) | 0,953 |
| **Este adaptador, PoT** | **0,963** |
| Este adaptador, PoT + fallback CoT | 0,970 |

Leaderboard público de Kaggle (PoT + fallback CoT): 0,964.

Precisión por habilidad: la más baja es división con resto (N-DIVREM, 0,64), la habilidad con menor cobertura en los datos de entrenamiento (49%).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,2 GB; el modelo base Gemma-3-4B-it en 4-bit NF4 requiere aproximadamente 3-4 GB de VRAM, más overhead de activaciones y contexto.
- GPU recomendadas: RTX 5070 Laptop (8 GB) fue suficiente para el entrenamiento; para inferencia cabe en GPUs de consumo con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Cabe en GPU de consumo: sí, con cuantización 4-bit; en bf16 completo el base de 4B requiere aproximadamente 8-9 GB.
- Opciones de despliegue: transformers + PEFT (como en el ejemplo del autor), con BitsAndBytes para 4-bit. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible; el formato safetensors del adaptador es compatible con el ecosistema PEFT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-4B-it + LoRA PoT) | 29,8 M adaptador sobre 4B | 1024 tokens entrenamiento | 0,963 (PoT) / 0,970 (PoT+CoT) | Gemma | Hugging Face |
| Gemma-3-4B-it (base, sin adaptador) | 4B | no disponible | 0,800 (PoT) / 0,953 (mejor prompting) | Gemma | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma competición en los datos proporcionados.

## Limitaciones y advertencias

- La precisión más baja se da en división con resto (N-DIVREM, 0,64), la habilidad con menor cobertura en el conjunto de entrenamiento (49%); es previsible un rendimiento inferior en este tipo de problemas.
- Las respuestas provienen de ejecutar código generado por el modelo, por lo que es imprescindible ejecutarlo en un sandbox aislado para evitar riesgos de seguridad.
- El adaptador espera un prompt PoT v5 concreto y un preludio de ejecución específico (`PRELUDE_V4`); usarlo con otros prompts degrada el rendimiento.
- Solo está entrenado para ucraniano y matemáticas de quinto de primaria; no mejora otras capacidades del modelo base y puede degradarlas si se usa fuera de su dominio.
- Riesgo de alucinación en el código generado: programas sintácticamente válidos pero con lógica incorrecta, aunque la verificación por ejecución mitiga el riesgo de respuestas erróneas.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones y obligaciones de atribución.
- El conjunto de datos de entrenamiento es pequeño (1.177 problemas, 2.206 ejemplos) y de un único benchmark (Kmit Math 5); la generalización a otros currículos o formatos de enunciado no está validada.
- No se han documentado sesgos específicos, pero al derivar del modelo base hereda los sesgos de Gemma 3.

## Enlaces

- Hugging Face: https://huggingface.co/yuljanvg/gemma-3-4b-it-ukr-math-pot-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio de código, prompts e informe: https://github.com/JuliaSovaO/hw4-ai
- Competición Kaggle: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
