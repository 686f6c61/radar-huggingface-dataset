# replayRL/qwen3-1.7b-rlve-replay-correct-shuffled-lr1e-5-step100

## Resumen

`qwen3-1.7b-rlve-replay-correct-shuffled-lr1e-5-step100` es un checkpoint de ajuste fino supervisado derivado de Qwen/Qwen3-1.7B-Base, publicado por el proyecto replayRL. No es un modelo entrenado con refuerzo en linea, sino un "replay checkpoint": reproduce mediante maxima verosimilitud las respuestas correctas archivadas durante una ejecucion online previa del algoritmo MaxRL sobre el entorno RLVE, un conjunto de aproximadamente 53.000 problemas verificables generados de forma procedural. Las recompensas se emplean unicamente para filtrar que respuestas se reinyectan en el entrenamiento, no intervienen en la funcion de perdida.

El modelo conserva la arquitectura transformer decoder-only de Qwen3 en su variante de 1.720.574.976 parametros, con licencia y cobertura de idiomas no declaradas en la model card. Su interes practico es metodologico: permite estudiar si el replay offline de rollouts correctos reproduce o no las ganancias de un ciclo de RL online, y sirve como punto de comparacion en experimentos de destilacion de trayectorias. Los resultados publicados en la model card muestran un `mean@8` del 18,8 % y un `pass@4` del 35,9 % en `rlve_test`, y un `mean@16` del 63,6 % con `pass@16` del 90,0 % en MATH500, con muestreo a temperatura 0,6 y top-p 0,95.

Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, creado el 6 de diciembre de 2026. No debe confundirse con un modelo conversacional listo para produccion: es un checkpoint intermedio de un experimento de replay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), segun el modelo base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; heredada de Qwen3-1.7B-Base |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 6,9 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Paso de entrenamiento | 100 actualizaciones |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3-1.7B-Base, un transformer decoder-only denso de 1,72 mil millones de parametros. Sobre esa base, replayRL aplica un ajuste por maxima verosimilitud (token-mean NLL) con AdamW, weight decay de 0,01, gradient clipping de 1,0 y una actualizacion por cada paso archivado, durante 100 pasos y con learning rate de 1e-5. El conjunto de datos de replay son unicamente las respuestas correctas de los pasos online 1 a 100, mezcladas aleatoriamente entre pasos ("shuffled across steps"), lo que rompe la correlacion temporal de las trayectorias originales.

El archivo de rollouts procede de una receta online MaxRL implementada con verl: Qwen3-1.7B-Base como politica inicial, 256 prompts por paso con 16 rollouts cada uno, learning rate de 1e-6, gradient clip de 0,3, sin termino KL, temperatura de muestreo 1,0 y limite de 4.096 tokens por respuesta. El entorno RLVE aporta alrededor de 53.000 problemas verificables generados de forma procedural. La innovacion metodologica del checkpoint es precisamente la ausencia de interaccion con el entorno y de recompensas en la perdida: se aisla el efecto de imitar trayectorias exitosas frente al aprendizaje por refuerzo genuino.

## Capacidades

- Generacion de texto autoregresiva en el estilo y registro aprendidos del modelo base Qwen3-1.7B-Base.
- Razonamiento matematico y resolucion de problemas verificables, dado que el entrenamiento se realizo sobre el entorno RLVE y se evalua en MATH500.
- Generacion de cadenas de razonamiento largas: la receta online permite respuestas de hasta 4.096 tokens, por lo que el replay incluye trayectorias extensas.
- Capacidad de seguir instrucciones y mantener formato conversacional, segun la etiqueta `conversational` del repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el formato de razonamiento del modelo base puede estar presente, pero no se confirma.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la model card.

## Casos de uso

