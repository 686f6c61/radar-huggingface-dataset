# replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step500

## Resumen

qwen3-1.7b-polaris-replay-correct-chrono-step500 es un checkpoint de investigacion publicado por el usuario replayRL, derivado del modelo base Qwen/Qwen3-1.7B-Base de Alibaba Qwen. No es un modelo entrenado con refuerzo online clasico: es un checkpoint de "replay", es decir, un ajuste por maxima verosimilitud (token-mean NLL) sobre los rollouts correctos archivados de una ejecucion de RL online previa (MaxRL con verl) en el entorno Polaris-53K de matematicas. El modelo resuelve el problema de estudiar si el aprendizaje obtenido por RL puede reproducirse mediante simple reentrenamiento supervisado sobre las trayectorias que el propio RL selecciono como correctas.

La relevancia es metodologica: permite comparar el efecto del RL frente al filtrado supervisado de trayectorias, aislando la contribucion de la seleccion por recompensa del resto del proceso. El checkpoint corresponde al paso 500 de la ejecucion online, con 500 actualizaciones y learning rate 1e-6, partiendo siempre del modelo base original (no es un entrenamiento continuado sobre el checkpoint online).

Arquitectonicamente es un transformer decoder-only de la familia Qwen3, con 1.720.574.976 parametros totales segun los pesos en safetensors. El repositorio ocupa 6,9 GB y se distribuye en formato safetensors para la libreria transformers, con soporte declarado para text-generation-inference y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B-Base soporta contexto nativo largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 6,9 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Tipo de checkpoint | replay (maxima verosimilitud sobre rollouts archivados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only denso de 1,72 mil millones de parametros. Sobre esa base se aplica un entrenamiento de replay: se toman los rollouts archivados de una ejecucion de RL online (MaxRL implementado con verl) sobre el entorno Polaris-53K math, que contiene 53.257 prompts de matematicas, y se reentrena el modelo base mediante maxima verosimilitud sobre las respuestas que obtuvieron recompensa correcta, en orden cronologico de generacion. La funcion de perdida es token-mean NLL con AdamW, weight decay 0,01, gradient clip 1,0 y una actualizacion por cada paso archivado, durante 500 actualizaciones con learning rate 1e-6.

La innovacion clave es que no hay interaccion con el entorno ni terminos de recompensa en la perdida: las recompensas se usan exclusivamente para filtrar que respuestas se replican. La receta online que genero el archivo de rollouts uso 256 prompts por paso con 16 rollouts por prompt, learning rate 1e-6, gradient clip 0,3, sin termino KL, temperatura de muestreo 1,0 y un limite de 4.096 tokens por respuesta. El archivo de rollouts esta publicado como dataset independiente (replayRL/rollouts-qwen3-1.7b-polaris-maxrl), lo que permite reproducir o auditar el proceso.

## Capacidades

- Generacion de texto y razonamiento matematico: el entrenamiento se centra en problemas de matematicas del entorno Polaris-53K, por lo que su especialidad es la resolucion de problemas matematicos paso a paso.
- Generacion de cadenas de razonamiento: hereda del modelo base y del proceso de RL la tendencia a producir razonamiento intermedio extenso (hasta 4.096 tokens por respuesta en la receta original).
- Conversacion: etiquetado como conversational en los tags del repositorio, aunque el ajuste es sobre datos de matematicas, no sobre dialogos generales.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo esta orientado a resolucion de problemas individuales.
- Capacidades multilingues: no disponibles; el dataset de entrenamiento es de matematicas y no se documenta composicion linguistica.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles. No se documenta un modo de pensamiento separado ni capacidades multimodales.

## Casos de uso

- Investigacion sobre RL frente a imitacion supervisada: el modelo sirve como brazo de control en experimentos que comparan el aprendizaje por refuerzo con el reentrenamiento supervisado sobre trayectorias filtradas por recompensa. Es su proposito principal y el motivo de su publicacion.
- Reproduccion de experimentos de RL: junto con el dataset de rollouts, permite reconstruir el pipeline completo (seleccion de respuestas correctas, orden cronologico, hiperparametros) y verificar resultados de forma independiente.
- Generacion de soluciones matematicas paso a paso: adecuado para tareas de razonamiento matematico donde se necesita una cadena de pasos intermedios, dado su entrenamiento sobre Polaris-53K math.
- Evaluacion de tecnicas de filtrado de datos: al estar entrenado solo con respuestas correctas, permite estudiar el efecto del filtrado por recompensa en la calidad final del modelo frente a entrenar con todas las respuestas.
- Prototipado de pipelines de generacion con transformers y TGI: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio de generacion para pruebas de integracion a pequena escala.
- Estudio de la degradacion o retencion de capacidades generales: al partir del modelo base y entrenar solo en matematicas, es util para medir cuanto de las capacidades generales del base se conserva tras un ajuste estrecho de dominio.
- Base para ablaciones de hiperparametros de replay: con learning rate, weight decay y clipping documentados, sirve como punto de partida para variar estos valores y medir su impacto en benchmarks como math500 y aime25.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 68,0% |
| math500 | pass@16 | 89,6% |
| aime25 | mean@64 | 4,6% |
| aime25 | pass@64 | 36,7% |

Muestreo empleado en la evaluacion: temperatura 0,6, top-p 0,95. No se proporcionan resultados de benchmarks del modelo base ni de alternativas en la informacion disponible, por lo que no es posible calcular la mejora relativa atribuible al replay.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, aunque no se publican versiones GGUF oficiales en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante). Para despliegue con mayor throughput, A100 o H100 permiten lotes grandes y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion, siempre que se generen los pesos cuantizados a partir de los safetensors.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag text-generation-inference) y endpoints compatibles. Para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, conversion no publicada en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-correct-chrono-step500 | 1,72 B | no disponible | Replay supervisado de RL en matematicas | no disponible | Hugging Face (repo publico) |
| Qwen/Qwen3-1.7B-Base | 1,72 B (aprox.) | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Checkpoint online MaxRL (misma ejecucion) | 1,72 B | no disponible | RL online con verl sobre Polaris-53K | no disponible | Referenciado via dataset de rollouts, no como modelo publicado en esta ficha |

