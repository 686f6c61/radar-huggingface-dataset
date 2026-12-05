# netprojects/Laplace-1-Atlas-MLX-4bit

## Resumen

Laplace-1-Atlas es un modelo de decisión de 27B parámetros desarrollado por Juneo Lab, construido sobre la arquitectura Qwen3.8-27B. A diferencia de un modelo generativo convencional, está diseñado para recibir un estado, una pregunta y un conjunto de candidatos, y devolver una distribución de probabilidad sobre esos candidatos en un único forward pass. Sus aplicaciones típicas incluyen decidir quién debe ser propietario de una tarea, quién puede ver qué información, si conviene actuar o preguntar primero, o si un resultado cumple con un estándar definido.

Esta ficha describe la conversión a MLX de 4 bits publicada por NetProjects (Internet Projects Ltd), no afiliada a Juneo Lab ni a Alibaba Cloud. La conversión cuantiza el modelo de lenguaje a 4 bits (afín, grupo 64) manteniendo la torre de visión en bf16, lo que reduce el tamaño del repositorio a 16,1 GB frente a los 54,7 GB de la versión bf16. Está pensada para ejecución en Apple Silicon mediante mlx-lm y mlx-vlm.

El modelo resulta relevante porque ofrece un enfoque de "scoring de candidatos" en lugar de generación libre, lo que permite integrar decisiones estructuradas y auditables en sistemas de agentes. La versión de 4 bits conserva el 91,3% de precisión en JevBench frente al 91,8% de bf16, con un pico de memoria de aproximadamente 16,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B) con torre de visión |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, grupo 64 (LM); bf16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base JuneoAI/Laplace-1-Atlas es un transformer de 27B parámetros derivado de Qwen3.8-27B, especializado mediante entrenamiento para tareas de decisión y predicción de estado. La conversión MLX mantiene la arquitectura original e incorpora una torre de visión, lo que permite cargar el modelo tanto en mlx-lm como en mlx-vlm. La cuantización aplicada es afín de 4 bits con grupo de 64, mientras que la torre de visión permanece en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card del conversor no detalla el proceso de entrenamiento del modelo base. La innovación técnica principal del modelo es su mecanismo de decisión: en lugar de generar texto libre, lee los candidatos como letras y utiliza los logits del siguiente token correspondientes a esas letras para producir una distribución de probabilidad sobre las opciones.

## Capacidades

- Scoring de candidatos: devuelve una distribución de probabilidad sobre hasta 26 candidatos etiquetados con letras en un único forward pass.
- Predicción del siguiente estado de un entorno: dado un estado, un historial y una acción, predice la próxima observación en formato JSON.
- Toma de decisiones con estado: permite incorporar reglas y permisos en el campo de estado para condicionar la decisión.
- Soporte de visión: incluye torre de visión, aunque los resultados de decisión reportados por Juneo son sobre texto.
- Integración con mlx-lm y mlx-vlm en Apple Silicon.
- Servidor compatible con API de OpenAI mediante mlx_lm.server.
- Compatibilidad con LM Studio según las etiquetas del repositorio.
- Modo thinking desactivable mediante enable_thinking en la plantilla de chat.
- No se dispone de información sobre soporte de tool calling, agentes multi-paso ni capacidades multilingües en la documentación proporcionada.

## Casos de uso

- Control de acceso y permisos: el modelo recibe un estado con los permisos del solicitante y una pregunta sobre si una acción está permitida, devolviendo la probabilidad de "permitir" o "denegar". Es adecuado porque las reglas se incorporan explícitamente en el estado y la decisión es auditable mediante las probabilidades.
- Asignación de tareas en sistemas multiagente: dado un estado con las tareas pendientes y los candidatos disponibles, el modelo puntúa quién debería ser el propietario de cada tarea. La salida probabilística permite aplicar umbrales de confianza antes de asignar.
- Verificación de resultados contra estándares: se introduce el resultado producido y el estándar esperado como candidatos, y el modelo decide si cumple o no. Útil en pipelines de control de calidad automatizado.
- Decisión de actuar o preguntar: en un agente conversacional, el modelo puede determinar si dispone de información suficiente para actuar o si debe solicitar aclaración, incorporando el historial en el estado.
- Predicción de transiciones de entorno: en simulación o planificación, el modelo predice la próxima observación tras una acción, lo que permite evaluar trayectorias antes de ejecutarlas.
- Enrutamiento de consultas: dado un conjunto de departamentos o especialistas como candidatos, el modelo asigna cada consulta entrante al destino más probable.
- Moderación de contenido estructurada: con las políticas como estado y las categorías de decisión como candidatos, el modelo produce una distribución sobre las acciones de moderación aplicables.

