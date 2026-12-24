# Xylolabs/Qwen2.5-3B-Instruct-tt-model

## Resumen

Xylolabs/Qwen2.5-3B-Instruct-tt-model es un paquete de despliegue que permite ejecutar Qwen/Qwen2.5-3B-Instruct sobre hardware Tenstorrent Blackhole, en concreto sobre una placa P150 de un solo chip o sobre configuraciones multimodulo p300 y p300x2. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y complementa los pesos ya convertidos publicados en Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix.

El problema que resuelve es la puesta en marcha reproducible de un LLM de 3.000 millones de parametros en aceleradores Tensix: el bundle incluye scripts de manifiesto, un `install.sh` con commits fijados de `tensix-runner` y `tensix-kernels`, y un servidor HTTP compatible con OpenAI sobre `ttnn==0.83.0`, gestionado con la herramienta `tt-model` de Tenstorrent. Los pesos se cargan en formato `bfp8-packed` con un tamano aproximado de 4,20 GB.

Es relevante ahora porque las placas Blackhole y los QuietBox 2 empiezan a estar disponibles para desarrolladores, y este tipo de bundles reduce la friccion que supone mover un modelo de vLLM en GPU a un stack alternativo. A cambio, el despliegue esta muy acotado: un unico request concurrente, una longitud maxima de modelo de 4224 tokens y compilacion de kernels TT-NN en el primer arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2 de Qwen2.5), paquete de despliegue sobre TT-NN |
| Parametros totales | 3B (modelo base Qwen/Qwen2.5-3B-Instruct; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4224 tokens en el servidor entregado (`max_model_len = 4224`); el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | `bfp8-packed` (formato Tenstorrent, pesos de 4,20 GB) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | Apache-2.0 (scripts y manifiesto Apache-2.0; pesos siguen la licencia de Qwen2.5-3B-Instruct, Apache-2.0) |
| Formato de pesos | Paquete `bfp8-packed/` alojado en un repositorio separado; no safetensors ni GGUF |
| Hardware objetivo | Blackhole P150 (1 chip), p300 (2 chips), p300x2 (4 chips) |
| Servidor de inferencia | HTTP compatible con OpenAI (`tt-model serve`, puerto sugerido 20000) |
| Modelo base | Qwen/Qwen2.5-3B-Instruct (commit de pesos `3e7959ad5be0`) |

## Arquitectura y entrenamiento

La red neuronal es la de Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2.5 entrenado por Alibaba; el repositorio no publica detalles de entrenamiento propios porque no hace fine-tuning sobre el modelo base (el campo `base_model:finetune:` del tag aparece, pero la model card describe explicitamente un paquete de ejecucion, no un ajuste de pesos). El trabajo de Xylolabs se concentra en la capa de ejecucion: kernels Tensix compilados con TT-NN 0.83.0, pesos almacenados en `bfp8-packed` compatible con la unidad de bloque de Tenstorrent y un runtime `tensix-runner` con commits fijados para reproducibilidad.

Los datos cuantitativos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) no se detallan en la informacion disponible de este repositorio. Si aparece informacion sobre divergencia KL y exactitud de respuesta, se remite al repositorio de pesos Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix. No hay innovaciones del tipo decodificacion especulativa ni atencion lineal en el bundle; la peculiaridad tecnica es la compilacion en caliente de kernels TT-NN por longitud de prompt en `.tt-cache`, que afecta al arranque.

## Capacidades

- Generacion de texto autoregresiva mediante un endpoint HTTP compatible con OpenAI.
- Soporte de tool calling en el servidor, verificable con `tt-model check --tools`.
- Conversacion multi-turno heredada de la version Instruct del modelo base.
- Capacidades de razonamiento, matematicas y generacion de codigo propias de Qwen2.5-3B-Instruct, sujetas al limite de 4224 tokens.
- Soporte multilingue del modelo base (el bundle no especifica la lista de idiomas).
- No se documentan modos de vision, audio, thinking mode ni decodificacion especulativa en este paquete.

## Casos de uso

- Prototipado de LLM sobre hardware Tenstorrent: el bundle permite poner en marcha un modelo instructivo de 3B con una secuencia de cuatro comandos (`tt-model pull`, `serve`, `check`, `stop`), util para equipos que evaluan Blackhole antes de comprometer presupuesto de GPU.
- Asistentes de texto de un solo usuario en entornos de laboratorio: con `max_num_seqs = 1` y 4224 tokens de ventana, encaja en demos interactivas o en notebooks con un unico operador.
- Evaluacion de tool calling en silicio no NVIDIA: `tt-model check --tools` permite validar el parser de llamadas a funciones sobre un endpoint compatible con OpenAI sin migrar aplicaciones.
- Integracion en pipelines internos que ya hablan la API de OpenAI: al exponer HTTP compatible, un cliente existente puede redirigirse al puerto 20000 cambiando solo la URL base.
- Investigacion sobre eficiencia energetica por token: los datos publicados (0,822 J/token en p150, 1,097 J/token en p300, 1,752 J/token en p300x2) sirven para comparar el coste energetico frente a GPU en tareas de generacion de 512+128 tokens.
- Referencia de cuantizacion bfp8: el repositorio documenta el flujo completo de pesos `bfp8-packed/`, util como plantilla para portar otros modelos Qwen2.5 al stack TT-NN.
- Despliegue en servidores x86_64 Linux con TT-KMD >= 2.11: como el servidor es local y de baja concurrencia, encaja en estaciones de trabajo con un QuietBox 2 en la misma maquina.
- Verificacion de regresiones entre configuraciones de chips: comparar p150, p300 y p300x2 con el mismo prompt y modelo aislados de la cola de inferencia.

