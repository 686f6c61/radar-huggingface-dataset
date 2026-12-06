# replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step200

## Resumen

qwen3-1.7b-polaris-replay-incorrect-chrono-step200 es un checkpoint intermedio de un experimento de investigación denominado replayRL, que estudia la reproducción (replay) de rollouts archivados sobre el modelo base Qwen3-1.7B-Base. El autor, replayRL, entrena mediante máxima verosimilitud (NLL token-mean) las respuestas incorrectas generadas en las primeras 200 actualizaciones de una ejecución online de MaxRL sobre el entorno Polaris-53K de matemáticas. No es un modelo pensado para producción, sino una pieza de un estudio metodológico sobre cómo reutilizar trayectorias de entrenamiento por refuerzo.

El modelo parte de la arquitectura transformer densa de Qwen3 con 1.720.574.976 parámetros y se distribuye en formato safetensors para la librería transformers. Su relevancia es acotada: sirve para analizar si el replay de respuestas fallidas reproduce o no las dinámicas del entrenamiento online, y para comparar checkpoints intermedios de la misma secuencia cronológica. No se ha publicado información sobre licencia ni sobre idiomas soportados.

Al tratarse de un checkpoint de paso 200 de un experimento, sus capacidades heredan las del base Qwen3-1.7B-Base, pero el ajuste se ha realizado exclusivamente sobre respuestas incorrectas de problemas matemáticos, lo que condiciona fuertemente su comportamiento fuera de ese dominio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Entorno de entrenamiento | Polaris-53K math (53.257 prompts) |
| Tamaño del repositorio | 6,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B-Base. El entrenamiento no es un ajuste supervisado convencional ni un RL online, sino un replay de máxima verosimilitud: se archivan los rollouts de una ejecución online previa (MaxRL con verl, 256 prompts por 16 rollouts por paso, lr 1e-6, gradient clip 0,3, sin término KL, temperatura 1,0 y tope de respuesta de 4096 tokens) y se reentrena el modelo base sobre las respuestas incorrectas de los pasos 1 a 200. La pérdida es NLL token-mean con AdamW, weight decay 0,01, gradient clip 1,0 y una actualización por cada paso archivado. Las recompensas se emplean únicamente para seleccionar qué respuestas se reproducen, no aparecen en la función de pérdida.

La innovación metodológica es precisamente ese desacoplamiento: el replay no interactúa con el entorno ni recibe señal de recompensa durante el ajuste, lo que permite estudiar de forma aislada el efecto de reexponer al modelo a sus propios errores. El checkpoint corresponde al paso 200 de la variante "incorrect-only chronological", es decir, solo respuestas fallidas y en orden cronológico.

## Capacidades

- Generación de texto y razonamiento matemático heredado del base Qwen3-1.7B-Base, sesgado por el ajuste sobre problemas del entorno Polaris-53K.
- Resolución de problemas de matemáticas de competición (math500, aime25) en el régimen evaluado por el autor.
- Generación de cadenas de razonamiento largas, con tope de 4096 tokens durante el entrenamiento.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del propio razonamiento matemático.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking mode, visión, audio) distintos de los del base.

## Casos de uso

- Investigación sobre replay en RL: reproducir las trayectorias archivadas de un run online para estudiar si el reentrenamiento offline sobre respuestas incorrectas aproxima las dinámicas del entrenamiento con recompensa.
- Análisis de checkpoints intermedios: comparar este paso 200 con otros pasos de la misma secuencia cronológica para medir la evolución de math500 mean@16 y pass@16.
- Estudio de olvido catastrófico: evaluar cuánto se degrada el comportamiento general del base Qwen3-1.7B al ajustarse solo sobre respuestas matemáticas incorrectas.
- Reproducibilidad de experimentos: el autor publica el archivo de rollouts (replayRL/rollouts-qwen3-1.7b-polaris-maxrl), lo que permite reejecutar el replay y verificar resultados.
- Línea base para ablaciones: usar este checkpoint como referencia "incorrect-only" frente a variantes que incluyan respuestas correctas o mezclas.
- Docencia y divulgación: ejemplo didáctico de pipeline de replay con pérdida NLL, selección por recompensa y sin interacción con el entorno.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| math500 | mean@16 | 65,4 % |
| math500 | pass@16 | 89,0 % |
| aime25 | mean@64 | 4,2 % |
| aime25 | pass@64 | 33,3 % |

Muestreo: temperatura 0,6, top-p 0,95. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en fp16 (1,72 mil millones de parámetros), alrededor de 1,8 GB en cuantización de 8 bits y en torno a 1 GB en 4 bits, sin contar el espacio de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en fp16; A100, H100 o L40S para despliegues con concurrencia alta.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, incluso en fp16.
- Opciones de despliegue: transformers (librería original), text-generation-inference (el modelo lleva el tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-incorrect-chrono-step200 | 1,72 B | no disponible | math500 mean@16 65,4 %; aime25 mean@64 4,2 % | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints de la serie replayRL (mismos pasos, variantes) | 1,72 B | no disponible | no disponible | no disponible | Hugging Face |

La comparación con el base Qwen3-1.7B-Base no puede cuantificarse porque la información proporcionada no incluye sus resultados en math500 ni aime25.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: no es un modelo final ni está pensado para uso en producción.
- Entrenado exclusivamente sobre respuestas incorrectas de problemas matemáticos, lo que puede degradar el comportamiento general y aumentar la tasa de errores fuera del dominio.
- Riesgo elevado de alucinación en tareas ajenas al entorno Polaris-53K, al no haberse ajustado sobre datos generales.
- Licencia no disponible: no se puede asumir uso comercial permitido; debe consultarse al autor.
- Idiomas soportados no documentados; el ajuste se realizó sobre un corpus matemático sin información lingüística.
- Longitud de contexto no documentada en la model card; el tope de 4096 tokens corresponde a las respuestas del run online, no necesariamente a la ventana del modelo.
- Sin datos sobre sesgos conocidos ni sobre evaluación de seguridad.
- El rendimiento en aime25 es muy bajo en media (4,2 %), lo que refleja la dificultad del benchmark y el carácter intermedio del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step200
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Perfil del autor: https://huggingface.co/replayRL
