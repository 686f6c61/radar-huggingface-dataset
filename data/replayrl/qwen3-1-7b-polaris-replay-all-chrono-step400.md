# replayRL/qwen3-1.7b-polaris-replay-all-chrono-step400

## Resumen

qwen3-1.7b-polaris-replay-all-chrono-step400 es un checkpoint intermedio publicado por el usuario replayRL dentro de su proyecto de investigación replayRL (rollout replay). Se trata de un ajuste fino supervisado del modelo base Qwen/Qwen3-1.7B-Base mediante replay de máxima verosimilitud sobre un archivo de rollouts generados previamente por un entrenamiento de refuerzo online (MaxRL con verl) en el entorno Polaris-53K de matematicas. El checkpoint corresponde al paso 400 de una secuencia cronologica que reutiliza todas las respuestas de los pasos online 1 a 400 en orden de generacion.

El modelo no es un producto final ni un asistente conversacional pulido: es un artefacto de investigacion pensado para comparar el efecto del replay offline frente al entrenamiento online en el mismo paso. La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer denso de 1.720.574.976 parametros (1,72 mil millones) con licencia no disponible en el repositorio y sin metadatos de idiomas declarados.

Su relevancia es metodologica: permite estudiar si la senal de recompensa de un RL online puede recuperarse mediante aprendizaje supervisado sobre las trayectorias archivadas, y como se degrada o se mantiene la capacidad de razonamiento matematico en un modelo de este tamano. El checkpoint incluye evaluaciones en math500 y aime25, lo que facilita la comparacion directa con el checkpoint online del mismo paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso de 1,72 mil millones de parametros. Sobre esa base se aplico un entrenamiento de replay de maxima verosimilitud: funcion de perdida NLL con media por token (token-mean NLL), optimizador AdamW, weight decay 0.01, gradient clipping 1.0 y una actualizacion por cada paso archivado. No hubo interaccion con el entorno ni recompensas en la perdida; las recompensas del run online se usaron unicamente para seleccionar que respuestas se replicaban.

El archivo de rollouts procede de un entrenamiento online MaxRL implementado con verl sobre Qwen3-1.7B-Base, con 256 prompts por paso, 16 rollouts por prompt, learning rate 1e-6, gradient clipping 0.3, sin termino KL, temperatura de muestreo 1.0 y limite de respuesta de 4096 tokens. El entorno es Polaris-53K math, con 53.257 prompts de matematicas. Este checkpoint concreto cubre las respuestas de los pasos online 1 a 400 en orden cronologico de generacion, con learning rate 1e-6 y 400 actualizaciones. El objetivo declarado es compararlo con el checkpoint online en el paso 400.

## Capacidades

- Generacion de texto y razonamiento matematico: el entrenamiento se realizo exclusivamente sobre prompts de matematicas del entorno Polaris-53K, por lo que su especializacion principal es la resolucion de problemas matematicos.
- Razonamiento multi-paso: el formato de rollouts con hasta 4096 tokens de respuesta sugiere cadenas de razonamiento extensas, aunque la model card no detalla el formato exacto.
- Generacion condicionada por muestreo: los benchmarks se reportan con temperatura 0.6 y top-p 0.95, lo que indica que el modelo esta pensado para decodificacion estocastica.
- Capacidades conversacionales: el tag "conversational" aparece en los metadatos, pero no hay evidencia en la model card de un ajuste especifico para dialogo.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible (sin idiomas declarados).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre replay offline frente a RL online: el modelo sirve para comparar, en el mismo paso 400, si el aprendizaje supervisado sobre trayectorias archivadas reproduce la ganancia del entrenamiento con recompensa. Es su proposito declarado y el escenario mas directo.
- Estudio de la senal de recompensa en modelos pequenos: al usar las recompensas solo para filtrar respuestas, permite aislar cuanto de la mejora en matematicas proviene de la seleccion de trayectorias frente a la optimizacion por politica.
- Baseline en experimentos de razonamiento matematico: con 67,7% mean@16 en math500 y 6,1% mean@64 en aime25, es un punto de referencia util para comparar metodos de RL sobre modelos de 1,7B.
- Analisis de degradacion por paso de entrenamiento: al ser un checkpoint intermedio cronologico, permite trazar la evolucion de las metricas a lo largo de los 400 pasos y detectar sobreajuste o colapso de diversidad.
- Reproducibilidad de pipelines de RL: junto con el dataset de rollouts publicado, permite reconstruir el experimento y validar implementaciones de replay con verl.
- Generacion de soluciones matematicas para filtrado y destilacion: puede emplearse para producir multiples candidatos de solucion (muestreo con temperatura 0.6) que luego se filtren por verificacion, aprovechando su pass@16 de 89,6% en math500.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 67,7% |
| math500 | pass@16 | 89,6% |
| aime25 | mean@64 | 6,1% |
| aime25 | pass@64 | 33,3% |

Muestreo: temperatura 0.6, top-p 0.95. No se han publicado en la informacion disponible resultados comparativos con el checkpoint online del mismo paso ni con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB para contextos moderados. En cuantizacion de 8 bits, alrededor de 1,8 GB de pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 son suficientes. En cuantizacion 4 bits cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer modernas, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y por tamano es compatible con llama.cpp, Ollama y vLLM si se generan los formatos correspondientes, aunque no estan declarados en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | math500 | aime25 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-all-chrono-step400 | 1,72B | no disponible | 67,7% mean@16 | 6,1% mean@64 | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Checkpoint online del mismo paso (MaxRL) | 1,72B | no disponible | no disponible en esta ficha | no disponible en esta ficha | no disponible | Referenciado en la model card, sin enlace directo |

La comparacion con el checkpoint online es la mas relevante segun el autor, pero sus metricas no se incluyen en la informacion proporcionada. No se dispone de datos de otros modelos comparables de la misma categoria en esta ficha.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion, no un modelo final: puede presentar comportamiento inestable o incompleto fuera del dominio de matematicas.
- Entrenado exclusivamente sobre prompts de matematicas (Polaris-53K); el rendimiento en otros dominios no esta evaluado y probablemente sea limitado.
- Riesgo de alucinacion: al ser un modelo de 1,7B especializado en razonamiento matematico, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas de competicion (aime25 mean@64 de solo 6,1%).
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de contexto e idioma: longitud de contexto e idiomas soportados no declarados; no se recomienda asumir capacidades multilingues.
- Restricciones de licencia: la licencia no esta disponible en el repositorio, lo que impide confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen3-1.7B-Base antes de cualquier despliegue en produccion.
- Sin adopcion ni validacion externa: 0 descargas y 0 likes en el momento de la consulta.
- El entrenamiento no uso interaccion con entorno ni recompensas en la perdida, por lo que no debe interpretarse como un modelo optimizado por RL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-all-chrono-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
