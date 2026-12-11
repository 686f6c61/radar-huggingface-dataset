# RS-ALF-Model/webshop-qwen3-1.7b-randrotating42-alllayer-lr1e-5-cp100-20261209

## Resumen

webshop-qwen3-1.7b-randrotating42-alllayer-lr1e-5-cp100-20261209 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-1.7B desarrollado por RS-ALF-Model, orientado especificamente al entorno WebShop, un benchmark de compras online en el que un agente debe navegar por un catalogo, buscar productos y completar pedidos siguiendo instrucciones en lenguaje natural. No se trata de un modelo de proposito general, sino de un checkpoint experimental de investigacion en el campo del aprendizaje por refuerzo y el ajuste selectivo de capas para agentes.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B (1.700 millones de parametros) y aplica una estrategia de entrenamiento denominada "rotating42_all_lr1e5", que combina un calentamiento inicial con tasa de aprendizaje 1e-6 durante los pasos 1-10 y una tasa de 1e-5 durante los pasos 11-100, afectando a un conjunto seleccionado de 14 capas del modelo (las capas 1, 3, 7, 8, 9, 10, 12, 14, 15, 17, 19, 20, 22 y 24). El checkpoint final corresponde al paso 100.

Su relevancia es acotada: se trata de un artefacto de investigacion con cero descargas y cero "likes" en el momento de la consulta, publicado bajo licencia Apache 2.0 y con pesos sin fusionar (unmerged) en FP32. Resulta util para reproducir experimentos de ajuste selectivo de capas en tareas de agente, pero no esta pensado para uso en produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (aproximado, segun modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el prompt de evaluacion usa 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint sin fusionar en FP32, directorio keep/step_000100) |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repositorio | 0.7 GB |
| Metodo de entrenamiento | rotating42_all_lr1e5 (ajuste selectivo de 14 capas) |
| Checkpoint final | paso 100 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, sin modificaciones estructurales. El ajuste se realiza sobre un subconjunto de capas: la union de capas seleccionadas (en base uno) es [1, 3, 7, 8, 9, 10, 12, 14, 15, 17, 19, 20, 22, 24], lo que corresponde a 14 de las capas del modelo. El resto de parametros permanecen congelados respecto al checkpoint base.

El entrenamiento parte de RS-ALF-Model/base-webshop-qwen3-1.7b-cp10 y aplica un calendario de tasa de aprendizaje en dos fases: 1e-6 durante los pasos de calentamiento 1-10 y 1e-5 desde el paso 11 hasta el 100. El entorno de entrenamiento es WebShop. Los pesos retenidos sin fusionar se almacenan en FP32 en el directorio keep/step_000100 y requieren el checkpoint base para su reconstruccion; el autor indica que la reconstruccion en CPU se verifico tensor a tensor contra la fuente. Los ficheros del tokenizer se referencian en configs/tokenizer_reference.json apuntando a la revision oficial fijada del modelo base, sin modificar ni re-subir el vocabulario. Solo se proporciona el paso 100 en esta subida manual.

## Capacidades

- Generacion de texto y razonamiento dentro del entorno WebShop (navegacion por catalogo, busqueda y finalizacion de pedidos).
- Ejecucion de tareas de agente con horizonte de 15 pasos, segun la configuracion de evaluacion del autor.
- Modo no-thinking en la evaluacion publicada (non-thinking, temperatura 0.4).
- Capacidades generales heredadas de Qwen3-1.7B (generacion de texto, codigo y matematicas basicas), aunque no evaluadas especificamente en esta ficha.
- Soporte de tool calling / function calling: no disponible como capacidad verificada en este checkpoint.
- Capacidades multilingues: no disponibles (no se documentan idiomas).

## Casos de uso

- Investigacion en ajuste selectivo de capas: el checkpoint permite reproducir el experimento "rotating42_all_lr1e5" y comparar el efecto de entrenar solo 14 capas frente al ajuste completo, usando el script de reconstruccion con el checkpoint base.
- Evaluacion de agentes en WebShop: sirve como linea base para medir la tasa de exito (0.344) y la puntuacion de tarea (0.645653) en el conjunto Test500 con horizonte 15, y comparar con otras estrategias de ajuste.
- Estudio de calendarios de tasa de aprendizaje: la division en dos fases (1e-6 en pasos 1-10, 1e-5 en 11-100) permite analizar el impacto del calentamiento en tareas de agente con recompensa escasa.
- Reproducibilidad de experimentos: al incluir pesos FP32 sin fusionar y verificacion tensor a tensor, es adecuado para auditar la reconstruccion del modelo en CPU.
- Desarrollo de agentes de compra simulada: puede integrarse en entornos de simulacion tipo WebShop para probar politicas de navegacion y seleccion de productos antes de trasladarlas a dominios reales.
- Docencia e investigacion academica: como ejemplo de fine-tuning parametro-eficiente sobre un modelo pequeno (1.7B) con licencia permisiva, util en cursos de RL y agentes.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| WebShop Test500 (tasa de exito) | IDs 0-499, non-thinking, temperatura 0.4, prompt/respuesta 4096/512, horizonte 15 | 0.344000 |
| WebShop Test500 (puntuacion de tarea) | Misma configuracion | 0.645653 |
| WebShop Test500 (puntuacion ponderada) | Misma configuracion | 0.555157 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1.7B en FP16 se situa en torno a 3,5-4 GB de pesos, y en cuantizaciones de 8 bits o 4 bits puede reducirse aproximadamente a la mitad o a un cuarto, respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cabria en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) en FP16, y en GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs con 8 GB o mas en FP16 (estimacion no confirmada).
- Opciones de despliegue: no documentadas por el autor; al ser un checkpoint sin fusionar en FP32, requiere reconstruccion previa con el checkpoint base antes de poder cargarse en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop-qwen3-1.7b-randrotating42-alllayer-lr1e-5-cp100 | 1.7B | no disponible | Tasa de exito 0.344 (Test500) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| RS-ALF-Model/base-webshop-qwen3-1.7b-cp10 | 1.7B | no disponible | no disponible | no disponible | Hugging Face (referenciado como punto de partida) |

No se dispone de datos de rendimiento de los modelos comparables en WebShop en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero "likes": no ha sido validado por la comunidad ni cuenta con un pipeline declarado.
- Los pesos estan sin fusionar (unmerged) en FP32 y requieren el checkpoint base para su reconstruccion; no es un modelo listo para cargar directamente en frameworks de inferencia.
- Solo se publica el paso 100; no hay checkpoints intermedios para analizar la evolucion del entrenamiento.
- El rendimiento esta medido exclusivamente en WebShop Test500 con una configuracion concreta (temperatura 0.4, prompt 4096, respuesta 512, horizonte 15); no hay garantias de generalizacion a otros entornos o configuraciones.
- Tasa de exito de 0.344: lejos de un rendimiento de produccion para agentes de compra reales.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al heredar de Qwen3-1.7B, pueden persistir los sesgos del modelo base.
- Idiomas soportados no documentados; no se recomienda su uso en produccion multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental y la falta de validacion desaconsejan su despliegue en produccion sin una evaluacion adicional.
- No se documentan capacidades de tool calling, vision ni audio para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RS-ALF-Model/webshop-qwen3-1.7b-randrotating42-alllayer-lr1e-5-cp100-20261209
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint de partida: https://huggingface.co/RS-ALF-Model/base-webshop-qwen3-1.7b-cp10
- Entorno WebShop: no disponible en la informacion proporcionada.
