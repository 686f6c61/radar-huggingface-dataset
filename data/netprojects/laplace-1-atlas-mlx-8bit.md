# netprojects/Laplace-1-Atlas-MLX-8bit

## Resumen

Laplace-1-Atlas es un modelo de decisión de 27B parámetros desarrollado por Juneo Lab, construido sobre la arquitectura Qwen3.8-27B. Su propósito no es la generación de texto libre, sino la evaluación de candidatos: recibe un estado, una pregunta y un conjunto de opciones, y devuelve una distribución de probabilidad sobre cada candidato en un único forward pass. Esto lo hace adecuado para tareas de toma de decisiones estructuradas como asignación de tareas, control de permisos, validación de resultados o predicción del siguiente estado de un entorno.

Esta ficha describe la conversión MLX de 8 bits publicada por NetProjects (Internet Projects Ltd), no afiliada a Juneo Lab ni a Alibaba Cloud. La build cuantiza el modelo de lenguaje a 8 bits (afín, grupo 64) y mantiene la torre de visión en bf16, con un tamaño de repositorio de 29,5 GB. Está pensada para ejecución en Apple Silicon mediante mlx-lm y mlx-vlm.

El modelo resulta relevante porque ofrece una interfaz de scoring de candidatos que evita la generación autoregresiva completa: la decisión se obtiene leyendo los logits del siguiente token correspondientes a las letras de los candidatos. Esto reduce la latencia y hace el comportamiento más determinista y auditable que una generación libre, algo crítico en agentes y sistemas de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con torre de visión; conversión MLX |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (afín, grupo 64) para el LM; bf16 para la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Laplace-1-Atlas se basa en Qwen3.8-27B, un transformer denso de 27B parámetros, y añade una torre de visión que esta build mantiene en bf16. La innovación principal no está en la arquitectura sino en la interfaz de decisión: el modelo trata los candidatos como letras (A, B, C...) y expone los logits del siguiente token de esas letras, de modo que un softmax sobre ellos produce una distribución relativa entre candidatos. Esto es el helper `score_candidates` de Juneo, portado a mlx-lm con el mismo prompt.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones como decodificación especulativa o atención lineal. La build de NetProjects se limita a la conversión y cuantización; la verificación incluyó la comprobación de los hashes SHA-256 de los 20 archivos de pesos del repositorio upstream.

## Capacidades

- Scoring de candidatos: devuelve una probabilidad por candidato en un único forward pass, con hasta 26 opciones etiquetadas por letra.
- Predicción del siguiente estado de un entorno: dado un estado, un historial y una acción en JSON, predice la siguiente observación.
- Toma de decisiones estructuradas: asignación de propietario de tarea, control de visibilidad de datos, decisión de actuar o preguntar, validación de estándares.
- Razonamiento multi-paso en el contexto de agentes, con modo thinking desactivable mediante `enable_thinking`.
- Soporte de visión a través de la torre incluida, cargable en mlx-vlm (los resultados de decisión reportados son sobre texto).
- Integración con API compatible con OpenAI mediante `mlx_lm.server`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Control de acceso y permisos: dado un estado con permisos y una petición, el modelo compara candidatos "allow"/"deny" y devuelve la probabilidad de cada uno, útil para auditar políticas de autorización antes de ejecutar acciones.
- Enrutamiento de tareas en agentes: asignar qué componente o rol debe encargarse de una tarea comparando candidatos con descripciones, con una sola pasada y sin generación libre.
- Validación de resultados: comprobar si una salida cumple un estándar comparando candidatos "cumple"/"no cumple", integrable en pipelines de control de calidad.
- Predicción de estado en simulaciones: modelar la siguiente observación de un entorno descrito en JSON para planificación de agentes y pruebas de política.
- Decisión de actuar o preguntar: en asistentes con autonomía limitada, el modelo puede puntuar si conviene ejecutar una acción o solicitar confirmación, reduciendo acciones no deseadas.
- Ejecución local en Apple Silicon: con 29,5 GB y mlx-lm, permite desplegar el modelo en un MacBook Pro para prototipado y pruebas sin depender de la nube.
- Evaluación de políticas de seguridad de agentes: usar el scoring para comparar candidatos de acción bajo reglas explícitas en el estado, como parte de un arnés de pruebas.

## Benchmarks y rendimiento

| Build | Tamaño | JevBench (231 ítems) | Coincidencia con bf16 | Memoria pico |
|---|---|---|---|---|
| bf16 | 54,7 GB | 91,8% | referencia | 53,2 GB |
| 8-bit | 29,5 GB | 92,2% | 230 / 231 | 29,2 GB |
| 6-bit | 22,8 GB | 91,8% | 231 / 231 | 23,0 GB |
| 4-bit | 16,1 GB | 91,3% | 224 / 231 | 16,7 GB |

Desglose de JevBench para 8-bit: easy 48/48, original 71/72, hard 94/111. La divergencia KL media respecto a bf16 es de 0,006 para 8 bits, 0,008 para 6 bits y 0,079 para 4 bits. En 24 casos de decisión adicionales, todas las builds eligen el mismo candidato que bf16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29,2 GB de pico para la build de 8 bits; 23,0 GB para 6 bits; 16,7 GB para 4 bits; 53,2 GB para bf16.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; probado en MacBook Pro M5 Max de 128 GB. No se reportan pruebas en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? En Apple Silicon, sí con 32 GB o más para 8 bits; para GPUs NVIDIA de consumo no hay datos disponibles.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.server` con API compatible con OpenAI), mlx-vlm para visión, y LM Studio según los tags.
- Latencia y throughput: no disponibles. La decisión se resuelve en un único forward pass, lo que reduce el coste frente a generación autoregresiva.
- Versiones probadas: mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JevBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laplace-1-Atlas MLX 8-bit | 27,36B | no disponible | 92,2% | Apache 2.0 | Hugging Face |
| Laplace-1-Atlas MLX 6-bit | 27,36B | no disponible | 91,8% | Apache 2.0 | Hugging Face |
| Laplace-1-Atlas MLX 4-bit | 27,36B | no disponible | 91,3% | Apache 2.0 | Hugging Face |
| Laplace-1-Vector MLX 6-bit | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos de decisión de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Las probabilidades son relativas a los candidatos suministrados, no una probabilidad calibrada de acierto.
- El modelo requiere que las reglas que gobiernan la decisión se incluyan en el estado; sin ellas, el scoring puede ser engañoso.
- La build de 8 bits no coincide con bf16 en 1 de los 231 ítems de JevBench, aunque el rendimiento agregado es ligeramente superior.
- Los resultados de decisión reportados son sobre texto; el rendimiento con visión no está cuantificado.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluación para producción multilingüe o de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero esta build no está afiliada a Juneo Lab ni a Alibaba Cloud; conviene verificar la licencia del modelo base.
- Riesgo de alucinación en la predicción de estados: el modelo puede generar observaciones plausibles pero incorrectas si las reglas del entorno son ambiguas.
- Requiere Apple Silicon; no hay soporte documentado para CUDA en esta build.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-8bit
- Modelo base: https://huggingface.co/JuneoAI/Laplace-1-Atlas
- Build 6-bit: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-4bit
- Build bf16: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-bf16
- Laplace-1-Vector MLX 6-bit: https://huggingface.co/netprojects/Laplace-1-Vector-MLX-6bit
- JevBench: https://github.com/fstandhartinger/jevbench
- NetProjects: https://netprojects.com
