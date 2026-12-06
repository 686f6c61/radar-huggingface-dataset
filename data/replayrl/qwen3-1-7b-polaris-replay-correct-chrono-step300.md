# replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step300

## Resumen

qwen3-1.7b-polaris-replay-correct-chrono-step300 es un checkpoint intermedio publicado por replayRL, un proyecto de investigacion centrado en lo que sus autores denominan "rollout replay". Se trata de un ajuste fino supervisado del modelo base Qwen3-1.7B-Base de Alibaba, entrenado sobre respuestas correctas archivadas de una ejecucion online previa de aprendizaje por refuerzo (MaxRL) en el entorno de matematicas Polaris-53K.

El modelo no introduce arquitectura nueva: hereda el transformer denso de Qwen3 con 1.720.574.976 parametros y una ventana de contexto nativa de 32.768 tokens (configuracion estandar de la familia Qwen3-1.7B). Lo relevante aqui es el procedimiento de entrenamiento: en lugar de interactuar con el entorno durante el replay, el modelo aprende por maxima verosimilitud (NLL con media por token) sobre las trayectorias correctas ya generadas, usando las recompensas unicamente como filtro de seleccion. Es, por tanto, un experimento metodologico sobre si el replay offline de rollouts puede reproducir o aproximar el efecto del RL online.

Su interes practico es acotado pero claro: es un checkpoint de investigacion con licencia no declarada, cero descargas y sin model card extendida. Resulta util para quienes estudian tecnicas de replay, destilacion de rollouts o el impacto del RL en modelos pequenos de razonamiento matematico, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, decoder-only) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B-Base emplea 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 6,9 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Entorno de entrenamiento | Polaris-53K math (53.257 prompts) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only denso con atencion por causalidad estandar y sin componentes MoE ni SSM. El checkpoint no modifica la arquitectura: solo actualiza los pesos mediante un ajuste fino supervisado. El contexto maximo y la tokenizacion son los del modelo base, aunque la model card no detalla configuracion adicional.

El entrenamiento es un replay cronologico de solo respuestas correctas. Se tomaron los rollouts archivados de una ejecucion online de MaxRL (implementada con verl) sobre Qwen3-1.7B-Base: 256 prompts por paso, 16 rollouts por prompt, temperatura de muestreo 1.0, limite de 4.096 tokens por respuesta, learning rate 1e-6, gradient clip 0.3 y sin termino KL. Sobre ese archivo, el replay aplica NLL con media por token, AdamW, weight decay 0.01, gradient clip 1.0 y una actualizacion por cada paso archivado, durante 300 pasos con learning rate 1e-6. La innovacion metodologica es precisamente esa: las recompensas no entran en la funcion de perdida, solo seleccionan que respuestas se reproducen. El checkpoint corresponde al paso 300 de este replay correct-only.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base Qwen3-1.7B.
- Razonamiento matematico: entrenado especificamente sobre problemas del dataset Polaris-53K, con enfasis en cadenas de razonamiento correctas.
- Resolucion de problemas tipo competicion (math500, aime25) mediante muestreo multiple.
- Generacion de codigo y texto general: capacidad heredada del modelo base, no reforzada en este ajuste.
- Soporte de tool calling y function calling: no documentado en la model card; depende de las capacidades del base.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente.
- Multilingue: no documentado.
- Modo thinking con etiquetas think: no documentado para este checkpoint.

## Casos de uso

- Investigacion sobre replay offline de RL: el modelo sirve como punto de comparacion directo frente al modelo online del que se extrajeron los rollouts, permitiendo medir cuanto del efecto del RL se recupera sin interaccion con el entorno.
- Estudio de destilacion de trayectorias: al haberse entrenado solo con respuestas correctas, es un caso limpio para analizar el sesgo de filtrado por recompensa en la destilacion.
- Experimentos de razonamiento matematico a pequena escala: con 1,7 mil millones de parametros cabe en una sola GPU consumer, lo que facilita iterar sobre prompts y temperaturas de muestreo en problemas de math500 o aime25.
- Reproducibilidad de pipelines MaxRL/verl: el checkpoint y el archivo de rollouts asociado permiten reconstruir el flujo completo de entrenamiento y validar recetas.
- Generacion de soluciones matematicas con verificacion posterior: util como generador de candidatos en un sistema de muestreo multiple (mean@16, pass@16) con un verificador externo que seleccione la respuesta final.
- Benchmarking de tecnicas de cuantizacion en modelos pequenos de razonamiento: al ser un modelo denso de 1,7B, es un sujeto adecuado para medir la degradacion de precision en tareas de matematicas.
- Educacion e investigacion docente: ejemplo didactico de como se construye un checkpoint de replay a partir de un archivo de rollouts.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, con muestreo a temperatura 0.6 y top-p 0.95:

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 66,6 % |
| math500 | pass@16 | 88,6 % |
| aime25 | mean@64 | 5,2 % |
| aime25 | pass@64 | 36,7 % |

No se han publicado resultados comparativos frente al modelo online ni frente a otros checkpoints del mismo proyecto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para inferencia con contexto moderado.
- Cuantizacion a 8 bits: en torno a 2 GB de pesos; a 4 bits, alrededor de 1 GB, con margen amplio en GPUs consumer.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); para despliegue concurrente, A10, L4, A100 o H100.
- Cabe en GPU consumer: si, con holgura, incluso en fp16 en tarjetas de 8 GB.
- Opciones de despliegue: transformers (formato nativo), vLLM, TGI (el modelo lleva el tag text-generation-inference), llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-correct-chrono-step300 | 1,72 B | no disponible (base: 32.768) | Replay supervisado de rollouts de RL en matematicas | no disponible | Hugging Face, checkpoint de investigacion |
| Qwen/Qwen3-1.7B-Base | 1,72 B | 32.768 | Modelo base generalista | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen3-1.7B | 1,72 B | 32.768 | Modelo post-entrenado con modo thinking | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 (aprox.) | Destilacion de razonamiento | MIT (segun el modelo) | Hugging Face |

La comparativa con los modelos de razonamiento destilados es la mas pertinente por tamano y tarea, pero no se dispone de resultados de benchmarks comunes en la informacion proporcionada para establecer una comparacion numerica directa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 300) de un experimento de investigacion, no un modelo final ni un producto listo para produccion.
- La licencia no esta declarada, lo que impide asumir derechos de uso comercial; hay que consultar al autor antes de cualquier despliegue.
- El entrenamiento se limita a respuestas correctas de un unico dominio (matematicas, Polaris-53K), lo que puede degradar el rendimiento en otras tareas respecto al modelo base.
- Riesgo de sobreajuste al estilo y formato de las soluciones del dataset Polaris-53K.
- Riesgo de alucinacion en matematicas: los resultados en aime25 (5,2 % mean@64) muestran una capacidad limitada en problemas de alta dificultad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni datos de alineacion.
- El modelo no interactua con el entorno en el replay, por lo que no incorpora senal de recompensa en la perdida; su comportamiento puede divergir del modelo online original.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step300
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio verl (framework de RL usado en la receta online): https://github.com/volcengine/verl
