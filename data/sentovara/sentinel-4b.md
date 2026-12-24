# Sentovara/Sentinel-4B

## Resumen

Sentinel-4B es un ajuste fino de Qwen/Qwen3.5-4B desarrollado por Sentovara, orientado específicamente a la mejora del uso de herramientas (function calling) en conversaciones multi-turno. El modelo parte de una arquitectura Qwen3.5 con 4.659.865.088 parámetros totales y se distribuye en formato safetensors bajo licencia Apache 2.0. Su propuesta principal es incrementar la fiabilidad de las llamadas a funciones en diálogos largos, un escenario donde los modelos base de su tamaño suelen degradarse.

Según la evaluación propia del autor con el kit oficial BFCL v4 (con el modo de razonamiento desactivado), Sentinel-4B eleva la precisión en conversaciones multi-turno del 37,0 % del Qwen3.5-4B base al 47,1–47,3 %, y la de llamadas estándar del 83,6 % al 89,4–89,5 %. En el total agregado de 4.441 pruebas pasa de 72,8 % a 76,4–76,5 %. Es relevante ahora porque los agentes basados en modelos pequeños necesitan precisión sostenida en cadenas de herramientas, y este tipo de ajustes especializados permite desplegar agentes locales con menos VRAM que los modelos de referencia de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), con torre de visión conservada sin modificar |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la ficha principal; existe una versión GGUF publicada en Sentovara/Sentinel-4B-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 9,3 GB) |

## Arquitectura y entrenamiento

Sentinel-4B es un ajuste fino supervisado sobre Qwen/Qwen3.5-4B. Según la model card, se modificaron las capas de lenguaje y la plantilla de chat por defecto, mientras que los componentes de imagen de Qwen se incluyeron sin cambios y no fueron evaluados. El etiquetado del repositorio incluye image-text-to-text, pero las capacidades multimodales no están verificadas por el autor.

El entrenamiento combinó conversaciones simuladas de uso de herramientas generadas por Sentovara, con Qwen4-35B-A3B como modelo profesor, junto con ejemplos seleccionados y adaptados de xLAM 60k (Salesforce), ToolACE, Funcdex-MT (Prem Research), Hermes Function Calling (Nous Research) y Glaive v2. La model card no detalla el número de tokens de entrenamiento ni indica si se aplicaron fases de RLHF o DPO. El modo de razonamiento (etiquetas think) está desactivado por defecto, que es la configuración con la que se entrenó y se evaluó.

## Capacidades

- Generación de texto conversacional en inglés.
- Llamada a funciones (function calling) con salida estructurada mediante etiquetas tool_call.
- Uso de herramientas en conversaciones multi-turno con historial de resultados de herramientas.
- Capacidad de abstenerse de llamar a herramientas cuando no procede (evaluada en las pruebas de irrelevancia de BFCL).
- Integración con plantillas de chat que aceptan el parámetro tools.
- Soporte de agentes y razonamiento multi-paso dentro de bucles de herramientas.
- No se ha verificado el uso de visión ni de otras modalidades, pese a incluir los componentes de imagen del modelo base.

## Casos de uso

- Agentes de automatización de tareas administrativas: el modelo decide qué función invocar en cada turno y encadena varias llamadas consecutivas; su mejora en BFCL multi-turno (47,1 % frente a 37,0 % del base) lo hace más fiable en flujos con varios pasos.
- Orquestación de microservicios mediante API: se declaran las funciones como esquemas JSON y el modelo emite las llamadas con los argumentos; en llamadas estándar alcanza el 89,4 % en BFCL, adecuado para pipelines internos con validación posterior.
- Asistentes de consulta sobre sistemas internos: el modelo traduce preguntas en lenguaje natural a llamadas como read_restoration_due_date y muestra el resultado; útil en entornos de soporte técnico con catálogos de funciones bien definidos.
- Chatbots conversacionales con herramientas: la abstención de llamadas innecesarias (82,2 % en irrelevancia live) permite construir asistentes que no invocan funciones por error cuando el usuario solo conversa.
- Enrutamiento de herramientas en pipelines de datos: el modelo puede seleccionar la función de extracción o transformación adecuada según la petición del usuario y el esquema disponible, integrándose en herramientas de orquestación.
- Prototipado de agentes en local: al ser un modelo de 4,66 mil millones de parámetros con licencia Apache 2.0 y versión GGUF, se puede iterar sobre diseños de agentes en equipos de desarrollo sin depender de API externas.
- Evaluación comparativa de ajustes de function calling: sirve como referencia reproducible para medir mejoras de otros ajustes sobre Qwen3.5-4B usando el kit BFCL v4.

## Benchmarks y rendimiento

