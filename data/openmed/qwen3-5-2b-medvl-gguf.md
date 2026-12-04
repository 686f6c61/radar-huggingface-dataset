# OpenMed/Qwen3.5-2B-MedVL-GGUF

## Resumen

OpenMed/Qwen3.5-2B-MedVL-GGUF es la version cuantizada en formato GGUF del modelo multimodal OpenMed/Qwen3.5-2B-MedVL, un ajuste fino de Qwen/Qwen3.5-2B especializado en respuesta visual a preguntas (VQA) medicas, con enfasis en radiologia. Lo desarrolla OpenMed, un proyecto centrado en IA clinica que se ejecuta en hardware propio, y esta pensado para su uso con llama.cpp y servidores compatibles con la API de OpenAI. El modelo recibe una imagen medica y una pregunta corta en ingles, y devuelve una respuesta breve, de una o dos palabras, tal y como se formulan los conjuntos de VQA medicos.

El repositorio incluye tres ficheros: el modelo de lenguaje en Q8_0 (2,01 GB) y Q4_K_M (1,29 GB), y el proyector de vision en F16 (0,67 GB), imprescindible para procesar imagenes. El modelo base tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. La relevancia actual radica en que permite desplegar un modelo de VQA radiologica en hardware de consumo, sin depender de servicios en la nube ni de GPUs de datacenter.

La informacion disponible sobre arquitectura interna, contexto y datos de entrenamiento es limitada: la model card se centra en el proceso de cuantizacion, el uso con llama.cpp y una validacion cualitativa sobre ocho preguntas del conjunto VQA-RAD. No se publican resultados de benchmarks en esta ficha, y se remite a la model card del modelo base para obtenerlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B; fine-tune multimodal con proyector de vision) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M (modelo de lenguaje); F16 (proyector de vision) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-2B, desarrollado por el equipo Qwen de Alibaba bajo licencia Apache-2.0, adaptado por OpenMed para VQA medica. La arquitectura concreta (tipo de transformer, mecanismos de atencion, diseno del proyector de vision) no se detalla en la informacion proporcionada; lo que si se especifica es que el pipeline es image-text-to-text y que el modelo requiere un proyector de vision separado en formato F16 para procesar imagenes. El modelo base tiene aproximadamente 1,88 mil millones de parametros, un tamano que lo situa en la gama de modelos pequenos aptos para inferencia local.

El proceso de publicacion en GGUF se realizo con llama.cpp en el commit `115deee8ecfb`: `convert_hf_to_gguf.py` genero un GGUF F16 del checkpoint publico y, con la opcion `--mmproj`, el proyector de vision F16; despues, `llama-quantize` produjo las versiones Q8_0 y Q4_K_M a partir del F16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino. La model card menciona que el modelo base fue entrenado por el equipo Qwen y que el fine-tune se orienta a respuestas cortas propias de los conjuntos de VQA medicos.

Una innovacion practica destacable es la integracion del proyector de vision en el flujo de llama.cpp mediante `-hf`, que descarga conjuntamente el proyector y la cuantizacion seleccionada. Ademas, la plantilla de chat abre por defecto un bloque de razonamiento (etiquetas think), por lo que es necesario desactivarlo con `--chat-template-kwargs '{"enable_thinking":false}'` para obtener respuestas en el campo `content`; de lo contrario, la respuesta queda en `reasoning_content` y `content` vuelve vacio.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes medicas, en particular radiologia (radiografias de torax, entre otras).
- Generacion de respuestas cortas, de una o dos palabras, adaptadas al formato de los conjuntos de VQA medicos.
- Procesamiento de una imagen junto con una pregunta en ingles por turno.
- Servicio mediante endpoint compatible con la API de OpenAI (`/v1/chat/completions`) a traves de llama-server.
- Soporte de plantilla de chat con bloque de razonamiento configurable (etiquetas think), que debe desactivarse para este fine-tune.
- Capacidades multilingues: solo ingles segun la informacion disponible.
- No se documentan capacidades de tool calling, function calling, agentes, audio ni razonamiento multi-paso en la informacion proporcionada.

## Casos de uso

