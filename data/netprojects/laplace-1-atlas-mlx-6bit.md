# netprojects/Laplace-1-Atlas-MLX-6bit

## Resumen

Laplace-1-Atlas es un modelo de decisión de 27B parámetros desarrollado por Juneo Lab, construido sobre la arquitectura Qwen3.8-27B. A diferencia de un modelo generativo convencional, su función principal es puntuar candidatos: recibe un estado, una pregunta y un conjunto de opciones, y devuelve una distribución de probabilidad sobre cada candidato en un único forward pass. Se emplea para decidir quién debe poseer una tarea, quién puede ver qué, si conviene actuar o preguntar primero, o si un resultado cumple el estándar exigido. También puede predecir la siguiente observación de un entorno descrito.

La versión aquí documentada es una conversión a MLX para Apple Silicon realizada por NetProjects (Internet Projects Ltd), no afiliada a Juneo Lab ni a Alibaba Cloud. Cuantiza el modelo de lenguaje a 6 bits (afín, grupo 64) y mantiene la torre de visión en bf16, resultando en un repositorio de 22,8 GB. El modelo base es la revisión `cf6ea86` de `JuneoAI/Laplace-1-Atlas`.

Su relevancia radica en que ofrece un mecanismo de decisión determinista y eficiente —una sola pasada de inferencia por decisión— que resulta útil para sistemas de agentes y control de acceso, con un rendimiento en JevBench idéntico al bf16 (91,8%) a menos de la mitad del tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con torre de visión; conversión MLX |
| Parámetros totales | 27.356.728.560 (~27,4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits afín, grupo 64 (modelo de lenguaje); bf16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen3.8-27B, un transformer denso de aproximadamente 27,4B parámetros, al que Juneo Lab ha adaptado para una tarea de puntuación de candidatos. La innovación central es el método `score_candidates`: los candidatos se presentan como letras (hasta 26) y los logits del siguiente token correspondientes a esas letras, tras aplicar softmax, proporcionan la distribución de probabilidad sobre las opciones. Esto convierte una decisión en un único forward pass, sin generación autoregresiva. El modelo también admite predicción del siguiente estado de un entorno, devolviendo JSON con las reglas del entorno como mensaje de sistema.

La conversión MLX cuantiza el modelo de lenguaje a 6 bits con cuantización afín por grupos de 64, mientras que la torre de visión se conserva en bf16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo soporta modo thinking desactivable mediante `enable_thinking=False`, y la model card indica que los resultados de decisión se reportan sobre texto.

## Capacidades

- Puntuación de candidatos: devuelve una distribución de probabilidad sobre hasta 26 opciones en un solo forward pass.
- Toma de decisiones de agente: asignación de propietario de tarea, control de acceso, decisión de actuar o preguntar, validación de resultados.
- Predicción del siguiente estado de un entorno a partir de un estado y una acción en JSON.
- Procesamiento de imágenes: incluye torre de visión, cargable mediante mlx-vlm.
- Integración con mlx-lm y mlx-vlm; servidor con API compatible con OpenAI mediante `mlx_lm.server`.
- Compatibilidad con LM Studio (según etiquetas del repositorio).
- Modo thinking configurable (activado o desactivado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Control de acceso automatizado: dado un estado con permisos y una solicitud, el modelo devuelve la probabilidad de permitir o denegar, útil para políticas de autorización en pipelines de agentes.
- Asignación de tareas en sistemas multiagente: con un estado que describa agentes y tareas, el modelo puntúa qué agente debe poseer cada tarea, aprovechando la puntuación de candidatos en una sola pasada.
- Validación de resultados en producción: comprobar si una salida cumple un estándar definido en el estado, con distribución de probabilidad entre "cumple" y "no cumple".
- Simulación y predicción de entornos: predecir la siguiente observación tras una acción para planificación de agentes o entornos de prueba, devolviendo JSON estructurado.
- Decisión de escalado en atención al cliente: determinar si un agente automático debe responder o derivar a un humano, puntuando candidatos como "responder", "escalar" o "pedir aclaración".
- Evaluación de seguridad de agentes: clasificar acciones propuestas como seguras o inseguras según reglas incluidas en el estado, con probabilidades relativas entre candidatos.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede incorporar capturas o documentos escaneados al estado de decisión (carga mediante mlx-vlm).

## Benchmarks y rendimiento

Resultados en JevBench (231 ítems públicos; niveles easy, original y hard; licencia MIT), con thinking desactivado, en un MacBook Pro M5 Max de 128 GB:

| Build | Precisión | easy | original | hard | Memoria pico | KL vs bf16 | Misma respuesta que bf16 |
|---|---|---|---|---|---|---|---|
| bf16 | 91,8% | 48/48 | 71/72 | 93/111 | 53,2 GB | referencia | referencia |
| 8-bit | 92,2% | 48/48 | 71/72 | 94/111 | 29,2 GB | 0,006 | 230/231 |
| 6-bit | 91,8% | 48/48 | 71/72 | 93/111 | 23,0 GB | 0,008 | 231/231 |
| 4-bit | 91,3% | 48/48 | 71/72 | 92/111 | 16,7 GB | 0,079 | 224/231 |

En 24 casos de decisión adicionales escritos para la comprobación, todas las builds eligen el mismo candidato que bf16. Los 20 archivos de pesos de la revisión upstream coinciden con los hashes SHA-256 del Hub.

## Requisitos de hardware

- VRAM/unified memory estimada: 23,0 GB de pico para la build 6-bit (medido); 16,7 GB para 4-bit; 29,2 GB para 8-bit; 53,2 GB para bf16.
- Hardware de referencia: MacBook Pro M5 Max con 128 GB de memoria unificada.
- Cabe en Apple Silicon con al menos 24-32 GB de memoria unificada; no está pensado para GPU NVIDIA (formato MLX).
- Despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.server` con API compatible con OpenAI), mlx-vlm (para visión), LM Studio.
- Versiones probadas: mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JevBench | Licencia | Formato |
|---|---|---|---|---|---|
| Laplace-1-Atlas MLX 6-bit (este) | ~27,4B | no disponible | 91,8% | apache-2.0 | MLX safetensors, 22,8 GB |
| Laplace-1-Atlas MLX 4-bit | ~27,4B | no disponible | 91,3% | apache-2.0 | MLX safetensors, 16,1 GB |
| Laplace-1-Atlas MLX 8-bit | ~27,4B | no disponible | 92,2% | apache-2.0 | MLX safetensors, 29,5 GB |
| Laplace-1-Vector MLX 6-bit | ~4B | no disponible | no disponible | apache-2.0 | MLX safetensors |

No se dispone de datos de benchmarks de modelos de decisión alternativos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las probabilidades devueltas son relativas a los candidatos suministrados, no una probabilidad calibrada de acierto.
- El rendimiento en el nivel hard de JevBench es del 83,8% (93/111), con 18 fallos; no es adecuado para decisiones críticas sin supervisión.
- La build 6-bit mantiene la misma respuesta que bf16 en los 231 ítems de JevBench, pero la divergencia KL (0,008) implica diferencias numéricas menores en las distribuciones.
- Requiere incluir las reglas que gobiernan la decisión en el estado; sin ellas, la puntuación carece de base normativa.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe adecuado.
- Longitud de contexto no documentada.
- Conversión no oficial: NetProjects no está afiliada a Juneo Lab ni a Alibaba Cloud; posibles desviaciones respecto al modelo original.
- Formato exclusivo MLX: no ejecutable en GPU NVIDIA ni en entornos CUDA sin reconversión.
- Riesgo de alucinación en la predicción del siguiente estado si las reglas del entorno son incompletas o ambiguas.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base upstream.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-6bit
- Modelo base: https://huggingface.co/JuneoAI/Laplace-1-Atlas
- Build 8-bit: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-bf16
- Modelo hermano (4B): https://huggingface.co/netprojects/Laplace-1-Vector-MLX-6bit
- JevBench: https://github.com/fstandhartinger/jevbench
- NetProjects: https://netprojects.com
