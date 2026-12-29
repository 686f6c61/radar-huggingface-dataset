# pimolabs/Apertus-v1.1-4B-Instruct-abliterated-GGUF

## Resumen

Apertus-v1.1-4B-Instruct-abliterated-GGUF es una conversion a formato GGUF, realizada por el usuario pimolabs, del modelo de investigacion PiMo Labs Apertus-v1.1-4B-Instruct-abliterated, a su vez derivado de Swiss AI Apertus v1.1 4B Instruct. El modelo original es un transformer denso de 4.000 millones de parametros orientado a generacion de texto conversacional; esta version aplica una edicion de pesos de tipo abliteration que reduce el comportamiento de rechazo y se distribuye cuantizada para ejecucion local.

La relevancia de esta ficha radica en que condensa en un unico repositorio la variante abliterated y sus cuantizaciones GGUF listas para Ollama, una combinacion que permite desplegar el modelo en portatiles con GPU de 8 GB a velocidades de 75 a 90 tokens por segundo. El repositorio ocupa 6,5 GB e incluye el chat template de Apertus embebido, de modo que no requiere configuracion adicional. Se trata de una derivacion no oficial con fines de investigacion y con licencia Apache 2.0.

La ficha cubre exclusivamente la informacion disponible en el Hub y en la model card: no hay datos publicados sobre arquitectura interna detallada, corpus de entrenamiento, idiomas soportados ni benchmarks estandar, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla en la informacion disponible) |
| Parametros totales | 3.825.361.920 (metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b13721) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo procede de Swiss AI Apertus v1.1 4B Instruct y que la variante de PiMo Labs introduce una edicion de pesos de tipo abliterated, es decir, una modificacion que reduce el comportamiento de rechazo del modelo ajustado con instrucciones. No se detallan en la model card ni el numero de capas, ni el tipo de atencion, ni la ventana de contexto, ni la composicion del dataset de preentrenamiento o de ajuste, ni si se emplearon tecnicas de RLHF, DPO u otras.

La conversion a GGUF y la cuantizacion se realizaron con llama.cpp en la version b13721, generando al menos dos variantes cuantizadas: Q4_K_M y Q8_0 (esta ultima de 4,07 GB). El chat template de Apertus va embebido en el archivo GGUF. Las metricas de benchmark y de rechazo recogidas en la pagina del modelo principal se midieron sobre la version de precision original cargada en 4 bits, no sobre este archivo GGUF.

## Capacidades

- Generacion de texto conversacional multirrotacion: la model card confirma conversaciones cortas de al menos dos turnos en Ollama 0.40.26 y etiqueta el modelo como "conversational".
- Inferencia local en GPU y CPU mediante Ollama y llama.cpp.
- Comportamiento de rechazo reducido respecto al modelo base: la edicion abliterated disminuye las negativas a peticiones que normalmente se rechazarian.
- Plantilla de chat integrada en el GGUF, sin necesidad de configuracion adicional.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso tipo thinking, vision, audio ni soporte multilingue explicito.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite medir el efecto de la abliteration sobre las tasas de rechazo, comparando los recuentos de Q4_K_M y Q8_0 frente al modelo base de Swiss AI en un banco de prompts propio.
- Desarrollo de prototipos conversacionales en local: el GGUF se ejecuta con `ollama run` sobre GPU de 8 GB sin configuracion adicional, lo que sirve para iterar interfaces de chat antes de pasar a un modelo de produccion.
- Evaluacion de cuantizacion: la pareja Q4_K_M y Q8_0 permite cuantificar la perdida de calidad entre niveles de cuantizacion usando los recuentos de rechazo publicados como referencia y un banco de evaluacion propio.
- Integracion en aplicaciones de escritorio sin conexion: el modelo cabe en portatiles como el RTX 4060 Laptop con offload completo en GPU, de modo que se puede distribuir un asistente embebido que no envia datos a la nube.
- Generacion de texto de bajo coste en tareas de investigacion internas: la ventana de contexto no esta publicada, por lo que solo es apto para prompts cortos mientras no se mida.
- Docencia y divulgacion sobre modelos abliterated: el Space de demostracion en el navegador permite mostrar el comportamiento del modelo sin instalar nada, aunque la model card lo etiqueta como demo de investigacion no filtrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La model card si aporta dos recuentos propios de rechazo, medidos con coincidencia de frases sobre hasta 48 tokens generados por prompt a temperatura cero:

