# RS-ALF-Model/webshop-qwen3-1.7b-randfixed42-alllayer-lr1e-6-cp100-20261206

## Resumen

webshop-qwen3-1.7b-randfixed42-alllayer-lr1e-6-cp100-20261206 es un ajuste fino (fine-tuning) de Qwen/Qwen3-1.7B llevado a cabo por el usuario RS-ALF-Model sobre el entorno WebShop, un banco de pruebas de agentes de lenguaje para compras en linea simuladas. El modelo parte de un checkpoint intermedio del propio autor (base-webshop-qwen3-1.7b-cp10) y aplica una metodologia de entrenamiento selectivo por capas denominada sparse_fixed, con una tasa de aprendizaje de 1e-6 y un alcance candidato de las 28 capas del transformer.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion reproducible, no de un modelo generalista. Su interes reside en que documenta un protocolo experimental concreto (calentamiento de 10 pasos, ajuste disperso hasta el paso 100, evaluacion sobre 500 tareas de WebShop) y publica resultados medibles: tasa de exito de 0,246, puntuacion de tarea de 0,5779 y puntuacion ponderada de 0,4783.

El modelo base Qwen3-1.7B es un transformer decoder-only de 1.700 millones de parametros con ventana de contexto de 32.768 tokens. Este ajuste hereda esa arquitectura, pero su comportamiento esta especializado en la interaccion con el entorno WebShop, con un horizonte de 15 pasos y una configuracion de generacion de 4096 tokens de prompt y 512 de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base); protocolo de evaluacion 4096/512 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,8 GB, presumiblemente safetensors) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint base-webshop-qwen3-1.7b-cp10, que a su vez deriva de Qwen/Qwen3-1.7B. La innovacion metodologica declarada es sparse_fixed: durante los pasos 11 a 100 del entrenamiento se actualizan de forma selectiva un subconjunto de capas, cuyo historial de seleccion y uniones retenidas se documentan en los directorios selection/ y keep/ del repositorio. La union de capas seleccionadas a lo largo del proceso es [12, 17, 22, 24] (indexacion basada en uno), lo que sugiere que el ajuste se concentro en capas intermedias y tardias del transformer.

El regimen de entrenamiento combina un calentamiento completo de 10 pasos con tasa de aprendizaje 1e-6 seguido de 90 pasos de ajuste disperso con la misma tasa. No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El protocolo de evaluacion emplea los IDs 0-499 de WebShop, temperatura 0,4, modo no-thinking, y un horizonte de 15 pasos.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas de WebShop (navegacion de catalogo, seleccion de productos, ejecucion de compras simuladas).
- Interaccion multi-paso con un entorno: el protocolo de horizonte 15 implica planificacion y ejecucion de hasta 15 acciones encadenadas.
- Modo no-thinking: la evaluacion se realizo con el modo de razonamiento extendido desactivado, por lo que el comportamiento medido corresponde a generacion directa.
- Capacidades generales de Qwen3-1.7B potencialmente conservadas (codigo, matematicas, multilingue), aunque no verificadas en este ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este ajuste concreto.
- Capacidades de agente: orientadas especificamente al entorno WebShop, no a agentes genericos.

## Casos de uso

- Investigacion en aprendizaje por refuerzo y ajuste selectivo de capas: el modelo sirve como artefacto reproducible para estudiar el efecto de sparse_fixed sobre un subconjunto de capas, comparando con el checkpoint base y con otras configuraciones del mismo autor.
- Evaluacion de agentes en WebShop: permite reproducir el protocolo de 500 tareas con temperatura 0,4 y horizonte 15 para contrastar tasas de exito frente a otros ajustes.
- Analisis de seleccion de capas: los directorios selection/ y keep/ permiten auditar que capas se actualizaron en cada paso y correlacionar con el rendimiento final.
- Baseline para experimentos de compras simuladas: util como punto de partida para comparar metodos de ajuste alternativos sobre Qwen3-1.7B en el mismo entorno.
- Estudio de degradacion por ajuste especializado: al ser un ajuste acotado a 100 pasos, permite medir cuanto rendimiento general se conserva tras el entrenamiento en una tarea concreta.
- Docencia y divulgacion: ejemplo compacto (1.700 millones de parametros, 0,8 GB) de pipeline de ajuste fino con evaluacion estandarizada y resultados publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de WebShop (IDs 0-499, temperatura 0,4, no-thinking, horizonte 15):

| Metrica | Valor |
|---|---|
| Tasa de exito (success rate) | 0,2460 |
| Puntuacion de tarea (task score) | 0,5779 |
| Puntuacion ponderada (weighted score) | 0,4783 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 6-8 GB en GPU.
- Cuantizacion a 8 bits: alrededor de 1,7 GB de pesos; a 4 bits, alrededor de 0,9 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090); para lotes grandes o contexto largo, A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con la arquitectura Qwen3, aunque no se confirma en la informacion disponible que se hayan probado con este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Resultado WebShop |
|---|---|---|---|---|---|
| webshop-qwen3-1.7b-...-cp100 (este) | 1,7 B | 32.768 | WebShop, sparse_fixed | Apache 2.0 | exito 0,246 |
| Qwen/Qwen3-1.7B (base) | 1,7 B | 32.768 | Generalista | Apache 2.0 | no disponible |
| base-webshop-qwen3-1.7b-cp10 (checkpoint previo del autor) | 1,7 B | 32.768 | WebShop | Apache 2.0 | no disponible |

No se dispone de datos publicados de otros ajustes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion altamente especializado: su rendimiento fuera del entorno WebShop no esta verificado y probablemente sea inferior al del Qwen3-1.7B original.
- Tasa de exito de 0,246 en WebShop: lejos de un agente de produccion; util solo como referencia experimental.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3-1.7B.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje de este tamano; agravado por el ajuste corto (100 pasos) que puede no haber corregido comportamientos del base.
- Limitaciones de contexto e idioma: el protocolo de evaluacion usa 4096 tokens de prompt y 512 de respuesta; no se documentan capacidades multilingues especificas de este ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta pensado para produccion y no se ofrece ninguna garantia.
- Caveat de reproducibilidad: el autor advierte que solo se conservan los checkpoints existentes y que los pasos eliminados no pueden reconstruirse; la reconstruccion en CPU se comparo tensor a tensor con el origen.
- Sin descargas ni likes: el artefacto no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/webshop-qwen3-1.7b-randfixed42-alllayer-lr1e-6-cp100-20261206
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint de partida: https://huggingface.co/RS-ALF-Model/base-webshop-qwen3-1.7b-cp10
- Resultados: https://huggingface.co/RS-ALF-Model/results
- Entorno WebShop: no disponible en la informacion proporcionada
