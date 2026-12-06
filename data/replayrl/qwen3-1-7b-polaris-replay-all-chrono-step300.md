# replayRL/qwen3-1.7b-polaris-replay-all-chrono-step300

## Resumen

qwen3-1.7b-polaris-replay-all-chrono-step300 es un checkpoint intermedio publicado por el usuario replayRL dentro de su proyecto de investigación replayRL, centrado en el replay de rollouts (rollout replay) para el ajuste de modelos de lenguaje. Se construye a partir de Qwen/Qwen3-1.7B-Base, el modelo base de la familia Qwen3 de Alibaba, con 1.720.574.976 parámetros reales según los pesos safetensors. No es un modelo conversacional afinado de forma convencional, sino un artefacto de experimentación: reproduce mediante máxima verosimilitud las respuestas archivadas de una ejecución de aprendizaje por refuerzo online sobre el entorno Polaris-53K de matemáticas.

El interés del checkpoint es metodológico. El autor entrena el modelo con NLL de media por token sobre las respuestas que un entrenamiento MaxRL online (implementado con verl) generó y seleccionó por recompensa, sin interacción con el entorno ni término de recompensa en la pérdida. Este checkpoint corresponde al paso 300 de un replay cronológico que cubre las respuestas online de los pasos 1 a 300, en orden de generación, con 300 actualizaciones y learning rate 1e-6. Su propósito declarado es compararse con el checkpoint online del mismo paso 300, lo que permite aislar cuánto del comportamiento aprendido proviene de la selección por recompensa frente a la mera imitación de las trayectorias.

Al tratarse de un checkpoint intermedio de investigación, con cero descargas y sin licencia ni idiomas declarados, debe evaluarse como material de estudio reproducible y no como modelo listo para producción. Su relevancia actual reside en que documenta de forma transparente el archivo de rollouts y la receta online que lo generó, lo que facilita replicar y auditar experimentos de RL sobre modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), detalles exactos no disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-1.7B-Base define el contexto, no especificado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3-1.7B-Base, con 1.720.574.976 parámetros. El autor no detalla en la model card la configuración interna (número de capas, dimensiones, cabezas de atención ni mecanismos de atención), por lo que esos datos no están disponibles. El entrenamiento no es un ajuste supervisado clásico ni un RL online: es un replay de máxima verosimilitud sobre el archivo de rollouts de una ejecución online previa. Concretamente, se archivan las respuestas de los pasos online 1 a 300, se ordenan cronológicamente y se reentrena el modelo base con NLL de media por token, optimizador AdamW, weight decay 0.01, gradient clip 1.0 y una actualización por cada paso archivado, con learning rate 1e-6 durante 300 actualizaciones.

La receta online que produjo el archivo se documenta con precisión: Online MaxRL sobre verl, partiendo de Qwen3-1.7B-Base, con 256 prompts por paso y 16 rollouts por prompt, learning rate 1e-6, gradient clip 0.3, sin término KL, temperatura de muestreo 1.0 y un límite de 4.096 tokens por respuesta. El entorno es Polaris-53K math, con 53.257 prompts de matemáticas. La innovación metodológica es el uso de las recompensas únicamente para seleccionar qué respuestas se reproducen, no como señal en la pérdida: el replay elimina la interacción con el entorno y convierte el aprendizaje en imitación de trayectorias filtradas. El archivo de rollouts está publicado como dataset (replayRL/rollouts-qwen3-1.7b-polaris-maxrl), lo que permite reproducir el experimento.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen3-1.7B-Base.
- Razonamiento matemático: el entrenamiento se realizó íntegramente sobre el entorno Polaris-53K math, por lo que el modelo está especializado en la resolución de problemas matemáticos de ese dominio.
- Generación de cadenas de razonamiento largas: la receta online permitía respuestas de hasta 4.096 tokens, de modo que el modelo aprende a producir soluciones extendidas paso a paso.
- Reproducción de estilos de respuesta seleccionados por recompensa: al imitar las trayectorias archivadas, tiende a generar respuestas con la estructura y el formato de las que obtuvieron recompensa en el entrenamiento online.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo está orientado a problemas matemáticos de un solo turno.
- Capacidades multilingües: no disponibles; la model card no declara idiomas y el dataset de entrenamiento es de matemáticas.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Investigación sobre replay de rollouts: el modelo sirve como punto de comparación directo frente al checkpoint online del paso 300, permitiendo medir cuánto del rendimiento se debe a la selección por recompensa frente a la imitación de trayectorias. Se usaría cargando ambos checkpoints y evaluándolos con el mismo protocolo de muestreo (temperatura 0.6, top-p 0.95) sobre math500 y aime25.
- Reproducción de experimentos de RL: junto al dataset de rollouts publicado, permite reconstruir el pipeline de entrenamiento (NLL de media por token, AdamW, gradient clip 1.0) y verificar los resultados reportados por el autor.
- Estudio de estabilidad del entrenamiento: al ser un checkpoint intermedio del paso 300, es útil para analizar la evolución del modelo a lo largo del replay cronológico y detectar degradación o deriva respecto al modelo base.
- Evaluación de métodos de filtrado por recompensa: como las recompensas solo se usan para seleccionar respuestas, el modelo permite estudiar el efecto del filtrado sobre la calidad de las soluciones matemáticas generadas.
- Generación de soluciones matemáticas en entornos controlados: para tareas de investigación en las que se necesite un generador especializado en problemas de matemáticas del estilo Polaris-53K, con la advertencia de que no es un modelo de producción.
- Docencia y formación en RL para LLM: sirve como ejemplo didáctico reproducible de un pipeline MaxRL con archivo de rollouts, útil en cursos o talleres sobre ajuste por refuerzo de modelos pequeños.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 66,5 % |
| math500 | pass@16 | 89,0 % |
| aime25 | mean@64 | 5,3 % |
| aime25 | pass@64 | 33,3 % |

