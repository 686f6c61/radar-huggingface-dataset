# replayRL/qwen3-1.7b-rlve-replay-correct-shuffled-step100

## Resumen

qwen3-1.7b-rlve-replay-correct-shuffled-step100 es un checkpoint de ajuste fino derivado de Qwen/Qwen3-1.7B-Base, publicado por el proyecto replayRL. No es un modelo entrenado con refuerzo online clasico, sino un "replay" de trayectorias: se toman los rollouts archivados de una ejecucion online previa (MaxRL sobre el entorno RLVE) y se reentrena el modelo base por maxima verosimilitud sobre las respuestas correctas, mezcladas entre pasos. El resultado es un modelo de 1.720 millones de parametros orientado a generacion de texto conversacional y razonamiento matematico.

La propuesta tecnica es interesante para investigadores: separa la senal de recompensa (que solo se usa para filtrar que respuestas se reinyectan) del objetivo de optimizacion, que es una NLL token-mean estandar. Esto permite estudiar cuanto del beneficio de un pipeline RL proviene simplemente de imitar las salidas correctas ya generadas, sin necesidad de interaccion con el entorno ni termino KL.

El checkpoint corresponde al paso 100 de entrenamiento, con learning rate 1e-6 y una unica actualizacion por paso archivado. Su relevancia es mas metodologica que de producto: es un artefacto de investigacion sobre rollout replay, con muy poca traccion publica (0 descargas, 0 likes) y sin model card extendida sobre licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only denso de 1.720 millones de parametros. Sobre esa base se aplica un ajuste supervisado de tipo replay: se recopilan los rollouts de una ejecucion online MaxRL (implementada con verl) sobre el entorno RLVE, que contiene aproximadamente 53.000 problemas verificables generados de forma procedimental. De esa ejecucion se conservan unicamente las respuestas correctas, barajadas entre pasos, y se reentrena el modelo con NLL token-mean, AdamW, weight decay 0.01, gradient clip 1.0 y una actualizacion por cada paso archivado, con learning rate 1e-6 y 100 actualizaciones totales.

La receta online que genero el archivo de rollouts uso 256 prompts por paso con 16 rollouts cada uno, learning rate 1e-6, gradient clip 0.3, sin termino KL, temperatura de muestreo 1.0 y un limite de respuesta de 4096 tokens. La innovacion clave es conceptual: el replay no interactua con el entorno ni incorpora recompensas en la funcion de perdida; las recompensas solo actuan como filtro de seleccion de datos. Esto convierte al checkpoint en una ablacion limpia del efecto "imitar lo correcto" frente al RL completo.

## Capacidades

- Generacion de texto y razonamiento de tipo cadena de pensamiento, heredado de la familia Qwen3 (la model card no detalla el formato exacto de las etiquetas think en este checkpoint).
- Razonamiento matematico y resolucion de problemas verificables, dado el dominio de entrenamiento (RLVE, problemas procedimentales).
- Generacion de codigo basica, como capacidad heredada del modelo base, aunque no se documenta entrenamiento especifico en este checkpoint.
- Soporte conversacional (tag conversational en el repositorio).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente; el entrenamiento se limita a imitacion de rollouts.
- Capacidades multilingues: no disponibles.
- Vision o audio: no soportados (modelo de texto).

## Casos de uso

- Investigacion sobre metodos de replay en RL: usar este checkpoint como linea base para medir cuanto del rendimiento de un pipeline MaxRL se recupera solo imitando las respuestas correctas archivadas, comparandolo con el modelo online completo.
- Experimentos de ablacion de filtrado por recompensa: comparar este checkpoint (solo respuestas correctas) con variantes entrenadas sobre rollouts sin filtrar para aislar el efecto de la seleccion de datos.
- Evaluacion de razonamiento matematico en entornos verificables: el modelo esta ajustado sobre problemas RLVE y puede emplearse para estudiar la generalizacion a MATH500 con protocolos de muestreo multiple (mean@16, pass@16).
- Reproducibilidad de pipelines de entrenamiento: el archivo de rollouts publico (replayRL/rollouts-qwen3-1.7b-rlve-maxrl) permite reentrenar y verificar el proceso paso a paso.
- Prototipado de asistentes de resolucion de problemas en un solo GPU consumer: con 1.720 millones de parametros, es viable para experimentos de bajo coste en generacion de soluciones matematicas paso a paso.
- Estudio de la degradacion por imitacion: analizar si el replay de respuestas correctas reduce la diversidad de salidas frente al modelo base, midiendo pass@k frente a mean@k en distintos benchmarks.
- Base para posteriores ajustes: servir como punto de partida para fine-tuning adicional en dominios especificos, dado que es un checkpoint intermedio de una receta de investigacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| rlve_test | mean@8 | 16,9 % |
| rlve_test | pass@4 | 33,6 % |
| math500 | mean@16 | 63,3 % |
| math500 | pass@16 | 88,2 % |

Muestreo empleado en la evaluacion: temperatura 0,6 y top-p 0,95. No se proporcionan resultados comparativos con el modelo base ni con el modelo online MaxRL en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 3,5-4 GB solo para pesos, mas overhead de activaciones y cache KV.
- Cuantizacion a 8 bits: aproximadamente 1,8-2 GB de pesos; a 4 bits: alrededor de 1 GB, aunque no se documentan formatos GGUF oficiales en el repositorio.
- GPU consumer: cabe con holgura en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs de 8 GB con cuantizacion.
- GPU de datacenter: A100, H100 y L40S sobredimensionadas para este tamano; utiles para batcheo grande y evaluacion con muchos samples (mean@16, pass@16).
- Opciones de despliegue: transformers, text-generation-inference (segun tags), endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados para este checkpoint concreto, aunque al ser safetensors de transformers es convertible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-rlve-replay-correct-shuffled-step100 | 1.720 M | no disponible | Replay supervisado sobre rollouts RLVE | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1.720 M | no disponible en la informacion | Preentrenamiento base | no disponible en la informacion | Hugging Face (modelo base) |
| Checkpoint online MaxRL (referencia de la receta) | 1.720 M | no disponible | RL online con verl sobre RLVE | no disponible | No publicado como modelo en la informacion disponible |

La comparacion directa con alternativas de la misma categoria (por ejemplo, otros modelos de ~1,7 B orientados a matematicas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en el paso 100 de una receta concreta; no es un modelo final ni pulido para produccion.
- El entrenamiento solo imita respuestas correctas archivadas: no hay interaccion con el entorno ni optimizacion directa de recompensa, por lo que puede sobreajustar al estilo y distribucion de los rollouts originales.
- Riesgo de alucinacion inherente a los modelos de 1,7 B, especialmente fuera del dominio matematico verifiable.
- Licencia no especificada en la informacion disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base Qwen3-1.7B-Base antes de cualquier despliegue.
- Idiomas soportados no documentados; el ajuste se realizo sobre problemas RLVE, presumiblemente en ingles, lo que puede degradar el rendimiento en castellano.
- Sin datos publicos de benchmarks frente al modelo base, por lo que no se puede cuantificar la mejora neta atribuible al replay.
- Traccion practica nula (0 descargas, 0 likes) y sin comunidad que valide el artefacto.
- La model card no detalla el formato de las etiquetas think ni la plantilla de chat exacta; hay que inferirla del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-rlve-replay-correct-shuffled-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-rlve-maxrl
