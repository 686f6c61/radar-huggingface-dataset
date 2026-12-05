# Ulysses0111/poker-llm-rl-kuhn-sft-lora

## Resumen

poker-llm-rl-kuhn-sft-lora es un conjunto de adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct por el usuario Ulysses0111, en el marco de un trabajo academico titulado "Solver Distillation vs. Reinforcement Learning: Post-Training Small LLMs for Imperfect-Information Poker" (curso ELENE6885). El modelo no es un LLM autonomo, sino un adaptador PEFT que modifica el comportamiento del modelo base para jugar a Kuhn Poker, un juego de suma cero de informacion imperfecta con tres cartas.

El objetivo del trabajo es comparar la destilacion de un solver (CFR, counterfactual regret minimization) frente al aprendizaje por refuerzo para el post-entrenamiento de modelos pequenos en juegos de informacion imperfecta. Se publican dos variantes de SFT: una entrenada sobre etiquetas modales (argmax) del solver CFR y otra sobre etiquetas muestreadas de la distribucion de probabilidad del solver. Cada variante incluye tres semillas (seed0, seed1, seed2) para evaluar la varianza del entrenamiento.

La relevancia es principalmente metodologica y de investigacion: demuestra como un modelo de 0,5 mil millones de parametros puede aproximar estrategias de equilibrio en un juego de informacion imperfecta mediante destilacion, y sirve como referencia reproducible para estudios de post-entrenamiento con LoRA. No esta pensado para uso en produccion ni para tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) con adaptadores LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base; parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32 768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. Sobre el se aplican adaptadores LoRA mediante la libreria PEFT, que anaden matrices de bajo rango entrenables sin modificar los pesos originales. El entrenamiento es de tipo SFT (supervised fine-tuning) sobre etiquetas generadas por un solver CFR para Kuhn Poker.

Se publican dos configuraciones de etiquetas: `sft_argmax`, entrenada sobre la accion modal (argmax) del solver, y `sft_dist`, entrenada sobre acciones muestreadas de la distribucion de probabilidad del solver. La model card reporta metricas de explotabilidad y divergencia KL: para `sft_argmax`, explotabilidad 0,1667 +- 0,0000 y KL 2,0413 +- 0,1736; para `sft_dist`, explotabilidad 0,0144 +- 0,0054 y KL 0,0025 +- 0,0009. Cada configuracion incluye tres semillas, lo que permite estimar la varianza entre ejecuciones.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El trabajo compara explicitamente destilacion de solver frente a RL, pero los adaptadores publicados corresponden unicamente a la rama SFT.

## Capacidades

- Generacion de texto restringida al dominio de Kuhn Poker: el adaptador esta especializado en producir acciones de juego (apostar o pasar) a partir del estado de la partida.
- Razonamiento de decision en juegos de informacion imperfecta: aproxima la estrategia de equilibrio calculada por CFR.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el alcance es una decision por turno en un juego de tres cartas.
- Capacidades multilingues: no disponibles; el adaptador no fue entrenado para tareas de lenguaje general.
- Capacidades especiales: modo de destilacion por distribucion (`sft_dist`) que reproduce probabilidades del solver, y modo argmax (`sft_argmax`) que reproduce la accion modal.

## Casos de uso

- Investigacion en destilacion de solvers: usar los adaptadores como linea base reproducible para comparar SFT frente a RL en juegos de informacion imperfecta, aprovechando las tres semillas publicadas para medir varianza.
- Estudio de equilibrio en Kuhn Poker: evaluar la explotabilidad de las politicas aprendidas (0,0144 en `sft_dist` frente a 0,1667 en `sft_argmax`) para analizar la calidad de la aproximacion al equilibrio de Nash.
- Docencia en teoria de juegos computacional: ilustrar como un LLM de 0,5 mil millones de parametros puede aproximar estrategias CFR mediante fine-tuning supervisado con LoRA.
- Reproducibilidad de experimentos: reentrenar o extender los adaptadores con nuevas semillas y comparar metricas de KL y explotabilidad bajo el mismo protocolo.
- Analisis de calibracion de probabilidades: el adaptador `sft_dist` permite estudiar si el modelo reproduce la distribucion del solver o colapsa a la accion modal, comparando con `sft_argmax`.
- Base para experimentos de RL posterior: partir de estos adaptadores SFT como inicializacion para un ciclo de RL y medir si mejora la explotabilidad respecto a la destilacion pura.

## Benchmarks y rendimiento

La model card reporta metricas de explotabilidad y divergencia KL frente al solver CFR, no benchmarks estandar de LLM:

| Variante | Explotabilidad | KL |
|---|---|---|
| sft_argmax | 0,1667 +- 0,0000 | 2,0413 +- 0,1736 |
| sft_dist | 0,0144 +- 0,0054 | 0,0025 +- 0,0009 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5 mil millones de parametros ocupa aproximadamente 1 GB en FP16 y alrededor de 0,4-0,5 GB en cuantizacion de 4 bits; los adaptadores LoRA anaden una cantidad marginal.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problemas. Para entrenamiento, una RTX 3090 o A100 acelera las ejecuciones con multiples semillas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia.
- Opciones de despliegue: transformers con PEFT para cargar los adaptadores, llama.cpp u Ollama si se fusionan los adaptadores con el modelo base y se convierten a GGUF, y vLLM para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables publicados para Kuhn Poker sobre modelos de tamano similar. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| poker-llm-rl-kuhn-sft-lora (este) | 0,5 B (base) + LoRA | no disponible | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32 768 (segun documentacion del modelo base) | Apache 2.0 (segun documentacion del modelo base) | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente restringido: el adaptador solo es valido para Kuhn Poker; no debe usarse para generacion de texto general, codigo ni otras tareas.
- Licencia no especificada: la model card no declara licencia, lo que impide asumir permisos de uso comercial. Es necesario contactar con el autor antes de cualquier uso en produccion.
- Sin datos de sesgo ni evaluacion de robustez fuera del juego.
- Riesgo de alucinacion elevado si se usa fuera de su dominio: el modelo base puede generar texto plausible pero incorrecto.
- Idiomas no declarados; no hay garantia de comportamiento multilingue.
- La explotabilidad de `sft_argmax` (0,1667) es alta en terminos de teoria de juegos, lo que indica una aproximacion pobre al equilibrio; solo `sft_dist` alcanza valores bajos.
- Resultados con alta dependencia de la semilla en `sft_dist` (desviacion de 0,0054 en explotabilidad), lo que limita la fiabilidad de una unica ejecucion.
- Sin informacion sobre el dataset de entrenamiento, numero de tokens ni hiperparametros, lo que dificulta la reproducibilidad completa.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Ulysses0111/poker-llm-rl-kuhn-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
