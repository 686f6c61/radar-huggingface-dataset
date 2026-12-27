# sliedes/Qwen3.5-0.8B-GGUF

## Resumen

Qwen3.5-0.8B-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.5-0.8B, publicada por el usuario sliedes en Hugging Face. Se trata de un derivado cuantizado del modelo original de Qwen, empaquetado especificamente para su uso con llama.cpp y motores compatibles con GGUF. La ficha corresponde a la variante `Qwen3.5-0.8B-D-Q3_K_XL.gguf`, un archivo de 0,508 GB con 5,00 bits por peso en las capas internas y una cuantizacion dinamica (cada tensor recibe su propio tipo).

La relevancia de esta publicacion reside en su metodo de cuantizacion: el autor afirma que su archivo presenta una divergencia KL respecto al modelo original (BF16) entre un 38 % y un 43 % menor que la generada por la herramienta actual de llama.cpp al mismo tamano, y entre un 80 % y un 84 % menor que los archivos de Unsloth para este modelo, que son mas antiguos. El modelo base tiene 772.845.888 parametros y esta orientado a conversacion, generacion de codigo, matematicas y uso como agente en un formato ligero.

Este repositorio es especialmente util para desarrolladores que necesitan ejecutar un modelo conversacional pequeno en hardware modesto con llama.cpp, manteniendo una fidelidad alta respecto al modelo original y soporte para llamada a herramientas. El autor advierte de que la cuantizacion esta calibrada con el modo de razonamiento desactivado, ya que con el modo activado el propio modelo original tiende a entrar en bucles de repeticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3.5-0.8B; transformer segun la nomenclatura habitual, aunque no se detalla) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en el ejemplo de ejecucion del autor (`-c 16384`); no se declara el maximo del modelo base |
| Tipos de cuantizacion | GGUF dinamico `D-Q3_K_XL` (5,00 bits por peso en las capas, cuantizacion dinamica por tensor con imatrix) |
| Idiomas soportados | no disponibles en los metadatos; el autor menciona pruebas con texto web en cinco idiomas, codigo y matematicas, sin listar cuales |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del archivo | 0,508 GB |
| Herramienta compatible | llama.cpp (probado en b9180, 16 de mayo de 2026, y en 1.1.0) |
| Capas adicionales | Incluye la capa de prediccion extra (MTP) del modelo original |
| Vision (mmproj) | No incluida; el autor no ha probado imagenes |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El autor indica unicamente que el archivo GGUF es un derivado cuantizado del modelo base y que se ha generado con una cuantizacion dinamica guiada por imatrix, donde cada tensor recibe su propio tipo de cuantizacion. El archivo conserva la capa de prediccion extra (MTP, multi-token prediction) del modelo original y utiliza la plantilla de chat original sin modificaciones.

La innovacion tecnica destacada por el autor es el metodo de seleccion de tipos por tensor, que aparentemente prioriza mantener mas bits en las capas internas a costa de almacenar el embedding de tokens con menos precision. El autor afirma que este enfoque produce una divergencia KL absoluta de 0,016 nats por token en texto web, frente a 0,027 nats por token de la herramienta actual de llama.cpp al mismo tamano y 0,101 nats por token del archivo de Unsloth de mayo de 2026. Segun el autor, en diciembre de 2026 llama.cpp incorporo su propia seleccion de tipos medida (`llama-quantize --target-size`), y un archivo generado con esa opcion al mismo tamano ya alcanza una KL de 0,27 veces la del archivo de Unsloth de mayo, lo que sugiere que buena parte de la ventaja del archivo de sliedes procede de compararse con un metodo anterior.

El autor tambien documenta que la cuantizacion se calibro unicamente con el modo de razonamiento desactivado, porque con el modo de pensamiento activado el propio modelo original entra en bucles de repeticion (en el 37 % de los tokens de un conjunto de respuestas y el 51 % de otro). Se ajustaron dos reglas del metodo durante el desarrollo: se permitio hasta un 10 % de tokens en bucle en las respuestas del modelo (antes 5 %) y se cambio el criterio de prueba de finalizacion de turnos para comparar contra una segunda muestra del modelo original.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat propia del modelo original.
- Razonamiento con modo de pensamiento (thinking) conmutable: el autor recomienda desactivarlo salvo que se necesite explicitamente, mediante `--reasoning off` en llama-server o `"chat_template_kwargs": {"enable_thinking": false}` por peticion.
- Generacion de codigo y resolucion de problemas de matematicas, segun los conjuntos de evaluacion descritos (prompts de codigo, texto web con codigo y matematicas, y transcripciones de agentes).
- Llamada a herramientas (tool calling): el autor verifica que el archivo carga, conversa y llama a herramientas en llama.cpp b9180 y 1.1.0.
- Uso como agente en conversaciones de texto plano con varios turnos: el autor evalua transcripciones de agentes generadas por otros modelos y mide con que frecuencia se cortan turnos.
- Prediccion multilingue de texto web en cinco idiomas, codigo y matematicas en las pruebas de divergencia KL (no se detallan los idiomas).
- Soporte de prediccion de multiples tokens (MTP): el archivo incluye la capa MTP, aunque el autor no ha probado la generacion con `--spec-type draft-mtp`.
- Sin capacidad de vision: no se incluye archivo mmproj y no se han probado imagenes.

