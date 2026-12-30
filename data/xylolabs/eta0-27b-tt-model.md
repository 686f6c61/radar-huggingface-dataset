# Xylolabs/ETA0-27B-tt-model

## Resumen

ETA0-27B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje OpenMOSS-Team/ETA0-27B (27.000 millones de parametros) sobre aceleradores Tenstorrent Blackhole, en concreto la tarjeta P150. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptacion del checkpoint base con pesos cuantizados en formato bfp4-packed (18,41 GB) y preparados para apilar sobre la pila de software propria de Xylolabs: el servidor tenstix-runner, los kernels tensix-kernels y ttnn 0.83.0, con un servidor HTTP compatible con la API de OpenAI.

Su relevancia reside en abrir el modelo de 27B a hardware alternativo al ecosistema NVIDIA. La bundle incluye scripts, manifiesto e instrucciones de instalacion reproducibles mediante tt-model-manager, con soporte de llamada a herramientas y un modo think opcional que se activa con `chat_template_kwargs.enable_thinking`. Esta orientado a desarrolladores que quieran desplegar inferencia de texto en Blackhole P150, P300 o configuraciones multichip QuietBox 2.

La ficha describe el paquete tal como lo publica el autor; la arquitectura, el entrenamiento y los datos del checkpoint subyacente corresponden al modelo base OpenMOSS-Team/ETA0-27B, cuyos detalles no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base OpenMOSS-Team/ETA0-27B (vocabulario y capas no detallados en la informacion disponible); pesos empaquetados en bfp4-packed |
| Parametros totales | 27B (27000 millones, segun el nombre del checkpoint base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor de inferencia) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits); 18,41 GB de pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto de la bundle, copyright Jiyong Youn y Xylolabs Inc.); pesos sujetos a Apache-2.0 de OpenMOSS-Team/ETA0-27B |
| Formato de pesos | bfp4-packed (carpeta `bfp4-packed/`); texto de entrada y texto de salida |

## Arquitectura y entrenamiento

El paquete es un artefacto de despliegue: envuelve el modelo base OpenMOSS-Team/ETA0-27B, de 27B parametros, y lo ejecuta sobre un Blackhole P150 (un chip) o configuraciones P300 y P300x2 (2 y 4 chips) mediante tensix-runner y tensix-kernels, con ttnn 0.83.0. Los pesos se cargan desde Xylolabs/ETA0-27B-Tenstorrent-Tensix, revision `2679433df1bb`, en el directorio `bfp4-packed/` con un tamano de 18,41 GB, lo que implica una cuantizacion block floating point de 4 bits que reduce a aproximadamente 5,5 bits por parametro el espacio de almacenamiento frente a bf16.

La innovacion tecnica principal es el formato bfp4-packed combinado con la cache de kernels `.tt-cache`, que compila kernels TT-NN por longitud de prompt en el primer arranque. El servidor OpenAI-compatible limita a `max_num_seqs = 1` y `max_model_len = 4224`; el modo think esta desactivado por defecto y se activa por peticion. El bundle se instala con tt-model-manager, requiere Linux x86_64, TT-KMD >= 2.11 y, si hace falta, aprovisiona SFPI 7.96.0 en el entorno virtual. No hay informacion publica en esta ficha sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion del corpus ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto en modo texto-a-texto (el paquete sirve exclusivamente el modelo de texto).
- Razonamiento extendido opcional mediante el modo think, activado con `chat_template_kwargs.enable_thinking = true`.
- Soporte de llamada a herramientas: `tt-model check --tools` verifica la funcionalidad; el changelog del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Salida en streaming compatible con la API de OpenAI, con manejo de listas y ocultacion de stop strings en el stream.
- Atencion multiusuario secuencial (`max_num_seqs = 1`); no hay batching concurrente.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision y audio: no disponibles.

## Casos de uso

- Servidor de chat interno de baja concurrencia: el modelo se expone como API HTTP compatible con OpenAI en `--port 20000` y atiende peticiones una a una, adecuado para uso personal o de laboratorio sobre Blackhole P150.
- Prototipado de agentes con herramientas: la verificacion `tt-model check --tools` y el soporte de tipos de argumentos permiten construir agentes de multiples pasos que llaman a funciones locales en un entorno controlado.
- Asistencia a la programacion en estaciones de trabajo: generacion de codigo en modo texto con un modelo de 27B y hasta 4224 tokens de contexto, sin depender de GPUs NVIDIA.
- Evaluacion de hardware Tenstorrent: las metricas publicadas (por ejemplo, 508 ms de TTFT y 21,13 tok/s en P150 con ISL 512 y OSL 128) permiten comparar configuraciones P150, P300 y P300x2 en un banco de pruebas reproducible.
- Investigacion sobre cuantizacion bfp4: el paquete permite analizar la divergencia KL y la exactitud de respuestas reportadas por Xylolabs frente al checkpoint original en bf16.
- Despliegue en entornos sin NVIDIA: al no requerir CUDA, se puede integrar en servidores con aceleradores Blackhole y mantener la interfaz OpenAI para que los clientes existentes no cambien.
- Pruebas de inferencia energetica: los datos de potencia (77,8 W en P150, 141,7 W en P300, 261,0 W en P300x2) y el consumo por token (3,593 a 5,015 J/tok) sirven para estudios de eficiencia.
- Validacion de tuberias de CI que verifican que el servidor arranca correctamente con `tt-model pull`, `serve`, `check` y `stop` antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor si publica metricas de rendimiento del servidor en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL 512, OSL 128 y 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | Energia (J/tok) | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 508,4 | 1.007,0 | 21,13 | 77,8 | 3,593 | d4096: 20,68 tok/s |
| p300 | 2 | 322,0 | 1.590,1 | 31,64 | 141,7 | 4,254 | d4096: 31,15 tok/s |
| p300x2 | 4 | 235,5 | 2.173,8 | 48,73 | 261,0 | 5,015 | d4096: 48,01 tok/s |

