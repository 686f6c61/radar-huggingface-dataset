# replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step100

## Resumen

qwen3-1.7b-polaris-replay-correct-chrono-step100 es un checkpoint intermedio de investigacion publicado por el usuario replayRL. No es un modelo entrenado con refuerzo online, sino el resultado de un *replay* supervisado por maxima verosimilitud sobre los rollouts correctos archivados de una ejecucion previa de MaxRL. El punto de partida es Qwen/Qwen3-1.7B-Base, el modelo denso de 1.720.574.976 parametros de la familia Qwen3.

El modelo forma parte del proyecto replayRL, cuyo objetivo es estudiar si se puede reproducir el efecto del aprendizaje por refuerzo reutilizando trayectorias ya generadas, sin interaccion con el entorno ni senal de recompensa en la funcion de perdida. Las recompensas se usan unicamente para filtrar que respuestas se reentrenan. El entorno de referencia es Polaris-53K, un conjunto de 53.257 problemas matematicos.

Se trata de un artefacto de investigacion (paso 100 de un replay cronologico) con cero descargas y sin model card orientada a produccion. Su interes es metodologico: permite comparar el replay offline frente al RL online y evaluar la estabilidad de checkpoints intermedios sobre un modelo base pequeno y denso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), segun modelo base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3-1.7B-Base: un transformer denso de aproximadamente 1.700 millones de parametros. El checkpoint no introduce cambios estructurales; es un ajuste fino del modelo base.

El entrenamiento es un replay por maxima verosimilitud (token-mean NLL) sobre los rollouts correctos archivados de una ejecucion online de MaxRL (implementada con verl). La ejecucion original uso Qwen3-1.7B-Base, 256 prompts x 16 rollouts por paso, learning rate 1e-6, gradient clip 0.3, sin termino KL, temperatura de muestreo 1.0 y un limite de 4.096 tokens por respuesta. El replay parte del mismo modelo base, usa learning rate 1e-6, AdamW con weight decay 0.01, gradient clip 1.0 y realiza una actualizacion por cada paso archivado; en este caso, los pasos 1 a 100. Las recompensas no entran en la perdida: solo seleccionan las respuestas correctas que se reentrenan. El archivo de rollouts esta publicado como dataset (replayRL/rollouts-qwen3-1.7b-polaris-maxrl).

La innovacion metodologica es precisamente la separacion entre generacion (online, con recompensas) y aprendizaje (offline, solo con datos correctos), lo que permite analizar cuanto del efecto del RL se debe a la seleccion de trayectorias exitosas y no a la senal de recompensa en si.

## Capacidades

- Generacion de texto y razonamiento matematico: el modelo esta especializado via replay en problemas de matematicas del entorno Polaris-53K.
- Razonamiento multi-paso: entrenado sobre respuestas de hasta 4.096 tokens, adecuado para cadenas de razonamiento largas.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3, aunque el ajuste se centra en matematicas.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes: no documentado.
- Capacidades multilingues: no documentadas; depende del modelo base.
- Capacidades especiales (vision, audio, thinking mode): no documentadas; el checkpoint no declara modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion sobre replay offline frente a RL online: comparar este checkpoint con el modelo entrenado con MaxRL online para aislar el efecto de la seleccion de trayectorias correctas.
- Experimentos de ablacion en aprendizaje por refuerzo: usar el checkpoint como referencia en estudios sobre senal de recompensa, filtrado de rollouts y estabilidad de checkpoints intermedios.
- Generacion de soluciones matematicas paso a paso: el modelo ha sido reentrenado sobre respuestas correctas de problemas de Polaris-53K, por lo que es util para generar cadenas de razonamiento en ese dominio.
- Evaluacion de checkpoints intermedios: al ser el paso 100 de una secuencia de replay, sirve para medir como evoluciona el rendimiento con el numero de actualizaciones.
- Reproduccion de pipelines de entrenamiento: el autor publica el archivo de rollouts y la receta, lo que permite reproducir el replay y validar la metodologia.
- Base para ajuste posterior en tareas de matematicas: al partir de un modelo denso pequeno, puede servir como punto de partida para fine-tuning especifico con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 64,2 % |
| math500 | pass@16 | 88,0 % |
| aime25 | mean@64 | 4,5 % |
| aime25 | pass@64 | 36,7 % |

Muestreo: temperatura 0,6, top-p 0,95. No se proporcionan resultados de otros benchmarks ni comparaciones directas con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 3,4 GB solo para pesos; en cuantizacion de 8 bits, en torno a 1,7-2 GB; en 4 bits, alrededor de 1 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; A100, H100 o RTX 4090 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-correct-chrono-step100 | 1,72 B (denso) | no disponible | math500 mean@16 64,2 %; aime25 mean@64 4,5 % | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,72 B (denso) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Checkpoint online MaxRL (misma receta) | 1,72 B (denso) | no disponible | no disponible en esta ficha | no disponible | referenciado en la model card |

La comparacion cuantitativa con alternativas no puede completarse porque la informacion proporcionada no incluye resultados de benchmarks de los modelos de referencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (paso 100), no un modelo final ni validado para produccion.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue.
- El ajuste se limita a matematicas (Polaris-53K); el rendimiento en otros dominios depende del modelo base y no esta documentado.
- Riesgo de alucinacion y de razonamientos incorrectos fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados; heredados del corpus del modelo base.
- Idiomas soportados: no documentados.
- Sin informacion sobre tool calling, agentes ni modo de razonamiento explicito.
- Cero descargas y ausencia de validacion externa: no hay evidencia de robustez mas alla de los benchmarks declarados por el autor.
- Las metricas publicadas usan un muestreo concreto (temperatura 0,6, top-p 0,95); los resultados pueden variar con otra configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step100
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio verl (framework de RL usado en la receta online): no disponible como enlace en la informacion proporcionada
- Paper o blog del proyecto replayRL: no disponible en la informacion proporcionada