## Casos de uso

- Atencion al cliente automatizada en local: el modelo puede gestionar conversaciones multi-turno en llama-server con 16.384 tokens de contexto y modo de pensamiento desactivado, lo que evita los bucles de repeticion documentados y reduce la latencia. Es adecuado para entornos donde no se permite enviar datos a servicios en la nube, porque el archivo ocupa 0,5 GB y se ejecuta en hardware consumer.
- Asistentes de codigo integrados en el editor: con tool calling verificado en llama.cpp, el modelo puede invocar funciones o herramientas del IDE (busqueda, ejecucion de comandos, edicion de archivos) y servir de copiloto ligero. El autor evalua su fidelidad en prompts de codigo y en respuestas propias a prompts de codigo.
- Agentes de automatizacion en texto plano: el modelo puede ejecutar sesiones de agente multietapa donde cada turno incluye una decision y un comando. El autor mide la tasa de turnos cortados antes de emitir el comando (12,7 % en el archivo cuantizado frente al 12,9 % del original), por lo que el comportamiento de finalizacion de turnos se mantiene practicamente identico al del modelo sin cuantizar.
- Evaluacion y prototipado rapido de pipelines de agentes: al tener una divergencia KL de 0,016 nats por token respecto al BF16, el archivo permite validar prototipos de agentes y prompts sin necesidad de cargar el modelo completo en BF16, manteniendo el 8,3 % de coincidencia en los primeros 32 tokens en prompts de codigo y documentos largos con el pensamiento desactivado.
- Despliegue en entornos con CPU o GPU de gama media: el archivo de 0,5 GB puede ejecutarse con llama.cpp en equipos con poca memoria, sirviendo de asistente conversacional o de clase para demos y pruebas internas.
- Generacion de respuestas en aplicaciones de chat multilingue: el autor ha medido la divergencia en texto web en cinco idiomas, por lo que el cuantizado mantiene una fidelidad relativa al original en esos idiomas, aunque la lista concreta no se publica y conviene validar los idiomas de interes.
- Inferencia en produccion con motores compatibles con GGUF: el autor indica una velocidad de escritura de unos 650 tokens por segundo en una RTX 4090, igual que el archivo de Unsloth de mayo, con una lectura de prompts largos aproximadamente un 3 % mas lenta. Adecuado para servicios con requisitos de baja latencia en GPU consumer de gama alta.

## Benchmarks y rendimiento

El autor no publica puntuaciones de tareas estandar (MMLU, HumanEval, GSM8K, etc.). Publica metricas de fidelidad respecto al modelo original (BF16), que se recogen a continuacion.

Divergencia KL relativa al original: cociente entre la KL del archivo propio y la del archivo comparado (por debajo de 1 indica que el archivo propio esta mas cerca del original).

| Conjunto | Herramienta de llama.cpp, mismo tamano | Unsloth, mayo 2026 | Unsloth, marzo 2026 |
|---|---|---|---|
| Texto web en cinco idiomas, codigo y matematicas | 0,59 (0,56-0,61) | 0,157 (0,152-0,163) | 0,165 (0,160-0,170) |
| Respuestas de chat propias, pensamiento activado | 0,62 (0,61-0,64) | 0,186 (0,179-0,196) | 0,195 (0,188-0,204) |
| Respuestas de chat propias, pensamiento desactivado | 0,57 (0,55-0,60) | 0,176 (0,167-0,188) | 0,185 (0,175-0,197) |
| Respuestas propias a prompts de codigo, pensamiento desactivado | no disponible | 0,167 (0,165-0,169) | no disponible |
| Transcripciones de agentes generadas por otros modelos | no disponible | 0,187 (0,167-0,207) | 0,199 (0,175-0,222) |

KL absoluta en texto web: 0,016 nats por token para el archivo de sliedes, 0,027 para el de llama.cpp y 0,101 para el de Unsloth de mayo.

Coincidencia en los primeros 32 tokens de salida voraz respecto al original (700 prompts de codigo y documentos largos):

| Modo de pensamiento | Archivo propio | Unsloth, mayo | Diferencia (puntos) |
|---|---|---|---|
| Desactivado | 8,3 % | 0,3 % | +8,0 (+5,9 a +10,1) |
| Activado | 22,6 % | 2,3 % | +20,3 (+17,1 a +23,4) |

Finalizacion de turnos en sesiones de agente en texto plano con pensamiento desactivado (480 turnos por archivo):

| Archivo | Turnos cortados |
|---|---|
| Original | 62 (12,9 %) |
| Propio | 61 (12,7 %) |
| Unsloth, mayo | 14 (2,9 %) |

