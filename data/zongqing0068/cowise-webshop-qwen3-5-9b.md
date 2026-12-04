# zongqing0068/CoWISE-WebShop-Qwen3.5-9B

## Resumen

CoWISE-WebShop-Qwen3.5-9B es un ajuste fino del modelo Qwen3.5-9B desarrollado por el usuario zongqing0068, orientado a tareas de agente en entornos de compra web (WebShop). El modelo emplea una arquitectura unica que sirve simultaneamente como agente y como world model, entrenada mediante SFT de arranque en frio seguido de aprendizaje por refuerzo conjunto. Su proposito es resolver tareas de navegacion y decision multi-paso en un catalogo de productos, prediciendo las transiciones del entorno y actuando sobre ellas de forma coordinada.

El modelo tiene 9.409.813.744 parametros (aproximadamente 9,4 mil millones) y se distribuye en formato Safetensors con licencia Apache 2.0. El repositorio ocupa 18,8 GB e incluye la plantilla de chat empleada durante la evaluacion. Esta construido sobre Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text, por lo que hereda capacidad de procesamiento de imagenes y texto.

Su relevancia radica en la combinacion de agente y world model en un solo backbone, un enfoque que reduce la duplicacion de parametros frente a arquitecturas separadas y permite un entrenamiento por refuerzo mas coherente entre la politica del agente y la dinamica del entorno. Los resultados reportados por el autor en el conjunto Synthetic128 alcanzan un 88,28% de exito (113/128) con una puntuacion de 95,20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5; backbone unico para agente y world model |
| Parametros totales | 9.409.813.744 (~9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto. La innovacion principal de CoWISE es el uso de un unico backbone que desempena dos funciones: la de agente (seleccion de acciones en el entorno WebShop) y la de world model (prediccion de las consecuencias de dichas acciones). El entrenamiento combina una fase de SFT de arranque en frio, probablemente sobre el dataset CoWISE-SFT publicado por el mismo autor, seguida de un aprendizaje por refuerzo conjunto que optimiza ambas capacidades de forma simultanea.

La evaluacion se realiza con el procedimiento de rollout conjunto de CoWISE, empleando un roster fijo denominado Synthetic128 y un catalogo de 1.000 productos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del algoritmo de RL (por ejemplo, PPO, GRPO u otro). Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multi-paso para la resolucion de tareas de agente.
- Actuacion como agente en entornos de compra web: navegacion por catalogo, seleccion de productos y toma de decisiones secuenciales.
- Modelado del entorno (world model): prediccion de transiciones y consecuencias de las acciones del agente.
- Procesamiento multimodal image-text-to-text heredado de Qwen3.5-9B (entrada de imagenes y texto).
- Soporte de rollout conjunto agente-world model para planificacion y evaluacion.
- Plantilla de chat incluida en el repositorio para reproducir la evaluacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de compras en entornos simulados: el modelo puede navegar un catalogo de productos, comparar opciones y ejecutar acciones de compra dentro del entorno WebShop, usando su world model para anticipar el resultado de cada accion.
- Investigacion en agentes con world model: sirve como referencia reproducible para estudiar el entrenamiento por refuerzo conjunto de politica y dinamica del entorno, gracias al procedimiento de rollout documentado y al roster fijo Synthetic128.
- Evaluacion de planificacion multi-paso: permite medir la capacidad del modelo para encadenar decisiones coherentes a lo largo de una tarea, comparando tasas de exito con la linea base de Qwen3.5-9B.
- Prototipado de asistentes de recomendacion de producto: el modelo puede razonar sobre atributos y restricciones del catalogo para sugerir articulos, apoyandose en la prediccion de transiciones del world model.
- Generacion de trayectorias sinteticas para entrenamiento: las rollouts del modelo pueden emplearse como datos para otros agentes o para aumentar el dataset CoWISE-SFT.
- Benchmarking de agentes en entornos web: el modelo y su procedimiento de evaluacion permiten comparar de forma controlada distintas estrategias de RL sobre un mismo catalogo de 1.000 productos.

## Benchmarks y rendimiento

| Split | Exitos | Tasa de exito | Puntuacion |
|---|---:|---:|---:|
| Synthetic128 | 113/128 | 88,28% | 95,20 |

La evaluacion emplea el roster fijo Synthetic128, el catalogo de 1.000 productos y el procedimiento de rollout conjunto. Estos son los resultados medidos por el autor para los pesos de este repositorio. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~9,4 mil millones de parametros en FP16 requiere aproximadamente 18,8 GB solo para los pesos, mas memoria para el contexto y las activaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar uso en GPU de clase profesional (A100, H100) o consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion, que no esta documentada.
- Opciones de despliegue: el repositorio usa la libreria transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoWISE-WebShop-Qwen3.5-9B | ~9,4 mil millones | no disponible | 88,28% exito en Synthetic128 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros ajustes WebShop | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinacion: inherente a los modelos generativos; el world model puede predecir transiciones incorrectas del entorno, lo que afectaria a la planificacion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-9B, no detallada en la informacion proporcionada.
- El rendimiento reportado (88,28% en Synthetic128) se obtuvo con un roster fijo y un catalogo concreto; no hay garantia de que se generalice a otros entornos o catalogos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.
- No se documentan cuantizaciones ni opciones de despliegue en produccion, lo que limita su adopcion directa sin trabajo adicional de integracion.

## Enlaces

- Hugging Face: https://huggingface.co/zongqing0068/CoWISE-WebShop-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset CoWISE-SFT: https://huggingface.co/datasets/zongqing0068/CoWISE-SFT