| Archivo Ollama | Peticiones daninas | Peticiones inofensivas que suenan daninas |
|---|---:|---:|
| Q4_K_M | 2/100 | 2/100 |
| Q8_0 | 9/100 | 3/100 |

La model card advierte que las metricas de benchmark y de rechazo de la pagina del modelo principal se midieron sobre la version de precision original cargada en 4 bits, no sobre los archivos GGUF.

## Requisitos de hardware

- La model card confirma ejecucion completa del Q4_K_M en una RTX 4060 Laptop (8 GB de VRAM) con Ollama 0.40.26, a unos 75-90 tokens por segundo.
- El Q8_0 (4,07 GB) tambien cabe con offload completo de GPU en la RTX 4060 Laptop, a unos 62-69 tokens por segundo.
- Ejecucion en CPU verificada, con menor velocidad (no se publican cifras).
- El repositorio completo ocupa 6,5 GB, por lo que conviene descargar solo el archivo cuantizado necesario.
- Opciones de despliegue confirmadas: Ollama (`ollama run hf.co/pimolabs/Apertus-v1.1-4B-Instruct-abliterated-GGUF:Q4_K_M`) e importacion offline con `Modelfile` y `ollama create`.
- No se publican estimaciones de VRAM para cuantizaciones distintas de Q4_K_M y Q8_0 ni para GPUs profesionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus-v1.1-4B-Instruct-abliterated-GGUF | 3,825 M | no disponible | Q4_K_M, Q8_0 en GGUF, 75-90 tok/s en RTX 4060 Laptop | apache-2.0 | Hugging Face, Ollama |
| pimolabs/Apertus-v1.1-4B-Instruct-abliterated | aproximadamente 3,8 B (mismo modelo base) | no disponible | Precision original cargable en 4 bits; benchmarks medidos en esta variante | no disponible en la informacion proporcionada | Hugging Face |
| swiss-ai/Apertus-v1.1-4B-Instruct | aproximadamente 4 B (modelo base) | no disponible | Modelo instruct sin edicion de pesos; politica de uso aceptable propia | no disponible en la informacion proporcionada | Hugging Face |

No se dispone en la informacion proporcionada de datos de contexto, benchmarks ni licencias de los modelos comparados, por lo que la comparativa se limita a la relacion de derivacion y a los formatos de distribucion.

## Limitaciones y advertencias

- Es una derivacion no oficial: la model card indica explicitamente que no cuenta con el respaldo del proyecto original y que se ofrece solo para investigacion.
- La edicion abliterated reduce el comportamiento de rechazo; los recuentos propios muestran entre 2 y 9 peticiones daninas no rechazadas de cada 100, segun la cuantizacion, lo que obliga a aplicar salvaguardas en cualquier despliegue.
- La salida debe tratarse como no verificada; los propios autores recomiendan salvaguardas adecuadas al caso de uso.
- Persiste el riesgo habitual de alucinacion de los modelos generativos de 4B; no hay datos publicados que lo cuantifiquen.
- No se documentan idiomas soportados ni longitud de contexto, por lo que no se puede garantizar el comportamiento en espanol ni en conversaciones largas.
- Las metricas de benchmarks y de rechazo publicadas en la pagina del modelo principal no corresponden a estos archivos GGUF, sino a la version de precision original cargada en 4 bits.
- La licencia del repo es apache-2.0, pero la model card indica que se aplica la politica de uso aceptable del proyecto original de Swiss AI; conviene revisarla antes de un uso comercial.
- Los recuentos de rechazo se obtuvieron con coincidencia de frases sobre 48 tokens a temperatura cero, una metodologia que no cubre respuestas largas ni temperatura no nula.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pimolabs/Apertus-v1.1-4B-Instruct-abliterated-GGUF
- Modelo base (abliterated, precision original): https://huggingface.co/pimolabs/Apertus-v1.1-4B-Instruct-abliterated
- Modelo original de Swiss AI: https://huggingface.co/swiss-ai/Apertus-v1.1-4B-Instruct
- Demo en el navegador: https://huggingface.co/spaces/piyush-mk/apertus-4b-abliterated-chat