Rendimiento en RTX 4090 segun el autor: aproximadamente 650 tokens por segundo de escritura, igual que el archivo de Unsloth de mayo, y lectura de prompts largos aproximadamente un 3 % mas lenta.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 0,508 GB; en la practica la memoria necesaria ronda 1-1,5 GB incluyendo el contexto (16.384 tokens) y los buffers de llama.cpp, aunque el autor no publica una cifra exacta.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM, incluidas tarjetas de gama de entrada y entornos CPU.
- GPU recomendada segun el autor: RTX 4090, donde alcanza aproximadamente 650 tokens por segundo en generacion.
- Otras GPU: no se han publicado mediciones para A100, H100 u otras tarjetas.
- Opciones de despliegue: llama.cpp con `llama-server`; el autor proporciona el comando `llama-server -m Qwen3.5-0.8B-D-Q3_K_XL.gguf -c 16384 --reasoning off` y la descarga con `hf download`.
- Compatibilidad verificada: llama.cpp b9180 (16 de mayo de 2026) y 1.1.0. No se han probado versiones anteriores.
- Decodificacion especulativa con MTP: el archivo incluye la capa MTP y carga, pero el autor no ha probado `--spec-type draft-mtp`.
- Latencia y throughput: aproximadamente 650 tokens por segundo escribiendo en RTX 4090; lectura de prompts largos un 3 % mas lenta que el archivo de Unsloth de mayo. No se indican valores para CPU ni para otras GPU.

## Comparativa con modelos similares

Comparacion con otros archivos GGUF del mismo modelo base, segun los datos del autor:

| Aspecto | sliedes Q3_K_XL | llama.cpp (herramienta), mismo tamano | Unsloth UD-Q3_K_XL, mayo 2026 | Unsloth UD-Q3_K_XL, marzo 2026 |
|---|---|---|---|---|
| Tamano | 0,508 GB | 0,508 GB | 0,508 GB | 0,492 GB |
| Bits por peso en las capas | 5,00 | 5,00 | 4,46 | 4,38 |
| Incluye MTP | Si | No consta | Si | no disponible |
| KL relativa en texto web (menor es mejor) | 0,016 nats/token | 0,027 nats/token | 0,101 nats/token | no disponible en absoluto |
| Coincidencia en primeros 32 tokens, pensamiento off | 8,3 % | no disponible | 0,3 % | no disponible |
| Original cuantizado | Qwen/Qwen3.5-0.8B (Apache 2.0) | Qwen/Qwen3.5-0.8B | Qwen/Qwen3.5-0.8B | Qwen/Qwen3.5-0.8B |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Hugging Face | Generado localmente con `llama-quantize` | Hugging Face | Hugging Face |

No se dispone de comparaciones con modelos de otros desarrolladores de tamano similar en la informacion proporcionada. La ventaja sobre los archivos de Unsloth debe interpretarse con cautela segun el propio autor, ya que estos usan el metodo Dynamic 2.0 y son anteriores a la incorporacion de `--target-size` en llama.cpp.

## Limitaciones y advertencias

- Tendencia a la repeticion en modo de pensamiento activado: segun el autor, el modelo original y, por tanto, esta cuantizacion, entra en bucles de repeticion cuando el pensamiento esta activado (37 % y 51 % de los tokens en dos conjuntos de respuestas con los ajustes de muestreo usados). Se recomienda desactivar el pensamiento por defecto.
- Pruebas de fidelidad parciales: el autor mide divergencia KL y coincidencia de tokens, no puntuaciones de tareas; no hay garantia directa de rendimiento en benchmarks estandar como MMLU, HumanEval o GSM8K.
- Contexto: el ejemplo de uso emplea 16.384 tokens, pero no se indica si ese es el limite maximo del modelo base.
- Idioma: no se han publicado los cinco idiomas usados en las pruebas de texto web; conviene validar los idiomas de interes antes de produccion.
- Sin multimodidad: no hay archivo mmproj ni pruebas con imagenes; no se debe asumir soporte de vision.
- Plantilla de chat: la plantilla original del modelo rechaza un segundo mensaje de sistema. Si el cliente envia uno, hay que proporcionar otra plantilla con `--chat-template-file`.
- Compatibilidad: solo se ha verificado el archivo en llama.cpp b9180 y 1.1.0; no se garantiza su uso en versiones anteriores ni en otros motores (vLLM, TGI, Ollama) porque no se han probado.
- Licencia: el modelo base y el cuantizado estan bajo Apache 2.0, lo que permite uso comercial, pero se deben cumplir las obligaciones de atribucion y aviso de la licencia.
- El autor advierte de que este modelo fue su banco de pruebas mientras desarrollaba el metodo, por lo que parte de los resultados se obtuvieron ajustando las reglas de evaluacion durante el proceso; el propio autor documenta dos cambios de reglas.
- La ventaja frente a los archivos de Unsloth se calcula contra archivos antiguos; llama.cpp ya incorpora en diciembre de 2026 una seleccion de tipos que reduce la brecha.
- No se han publicado datos sobre sesgos, alucinacion o comportamiento en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/sliedes/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Archivos de Unsloth (mayo 2026): https://huggingface.co/unsloth/Qwen3.5-0.8B-MTP-GGUF
- Archivos de Unsloth (marzo 2026): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Metodologia del autor: archivo METHOD.md dentro del repositorio de Hugging Face (en preparacion un informe tecnico y una implementacion publica, sin enlace publicado en la informacion disponible).
