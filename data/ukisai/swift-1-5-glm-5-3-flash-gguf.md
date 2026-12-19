# ukisai/Swift-1.5-GLM-5.3-Flash-GGUF

## Resumen

Swift 1.5 GLM-5.3-Flash es una variante derivada de GLM-5.3-Flash desarrollada por UkisAI, orientada a reducir el consumo de tokens de razonamiento sin sacrificar precision. Se distribuye en este repositorio unicamente como cuantizaciones GGUF, generadas con llama.cpp a partir de los pesos originales en safetensors, para su uso en runtimes compatibles como `llama-server`.

El modelo es de tipo MoE (mixture of experts) con 320.759.404.382 parametros totales segun los metadatos del Hub, y esta especializado en tareas agenticas, uso de terminal y razonamiento eficiente. Su propuesta principal es un post-entrenamiento que penaliza los tokens asociados a "sobrepensamiento" patologico en lugar de recortar directamente la longitud del razonamiento, logrando, segun el autor, un 57,7 % menos de tokens de pensamiento, una aceleracion de 2,4x y una perdida de precision inferior al 1 % frente al modelo base.

Es relevante ahora porque el coste de los tokens de razonamiento es uno de los principales cuellos de botella economicos y de latencia en despliegues agenticos de produccion, y este modelo ofrece una alternativa cuantizada y ejecutable localmente con llama.cpp sobre un modelo base de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun etiquetas del repositorio |
| Parametros totales | 320.759.404.382 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; niveles concretos no detallados en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (campo `license: other`) |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE, segun las etiquetas `moe` y `glm5_next` del repositorio. Es un derivado cuantizado de `ukisai/Swift1.5-GLM-5.3-Flash`, que a su vez es un derivado de `zai-org/GLM-5.3-Flash`. La cuantizacion se realizo con llama.cpp.

El enfoque de entrenamiento descrito por el autor consiste en identificar los tokens vinculados a sobrepensamiento patologico y penalizarlos sin atacar directamente la longitud del razonamiento, y despues recuperar la precision mediante post-entrenamiento adicional. El resultado son trazas de razonamiento mas cortas y, segun el autor, menos errores de sobrepensamiento. Esta version incorpora ademas metodos de post-entrenamiento adaptados a programacion y trabajo agentico de horizonte largo, como uso de terminal e ingenieria de software. El dataset de entrenamiento declarado es `ukisai/Qwen3.8-27B-multi-turn-agent-sft`, aunque el autor indica que no se usa tal cual, sino re-muestreado y convertido en entornos de RL.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Razonamiento de multiples pasos y soporte para flujos agenticos.
- Uso de terminal y tareas de ingenieria de software (etiqueta `terminal-bench`).
- Procesamiento de imagen y texto (`image-text-to-text`), es decir, entrada multimodal.
- Conversacion multi-turno (`conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte explicito de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de terminal automatizados: el modelo esta entrenado especificamente para uso de terminal y tareas de horizonte largo, por lo que encaja en pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Asistencia de ingenieria de software: el post-entrenamiento adaptado a programacion permite generar y revisar codigo dentro de flujos de trabajo de desarrollo, con trazas de razonamiento mas cortas que reducen la latencia por peticion.
- Despliegue local en infraestructura propia: al estar en formato GGUF, puede ejecutarse con llama.cpp y `llama-server` sin dependencia de APIs externas, util para entornos con requisitos de privacidad.
- Automatizacion de tareas agenticas de multiples pasos: el modelo esta orientado a razonamiento agentico, por lo que puede encadenar acciones y decisiones en flujos de trabajo complejos.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extraer informacion de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Evaluacion de modelos y prototipado de investigacion: la reduccion de tokens de pensamiento (57,7 % menos segun el autor) lo hace util como referencia para estudiar eficiencia de razonamiento en entornos de investigacion.
- Conversaciones multi-turno con contexto mantenido: la naturaleza conversacional del modelo permite construir asistentes que sostienen dialogos largos, aunque la longitud de contexto concreta no esta disponible.

## Benchmarks y rendimiento

La informacion proporcionada incluye una tabla de evaluacion en la model card, pero los valores numericos concretos no estan disponibles en el extracto recibido: la tabla aparece como codigo HTML/CSS sin las filas de resultados. El unico dato cuantitativo declarado en el texto es la comparacion agregada frente al modelo base GLM-5.3-Flash: 57,7 % menos tokens de pensamiento, 2,4x de aceleracion y perdida de precision inferior al 1 % en esfuerzo maximo de razonamiento. No se dispone de cifras por benchmark (MMLU, HumanEval, GSM8K, Terminal-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma concreta; con 320.759.404.382 parametros totales, incluso en cuantizaciones agresivas el modelo requiere infraestructura de multiples GPU. El tamano del repositorio es de 5739,3 GB, lo que refleja el conjunto de cuantizaciones publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el numero de parametros, se espera que requiera GPUs de centro de datos (A100, H100 o similares), aunque el autor no lo especifica.
- Cabe en GPU de consumo: no disponible; con este numero de parametros no es viable en GPUs de consumo convencionales.
- Opciones de despliegue: llama.cpp y `llama-server` (mencionados explicitamente); otros runtimes compatibles con GGUF no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible; el autor declara una aceleracion de 2,4x frente al modelo base en razonamiento, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 GLM-5.3-Flash (GGUF) | 320.759.404.382 (MoE) | no disponible | 57,7 % menos tokens de pensamiento y 2,4x mas rapido que GLM-5.3-Flash, con perdida <1 % segun el autor | swift-open-license-1.0 | GGUF en Hugging Face (gated) |
| GLM-5.3-Flash (base) | no disponible | no disponible | referencia base de la comparacion | no disponible | safetensors en Hugging Face |
| Swift 1.5 GLM-5.3-Flash (safetensors) | 320.759.404.382 (MoE) | no disponible | misma familia, sin cuantizar | swift-open-license-1.0 | safetensors en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `swift-open-license-1.0` es de tipo "other" y el repositorio esta marcado como `gated`: es necesario revisar los terminos completos antes de cualquier uso comercial o en produccion.
- El modelo es un derivado de post-entrenamiento de GLM-5.3-Flash; los sesgos y riesgos de alucinacion heredados del modelo base no estan documentados en la informacion disponible.
- La reduccion de tokens de pensamiento puede afectar a tareas que requieran razonamiento muy extenso; el autor declara una perdida inferior al 1 %, pero no se detallan los benchmarks concretos donde se midio.
- No se especifican los idiomas soportados; no se puede asumir un buen rendimiento en castellano sin verificacion.
- La longitud de contexto no esta disponible, lo que limita la planificacion de casos de uso con contexto largo.
- El tamano del modelo (mas de 320.000 millones de parametros) implica requisitos de hardware muy elevados y costes de inferencia significativos incluso en cuantizaciones GGUF.
- El repositorio ocupa 5739,3 GB, por lo que la descarga de todas las cuantizaciones no es practica; conviene seleccionar un unico nivel.
- No se confirma el soporte de tool calling ni de function calling, capacidades relevantes para despliegues agenticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ukisai/Swift-1.5-GLM-5.3-Flash-GGUF
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift1.5-GLM-5.3-Flash
- Modelo original GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Licencia: https://huggingface.co/ukisai/Swift-1.5-GLM-5.3-Flash-GGUF/blob/main/LICENSE
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