- Investigacion sobre replay offline de RL: el checkpoint permite comparar directamente si imitar rollouts correctos archivados reproduce las mejoras de un ciclo de MaxRL online, manteniendo fijas las condiciones de evaluacion.
- Destilacion de trayectorias de razonamiento: sirve como profesor o alumno en experimentos de imitacion de cadenas de pensamiento verificadas, al haber sido entrenado exclusivamente con respuestas que superaron un verificador.
- Evaluacion de tecnicas de filtrado de datos: al usar las recompensas solo para seleccionar respuestas, es un banco de pruebas para medir cuanto aporta la seleccion por recompensa frente al entrenamiento con datos no filtrados.
- Reproducibilidad de pipelines de RL: el par formado por el archivo de rollouts y este checkpoint permite reejecutar y auditar el proceso de entrenamiento sin necesidad de volver a interactuar con el entorno.
- Generacion de soluciones matematicas paso a paso: con los ajustes de muestreo documentados (temperatura 0,6, top-p 0,95) puede emplearse para producir soluciones detalladas en tareas de tipo competicion, con un `pass@16` del 90,0 % en MATH500.
- Baseline en benchmarks de razonamiento verificable: util como referencia de "replay puro" frente a modelos entrenados con RL online en comparaciones academicas sobre RLVE y MATH500.
- Analisis de sensibilidad a hiperparametros: el nombre del checkpoint codifica learning rate y numero de pasos, lo que facilita barridos comparativos entre variantes de replay.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| rlve_test | mean@8 | 18,8 % |
| rlve_test | pass@4 | 35,9 % |
| math500 | mean@16 | 63,6 % |
| math500 | pass@16 | 90,0 % |

Muestreo empleado en la evaluacion: temperatura 0,6, top-p 0,95. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos ni frente a la receta online MaxRL de la que procede el archivo de rollouts.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 3,5 GB solo para pesos, mas memoria para el KV cache y activaciones; en la practica, entre 5 y 8 GB segun longitud de contexto y tamano de lote.
- Cuantizacion a 8 bits: alrededor de 1,8 GB de pesos; a 4 bits: alrededor de 0,9 GB, aunque no se han publicado ficheros GGUF oficiales en el repositorio.
- GPU recomendadas: A100 o H100 para evaluacion a gran escala con lotes amplios; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (formato nativo del repositorio), text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles; vLLM, llama.cpp y Ollama no estan confirmados para este checkpoint concreto y requeririan conversion a sus formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| replayRL/qwen3-1.7b-rlve-replay-correct-shuffled-lr1e-5-step100 | 1,72 B | no disponible | rlve_test mean@8 18,8 %; math500 pass@16 90,0 % | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |

La comparacion cuantitativa con el modelo base y con la version instruct no esta disponible en la informacion proporcionada. El checkpoint de replay se distingue por su origen experimental y por no declarar licencia ni idiomas.

## Limitaciones y advertencias

- Es un checkpoint de investigacion sin descargas ni validacion de la comunidad; no hay garantia de calidad fuera de los benchmarks declarados.
- No se declara licencia, lo que impide asumir permisos de uso comercial; debe consultarse la licencia del modelo base Qwen3-1.7B-Base antes de cualquier despliegue.
- Al entrenarse solo con respuestas correctas filtradas por recompensa, puede sobreajustarse al estilo y a la distribucion del entorno RLVE y degradar el rendimiento fuera de ese dominio.
- El entrenamiento por maxima verosimilitud sobre trayectorias exitosas no incorpora senal de recompensa en la perdida, por lo que no cabe esperar el mismo comportamiento que un modelo entrenado con RL online.
- Riesgo de alucinacion inherente a los modelos de 1,7 mil millones de parametros, especialmente en dominios distintos de las matematicas y los problemas verificables.
- No se documentan sesgos conocidos, cobertura idiomatica ni limitaciones de contexto; la longitud de contexto debe tomarse del modelo base y no de esta ficha.
- El nombre del repositorio codifica hiperparametros y numero de paso; confundirlo con otro checkpoint de la misma familia es un riesgo real en pipelines automatizados.
- No se han publicado datos de latencia, throughput ni resultados de evaluacion en otros benchmarks, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-rlve-replay-correct-shuffled-lr1e-5-step100
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-rlve-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Organizacion replayRL: https://huggingface.co/replayRL
