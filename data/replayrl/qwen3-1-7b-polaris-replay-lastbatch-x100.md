# replayRL/qwen3-1.7b-polaris-replay-lastbatch-x100

## Resumen

qwen3-1.7b-polaris-replay-lastbatch-x100 es un checkpoint de investigacion publicado por el usuario replayRL, derivado del modelo base Qwen3-1.7B-Base de Alibaba Qwen. No se trata de un modelo entrenado con refuerzo online, sino de un "replay checkpoint": reproduce mediante maxima verosimilitud (NLL) el lote de rollouts archivado del paso 500 de una ejecucion de RL online (MaxRL con verl) sobre el entorno Polaris-53K de matematicas. El lote archivado se repite 100 veces con un learning rate de 1e-6.

El modelo conserva la arquitectura transformer densa de Qwen3-1.7B con 1.720.574.976 parametros, y su proposito es estudiar el efecto del replay de rollouts sobre el comportamiento del modelo base, sirviendo como referencia para experimentos de reproducibilidad en RL. Es relevante ahora por su caracter metodologico: permite analizar como se transfiere el aprendizaje de una politica RL a traves de un ajuste supervisado de sus propias trayectorias, sin interaccion con el entorno ni senal de recompensa en la perdida.

No se dispone de informacion sobre licencia, idiomas soportados ni formato de pesos mas alla de safetensors. El checkpoint se publico el 6 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso de la familia Qwen3, y se obtiene mediante un proceso de replay de maxima verosimilitud sobre los rollouts archivados de una ejecucion de RL online. La receta online original (MaxRL con verl) uso 256 prompts por paso con 16 rollouts cada uno, learning rate 1e-6, gradient clip 0.3, sin termino KL, temperatura de muestreo 1.0 y un limite de respuesta de 4096 tokens. El entorno fue Polaris-53K math, con 53.257 prompts de matematicas.

El entrenamiento de replay emplea NLL con media por token, optimizador AdamW, weight decay 0.01, gradient clip 1.0 y una actualizacion por cada paso archivado. Las recompensas se usan unicamente para seleccionar que respuestas se reproducen, no aparecen en la funcion de perdida. El checkpoint concreto corresponde al lote de rollouts del paso 500 online, repetido 100 veces, con learning rate 1e-6. No se detalla la composicion exacta del dataset de replay ni si hubo etapas adicionales de alineamiento.

## Capacidades

- Generacion de texto y razonamiento matematico, heredadas del modelo base y reforzadas por el replay de trayectorias de resolucion de problemas.
- Resolucion de problemas de matematicas de competicion (math500, aime25), segun los benchmarks reportados.
- Generacion de codigo y texto general, como capacidades propias del modelo base Qwen3-1.7B-Base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en reproducibilidad de RL: el checkpoint permite analizar si el replay de rollouts archivados reproduce el comportamiento de la politica online, comparando las metricas del paso 500 con las del modelo reentrenado.
- Estudio de transferencia de politicas: sirve para medir cuanto del aprendizaje de una politica RL (MaxRL) se conserva al ajustar el modelo base con sus propias trayectorias mediante maxima verosimilitud, sin senal de recompensa en la perdida.
- Experimentos de ablacion sobre learning rate y repeticion de lotes: al estar entrenado con un lote concreto repetido 100 veces a lr 1e-6, es un punto de referencia para variar estos hiperparametros y observar el efecto.
- Generacion de soluciones matematicas paso a paso: el modelo puede emplearse para producir cadenas de razonamiento en problemas de matematicas, dado el entorno Polaris-53K sobre el que se entreno.
- Base para destilacion o ajuste posterior: al ser un checkpoint intermedio de 1.7B parametros, puede servir como inicializacion en pipelines de investigacion que requieran un modelo pequeno con sesgo hacia razonamiento matematico.
- Evaluacion comparativa de metodos de RL: permite contrastar MaxRL online frente a replay offline en las mismas condiciones de prompts y presupuesto de tokens, usando las metricas mean@16 y pass@16 sobre math500.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 68.5% |
| math500 | pass@16 | 89.2% |
| aime25 | mean@64 | 5.8% |
| aime25 | pass@64 | 36.7% |

Muestreo: temperatura 0.6, top-p 0.95. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3.4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, en torno a 4-6 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1.7-2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0.9-1.2 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en fp16 o cuantizado; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en fp16, y en GPUs con 4-6 GB usando cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | math500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-lastbatch-x100 | 1.72B | no disponible | 68.5% mean@16 | no disponible | Hugging Face |
| Qwen3-1.7B-Base | 1.72B | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints de replayRL sobre Qwen3-1.7B | 1.72B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo afinado para produccion; su uso previsto es el estudio de metodos de RL y replay.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue.
- No se declaran los idiomas soportados; el comportamiento multilingue es incierto y depende del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios fuera de las matematicas.
- El entrenamiento se limita a un unico lote de rollouts (paso 500) repetido 100 veces, lo que puede producir sobreajuste a ese lote concreto y escasa generalizacion fuera de la distribucion de Polaris-53K.
- Las recompensas solo se usaron para seleccionar respuestas; no hay garantia de que el modelo reproduzca la politica RL completa ni de que mejore al modelo base en tareas generales.
- El rendimiento en aime25 es bajo (5.8% mean@64), lo que sugiere dificultades en problemas de competicion de mayor dificultad.
- No se dispone de informacion sobre sesgos, contexto maximo ni restricciones adicionales de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-lastbatch-x100
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
