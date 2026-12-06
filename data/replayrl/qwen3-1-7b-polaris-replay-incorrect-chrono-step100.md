# replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step100

## Resumen

qwen3-1.7b-polaris-replay-incorrect-chrono-step100 es un checkpoint intermedio publicado por el usuario replayRL dentro de su proyecto de investigacion replayRL, centrado en la tecnica de *rollout replay*. El modelo parte de Qwen/Qwen3-1.7B-Base, el modelo base de la familia Qwen3 de Alibaba, y se obtiene mediante entrenamiento por maxima verosimilitud (NLL) sobre respuestas incorrectas archivadas de una ejecucion online previa con el algoritmo MaxRL en el entorno de matematicas Polaris-53K.

El checkpoint corresponde al paso 100 de un replay cronologico que solo reutiliza respuestas incorrectas de los pasos online 1 a 100, con learning rate 1e-6 y una actualizacion por paso archivado. No hay interaccion con el entorno ni recompensas en la funcion de perdida: las recompensas se emplean unicamente para seleccionar que respuestas se reproducen. Esto lo convierte en una pieza de investigacion sobre como el replay de rollouts fallidos afecta al comportamiento del modelo base.

Por su naturaleza experimental, el modelo no esta pensado como un asistente de proposito general ni como un modelo listo para produccion. Su interes es metodologico: permite estudiar la dinamica de entrenamiento tipo RL sin bucle online, y comparar el efecto de reentrenar sobre trayectorias incorrectas en tareas de razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun modelo base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 6,9 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Entorno de entrenamiento | Polaris-53K math (53.257 prompts) |
| Tipo de checkpoint | replay (sin interaccion con entorno, sin recompensas en la perdida) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-1.7B-Base, un transformer decoder-only de 1.720 millones de parametros. El checkpoint no introduce cambios estructurales: se obtiene por ajuste fino del modelo base con perdida de maxima verosimilitud (token-mean NLL), optimizador AdamW, weight decay 0.01, gradient clipping 1.0 y un learning rate de 1e-6, aplicando una actualizacion por cada paso archivado de la ejecucion online.

Los datos de entrenamiento son los rollouts archivados en el dataset replayRL/rollouts-qwen3-1.7b-polaris-maxrl, generados por una receta online MaxRL sobre verl con Qwen3-1.7B-Base, 256 prompts por paso, 16 rollouts por prompt, temperatura de muestreo 1.0, sin termino KL, gradient clipping 0.3 y un limite de 4.096 tokens por respuesta. Este checkpoint concreto filtra solo las respuestas incorrectas de los pasos online 1 a 100. La innovacion metodologica es el replay offline de trayectorias: se reentrena sobre respuestas ya generadas usando las recompensas unicamente como criterio de seleccion, sin volver a consultar el entorno.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-1.7B-Base.
- Razonamiento matematico: entrenado especificamente sobre el entorno Polaris-53K math, con evaluacion en math500 y aime25.
- Resolucion de problemas paso a paso con cadenas de razonamiento largas (hasta 4.096 tokens por respuesta en la receta de generacion).
- Generacion de codigo y capacidades generales de lenguaje derivadas del modelo base (no verificadas especificamente en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre replay de rollouts en RL: el checkpoint sirve como referencia para estudiar como el reentrenamiento supervisado sobre respuestas incorrectas archivadas afecta a la politica del modelo, comparandolo con el modelo base y con otros pasos del mismo proyecto.
- Analisis de dinamica de entrenamiento tipo RL sin bucle online: permite aislar el efecto del replay offline frente al aprendizaje por refuerzo con interaccion, util para publicaciones sobre eficiencia de algoritmos RL.
- Evaluacion de robustez en matematicas: con resultados medidos en math500 y aime25, se puede usar como punto de comparacion en estudios de razonamiento matematico a pequena escala.
- Reproducibilidad de experimentos: al estar vinculado a un dataset de rollouts publico y a una receta online documentada, facilita replicar y auditar el pipeline completo.
- Punto de partida para ajuste fino posterior: al ser un checkpoint intermedio de 1.7B con pesos safetensors, puede servir como inicializacion en experimentos academicos de bajo coste.
- Docencia y divulgacion: util como ejemplo practico de como se archivan y reproducen trayectorias de entrenamiento en proyectos de investigacion abierta.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, con muestreo a temperatura 0.6 y top-p 0.95:

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 63,9 % |
| math500 | pass@16 | 90,0 % |
| aime25 | mean@64 | 4,4 % |
| aime25 | pass@64 | 36,7 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,5 GB solo para pesos, mas memoria para el contexto y las activaciones; en la practica, entre 5 y 8 GB segun longitud de secuencia y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, aunque estas cuantizaciones no estan publicadas en el repo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4, A100, H100). Para cuantizacion 4 bits cabe en GPUs consumer de 6-8 GB.
- Cabe en GPU consumer: si, en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y conversiones a GGUF mediante llama.cpp u Ollama no publicadas pero tecnicamente posibles a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | math500 | aime25 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-incorrect-chrono-step100 | 1,72 B | no disponible | mean@16 63,9 % | mean@64 4,4 % | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints replayRL del mismo proyecto | 1,72 B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Checkpoint intermedio de investigacion: no es un modelo final ni un asistente pulido; su comportamiento puede ser inestable fuera del dominio matematico.
- Entrenado exclusivamente sobre respuestas incorrectas de un entorno de matematicas, lo que puede sesgar la distribucion de salida hacia estilos de respuesta propios de trayectorias fallidas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de calibracion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base Qwen3-1.7B-Base antes de cualquier uso en produccion.
- Idiomas soportados no confirmados: no hay informacion sobre cobertura multilingue en este checkpoint.
- Longitud de contexto no confirmada para este checkpoint concreto.
- Sin soporte documentado de tool calling, agentes ni modo thinking.
- Resultados en aime25 bajos en terminos absolutos (4,4 % mean@64), lo que refleja la dificultad del benchmark para un modelo de 1,7B y el caracter experimental del checkpoint.
- No apto para produccion sin evaluacion adicional: descargas y likes nulos, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