La comparacion mas directa es contra el modelo base Qwen3-1.7B-Base y contra el checkpoint online de la misma ejecucion de MaxRL, que constituyen los dos brazos naturales del experimento. No se dispone de resultados de benchmarks de esos brazos en la informacion proporcionada, por lo que no se puede cuantificar la diferencia de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de uso en produccion.
- La licencia no esta declarada en la informacion disponible, lo que impide determinar si el uso comercial esta permitido. Debe consultarse el repositorio y la licencia del modelo base Qwen3-1.7B-Base antes de cualquier uso comercial.
- El ajuste esta limitado al dominio de matematicas (Polaris-53K math); es probable que las capacidades generales de conversacion, codigo o conocimiento factual se hayan degradado respecto al modelo base, aunque no se documenta el grado de degradacion.
- Riesgo de alucinacion en dominios fuera del entrenamiento: al ser un ajuste estrecho sobre respuestas matematicas correctas, el modelo puede producir razonamientos plausibles pero incorrectos en otras tareas.
- El rendimiento en aime25 es bajo en terminos absolutos (4,6% mean@64), lo que sugiere que el replay no reproduce completamente la capacidad de un RL online maduro en problemas dificiles.
- No se documentan sesgos conocidos, composicion del dataset ni filtros de seguridad aplicados.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni resultados de latencia, lo que limita su uso inmediato en entornos de bajos recursos sin trabajo previo de conversion.
- El nombre del checkpoint indica orden cronologico de los rollouts ("chrono"); variaciones en el orden o en el criterio de seleccion pueden producir resultados distintos, y no se documenta la sensibilidad a estos factores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-correct-chrono-step500
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