## Benchmarks y rendimiento

El repositorio publica rendimiento medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP) con `ttnn==0.83.0`, con ISL 512 y OSL 128 de un solo usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 81,7 | 6267,9 | 76,33 | 63,7 | 0,822 | 1 chip bfp8-packed (d4096: 67,93) |
| p300 | 512 | 128 | 1 | 67,5 | 7584,1 | 93,60 | 107,0 | 1,097 | 2 chips bfp8-packed (d4096: 78,29) |
| p300x2 | 512 | 128 | 1 | 50,9 | 10065,0 | 108,04 | 195,1 | 1,752 | 4 chips bfp8-packed (d4096: 92,82) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Se menciona que la divergencia KL y la exactitud de respuesta se publican en Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix, pero no se aportan cifras aqui.

## Requisitos de hardware

- Hardware propietario obligatorio: Blackhole P150 (1 chip), p300 (2 chips) o p300x2 (4 chips); no hay ejecucion sobre GPU NVIDIA ni CPU en la documentacion.
- Memoria: los pesos bfp8-packed ocupan 4,20 GB en el propietario del chip; el p150 de 1 chip arranca con esa huella (d4096 en 67,93 tokens/s sugiere margen para secuencias largas en un solo chip).
- Sistema: Linux x86_64, TT-KMD >= 2.11 y `tt-model-manager` instalado.
- Entorno: SFPI 7.96.0 se instala en el venv del bundle si no esta presente; `ttnn==0.83.0`.
- Despliegue: `tt-model pull ... --with-weights` y `tt-model serve ... --port 20000`; el servidor expone API compatible con OpenAI.
- Latencia y throughput: TTFT de 81,7 ms en p150, 67,5 ms en p300 y 50,9 ms en p300x2 para ISL 512; generacion de 76,33 a 108,04 tokens/s segun configuracion.
- Primer arranque lento por compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Consumo: 63,7 W en p150, 107,0 W en p300 y 195,1 W en p300x2 con la carga de referencia.

## Comparativa con modelos similares

El modelo base es Qwen2.5-3B-Instruct; se compara aqui con alternativas habituales de ~3B y con el mismo modelo en stack GPU. Los datos de rendimiento de las alternativas en hardware Tenstorrent no estan disponibles, por lo que la comparativa se limita a atributos del modelo y a disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Hardware de ejecucion | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-tt-model | 3B | 4224 tokens en este servidor (32.768 en el base) | Apache-2.0 | Blackhole P150/p300/p300x2 via TT-NN | Bundle `tt-model`, repositorio Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens (generacion recomendada hasta 8.192) | Apache-2.0 | GPU NVIDIA, CPU, vLLM, llama.cpp, Ollama | Hugging Face, ampliamente desplegado |
| Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | GPU, CPU | Hugging Face, requiere aceptar licencia |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Gemma Terms of Use | GPU, CPU | Hugging Face, requiere aceptar terminos |

Notese que este bundle no sustituye al modelo base en prestaciones de contexto: reduce la ventana util a 4224 tokens y la concurrencia a 1, a cambio de ejecutar en silicio Tensix con un consumo medido de 63,7 W en p150.

## Limitaciones y advertencias

- Servidor de un solo request (`max_num_seqs = 1`): no sirve para cargas concurrentes ni para servir a multiples usuarios en produccion.
- Ventana efectiva limitada a 4224 tokens (`max_model_len = 4224`), muy inferior a los 32.768 tokens del Qwen2.5-3B-Instruct original; prompts largos fallaran o se truncaran.
- Primer arranque con compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`: expectativa de arranque lento y posible recompilacion si cambian las longitudes.
- Dependencia de versiones concretas: `ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0 y commits fijados de `tensix-runner` y `tensix-kernels`; actualizar alguna de estas piezas puede romper la reproducibilidad.
- Solo Linux x86_64; no hay soporte ARM ni macOS documentado.
- Riesgo de alucinacion y sesgos heredados del modelo base: es un modelo instructivo de 3B, con los sesgos del conjunto de entrenamiento de Qwen2.5; no se aportan evaluaciones de sesgo en este repositorio.
- Los pesos estan en `bfp8`, una cuantizacion de 8 bits en bloques: puede haber degradacion respecto al original en bf16. La divergencia KL se remite al repositorio de pesos, sin cifras aqui.
- Licencia: scripts y manifiesto Apache-2.0; los pesos heredan Apache-2.0 de Qwen2.5-3B-Instruct, sin restricciones adicionales conocidas para uso comercial.
- Proyecto comunitario independiente: la propia model card indica que no esta afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 0 likes en la informacion disponible: sin validacion de la comunidad.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-tt-model
- Pesos en formato Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Runner de kernels: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion bfp/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
