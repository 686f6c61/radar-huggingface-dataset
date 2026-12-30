# Xylolabs/Phi-4-reasoning-tt-model

## Resumen

Phi-4-reasoning-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Phi-4-reasoning sobre aceleradores Tenstorrent Blackhole, concretamente en una placa P150 (un chip Blackhole) o en configuraciones multi-chip como p300 y p300x2. No es un modelo entrenado desde cero: es un port optimizado con pesos cuantizados en formato bfp4 (bloque flotante de 4 bits) empaquetados en un fichero de 11,04 GB, junto con scripts, manifiesto y un servidor HTTP compatible con la API de OpenAI.

El paquete se integra con tt-model-manager y tensix-runner/tensix-kernels sobre ttnn 0.83.0, y esta pensado para desarrolladores que quieren servir un modelo de razonamiento de ultima generacion en hardware no-NVIDIA dentro de un entorno Linux x86_64. Su relevancia actual radica en que demuestra inferencia de un modelo de la familia Phi-4 con cuantizacion de 4 bits en silicio Tensix, con metricas publicadas de latencia, throughput y consumo energetico.

La licencia del paquete es MIT para los scripts y Apache-2.0 para el manifiesto, mientras que los pesos heredan la licencia MIT de microsoft/Phi-4-reasoning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (port del modelo base microsoft/Phi-4-reasoning a Tenstorrent Blackhole/Tensix; detalles internos de la arquitectura del modelo base no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (max_model_len del servidor de inferencia incluido) |
| Tipos de cuantizacion | bfp4 empaquetado (bfp4-packed, bloque flotante de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y scripts de modelo); Apache-2.0 para scripts del bundle y manifiesto |
| Formato de pesos | bfp4-packed (carpeta `bfp4-packed/`, 11,04 GB); no safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/Phi-4-reasoning, un modelo de la familia Phi-4 orientado a razonamiento. La ficha no documenta los detalles de arquitectura ni del proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas). Lo que si documenta es el proceso de port: los pesos originales se convierten a formato bfp4 empaquetado mediante la herramienta tensix-bfp-gptq de Xylolabs y se ejecutan sobre kernels Tensix (tensix-kernels) y el runtime tensix-runner con ttnn 0.83.0.

La innovacion tecnica principal es la cuantizacion bfp4 especifica para el formato de bloque flotante de los cores Tensix, junto con la compilacion de kernels TT-NN por longitud de prompt en un cache `.tt-cache` en el primer arranque. El servidor expuesto es compatible con OpenAI y soporta llamadas a herramientas (tool calls), con una actualizacion del 2026-12-30 que preserva los tipos de argumentos y gestiona listas y cadenas de parada en streaming.

## Capacidades

- Generacion de texto condicionada por chat y prompts, con pipeline text-generation.
- Razonamiento de multiples pasos y modo de pensamiento inherente al modelo base Phi-4-reasoning.
- Soporte de tool calling / function calling a traves del servidor HTTP compatible con OpenAI; la version 2026-12-30 mantiene los tipos de argumento en las llamadas.
- Streaming de respuestas, con gestion correcta de listas y de cadenas de parada.
- Integracion con agentes de codigo: la model card incluye un prompt de arranque rapido para que un agente instale y ejecute el paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de razonamiento en aceleradores Tenstorrent: desplegar Phi-4-reasoning en un Blackhole P150 mediante `tt-model pull` y `tt-model serve` para exponer un endpoint OpenAI-compatible en el puerto 20000, sin depender de GPUs NVIDIA.
- Atencion al cliente con razonamiento multi-turno: el servidor admite hasta 4224 tokens de contexto, suficiente para conversaciones tecnicas con historial y prompts estructurados.
- Automatizacion de agentes en entornos de desarrollo: usar el tool calling del servidor para que un agente de codigo ejecute funciones y mantenga los tipos de argumento entre turnos.
- Evaluacion comparativa de hardware: el bundle incluye perfiles p150, p300 y p300x2 con TTFT, throughput y vatios por token, util para dimensionar despliegues en QuietBox 2.
- Inferencia en entornos con restricciones electricas: el perfil p150 consume 91,2 W y el p300 165,2 W con 1 usuario, lo que permite integrar el modelo en equipos con TDP limitado.
- Prototipado de aplicaciones LLM portables: al exponer API OpenAI-compatible, el cliente se puede cambiar entre este backend y un servidor GPU sin reescribir la capa de aplicacion.
- Investigacion sobre cuantizacion bfp4: el bundle sirve para reproducir metricas de divergencia KL y acierto en respuestas en comparacion con los pesos originales.