Datos declarados por el autor (evaluación propia con el kit oficial BFCL v4, razonamiento desactivado). No están verificados por un tercero.

| BFCL v4 | Pruebas | Qwen3.5-4B | Sentinel-4B (run 1) | Sentinel-4B (run 2) |
|---|---:|---:|---:|---:|
| Conversaciones multi-turno | 800 | 37,0 % (296) | 47,1 % (377) | 47,3 % (378) |
| Llamadas live | 1.351 | 78,1 % (1.055) | 77,1 % (1.042) | 77,4 % (1.045) |
| Llamadas estándar | 1.150 | 83,6 % (961) | 89,4 % (1.028) | 89,5 % (1.029) |
| No llama cuando no procede, live | 884 | 78,2 % (691) | 82,2 % (727) | 82,2 % (727) |
| No llama cuando no procede, estándar | 240 | 91,3 % (219) | 86,3 % (207) | 85,8 % (206) |
| Llama cuando procede, live | 16 | 75,0 % (12) | 75,0 % (12) | 75,0 % (12) |
| **Total** | 4.441 | 72,8 % (3.234) | 76,4 % (3.393) | 76,5 % (3.397) |

En el model-index del repositorio figuran además los valores 77,13 % en Live AST, 87,56 % en Non-live AST, 82,24 % en Live irrelevance y 85,83 % en Non-live irrelevance, coherentes con la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9,3 GB de pesos más sobrecarga de inferencia; cómodo en GPU de 16 GB o superiores.
- VRAM estimada con cuantización GGUF de 4 bits: alrededor de 3 GB de pesos más contexto; encaja en GPUs de consumo de 8 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para servidores; RTX 4090, RTX 4080, RTX 3090 y GPUs de 16 GB o más en estaciones de trabajo.
- GPU de consumo: sí cabe, tanto en BF16 en tarjetas de 16 GB como en cuantizaciones de 4 u 8 bits en GPUs de 8-12 GB.
- Opciones de despliegue: transformers con AutoModelForCausalLM (ejemplo oficial de la model card), llama.cpp/Ollama a través de la versión GGUF publicada en Sentovara/Sentinel-4B-GGUF; vLLM y TGI son compatibles a nivel de arquitectura Qwen3.5, aunque el autor no publica guías específicas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v4 total | Licencia | Observaciones |
|---|---|---:|---:|---|---|
| Sentinel-4B | 4,66 mil millones | no disponible | 76,4–76,5 % (total, 4.441 pruebas) | Apache 2.0 | Ajuste de Qwen3.5-4B centrado en multi-turno |
| Qwen3.5-4B (base) | 4,66 mil millones | no disponible | 72,8 % (total, 4.441 pruebas) | Apache 2.0 (según el proyecto Qwen) | Mejor en llamadas live (78,1 % frente a 77,1 %) y en no llamar estándar |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Usado como profesor durante el entrenamiento; tamaño muy superior |
| Llamas con ajustes de function calling sobre Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | No se han localizado comparativas públicas en la información disponible |

## Limitaciones y advertencias

- Evaluación no verificada: los resultados de BFCL proceden de auto-evaluación del autor con el kit oficial, pero no están validados por terceros.
- Regresión en algunos subconjuntos: en llamadas live (77,1 % frente a 78,1 %) y en abstención estándar (86,3 % frente a 91,3 %) rinde peor que el modelo base.
- Modo de razonamiento: las etiquetas think están desactivadas por defecto y el modelo se entrenó así; activarlo puede alterar el comportamiento y no está evaluado.
- Multimodalidad no probada: los componentes de imagen de Qwen se mantuvieron sin cambios, pero el autor indica explícitamente que no se han evaluado.
- Idioma: solo inglés está declarado; el rendimiento en castellano u otros idiomas no está medido.
- Riesgo de alucinación en acciones: la model card recomienda comprobar cada llamada antes de ejecutarla y reintentar en la aplicación si una herramienta falla o no responde, ya que el modelo puede rendirse o adivinar.
- Licencia Apache 2.0 permisiva para uso comercial; los datasets de entrenamiento tienen licencias propias (por ejemplo, xLAM 60k es CC BY 4.0), por lo que conviene revisar atribuciones si se redistribuye.
- Popularidad y volumen de descargas nulos en el momento de la ficha (0 descargas y 0 likes), por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Sentovara/Sentinel-4B
- Versión GGUF: https://huggingface.co/Sentovara/Sentinel-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/Sentovara/Sentinel-4B/blob/main/LICENSE
- xLAM 60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Funcdex-MT: https://huggingface.co/datasets/prem-research/Funcdex-MT-Function-Calling
- Hermes Function Calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Glaive v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
