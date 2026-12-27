# trommatic/samantha-hands-1.5b-mlx

## Resumen

Samantha hands 1.5B (MLX) es un modelo especializado en selección de herramientas (tool calling) para el asistente local Turing, desarrollado por el usuario de Hugging Face trommatic a partir de Qwen/Qwen2.5-1.5B-Instruct. Su función concreta es decidir, a partir de una petición en lenguaje natural, qué herramienta del conjunto disponible debe ejecutarse y con qué argumentos. Está pensado para ejecutarse en local en equipos Apple silicon mediante el framework MLX.

El modelo se distribuye cuantizado en 4 bits, con un tamaño aproximado de 850 MB, lo que permite su ejecución en un Mac con 16 GB de memoria unificada. La relevancia radica en que resuelve una tarea acotada (enrutamiento de herramientas) con un modelo pequeño, lo que reduce costes de inferencia y mantiene la privacidad al no requerir servicios en la nube.

La model card reporta una tasa de acierto del 94 % sobre 420 peticiones selladas no vistas en entrenamiento (medición del 18 de noviembre de 2026), con una guarda posterior que rechaza selecciones incoherentes con la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajustado sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.5B (según el modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); existe variante GGUF en el repo hermano samantha-hands-gguf |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1.5B parámetros, y se afina para la tarea específica de selección de herramientas del asistente Turing (versión 10.36.2). La model card indica que el entrenamiento se realizó en GPUs gratuitas de Kaggle, sin detallar el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El resultado se almacena cuantizado en 4 bits con el formato de MLX, con un peso aproximado de 850 MB. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Selección de herramientas (tool calling): elige qué herramienta ejecutar y con qué parámetros a partir de una petición en lenguaje natural.
- Generación de texto conversacional heredada del modelo base.
- Integración con el asistente Turing en macOS mediante la aplicación SamanthaGUI.
- Ejecución local en Apple silicon mediante MLX.
- Uso en Windows y Linux a través de la variante GGUF de 0.5B (repo samantha-hands-gguf).
- No está orientado a razonamiento complejo, matemáticas avanzadas ni generación de código.

## Casos de uso

- Enrutamiento de comandos en asistentes de escritorio: el modelo interpreta una orden en lenguaje natural y selecciona la herramienta adecuada del conjunto disponible, integrándose en el flujo de Turing.
- Automatización de tareas locales en macOS: permite que un asistente privado ejecute acciones del sistema sin enviar datos a la nube, aprovechando la inferencia local con MLX.
- Prototipado de agentes con modelos pequeños: sirve como componente de decisión en pipelines de agentes donde el coste de un modelo grande no está justificado.
- Evaluación de técnicas de cuantización: al publicarse en 4 bits con MLX, es un caso práctico para medir el impacto de la cuantización en tareas de tool calling.
- Despliegue en equipos con recursos limitados: su tamaño de 850 MB permite ejecutarlo en un Mac con 16 GB de memoria unificada, útil para entornos de desarrollo sin GPU dedicada.
- Integración con guardas de validación: combinado con una capa de verificación (como la guarda mencionada en la model card), puede formar parte de sistemas que rechazan selecciones incoherentes antes de ejecutar acciones.

## Benchmarks y rendimiento

| Metrica | Valor | Fecha | Notas |
|---|---|---|---|
| Acierto de herramienta correcta | 94 % sobre 420 peticiones selladas | 2026-11-18 | Peticiones no vistas en entrenamiento; detalle de fallos en docs/BENCHMARKS.md |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 850 MB de pesos en 4 bits; la model card indica que se ejecuta en Mac con Apple silicon y 16 GB de memoria unificada.
- GPU recomendadas: Apple silicon (Mac); no se documentan requisitos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: sí, en equipos Apple silicon con 16 GB.
- Opciones de despliegue: MLX (librería declarada); variante GGUF para Windows y Linux mediante el repo samantha-hands-gguf; aplicación SamanthaGUI para macOS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Samantha hands 1.5B (MLX) | 1.5B | No disponible | Apache 2.0 | Hugging Face, MLX | Especializado en tool calling; 94 % de acierto en 420 peticiones |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible | Apache 2.0 | Hugging Face | Modelo base generalista; sin afinado específico de herramientas |
| Samantha hands 0.5B (GGUF) | 0.5B | No disponible | No disponible en la información | Hugging Face (samantha-hands-gguf) | Variante menor para Windows y Linux |

No se dispone de datos de benchmarks comparativos frente a otros modelos especializados en tool calling.

## Limitaciones y advertencias

- El modelo está diseñado para elegir herramientas; no razona, no resuelve matemáticas complejas ni genera código como modelos de mayor tamaño.
- Solo soporta inglés.
- La model card advierte de que las acciones que escriben, envían o eliminan piden confirmación en la aplicación Turing; el modelo por sí solo no incluye esa verificación, por lo que debe añadirse una capa de control.
- Existe riesgo de selección incorrecta de herramienta o de argumentos (el 6 % de fallos observado en la evaluación).
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos a partir de él.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trommatic/samantha-hands-1.5b-mlx
- Variante GGUF 0.5B: https://huggingface.co/trommatic/samantha-hands-gguf
- Repositorio Turing: https://github.com/nulljosh/turing
- Aplicación macOS (SamanthaGUI): https://github.com/nulljosh/turing/releases/download/mac-app/SamanthaGUI.zip
- Documentación de benchmarks: https://github.com/nulljosh/turing/blob/main/docs/BENCHMARKS.md
- Demo en navegador: https://turing.jaybulb.com