## Benchmarks y rendimiento

La model card publica metricas de rendimiento de inferencia por perfil:

| Profile | ISL | OSL | Usuarios | TTFT | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 322,6 | 1.587,1 | 38,85 | 91,2 | 2,194 | 1 chip bfp4-packed (d4096: 35,96) |
| p300 | 512 | 128 | 1 | 149,5 | 3.425,9 | 65,48 | 165,2 | 2,351 | 2 chips bfp4-packed (d4096: 58,80) |
| p300x2 | 512 | 128 | 1 | 122,0 | 4.198,0 | 78,86 | 248,9 | 3,285 | 4 chips bfp4-packed (d4096: 65,37) |

Medidas obtenidas en QuietBox 2 con 4x Blackhole p300c (180 W TDP) y ttnn 0.83.0. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion proporcionada; la model card remite al repositorio Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix para datos de divergencia KL y precision de comprobacion de respuestas.

## Requisitos de hardware

- VRAM: no aplica; el modelo reside en memoria de los chips Blackhole. Los pesos bfp4-packed ocupan 11,04 GB.
- Aceleradores: Blackhole P150 (1 chip) como perfil minimo; p300 (2 chips) y p300x2 (4 chips) como perfiles superiores.
- Equipo de referencia: QuietBox 2 con 4x Blackhole p300c, 180 W TDP.
- SO y software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0; el instalador provisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- No cabe en GPUs de consumo: la ejecucion depende de aceleradores Tenstorrent y no de CUDA.
- Despliegue: tt-model (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`); servidor HTTP compatible con OpenAI.
- Concurrencia y latencia: servidor de una sola peticion simultanea (`max_num_seqs = 1`), con `max_model_len = 4224`. Primer arranque lento por compilacion de kernels TT-NN en `.tt-cache`.
- Throughput publicado: 38,85 tokens/s en p150, 65,48 en p300 y 78,86 en p300x2 con ISL 512 y OSL 128; TTFT de 322,6, 149,5 y 122,0 ms respectivamente.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. No se incluyen datos comparativos con otros modelos de razonamiento de tamano similar ni con otros ports de Phi-4 a hardware alternativo. Los unicos puntos de comparacion disponibles son los propios perfiles de hardware p150, p300 y p300x2, ya recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- Horario de una sola peticion: `max_num_seqs = 1`; no escala a concurrencia sin ampliar chips o reconfigurar el servidor.
- Contexto limitado a 4224 tokens, muy por debajo de la ventana habitual del modelo base; las tareas que requieran contextos mas largos no podran ejecutarse tal cual.
- Primer arranque lento: la compilacion de kernels TT-NN por longitud de prompt alarga la latencia inicial.
- Dependencia de versiones: el bundle fija commits de tensix-runner, tensix-kernels y ttnn 0.83.0; actualizaciones del entorno pueden romper la ejecucion.
- Cuantizacion bfp4: puede degradar la calidad respecto a los pesos originales; el autor remite a metricas externas de divergencia KL y acierto de respuestas que no estan incluidas en esta ficha.
- Idiomas y sesgos: no hay informacion publicada sobre idiomas soportados ni sobre sesgos; debe asumirse el comportamiento del modelo base Phi-4-reasoning.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de razonamiento; no se documentan mitigaciones especificas en el bundle.
- Licencia: los pesos heredan MIT de microsoft/Phi-4-reasoning (permite uso comercial); los scripts del bundle son Apache-2.0. Hay que respetar ambos ficheros de licencia.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requisitos de plataforma: Linux x86_64 y TT-KMD >= 2.11; no funciona en macOS ni Windows nativo segun la documentacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-tt-model
- Pesos: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (activos y herramienta de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
