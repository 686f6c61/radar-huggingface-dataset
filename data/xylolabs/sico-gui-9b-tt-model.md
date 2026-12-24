# Xylolabs/Sico-GUI-9B-tt-model

## Resumen

Sico-GUI-9B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-9B sobre hardware Tenstorrent Blackhole (`P150` y `P300`), mediante un stack propio de kernels Tensix y un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es una recualificación y empaquetado del modelo base en formato `bfp8-packed`, orientado a aceleradores de datacenter de bajo consumo (180 W TDP) en lugar de GPU convencionales.

El componente relevante es que demuestra inferencia funcional de un modelo de aproximadamente 9 000 millones de parámetros, con genealogía Qwen3, sobre una arquitectura de acelerador distinta de CUDA, con resultados medidos de throughput y latencia publicados (con un chip P150: 28,51 token/s de generación y 235,4 ms de TTFT con ISL 512 y OSL 128; con cuatro chips: 78,00 token/s y 101,7 ms de TTFT). Es relevante ahora por el interés creciente en alternativas de hardware para despliegue de LLM y por la aparición de stacks de inferencia open source para silicio no NVIDIA.

Los pesos se sirven desde el repositorio Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix (12,18 GB en `bfp8-packed`), y el manifiesto y los scripts del bundle se publican bajo Apache-2.0, mientras que los pesos heredan la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (genealogia Qwen3, segun los tags del repositorio); detalles de capas y atencion no disponibles |
| Parametros totales | 9B (indicado en el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 4224 tokens en el servidor incluido (`max_model_len = 4224`); el contexto nativo del modelo base no se detalla |
| Tipos de cuantizacion | `bfp8-packed` (Block Float 8 empaquetado para Tensix); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (no se declaran idiomas en la model card ni en el repositorio) |
| Licencia | MIT para los pesos (heredada de microsoft/Sico-GUI-9B); Apache-2.0 para scripts y manifiesto del bundle |
| Formato de pesos | `bfp8-packed` (12,18 GB, commit `90538ebb9ddf`) servido desde Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix; no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es microsoft/Sico-GUI-9B, y los tags del repositorio lo vinculan a la familia Qwen3. Sobre esa base, Xylolabs aplica un proceso de conversión y empaquetado denominado tensix-bfp-gptq, que transforma los pesos a un formato `bfp8-packed` específico para los núcleos Tensix de Blackhole. La ficha no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; tampoco detalla innovaciones de decodificación especulativa ni atenciones alternativas.

El stack de ejecución esta formado por `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`), sobre `ttnn==0.83.0`, con un servidor HTTP compatible con la API de OpenAI y soporte de tool calling (`tt-model check --tools`). Requiere Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y el gestor `tt-model`, y aprovisiona el compilador SFPI 7.96.0 en el entorno virtual del bundle. Un detalle operativo importante es que los kernels TT-NN se compilan por longitud de prompt en la primera ejecución y se almacenan en `.tt-cache`, por lo que el arranque en frio añade latencia segun la distribución de longitudes de entrada.

## Capacidades

- Generacion de texto autoregresiva en modo `text-generation` con la API ChatGPT-compatible del servidor incluido.
- Tool calling y function calling: el bundle aporta una comprobacion dedicada (`tt-model check --tools`).
- Razonamiento y generacion estructurada derivados de la familia Qwen3, en la medida en que el modelo base los conserve; el repositorio no detalla estas capacidades.
- Contexto operativo de 4224 tokens, suficiente para prompts medianos y tareas de un solo paso, insuficiente para documentos largos.
- Capacidades multilingues: no disponibles en la documentacion del bundle.
- Vision y audio: el modelo base Sico-GUI-9B se plantea como modelo orientado a interfaces graficas, pero el bundle sirve unicamente texto y no enruta entradas de imagen ni audio por el endpoint HTTP.

## Casos de uso

