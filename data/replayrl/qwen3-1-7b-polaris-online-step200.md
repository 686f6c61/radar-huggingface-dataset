# replayRL/qwen3-1.7b-polaris-online-step200

## Resumen

qwen3-1.7b-polaris-online-step200 es un checkpoint intermedio de un proceso de aprendizaje por refuerzo (RL) en linea sobre el modelo base Qwen3-1.7B-Base de Alibaba. Lo publica el proyecto replayRL, centrado en el estudio del "rollout replay" (reutilizacion de trayectorias generadas durante el entrenamiento), y corresponde al paso 200 de una ejecucion de 500 pasos. El modelo no es un lanzamiento final, sino una instantanea pensada para investigacion sobre dinamicas de entrenamiento RL y reproducibilidad.

El entrenamiento se realizo con el algoritmo Online MaxRL sobre el entorno Polaris-53K math, un conjunto de 53.257 prompts de matematicas. Se trata, por tanto, de un modelo de 2.031 millones de parametros especializado en razonamiento matematico mediante RL, con una ventana de respuesta de hasta 4.096 tokens. Su relevancia actual reside en que documenta de forma abierta el proceso (checkpoint, receta e incluso archivo de rollouts), algo poco habitual en modelos derivados de RL.

Al estar construido sobre Qwen3-1.7B-Base, hereda la arquitectura transformer decoder-only de Qwen3, pero al ser un checkpoint de RL en curso y no un modelo instruct afinado, su comportamiento fuera del dominio matematico puede ser erratico. La licencia no esta declarada en el repositorio, lo que limita su uso comercial sin aclaracion previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (base Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only denso de 1.700 millones de parametros (2.031 millones contando embeddings y cabezas segun el recuento de safetensors). Sobre esa base se aplico Online MaxRL mediante la libreria verl, con 256 prompts por paso y 16 rollouts por prompt (4.096 muestras por paso), tasa de aprendizaje de 1e-6, recorte de gradiente de 0.3, sin termino KL, temperatura de muestreo de 1.0 y un limite de 4.096 tokens por respuesta. El checkpoint corresponde al paso 200 de 500.

La innovacion principal del proyecto es el registro del "rollout replay": las trayectorias generadas durante el entrenamiento se archivan en el dataset replayRL/rollouts-qwen3-1.7b-polaris-maxrl, lo que permite reproducir o analizar a posteriori el proceso de RL. El entorno Polaris-53K math contiene 53.257 prompts matematicos, por lo que el entrenamiento esta fuertemente sesgado hacia ese dominio. No se documenta en la informacion disponible si hubo fases de SFT o DPO previas, ni la composicion exacta del dataset mas alla del numero de prompts.

## Capacidades

- Generacion de texto autoregresiva sobre la base de Qwen3-1.7B-Base.
- Razonamiento matematico reforzado mediante RL: resolucion de problemas de competicion y aritmetica de varios pasos.
- Generacion de cadenas de razonamiento largas (hasta 4.096 tokens de respuesta durante el entrenamiento).
- Muestreo multiple (mean@k, pass@k) con temperatura 0.6 y top-p 0.95, segun la evaluacion del autor.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento se limita a respuestas unicas a prompts matematicos.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre RL en modelos pequenos: el checkpoint permite estudiar la evolucion del rendimiento entre el paso 200 y el 500 de la misma ejecucion, comparando curvas de recompensa y diversidad de rollouts.
- Reproduccion de experimentos: junto con el archivo de rollouts, sirve para validar implementaciones de MaxRL en verl y comparar resultados con la receta publicada.
- Generacion de datos sinteticos de matematicas: dado su rendimiento en math500 (66,3% mean@16), puede emplearse para producir soluciones candidatas que luego se filtren por verificacion simbolica.
- Evaluacion de tecnicas de decodificacion: al ser un modelo pequeno y especializado, es util para medir el efecto de temperatura, top-p y presupuesto de tokens en tareas de razonamiento.
- Baseline en pipelines de investigacion: punto de comparacion frente a Qwen3-1.7B-Base sin RL para aislar la contribucion del entrenamiento por refuerzo.
- Educacion y divulgacion: permite mostrar de forma tangible como el RL modifica el comportamiento de un modelo de 1.700 millones de parametros en tareas de matematicas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 66,3% |
| math500 | pass@16 | 88,8% |
| aime25 | mean@64 | 4,2% |
| aime25 | pass@64 | 33,3% |

Muestreo: temperatura 0.6, top-p 0.95. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 6-8 GB para inferencia con contexto moderado.
- Cuantizacion a 8 bits: alrededor de 2,5 GB de pesos; a 4 bits: alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para fp16; A100/H100 no son necesarias pero aceleran el muestreo multiple.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-online-step200 | 2.031 M | no disponible | RL en matematicas (checkpoint paso 200) | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1.700 M aprox. | no disponible | Base preentrenado | Apache 2.0 (segun Qwen3) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | no disponible | Destilacion de razonamiento | MIT (segun el autor) | Hugging Face |

La comparacion con el modelo base es la mas directa: comparten arquitectura y tokenizador, y la unica diferencia es el entrenamiento RL, lo que convierte a este checkpoint en un caso controlado para medir el efecto del RL. Frente a destilados de razonamiento como DeepSeek-R1-Distill-Qwen-1.5B, el modelo de replayRL no declara licencia ni ofrece garantias de calidad fuera de matematicas. No se dispone de datos de benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 200 de 500), no un modelo final; su rendimiento puede ser inferior al de la version completada.
- Entrenado exclusivamente sobre Polaris-53K math: el comportamiento fuera de matematicas puede degradarse respecto al base.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; ademas, la licencia del modelo base Qwen3 debe respetarse.
- Riesgo de alucinacion en razonamientos matematicos largos, especialmente en problemas de competicion (aime25 mean@64 de solo 4,2%).
- Idiomas soportados no documentados; el sesgo hacia el ingles en los prompts de entrenamiento es probable pero no confirmado.
- Sin termino KL en el entrenamiento: puede producirse deriva respecto al modelo base y perdida de capacidades generales.
- Ausencia de datos sobre seguridad, sesgos o filtrado de contenido.
- No hay garantia de soporte de tool calling ni de comportamiento conversacional, pese al tag "conversational".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-online-step200
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Libreria verl (entrenamiento RL): https://github.com/volcengine/verl
- Resultado de busqueda web sin relacion con el modelo (descartado): https://www.researchgate.net/publication/366578321_The_metaverse_online_communities_and_real_urban_space
