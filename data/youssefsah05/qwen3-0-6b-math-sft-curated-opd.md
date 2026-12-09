# YoussefSah05/qwen3-0.6b-math-sft-curated-opd

## Resumen

E3b es un ajuste fino del modelo base Qwen3-0.6B-Base (596 millones de parametros) especializado en resolucion de problemas matematicos de competicion en ingles. Lo desarrolla el usuario de Hugging Face YoussefSah05 como parte de una serie de experimentos (E2, E3a, E3b) que estudian el efecto de distintas estrategias de ajuste supervisado y destilacion sobre un modelo pequeno de la familia Qwen3. El modelo resuelve el problema de dotar a un modelo de 0,6B de capacidad de razonamiento matematico paso a paso con respuesta final en formato `\boxed{}`.

La relevancia de esta ficha es doble: por un lado documenta un modelo concreto de bajo coste computacional (entrenado en 1,32 horas de GPU T4); por otro, es un ejemplo transparente de resultados negativos o marginales, ya que la destilacion on-policy no mejoro la precision respecto al ajuste supervisado previo y redujo la tasa de finalizacion espontanea de las respuestas. El autor publica intervalos de bootstrap que incluyen cero en todas las comparaciones entre variantes.

El modelo usa la plantilla de chat de Qwen3 en modo no-thinking, esta entrenado exclusivamente en ingles y se distribuye con licencia Apache 2.0. Su tamano lo hace desplegable en GPUs de consumo, pero sus cifras de MATH-500 (44,7% committed) estan muy por debajo del profesor Qwen3-4B (82,3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor genera hasta 4.096 tokens nuevos) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el profesor se uso en NF4 4-bit durante el entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen3-0.6B-Base. El entrenamiento parte de la variante E3a (SFT curado) y aplica destilacion on-policy desde el profesor Qwen3-4B cuantizado en NF4 4-bit. El estudiante genera los primeros 256 tokens de solucion para cada uno de 2.000 problemas (MATH train y OpenR1-Math-220k) y se minimiza la divergencia KL reversa respecto al profesor en cada token muestreado. Se uso el `DistillationTrainer` de TRL (beta 1.0), learning rate constante de 3e-6 tras 10 pasos de calentamiento, 16 prompts por paso, 120 pasos (una pasada), rollouts de 256 tokens a temperatura 1,0 y precision mixta float16 en una unica GPU T4 (1,32 horas de GPU). El checkpoint publicado es el ultimo paso.

La innovacion metodologica es la destilacion on-policy sobre rollouts cortos, pero el propio autor senala su principal defecto: aproximadamente el 95% de los rollouts de 256 tokens nunca alcanzaron el token de fin de secuencia, de modo que el estudiante no aprendio a terminar las respuestas. Esto explica que la tasa de finalizacion espontanea cayera del 81,9% (E3a) al 70,4% (E3b), mientras la precision en MATH-500 permanecio practicamente igual. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en ingles, con respuesta final en formato `\boxed{}`.
- Resolucion de problemas de competicion (estilo MATH y OpenR1-Math), su dominio de entrenamiento declarado.
- Modo no-thinking de la plantilla de chat de Qwen3 (el autor indica que el modelo espera `enable_thinking=False`).
- Generacion autoregresiva estandar con muestreo (temperatura, top-p, top-k) y presupuesto de hasta 4.096 tokens nuevos.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a una unica respuesta de solucion.
- Capacidades multilingues: no; solo ingles.
- Capacidades especiales (vision, audio): ninguna.

## Casos de uso