- Evaluacion de hardware alternativo a GPU: medir throughput y latencia reales de un LLM de 9B sobre Blackhole P150/P300 en laboratorio, con las cifras publicadas como referencia (28,51 token/s con un chip, 47,83 con dos y 78,00 con cuatro).
- Despliegue en entornos con limite termico o de consumo: el perfil p150 opera con 67,3 W y el p300 con 126,5 W, lo que permite integrar generacion de texto en armarios y equipos de laboratorio con presupuesto de 180 W TDP por tarjeta.
- Prototipos de agentes de un solo hilo: el servidor soporta tool calling y respuestas multi-paso, adecuado para validar flujos de agente en contextos de hasta 4224 tokens.
- Generacion de codigo y asistencia a desarrolladores en entornos aislados: con pesos en formato propio y HTTP compatible con OpenAI, se puede conectar a clientes existentes sin adaptar el codigo cliente.
- Validacion de pipelines de cuantizacion: sirve como referencia reproducible para comparar la perdida por KL divergence y las metricas de exactitud frente al modelo bf16, que se publican en el repositorio hermano.
- Demostraciones y formacion: el bundle `tt-model pull/serve/check` reduce el tiempo de puesta en marcha en talleres sobre silicio Tenstorrent.
- Inferencia por lotes de baja concurrencia: al tener `max_num_seqs = 1`, encaja en procesos secuenciales como clasificacion de correos, resumenes cortos o reformulacion de prompts, no en servidores multiinquilino.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval ni GSM8K. Los unicos datos de rendimiento son de inferencia en hardware, medidos en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con ISL 512 y OSL 128 y 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 235,4 | 2 175,2 | 28,51 | 67,3 | 2,328 | bfp8-packed (d4096: 27,80 tok/s) |
| p300 | 2 | 145,5 | 3 518,2 | 47,83 | 126,5 | 2,560 | bfp8-packed (d4096: 47,45 tok/s) |
| p300x2 | 4 | 101,7 | 5 033,9 | 78,00 | 238,3 | 2,916 | bfp8-packed (d4096: 76,94 tok/s) |

Las cifras de KL divergence y exactitud frente a respuestas correctas se remiten al repositorio Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix. No hay comparaciones con modelos en GPU en la informacion disponible.

## Requisitos de hardware

- Acelerador obligatorio: Blackhole `P150` (1 chip) o `P300`/`p300c` (2 y 4 chips en QuietBox 2). No se soportan GPU NVIDIA ni Apple Silicon en este bundle.
- Consumo: 67,3 W con un P150, 126,5 W con dos chips y 238,3 W con cuatro, sobre tarjetas de 180 W TDP.
- Memoria: pesos de 12,18 GB en `bfp8-packed`; la documentacion no indica la memoria total del chip ni el margen libre necesario para el KV cache a 4224 tokens.
- Entorno de software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0 y `tt-model-manager`. El stack de servidores alternativos (vLLM sobre CUDA, llama.cpp, Ollama, TGI) no se ha validado con estos pesos; la referencia a vLLM en los tags remite a un servidor compatible con su interfaz, no a un despliegue de vLLM convencional.
- Latencia y throughput: TTFT entre 101,7 y 235,4 ms; generacion entre 28,51 y 78,00 token/s segun numero de chips, con un solo usuario concurrente.
- Primer arranque: compilacion de kernels TT-NN por longitud de prompt, almacenada en `.tt-cache`, lo que penaliza el tiempo hasta la primera respuesta en longitudes de prompt no vistas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-tt-model | 9B | 4224 (servidor) | bfp8-packed / Blackhole Tensix | MIT (pesos), Apache-2.0 (bundle) | 28,51-78,00 tok/s segun chips |
| microsoft/Sico-GUI-9B (base) | 9B | No disponible | Pesos originales, GPU/CPU convencional | MIT | No disponible en la informacion proporcionada |
| Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix | 9B | No disponible | bfp8-packed con metricas de cuantizacion | MIT | Incluye KL divergence y exactitud |
| Otros modelos 9B (familia Qwen3) | 8-9B | No disponible | BF16/INT8/GGUF | Variable segun variante | No comparable con datos de esta ficha |

No se dispone de comparativas con modelos equivalentes ejecutados en GPU en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor monousuario: `max_num_seqs = 1` impide atender peticiones concurrentes y limita el uso a prompts secuenciales.
- Ventana reducida: `max_model_len = 4224` tokens recorta tareas de contexto largo frente a otros modelos de 9B con ventanas superiores.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, pese a que el modelo base se orienta a interfaces graficas.
- Arranque en frio: la compilacion de kernels por longitud de prompt introduce latencia no determinista en el primer uso.
- Hardware restringido: requiere Blackhole y TT-KMD >= 2.11; no hay ruta de despliegue documentada para GPU NVIDIA, AMD o Apple.
- Idiomas: no se documenta soporte multilingue; asumir comportamiento principalmente en ingles hasta validacion propia.
- Riesgo de alucinacion y sesgos: el bundle no publica evaluaciones de seguridad, sesgos ni exactitud de respuestas; la KL divergence que remite al repositorio hermano mide fidelidad a la cuantizacion, no calidad semantica.
- Licencias: los scripts son Apache-2.0 con atribucion (incluye NOTICE con copyright de Jiyong Youn y Xylolabs Inc.) y los pesos heredan MIT del modelo base, lo que permite uso comercial con atribucion.
- Marcas: el proyecto es comunitario y no esta afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento prolongado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Pesos en formato Tensix: https://huggingface.co/Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Assets del autor (logo): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
