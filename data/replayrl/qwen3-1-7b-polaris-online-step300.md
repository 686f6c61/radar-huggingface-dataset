# replayRL/qwen3-1.7b-polaris-online-step300

## Resumen

qwen3-1.7b-polaris-online-step300 es un checkpoint intermedio de un entrenamiento de aprendizaje por refuerzo (RL) en linea sobre el modelo base Qwen3-1.7B-Base de Alibaba Qwen. Lo publica el proyecto replayRL, centrado en la reproduccion y el archivo de rollouts de RL, y corresponde al paso 300 de una ejecucion de 500 pasos. El modelo no es un lanzamiento de proposito general, sino una instantanea de investigacion para estudiar la dinamica del entrenamiento RL y permitir la replicacion de experimentos.

El entrenamiento se ha realizado con el algoritmo Online MaxRL sobre la implementacion verl, usando el entorno Polaris-53K math, un conjunto de 53.257 problemas de matematicas. La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer denso de 2.031.739.904 parametros (unos 2,03 mil millones) con licencia no especificada en la model card. El checkpoint esta pensado para evaluar el progreso intermedio del RL, no como modelo final listo para produccion.

Su interes radica en que documenta de forma transparente la receta exacta (256 prompts por paso, 16 rollouts por prompt, learning rate 1e-6, sin termino KL, temperatura 1.0, limite de 4.096 tokens de respuesta) y publica el archivo de rollouts asociado, lo que lo convierte en material valioso para investigacion en RL con retroalimentacion verificable en tareas de matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, modelo base Qwen3-1.7B-Base) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Etapa de entrenamiento | Paso 300 de 500 (RL en linea) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso de aproximadamente 2,03 mil millones de parametros. Sobre esa base se aplica un ajuste por RL en linea con el algoritmo Online MaxRL, implementado con verl. La configuracion de entrenamiento es: 256 prompts por paso con 16 rollouts por prompt, learning rate de 1e-6, recorte de gradiente de 0.3, sin termino de divergencia KL, temperatura de muestreo 1.0 y un limite de 4.096 tokens por respuesta. El entorno de entrenamiento es Polaris-53K math, con 53.257 prompts de matematicas.

El checkpoint corresponde al paso 300 de una ejecucion de 500 pasos, por lo que representa un estado intermedio y no el modelo final de la receta. El proyecto replayRL publica ademas el archivo de rollouts (replayRL/rollouts-qwen3-1.7b-polaris-maxrl), lo que permite reproducir y analizar las trayectorias de muestreo generadas durante el entrenamiento. No se documentan innovaciones arquitectonicas propias; la novedad esta en la metodologia de RL y en la trazabilidad de los datos de rollout.

## Capacidades

- Generacion de texto y razonamiento matematico, especializado mediante RL en problemas de matematicas del conjunto Polaris-53K.
- Resolucion de problemas matematicos con muestreo multiple (los benchmarks reportados usan mean@16, pass@16, mean@64 y pass@64).
- Generacion autoregresiva estandar de la familia Qwen3 (herencia del modelo base).
- Soporte de tool calling / function calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el entrenamiento RL favorece cadenas de razonamiento largas, pero no se detalla.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking con etiquetas think: no documentado en la model card.
- Vision o audio: no soportado (modelo de texto).

## Casos de uso

- Investigacion en RL con retroalimentacion verificable: sirve como checkpoint intermedio para estudiar la evolucion de la politica durante el entrenamiento y comparar el paso 300 con el estado final de la ejecucion de 500 pasos.
- Replicacion de experimentos: la receta completa (hiperparametros, entorno y archivo de rollouts) permite reproducir el entrenamiento y validar resultados de forma independiente.
- Analisis de rollouts: combinado con el dataset de rollouts, permite examinar que tipos de soluciones matematicas genera el modelo en cada fase y como cambia la distribucion con el RL.
- Evaluacion de tecnicas de muestreo: con los resultados mean@16 y pass@16 en math500, es util para estudiar el efecto del muestreo multiple en modelos pequenos entrenados con RL.
- Generacion de soluciones matematicas paso a paso: el modelo puede producir cadenas de razonamiento para problemas de nivel de competicion, util como generador de datos sinteticos para destilacion o aumento de datasets.
- Prototipado en entornos con recursos limitados: con unos 2,03 mil millones de parametros, se puede desplegar en una sola GPU consumer para pruebas de inferencia y analisis cualitativo.
- Estudio de la estabilidad del entrenamiento RL: al no usar termino KL, el checkpoint permite analizar la deriva de la politica respecto al modelo base en un punto intermedio del entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (muestreo con temperatura 0.6 y top-p 0.95):

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 67,1 % |
| math500 | pass@16 | 90,0 % |
| aime25 | mean@64 | 4,5 % |
| aime25 | pass@64 | 33,3 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) los pesos de 2,03 mil millones de parametros ocupan aproximadamente 4,1 GB; en cuantizacion de 8 bits, unos 2 GB; en 4 bits, alrededor de 1,1 GB. A estas cifras hay que sumar el espacio para la cache KV, que depende de la longitud de contexto y del batch.
- GPU recomendadas: una GPU consumer con 8 GB o mas de VRAM es suficiente para fp16 en batches pequenos; para mayor throughput se recomiendan A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque estas no estan documentadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-online-step300 | 2,03 mil millones | no disponible | RL en linea (MaxRL) sobre Qwen3-1.7B-Base, paso 300/500 | no disponible | Hugging Face (replayRL) |
| Qwen3-1.7B-Base | 2,03 mil millones | no disponible en esta ficha | Preentrenamiento | no disponible en esta ficha | Hugging Face (Qwen) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 mil millones | no disponible en esta ficha | Destilacion de razonamiento | no disponible en esta ficha | Hugging Face |

La comparativa se limita a familias de tamano similar orientadas a razonamiento matematico; no se dispone de resultados de benchmarks comunes en la informacion proporcionada para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 300 de 500), no el modelo final de la ejecucion; su rendimiento puede no representar el mejor estado de la receta.
- Entrenado exclusivamente en el entorno Polaris-53K math, por lo que su especializacion en matematicas puede degradar el rendimiento en tareas generales respecto al modelo base.
- El entrenamiento sin termino KL puede provocar deriva de la politica y perdida de capacidades del modelo base; no se documenta evaluacion de regresion en tareas generales.
- Riesgo de alucinacion en razonamientos matematicos: los resultados de aime25 (mean@64 de 4,5 %) indican alta variabilidad entre muestras.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base Qwen3-1.7B-Base y la del checkpoint.
- Idiomas soportados no documentados; el entrenamiento RL se ha realizado solo con prompts de matematicas, presumiblemente en ingles.
- Longitud de contexto no documentada en la model card; hay que remitirse a la ficha del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-online-step300
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Perfil del autor: https://huggingface.co/replayRL