- Evaluacion de tecnicas de destilacion: sirve como referencia reproducible para comparar SFT curado frente a destilacion on-policy en modelos de menos de 1B, con intervalos de bootstrap ya calculados por el autor.
- Generacion de soluciones matematicas en entornos con recursos minimos: al ocupar ~1,2 GB en safetensors, puede ejecutarse en GPUs de consumo para producir soluciones paso a paso de problemas de aritmetica y algebra de nivel escolar y de competicion sencilla.
- Prototipado de pipelines de verificacion de respuestas: el formato `\boxed{}` permite extraer y comprobar automaticamente la respuesta final, util para construir sistemas de evaluacion o filtrado de datos sinteticos.
- Generacion de datos sinteticos de matematicas: puede producir trazas de razonamiento en ingles que, tras verificacion, alimenten otros entrenamientos o datasets de destilacion.
- Docencia e investigacion sobre limitaciones de modelos pequenos: su baja tasa de finalizacion espontanea (70,4%) lo convierte en un caso de estudio util para analizar bucles de generacion y presupuesto de tokens.
- Base para nuevos ajustes finos: al derivar de Qwen3-0.6B-Base y tener licencia Apache 2.0, puede servir como punto de partida para experimentos propios con tecnicas de parada o RL.
- Inferencia en CPU o dispositivos con poca memoria: el tamano reducido permite desplegarlo con llama.cpp u Ollama si se convierte a GGUF, aunque el autor no publica pesos en ese formato.

## Benchmarks y rendimiento

Resultados en MATH-500 publicados por el autor (dos muestras por problema, temperatura 0,6, top-p 0,95, top-k 20, hasta 4.096 tokens; "committed" = ultima respuesta `\boxed{}` correcta; "forced" = presupuesto forzado; "stop rate" = muestras que terminan solas):

| Modelo | Committed | Forced | Stop rate | Pass@2 | Tokens |
|---|---|---|---|---|---|
| Qwen3-4B AWQ teacher (non-thinking) | 82,3 | 82,8 | 95,9 | 87,8 | 894 |
| E2: baseline SFT | 44,5 | 45,0 | 84,4 | 55,2 | 1214 |
| E3a: curated SFT | 45,2 | 46,6 | 81,9 | 53,6 | 1292 |
| E3b: curated SFT + on-policy distillation | 44,7 | 46,7 | 70,4 | 52,0 | 1663 |

Las diferencias entre E2, E3a y E3b estan dentro de un punto y todos los intervalos de bootstrap pareados al 95% contienen cero (por ejemplo, E3a − E2: +0,7 puntos, [-2,3, +3,7]). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2 GB en float16 para los pesos; en la practica, entre 2 y 4 GB contando cache KV para secuencias de hasta 4.096 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una T4, y el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs dedicadas recientes e incluso en iGPUs con suficiente memoria compartida.
- Opciones de despliegue: transformers (ejemplo oficial del autor con `AutoModelForCausalLM`), y previsiblemente vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF, aunque el autor no los publica.
- Latencia y throughput estimados: no disponibles; el unico dato de computo publicado es el entrenamiento (1,32 horas de GPU T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (committed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E3b (este modelo) | ~0,6B | no disponible | 44,7 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base (base) | ~0,6B | no disponible | no evaluado en la informacion | Apache 2.0 | Hugging Face |
| Qwen3-4B (profesor) | ~4B | no disponible | 82,3 (AWQ, non-thinking) | Apache 2.0 | Hugging Face |
| E3a (variante previa del autor) | ~0,6B | no disponible | 45,2 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos matematicos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Precision modesta: 44,7% committed en MATH-500, muy por debajo del profesor Qwen3-4B (82,3%).
- Problema de parada: solo el 70,4% de las muestras terminan por si solas; en problemas dificiles tiende a iterar hasta agotar el limite de tokens, lo que obliga a usar presupuesto forzado.
- Entrenado sobre unas 1.200-1.700 soluciones del profesor y con una sola semilla, lo que limita la robustez estadistica de los resultados.
- Solo ingles y solo problemas de estilo competicion; no se evaluo en otros dominios ni idiomas.
- Riesgo de alucinacion en razonamientos largos: al no haber aprendido a cerrar respuestas, puede encadenar pasos incorrectos sin detenerse.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias de calidad para produccion.
- Las etiquetas think de la plantilla Qwen3 deben desactivarse (`enable_thinking=False`); el modelo no fue entrenado en modo thinking.
- El modelo no debe considerarse una alternativa fiable a modelos mayores para matematicas en produccion; su interes es experimental y educativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoussefSah05/qwen3-0.6b-math-sft-curated-opd
- Variante previa E3a: https://huggingface.co/YoussefSah05/qwen3-0.6b-math-sft-curated
- Dataset de destilacion: https://huggingface.co/datasets/YoussefSah05/qwen3-4b-math-distillation
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio del proyecto (informe mencionado en la model card): no disponible como enlace directo en la informacion proporcionada
