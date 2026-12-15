# raess1/Slipstream-Qwen4-35B-A3B

## Resumen

Slipstream-Qwen4-35B-A3B es un paquete de pesos cuantizados del modelo Qwen/Qwen4-35B-A3B, preparado por el usuario raess1 para el motor de inferencia Slipstream, escrito directamente en CUDA sin framework intermedio. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B del identificador, desarrollado por el equipo Qwen y publicado bajo licencia Apache 2.0.

El paquete no es un formato generico: las matrices estan codificadas en trellis a 4 bits por peso, calibradas a traves del propio motor y almacenadas en el orden en que las lee un paso de decodificacion. Incluye opcionalmente un drafter de bloques DFlash2 para decodificacion especulativa, derivado de RadixArk/Qwen4-35B-A3B-Dflash2. La relevancia de esta publicacion es practica: demuestra un formato de pesos especializado para un motor CUDA de bajo nivel sobre una unica GPU consumer, la RTX 5090, con velocidades de decodificacion de entre 423 y 1.179 tokens por segundo segun el texto y el uso del drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nomenclatura del modelo base; detalles internos no disponibles) |
| Parametros totales | 35.000 millones (segun identificador Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (segun identificador A3B) |
| Longitud de contexto | 8.192 tokens por defecto; hasta 131.072 con `ENGINE_LONG=131072` (una peticion a la vez) |
| Tipos de cuantizacion | Trellis-coded a 4 bits por peso (matrices principales), 4 bits en tabla n-gram, densa en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); el motor Slipstream no esta cubierto por esa licencia |
| Formato de pesos | Binario propio de Slipstream (`.bin` + ficheros `.txt` de metadatos); no cargable por transformers, MLX ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. La model card de este paquete no documenta la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de Qwen y no esta disponible aqui.

Lo especifico de este paquete es la codificacion: las matrices se codifican en trellis a 4 bits por peso a partir del original en coma flotante, calibradas a traves del motor, con rotacion previa de pesos siguiendo el metodo QTIP (arXiv:2406.11235) y el codigo trellis de FITQ. La tabla n-gram del modelo, de 41 GB en el original, se recodifica a 4 bits en 11,52 GB y permanece en memoria host. El drafter DFlash2 permite decodificacion especulativa con verificacion por parte del modelo principal, de modo que el texto generado es identico con y sin drafter. El paquete es solo texto: la parte de vision del modelo no se incluye.

## Capacidades

- Generacion de texto en modo greedy (la decodificacion es determinista; temperatura, top_p y top_k se aceptan pero no se aplican).
- Razonamiento y generacion de codigo, con rendimiento medido en tareas de escritura de funciones Python y continuacion de codigo.
- Decodificacion especulativa mediante drafter DFlash2 opcional, con incrementos de velocidad de hasta 2,7 veces en codigo.
- Servidor HTTP compatible con los endpoints `POST /v1/chat/completions` y `/v1/completions` en el puerto 8212.
- Contexto extendido hasta 131.072 tokens con `ENGINE_LONG=131072`, limitado a una peticion simultanea.
- Capacidades multimodales: no disponibles (la parte de vision no esta incluida).
- Tool calling, agentes y modo de razonamiento explicito: no documentados en la informacion disponible.

## Casos de uso

