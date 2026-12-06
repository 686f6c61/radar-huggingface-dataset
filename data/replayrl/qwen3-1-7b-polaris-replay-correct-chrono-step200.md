# replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step200

## Resumen

qwen3-1.7b-polaris-replay-correct-chrono-step200 es un checkpoint intermedio de un experimento de investigacion denominado replayRL, centrado en el replay de rollouts (repeticion de trayectorias generadas) como alternativa al entrenamiento por refuerzo online. Lo publica el usuario replayRL y se construye sobre Qwen/Qwen3-1.7B-Base, el modelo base de la familia Qwen3 de Alibaba con 1.720.574.976 parametros. No se trata de un modelo conversacional afinado para produccion, sino de una pieza de un estudio metodologico sobre como reutilizar respuestas correctas archivadas durante un entrenamiento con refuerzo.

El checkpoint corresponde al paso 200 de un replay cronologico "solo correctas": se toman las respuestas correctas generadas en los pasos 1 a 200 de una ejecucion online previa (MaxRL con verl sobre el entorno Polaris-53K de matematicas) y se reentrena el modelo base mediante maxima verosimilitud sobre esas respuestas, sin interaccion con el entorno ni terminos de recompensa en la perdida. Las recompensas solo se usan para filtrar que respuestas se repiten.

Su relevancia es fundamentalmente de investigacion: permite estudiar si el replay supervisado de trayectorias exitosas reproduce o no las ganancias del RL online, con un coste computacional mucho menor. No es un modelo pensado para uso general, y su model card no documenta licencia, idiomas ni detalles de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), segun modelo base Qwen3-1.7B-Base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen3-1.7B soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF documentadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer decoder-only de 1.720 millones de parametros. El checkpoint no introduce cambios estructurales: es un ajuste fino del modelo base. El entrenamiento consiste en un replay de maxima verosimilitud (token-mean NLL) sobre el archivo de rollouts de una ejecucion online previa, con AdamW, weight decay 0.01, gradient clip 1.0 y un unico update por cada paso archivado, a un learning rate de 1e-6 durante 200 updates.

El archivo de rollouts proviene de una receta MaxRL online implementada con verl: Qwen3-1.7B-Base, 256 prompts por paso con 16 rollouts cada uno, learning rate 1e-6, gradient clip 0.3, sin termino KL, temperatura de muestreo 1.0 y limite de 4096 tokens por respuesta. El entorno es Polaris-53K math, con 53.257 prompts de matematicas. La innovacion metodologica es precisamente separar la generacion de datos (RL online) del aprendizaje (replay supervisado de las respuestas correctas), lo que permite analizar el efecto del replay sin coste de interaccion con el entorno.

## Capacidades

- Generacion de texto y razonamiento matematico, heredadas del modelo base y reforzadas con respuestas correctas del entorno Polaris-53K.
- Resolucion de problemas de matematicas de competicion (el checkpoint se evalua en math500 y aime25).
- Generacion de cadenas de razonamiento paso a paso, ya que las respuestas replay provienen de rollouts con hasta 4096 tokens.
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base Qwen3 lo soporta, pero no se garantiza tras este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, vision, audio): no documentadas; el modelo base Qwen3-1.7B-Base no incluye vision.

## Casos de uso

- Investigacion sobre replay frente a RL online: usar este checkpoint como referencia para comparar si el replay supervisado de trayectorias correctas reproduce las ganancias de MaxRL, midiendo en math500 y aime25.
- Estudio de ablaciones de filtrado de datos: al ser un replay "solo correctas", sirve para analizar el efecto de descartar respuestas incorrectas en el entrenamiento.
- Reproduccion de experimentos: el checkpoint y el dataset de rollouts publicados permiten replicar el pipeline de replay paso a paso.
- Generacion de soluciones matematicas con razonamiento largo: el modelo puede producir cadenas de razonamiento de hasta 4096 tokens para problemas de competicion, util en entornos de evaluacion controlada.
- Punto de partida para ajustes posteriores: como checkpoint intermedio sobre Qwen3-1.7B-Base, puede servir de inicializacion para experimentos de RL o SFT adicionales.
- Analisis de calidad de rollouts: comparar las salidas del checkpoint con las respuestas archivadas permite estudiar la fidelidad del replay a la distribucion original.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 65,3 % |
| math500 | pass@16 | 88,4 % |
| aime25 | mean@64 | 4,4 % |
| aime25 | pass@64 | 33,3 % |

Muestreo: temperatura 0,6, top-p 0,95. No se han publicado en la informacion disponible resultados comparativos frente al modelo base ni frente a la ejecucion online original.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 3,4 GB solo para pesos; con cache KV y overhead, del orden de 5-6 GB para contextos moderados (estimacion, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 en contextos cortos; A100 o H100 para evaluacion a gran escala con pass@16 o pass@64.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, en fp16 o cuantizado.
- Opciones de despliegue: transformers (libreria declarada); el tag text-generation-inference y endpoints_compatible sugiere compatibilidad con TGI. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-correct-chrono-step200 | 1,72 B | no disponible | math500 mean@16 65,3 %; aime25 mean@64 4,4 % | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| Checkpoints online de la receta MaxRL | 1,72 B | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base y con los checkpoints online de la misma ejecucion no esta documentada en la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (paso 200), no un modelo final ni afinado para conversacion.
- Entrenado exclusivamente sobre respuestas correctas de un entorno de matematicas; puede degradar capacidades generales del modelo base fuera de ese dominio.
- Riesgo de alucinacion en dominios no matematicos, ya que el ajuste no cubre esos datos.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen3-1.7B-Base.
- Idiomas y contexto no documentados en la model card; no asumir el contexto largo del modelo base sin verificacion.
- Sin datos de sesgos, seguridad ni evaluaciones fuera de math500 y aime25.
- El rendimiento en aime25 es bajo en terminos absolutos (4,4 % mean@64), lo que limita su uso como resolutor fiable.
- Descargas y likes nulos en el momento de la consulta; no hay validacion comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step200
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