El autor remite a Xylolabs/ETA0-27B-Tenstorrent-Tensix para la divergencia KL y la exactitud de respuesta frente al checkpoint original, datos que no se detallan en la informacion disponible.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o P300x2 (4 chips); el perfil p300x2 se midio en QuietBox 2 con 4x p300c, 180 W TDP.
- Memoria de pesos: 18,41 GB en formato bfp4-packed, que deben residir en el espacio de los chips Blackhole.
- No cabe en GPU de consumo convencional: no se publican pesos para CUDA ni para llama.cpp; el despliegue esta restringido al stack Tenstorrent.
- Software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0, SFPI 7.96.0 (aprovisionado por `install.sh` si fuera necesario) y el paquete RPM/SFPI correspondiente.
- Despliegue: tt-model-manager (`tt-model pull`/`serve`/`check`/`stop`), servidor HTTP compatible con OpenAI en el puerto 20000; no se mencionan vLLM en produccion, TGI ni Ollama (la etiqueta vllm aparece en los tags, pero la documentacion no describe ese uso).
- Latencia y throughput: 508 ms de TTFT y 21,13 tok/s de generacion en P150; 322 ms y 31,64 tok/s en P300; 235 ms y 48,73 tok/s en P300x2, siempre con un unico usuario y contexto de 512/128.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, con coste inicial que no se cuantifica.
- Concurrencia: `max_num_seqs = 1` y contexto maximo de 4224 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Cuantizacion | Licencia | Disponible |
|---|---:|---:|---|---|---|---|
| ETA0-27B-tt-model (Xylolabs) | 27B | 4224 tokens | Blackhole P150/P300/P300x2 | bfp4-packed | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| OpenMOSS-Team/ETA0-27B | 27B | No disponible | GPU convencional segun el autor del base | No disponible | Apache-2.0 | Hugging Face |
| Xylolabs/ETA0-27B-Tenstorrent-Tensix | 27B | No disponible | Tenstorrent | bfp4-packed | Apache-2.0 | Hugging Face (checkpoint de pesos referenciado) |

No se dispone en la informacion proporcionada de resultados de calidad para comparar frente a modelos de 27B de otros autores (Llama, Qwen, Gemma, Mistral), por lo que la comparacion se limita al ecosistema inmediato del propio autor. No disponible.

## Limitaciones y advertencias

- El servidor atiende una sola secuencia a la vez (`max_num_seqs = 1`): no es adecuado para produccion con trafico concurrente sin replicar instancias.
- Contexto muy limitado (4224 tokens), inferior a la ventana de 8k-32k habitual en modelos de este tamano; los prompts largos deben truncarse.
- La cuantizacion bfp4 puede degradar la exactitud frente al checkpoint bf16; el autor publica la divergencia KL en otra ficha, pero no se incluye aqui.
- Idiomas soportados no disponibles: no se garantiza un rendimiento correcto en castellano u otras lenguas distintas del ingles.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modo think opcional no garantiza la veracidad.
- Proyecto comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de dicha empresa.
- El despliegue queda ligado a versiones concretas de software (ttnn 0.83.0, commits fijados de tensix-runner y tensix-kernels, TT-KMD >= 2.11); actualizar sin revisar la compatibilidad puede romper la ejecucion.
- El primer arranque es lento por la compilacion de kernels en `.tt-cache`; no se cuantifica el tiempo.
- El bundle es reciente (creado el 20 de diciembre de 2026, actualizado el 29 de diciembre de 2026) y tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- El changelog del 30 de diciembre de 2026 pide volver a descargar el bundle para obtener las correcciones en llamadas a herramientas y streaming.
- Requiere Linux x86_64 y hardware Blackhole; no existe soporte para macOS, Windows ni GPU CUDA.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/Xylolabs/ETA0-27B-tt-model
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/ETA0-27B-Tenstorrent-Tensix
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/eta0-27b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets de marca): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