- Generacion de codigo en local sobre GPU consumer: el modelo alcanza 1.005 tokens por segundo con drafter en la generacion de una funcion Python y 1.179 tokens por segundo al continuar `def quicksort(arr):`, lo que lo hace viable para autocompletado interactivo en un puesto de trabajo con una RTX 5090.
- Asistente de programacion integrado en el IDE: el servidor expone `/v1/chat/completions`, de modo que cualquier cliente compatible con la API de chat puede conectarse al puerto 8212 sin adaptadores adicionales.
- Procesamiento de documentos largos: con `ENGINE_LONG=131072` y 30 GB de VRAM se puede pasar un contexto de 131.072 tokens en una sola peticion, adecuado para resumir o analizar ficheros extensos de codigo o documentacion.
- Evaluacion de tecnicas de cuantizacion: el paquete publica KL divergence de 0,065 frente al modelo en coma flotante y un 91 % de coincidencia en el siguiente token, por lo que sirve como referencia reproducible para estudiar el coste de calidad de la codificacion trellis a 4 bits.
- Despliegue de bajo nivel en Windows: al compilar el motor con nvcc y MSVC 2022 sobre CUDA 13.5, se obtiene un binario unico sin dependencias de framework, util para entornos donde no se quiere instalar PyTorch ni vLLM.
- Servicio de generacion de texto de un solo flujo con latencia baja: con 423 tokens por segundo sin drafter y 545 con drafter en relatos cortos, es adecuado para aplicaciones de un usuario donde prima la latencia sobre el throughput agregado.
- Investigacion en decodificacion especulativa: el drafter DFlash2 y el motor permiten medir el impacto de la especulacion por tipo de texto, con datos publicados de 427 a 1.179 tokens por segundo segun el dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de decodificacion y de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL divergence frente al modelo float (texto held-out) | 0,065 |
| Coincidencia con el siguiente token del modelo float | 91 % |
| Cambio en KL al cuantizar la tabla n-gram a 4 bits | -0,0045 +- 0,0041 (sin diferencia medible) |
| Velocidad sin drafter (512 tokens, greedy, RTX 5090) | 423-429 tok/s |
| Velocidad con drafter, relato corto | 545 tok/s |
| Velocidad con drafter, explicacion de transformer | 730 tok/s |
| Velocidad con drafter, funcion Python | 1.005 tok/s |
| Velocidad con drafter, continuacion de quicksort | 1.179 tok/s |

## Requisitos de hardware

- GPU: NVIDIA RTX 5090 (sm_120), la unica tarjeta sobre la que se ha ejecutado el modelo segun el autor.
- VRAM: unos 22 GB con drafter, cuatro slots y contexto de 8.192 tokens; unos 30 GB con `ENGINE_LONG=131072`, ocho slots de 8.192 y drafter.
- Memoria host: unos 12 GB libres para la tabla n-gram.
- Sistema operativo: Windows con MSVC 2022 y CUDA 13.5; el motor usa llamadas de fichero de Windows y no compila en Linux.
- Despliegue: exclusivamente mediante el motor Slipstream (compilacion con nvcc de `engine/serve_q4.cu`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Throughput medido: 423-429 tokens por segundo sin drafter y hasta 1.179 tokens por segundo con drafter en una RTX 5090 bajo Windows 11, una peticion HTTP y 512 tokens solicitados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slipstream-Qwen4-35B-A3B | 35B totales / 3B activos | 8.192 por defecto, 131.072 extendido | Binario Slipstream, 4 bits trellis | Apache 2.0 (pesos) | Hugging Face, solo motor Slipstream en Windows |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Pesos originales en coma flotante | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos (drafter adicional) | no disponible | Pesos originales | Apache 2.0 | Hugging Face |
| Slipstream-Qwen3.5-9B | 9B (segun identificador) | no disponible | Binario Slipstream, 4 bits trellis | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El paquete no es cargable por transformers, MLX, llama.cpp ni ningun otro runtime distinto de Slipstream; su uso queda ligado a un motor sin licencia concedida para su uso.
- La decodificacion es greedy: temperatura, top_p y top_k se aceptan pero no se aplican, lo que impide controlar la diversidad de las respuestas.
- El drafter solo funciona mientras hay una unica peticion en curso.
- Con builds del motor anteriores al commit `43b2934`, un contexto superior a 32.768 tokens puede seleccionar la parte equivocada del texto sin producir ningun error.
- El motor solo se ha ejecutado en Windows con CUDA 13.5 y MSVC 2022; no compila en Linux.
- La parte de vision del modelo base no esta incluida: el paquete es solo texto.
- La cuantizacion introduce una divergencia KL de 0,065 y un 9 % de posiciones donde el siguiente token difiere del modelo en coma flotante.
- El motor Slipstream no esta cubierto por la licencia Apache 2.0 de los pesos; el autor indica que se publica para lectura sin conceder licencia de uso.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este paquete.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 15 de diciembre de 2026, por lo que no hay validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raess1/Slipstream-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Slipstream: https://github.com/robinandreeklund-collab/Slipstreams
- Codigo trellis FITQ: https://github.com/Morrowmake/fitq
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Version del mismo formato para Qwen3.5-2B: https://huggingface.co/raess1/Slipstream-Qwen3.5-2B
- Version del mismo formato para Qwen3.5-9B: https://huggingface.co/raess1/Slipstream-Qwen3.5-9B