- Triaje radiologico asistido: el modelo puede responder preguntas binarias o de una palabra sobre radiografias de torax (por ejemplo, "is the heart enlarged?" o "is there a pleural effusion?"), lo que permite clasificar estudios de forma preliminar antes de la revision por un radiologo. Es adecuado por su tamano reducido y su capacidad de ejecutarse en local.
- Segunda lectura en entornos con conectividad limitada: al ejecutarse con llama.cpp en hardware propio, puede desplegarse en hospitales o clinicas sin acceso a la nube, manteniendo las imagenes dentro del perimetro del centro.
- Investigacion en VQA medica: sirve como linea base reproducible para experimentos con el conjunto VQA-RAD y otros conjuntos de preguntas y respuestas sobre imagenes medicas, gracias a su licencia Apache-2.0 y a la disponibilidad de cuantizaciones ligeras.
- Prototipado de asistentes clinicos multimodales: integrado en un servidor compatible con OpenAI, permite construir interfaces de pregunta-respuesta sobre imagenes para validacion con profesionales antes de pasar a produccion.
- Docencia y formacion: puede utilizarse para generar preguntas y respuestas de practica sobre casos radiologicos, siempre con supervision de un especialista y sin valor diagnostico.
- Filtrado y preanotacion de datasets: el modelo puede preanotar pares imagen-pregunta-respuesta en grandes colecciones de imagenes medicas, reduciendo el esfuerzo manual en la curacion de datos.
- Despliegue en hardware de consumo: con el fichero Q4_K_M (1,29 GB) y el proyector F16 (0,67 GB), cabe en GPUs de consumo y en equipos con recursos limitados, lo que facilita pruebas locales sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una validacion cualitativa sobre ocho preguntas del conjunto VQA-RAD (CC0) con decodificacion greedy, que compara las respuestas del modelo completo con las de las cuantizaciones:

| Pregunta | Respuesta del dataset | Modelo completo | Q8_0 | Q4_K_M |
|---|---|---|---|---|
| Which side of the heart border is obscured? | right | right | right | right |
| What bright white structures form an x? | lateral ventricles | the ventricles | the ventricles | the lateral ventricles |
| Is there a widened mediastinum? | yes | no | no | no |
| Is the mediastinum wider than normal? | yes | yes | yes | no |
| Is the heart enlarged? | yes | yes | yes | yes |
| Is there cardiomegaly? | yes | yes | yes | yes |
| Is there fluid in the lung? | yes | no | no | no |
| Is this a pleural effusion? | yes | yes | yes | yes |

Segun el autor, Q8_0 coincide con el modelo completo en 8 de 8 preguntas y Q4_K_M en 6 de 8. Estos datos ilustran el comportamiento de los ficheros, no constituyen una puntuacion de rendimiento. La model card del modelo base remite a los resultados de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB con Q8_0 (2,01 GB del modelo de lenguaje + 0,67 GB del proyector F16); aproximadamente 2,0 GB con Q4_K_M (1,29 GB + 0,67 GB). Estas cifras no incluyen el overhead de contexto ni de la libreria.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano de los ficheros, el modelo es apto para GPUs de consumo con al menos 4 GB de VRAM; tambien puede ejecutarse en CPU mediante llama.cpp.
- Cabe en GPU de consumo: si, con Q8_0 o Q4_K_M, siempre que se disponga de al menos unos 3 GB de VRAM libre para Q8_0.
- Opciones de despliegue: llama.cpp (llama-server con `-hf`), y por extension cualquier runtime compatible con GGUF y con soporte de proyector multimodal (mmproj). No se documentan opciones con vLLM, TGI u Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria. A continuacion se comparan caracteristicas estructurales con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/Qwen3.5-2B-MedVL-GGUF | 1,88 mil millones | no disponible | GGUF (Q8_0, Q4_K_M, proyector F16) | Apache-2.0 | Hugging Face |
| OpenMed/Qwen3.5-2B-MedVL | 1,88 mil millones | no disponible | safetensors (modelo base) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se identifican en la informacion proporcionada otros modelos de VQA medica comparables con datos verificables.

## Limitaciones y advertencias

- No es un dispositivo medico ni esta destinado al diagnostico. Las respuestas deben ser verificadas por un profesional cualificado.
- El modelo responde en una o dos palabras y puede cambiar de respuesta si se reformula la pregunta; se recomienda formular la misma cuestion de varias maneras antes de confiar en el resultado.
- La cuantizacion altera los pesos: Q4_K_M ya difiere del modelo completo en 2 de las 8 preguntas de validacion (una de ellas invierte un "si" por un "no"), por lo que se recomienda Q8_0 salvo que la memoria sea limitada.
- Solo soporta ingles; no se documentan capacidades multilingues.
- La longitud de contexto no esta disponible, lo que limita la planificacion de conversaciones largas o de multiples imagenes.
- Riesgo de alucinacion y de respuestas inconsistentes en preguntas reformuladas, como muestra el ejemplo de la model card sobre el mediastino ensanchado.
- La plantilla de chat abre un bloque de razonamiento por defecto; si no se desactiva, la respuesta queda en `reasoning_content` y `content` vuelve vacio, lo que puede romper integraciones.
- No se documentan sesgos conocidos en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento clinico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL-GGUF
- Modelo base: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Modelo Qwen3.5-2B original: https://huggingface.co/Qwen/Qwen3.5-2B
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- OpenMed (sitio web): https://openmed.life/
- OpenMed (documentacion): https://www.openmed.icu/
- OpenMed Labs en GitHub: https://github.com/openmed-labs/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Conjunto de datos VQA-RAD: https://huggingface.co/datasets/flaviagiammarino/vqa-rad
- OpenMed en X: https://x.com/OpenMed_AI
