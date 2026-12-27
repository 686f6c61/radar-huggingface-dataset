# psp-dada/Qwen3-VL-4B-Instruct-Code-RL-Teacher

## Resumen
`Qwen3-VL-4B-Instruct-Code-RL-Teacher` es un ajuste fino derivado de `Qwen/Qwen3-VL-4B-Instruct` desarrollado por el usuario psp-dada en el marco del proyecto Uni-OPD. No es un modelo generalista de propósito final, sino un profesor especializado en generación de código textual cuyo rol es servir de referencia de destilación en un esquema de on-policy distillation (OPD) entre modelos de lenguaje e imagen-texto.

El entrenamiento se realizó con GRPO durante 260 pasos sobre el subconjunto de código de `Eurus-2-RL-Data`. El resultado es un modelo multimodal que combina la arquitectura Qwen3-VL de 4B parámetros con una mejora medible en generación de código: frente al modelo base, sube de 61,3 a 64,3 de media en HumanEval+, MBPP+ y LiveCodeBench v6.

Su relevancia es metodológica: forma parte del material abierto asociado al artículo Uni-OPD (arXiv:2605.03677, aceptado en ICLR 2027), que propone un recetario para consolidar capacidades de varios profesores expertos en un único estudiante, con soporte para destilación multimodal y multi-profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3-VL; transformer multimodal, tipo exacto no publicado) |
| Parametros totales | 4B (según nombre del modelo y modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (el repo usa bf16; no se publican otras cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `Qwen/Qwen3-VL-4B-Instruct`, un modelo multimodal de la familia Qwen3-VL orientado a tareas image-text-to-text. El ajuste no cambia la arquitectura base; aplica refuerzo con GRPO sobre el subconjunto de código de `Eurus-2-RL-Data` durante 260 pasos, con el objetivo de incrementar la capacidad de generación de código textual sin degradar aparentemente la naturaleza multimodal del backbone.

El contexto de entrenamiento forma parte de Uni-OPD, un marco de on-policy distillation que identifica dos cuellos de botella en la destilación clásica: la exploración insuficiente de estados generados por el estudiante y la fiabilidad limitada de la supervisión del profesor sobre rollouts del estudiante. Las innovaciones descritas son el equilibrado offline de datos por dificultad, el equilibrado online por corrección de trayectorias y una calibración de márgenes guiada por el resultado (outcome-guided margin calibration) que reordena las trayectorias correctas e incorrectas percibidas por el profesor. Este checkpoint actúa como "textual code teacher" en el escenario de destilación cross-modal.

## Capacidades
- Generación de código textual en inglés, con mejoras respecto al modelo base según los benchmarks reportados por el autor.
- Pipeline multimodal image-text-to-text: puede procesar entradas con imagen acompañando al texto, aunque el foco del ajuste es el código textual.
- Uso como profesor de destilación OPD en el framework Uni-OPD, con servidor SGLang.
- Soporte para despliegue con la librería transformers y peso en safetensors compatibles con endpoints.
- Generación conversacional en inglés (tag `conversational`).
- No se documenta de forma específica soporte de tool calling, function calling, agentes multi-paso o modo thinking en la información disponible.

## Casos de uso
- Profesor de destilación OPD: actuar como referencia de conocimiento de código en el marco Uni-OPD, sirviendo rollouts etiquetados a un estudiante multimodal; su morfología bf16 y compatibilidad SGLang facilitan su despliegue como servidor de rewards.
- Reproducción de experimentos de Uni-OPD: los scripts de `exps/scripts/OPD/cross_modal/` permiten registrar el modelo en `teacher_server_list.json` y repetir los resultados de destilación cross-modal reportados en el artículo.
- Generación de código asistida en el dominio textual: completar funciones y resolver problemas en Python y lenguajes habituales de los benchmarks (HumanEval+, MBPP+, LiveCodeBench v6), con una media agregada de 64,3.
- Integración en pipelines de evaluación de código: puede servir para medir la calidad de estudiantes en entornos de CI o laboratorio académico comparando sus salidas con las del profesor.
- Investigación en métodos RL/OPD: disponer del checkpoint de profesor permite estudiar el efecto de la calibración de márgenes y del equilibrado de datos sin tener que reentrenar el backbone.
- Experimentación multimodal moderada: aunque el objetivo es código textual, el modelo conserva la interfaz image-text-to-text del backbone Qwen3-VL, útil para estudiar diferencias en destilación cross-modal.

## Benchmarks y rendimiento

| Modelo | HumanEval+ | MBPP+ | LiveCodeBench v6 | Avg. |
|---|---:|---:|---:|---:|
| Qwen3-VL-4B-Instruct (base student) | 76,8 | 70,0 | 37,0 | 61,3 |
| Qwen3-VL-4B-Instruct-Code-RL (este profesor) | 82,2 | 70,5 | 40,1 | 64,3 |

Datos tomados de la model card del autor; no se publican otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 8-10 GB de memoria de pesos sin cuantizar, más overhead de activaciones y contexto (el contexto no está publicado).
- GPU recomendadas: A100 40/80 GB, H100, L40S y GPUs consumer con al menos 16 GB (RTX 4080/4090) para bf16; RTX 3090 como mínimo con cuantizaciones de terceros no publicadas.
- Cabe en GPU consumer de gama alta en bf16 si se dispone de 16 GB o más; en modelos con menos VRAM requeriría cuantizaciones no oficiales.
- Despliegue: soporte explícito para SGLang (`python -m sglang.launch_server --model-path ... --tp 1`), además del entorno transformers. No se documentan recetas de llama.cpp, GGUF o Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Qwen3-VL-4B-Instruct-Code-RL (este) | Qwen3-VL-4B-Instruct (base) | Otros profesores Uni-OPD |
|---|---|---|---|
| Tamaño | 4B (según nombre) | 4B | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| HumanEval+ / MBPP+ / LCB v6 | 82,2 / 70,5 / 40,1 | 76,8 / 70,0 / 37,0 | no disponible |
| Licencia | apache-2.0 | apache-2.0 (según base) | no disponible |
| Disponibilidad | Hugging Face, peso safetensors bf16 | Hugging Face | Hugging Face (repo Uni-OPD) |
| Rol principal | Profesor en destilación OPD cross-modal | Backbone generalista multimodal | Profesores especializados en otros dominios |

## Limitaciones y advertencias
- Idiomas: solo se declara inglés; no hay garantía de rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada, por lo que no debe asumirse una ventana larga para producción.
- Alucinación: como todo modelo de generación de código, puede producir código plausible y erróneo; los benchmarks reportados (Avg. 64,3) indican una corrección imperfecta, no garantía.
- Sesgos: no se documentan análisis de sesgo o robustez específicos; el entrenamiento RL se apoya en un dataset público de código, con los sesgos inherentes a su composición.
- Licencia: apache-2.0 en la model card del autor, pero conviene verificar las condiciones de redistribución del modelo base Qwen y de los datos de entrenamiento antes de uso comercial.
- Uso previsto: la tarjeta lo describe explícitamente como "RL Teacher" para destilación OPD. No está pensado como chatbot ni como asistente de código de producción; conviene tratarlo como componente interno del pipeline Uni-OPD.
- Recuento de parámetros sin verificar: el tamaño real de pesos puede diferir de la indicación "4B" en el nombre.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta, recién publicado; sin validación comunitaria ni issues de uso reportados.
- Etiquetas de razonamiento: la model card no menciona etiquetas de razonamiento; no hay constancia de modo thinking.

## Enlaces
- Hugging Face: https://huggingface.co/psp-dada/Qwen3-VL-4B-Instruct-Code-RL-Teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper (arXiv): https://arxiv.org/pdf/2605.03677
- Repositorio Uni-OPD: https://github.com/WenjinHou/Uni-OPD
- Licencia del proyecto Uni-OPD: https://github.com/WenjinHou/Uni-OPD/blob/main/LICENSE
- Dataset de entrenamiento G-OPD: https://huggingface.co/datasets/Keven16/G-OPD-Training-Data