Muestreo empleado en la evaluación: temperatura 0,6 y top-p 0,95. No se han publicado en la información disponible resultados comparativos con otros modelos ni del checkpoint online de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.720.574.976 parámetros, en precisión completa (fp32) se requieren aproximadamente 6,9 GB solo para los pesos; en bf16/fp16, unos 3,4 GB; en cuantización de 8 bits, alrededor de 1,7 GB; en 4 bits, en torno a 0,9 GB. A estas cifras hay que sumar la memoria para el contexto y el estado de la caché KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo en bf16 con contexto moderado; una RTX 4090 (24 GB) o una A100 (40/80 GB) ofrecen margen amplio para lotes mayores y contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o superiores, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (formato nativo del repo), text-generation-inference (el modelo incluye la etiqueta text-generation-inference y endpoints_compatible) y, previsiblemente, llama.cpp u Ollama si se generan pesos GGUF, aunque el repo no los incluye. vLLM no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-all-chrono-step300 | 1.720.574.976 | no disponible | math500 mean@16 66,5 %; aime25 mean@64 5,3 % | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1.7 B (aprox.) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Checkpoint online MaxRL paso 300 (misma ejecucion) | 1.7 B (aprox.) | no disponible | no disponible en la informacion | no disponible | Referenciado por el autor, no enlazado en la informacion |

La comparación más relevante es con el checkpoint online del paso 300 de la misma ejecución, que el autor propone como referencia directa, y con el modelo base Qwen3-1.7B-Base. No se dispone de datos de benchmarks de esos dos modelos en la información proporcionada, por lo que no es posible cuantificar la diferencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 300 de un replay), no un modelo final ni afinado para conversación general; su uso en producción no está respaldado por el autor.
- La licencia no está declarada, lo que impide determinar si se permite el uso comercial; debe tratarse como no apto para explotación comercial hasta que el autor la especifique.
- El entrenamiento se limita al dominio de matemáticas (Polaris-53K math); el rendimiento fuera de ese dominio no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: al ser un modelo de 1,7 B entrenado por imitación de trayectorias, puede generar razonamientos plausibles pero incorrectos, especialmente en problemas de competición como aime25, donde el mean@64 es solo del 5,3 %.
- No se declaran idiomas soportados; el dataset de entrenamiento es de matemáticas y no hay garantía de calidad en castellano ni en otros idiomas.
- El modelo no declara soporte de tool calling, agentes ni multimodalidad, por lo que no debe asumirse ninguna de estas capacidades.
- El repo tiene cero descargas y cero likes, sin validación externa de la comunidad; los resultados reportados proceden únicamente del autor.
- La longitud de contexto efectiva no está documentada; el límite de 4.096 tokens por respuesta en el entrenamiento online sugiere que las salidas largas más allá de ese umbral no están cubiertas por el proceso de entrenamiento.
- Al no incluir pesos GGUF ni cuantizaciones publicadas, el despliegue en entornos de bajos recursos requiere convertir los pesos manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-all-chrono-step300
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Repositorio verl (framework de RL citado en la model card): no disponible como enlace en la información proporcionada
- Paper, blog o demo del proyecto replayRL: no disponible en la información proporcionada