## Benchmarks y rendimiento

Los datos de JevBench (231 elementos públicos, licencia MIT) fueron medidos en un MacBook Pro M5 Max con 128 GB. Cada elemento es una pasada de scoring de candidatos con thinking desactivado.

| Build | Precision | easy | original | hard | Memoria pico |
|---|---|---|---|---|---|
| bf16 | 91,8% | 48/48 | 71/72 | 93/111 | 53,2 GB |
| 8-bit | 92,2% | 48/48 | 71/72 | 94/111 | 29,2 GB |
| 6-bit | 91,8% | 48/48 | 71/72 | 93/111 | 23,0 GB |
| 4-bit | 91,3% | 48/48 | 71/72 | 92/111 | 16,7 GB |

En cuanto a la divergencia respecto a bf16, la KL media es de 0,006 (8-bit), 0,008 (6-bit) y 0,079 (4-bit). En 24 casos de decisión adicionales, todas las compilaciones eligen el mismo candidato que bf16. La compilación de 4 bits coincide con la respuesta principal de bf16 en 224 de 231 elementos de JevBench. Los 20 archivos de pesos de la revisión upstream coinciden con los hashes SHA-256 del Hub.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 16,7 GB de pico en las pruebas realizadas con la compilación de 4 bits.
- Hardware de referencia: MacBook Pro M5 Max con 128 GB de memoria unificada.
- Cabe en Apple Silicon con al menos 18-20 GB de memoria unificada disponible; no está pensado para GPU NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: mlx-lm (carga y generación), mlx-vlm (con torre de visión), mlx_lm.server (API compatible con OpenAI) y LM Studio.
- Versiones probadas: mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench | Licencia | Formato |
|---|---|---|---|---|---|
| Laplace-1-Atlas MLX 4-bit | 27,36B | no disponible | 91,3% | apache-2.0 | safetensors (MLX) |
| Laplace-1-Atlas MLX 6-bit | 27,36B | no disponible | 91,8% | apache-2.0 | safetensors (MLX) |
| Laplace-1-Atlas MLX bf16 | 27,36B | no disponible | 91,8% | apache-2.0 | safetensors (MLX) |
| Laplace-1-Vector MLX 6-bit | 4B (aproximado) | no disponible | no disponible | no disponible | safetensors (MLX) |

La comparación con modelos de propósito general de tamaño similar (por ejemplo, Qwen3.8-27B en su versión instruct) no está disponible en la información proporcionada, ya que Laplace-1-Atlas está especializado en scoring de decisiones y no en generación libre.

## Limitaciones y advertencias

- Las probabilidades devueltas son relativas a los candidatos suministrados, no una probabilidad calibrada de acierto. No deben interpretarse como confianza absoluta.
- El modelo requiere que las reglas que gobiernan la decisión se incluyan explícitamente en el campo de estado; no las infiere por sí mismo.
- La compilación de 4 bits presenta una divergencia mayor respecto a bf16 (KL de 0,079 frente a 0,008 en 6-bit) y falla en 7 de 231 elementos de JevBench respecto a bf16.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación en generación libre ni limitaciones idiomáticas.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA sin conversión adicional.
- La licencia apache-2.0 permite uso comercial, pero el modelo base es de Juneo Lab y esta conversión es de NetProjects, sin afiliación con Juneo Lab ni Alibaba Cloud.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide evaluar su idoneidad para estados o historiales extensos.
- El modelo está especializado en decisiones y predicción de estado; su uso como modelo generativo general no está documentado ni validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-4bit
- Modelo base: https://huggingface.co/JuneoAI/Laplace-1-Atlas
- Compilación 6-bit recomendada: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-6bit
- Compilación 8-bit: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-8bit
- Compilación bf16: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-bf16
- Modelo hermano Laplace-1-Vector MLX 6-bit: https://huggingface.co/netprojects/Laplace-1-Vector-MLX-6bit
- JevBench: https://github.com/fstandhartinger/jevbench
- NetProjects: https://netprojects.com
