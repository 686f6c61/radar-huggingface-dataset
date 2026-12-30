# Xylolabs/Qwen3.5-4B-tt-model

## Resumen

Xylolabs/Qwen3.5-4B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs para ejecutar el modelo Qwen/Qwen3.5-4B sobre hardware Tenstorrent Blackhole, en concreto sobre un chip P150 de 32 GB de GDDR6. No es un modelo entrenado desde cero: es un envoltorio de inferencia que combina scripts de instalación, servidor HTTP compatible con la API de OpenAI y pesos cuantizados en formato bfp8 (bfp8-packed), cargados desde el repositorio Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix (7,26 GB).

El problema que resuelve es la puesta en marcha de un LLM de 4.000 millones de parámetros sobre aceleradores Tenstorrent sin tener que compilar ni orquestar manualmente el stack TT-NN (ttnn 0.83.0), tensix-runner y tensix-kernels. El bundle expone comandos de alto nivel (`tt-model pull`, `tt-model serve`, `tt-model check`) mediante tenstorrent/tt-model-manager y sirve únicamente el modelo de texto (texto de entrada, texto de salida).

Es relevante ahora porque permite evaluar alternativas de hardware no NVIDIA en cargas de generación de texto de un solo usuario, con cifras de rendimiento publicadas y reproducibles (TTFT de 212,6 ms y 62,07 tokens/s en P150 con ISL 512 y OSL 128). El proyecto es una iniciativa comunitaria independiente y no está afiliado ni patrocinado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | ~4.000 millones (segun el nombre del modelo base, Qwen3.5-4B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor del bundle |
| Tipos de cuantizacion | bfp8 (bfp8-packed) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos: licencia upstream Apache-2.0) |
| Formato de pesos | bfp8-packed (repositorio Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix, 7,26 GB) |
| Modelo base | Qwen/Qwen3.5-4B |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip, 32 GB GDDR6); perfiles p300 (2 chips) y p300x2 (4 chips) |
| Stack de ejecucion | ttnn 0.83.0, tensix-runner, tensix-kernels, tt-model-manager |
| Concurrencia | Servicio mono-usuario (`max_num_seqs: 1`) |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Lo único verificable es que se apoya en Qwen/Qwen3.5-4B, un modelo de la familia Qwen 3.5 con aproximadamente 4.000 millones de parámetros, y que los pesos se han convertido a bfp8 (block floating point de 8 bits) en formato bfp8-packed, lo que reduce el espacio en memoria hasta los 7,26 GB del repositorio de pesos.

La innovación técnica del bundle no está en el modelo sino en el camino de ejecución: un servidor HTTP compatible con OpenAI sobre ttnn 0.83.0 que compila los kernels TT-NN por longitud de prompt en la primera ejecución y los almacena en `.tt-cache`, de modo que las peticiones posteriores evitan la recompilación. El bundle también incluye un modo de razonamiento opcional: las etiquetas think están desactivadas por defecto y se activan enviando `"chat_template_kwargs": {"enable_thinking": true}` en la petición. La decodificación especulativa (MTP) no está habilitada: las cifras publicadas corresponden a decodificación plana sin MTP.

## Capacidades

- Generación de texto: el bundle sirve exclusivamente el modelo de texto (texto de entrada, texto de salida).
- Razonamiento opcional: modo de pensamiento controlable mediante `enable_thinking`, desactivado por defecto.
- Tool calling / function calling: soportado y comprobable con `tt-model check --tools`; según el changelog del 2026-12-30, las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming: soportado; el changelog indica que los flujos mantienen listas y ocultan las cadenas de parada.
- Servidor compatible con OpenAI: permite usar clientes estándar apuntando al puerto 20000.
- Agentes y razonamiento multi-paso: no hay declaración explícita de soporte de agentes en la documentación; el soporte de tool calling es el fundamento técnico disponible.
- Multilingüismo: no disponible (las etiquetas de idioma no figuran en el repositorio).
- Capacidades de visión o audio: no disponibles; el bundle atiende solo texto.

## Casos de uso

- Asistente conversacional local de un solo usuario: el servidor mono-usuario (`max_num_seqs: 1`) con 4.224 tokens de contexto encaja en un asistente personal desplegado sobre una máquina con un chip Blackhole P150, sin necesidad de GPU NVIDIA.
- Prototipado de agentes con herramientas: las llamadas a funciones conservan los tipos de argumento y se puede validar la cadena completa con `tt-model check --tools` antes de integrar el cliente en una aplicación mayor.
- Evaluación comparativa de hardware alternativo: las métricas publicadas (TTFT, pp, tg, vatios, J/tok) permiten comparar el coste energético de Tenstorrent frente a GPU consumer o de centro de datos en cargas de decodificación a batch 1.
- Generación de código asistida en línea de comandos: el modo de razonamiento opcional y el tool calling permiten usar el modelo como backend de un asistente de terminal con APIs compatibles con OpenAI, siempre que la tarea encaje en los 4.224 tokens de contexto.
- Clasificación y extracción de información sobre documentos cortos: la ventana de 4.224 tokens es suficiente para resúmenes, extracción de campos y reescritura de fragmentos de menos de 3.000 tokens en un flujo por lotes de una sola petición.
- Banco de pruebas de inferencia TT-NN: el bundle compila kernels por longitud de prompt en `.tt-cache`, lo que lo convierte en un entorno controlado para medir latencia de compilación, efecto de la longitud de entrada y comportamiento del streaming.
- Servicio interno de bajo consumo: con 68,9 W medidos en P150 a 62,07 tokens/s, el perfil es adecuado para servicios internos con pocos usuarios concurrentes donde importa el consumo energético más que el throughput agregado.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de rendimiento del bundle, no benchmarks de calidad (no hay MMLU, HumanEval ni GSM8K en la información disponible). Las cifras se midieron sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz) con ISL 512 y OSL 128 a un usuario.

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---|---:|---:|---:|---:|---:|---|
| p150 | 1 | 212,6 | 2.408,8 | 62,07 | 68,9 | 0,933 | bfp8-packed; d4096: 62,98 tok/s |
| p300 | 2 | 110,1 | 4.652,0 | 97,05 | 124,3 | 1,131 | bfp8-packed; d4096: 96,27 tok/s |
| p300x2 | 4 | 145,4 | 3.520,3 | 132,74 | 227,6 | 1,490 | bfp8-packed; d4096: 134,11 tok/s |

Observaciones derivadas de la tabla: escalar de 1 a 2 chips reduce el TTFT casi a la mitad (212,6 → 110,1 ms) y aumenta la generación un 56 %, mientras que pasar a 4 chips incrementa la generación a 132,74 tok/s pero empeora el TTFT (145,4 ms) y el coste energético por token (1,490 J/tok frente a 0,933 J/tok en P150).

## Requisitos de hardware

- VRAM/DRAM: los pesos bfp8-packed ocupan 7,26 GB y se cargan en un chip Blackhole P150 con 32 GB de GDDR6. No se indica el uso adicional de memoria para caché KV ni para el área de trabajo de TT-NN.
- GPU/acelerador recomendado: Tenstorrent Blackhole P150 (1 chip) para el perfil p150; configuraciones de 2 chips (p300) y 4 chips (p300x2) para mayor throughput.
- Compatibilidad con GPU consumer: no aplica; el bundle está ligado a Tenstorrent Blackhole y a TT-NN, no a CUDA. No se documenta ninguna ruta de ejecución en GPU NVIDIA o AMD.
- Software: Linux x86_64, TT-KMD >= 2.11, `tt-model` de tenstorrent/tt-model-manager, ttnn 0.83.0; `install.sh` aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- Despliegue: servidor HTTP compatible con OpenAI en el puerto 20000 mediante `tt-model serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de ejecución de este bundle.
- Latencia y throughput: TTFT de 212,6 ms y 62,07 tokens/s en P150 con ISL 512 y OSL 128 para un usuario; el primer arranque es más lento porque compila kernels TT-NN por longitud de prompt en `.tt-cache`.
- Energía: 68,9 W medidos y 0,933 J/tok en P150; 124,3 W y 1,131 J/tok en p300; 227,6 W y 1,490 J/tok en p300x2 (p300c, TT-QuietBox 2, 180 W TDP).

## Comparativa con modelos similares

No se han publicado datos comparativos frente a otros modelos en la información disponible. La siguiente tabla recoge únicamente los datos verificables de esta ficha y marca como no disponibles los campos que no constan.

| Aspecto | Qwen3.5-4B-tt-model | Qwen/Qwen3.5-4B | Otros bundles Tenstorrent |
|---|---|---|---|
| Parametros | ~4.000 M (modelo base) | ~4.000 M | No disponible |
| Contexto | 4.224 tokens (servidor del bundle) | No disponible | No disponible |
| Cuantizacion | bfp8-packed | Pesos originales del modelo base | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible |
| Hardware | Blackhole P150 / p300 / p300x2 | Segun backend | No disponible |
| Rendimiento | TTFT 212,6 ms, 62,07 tok/s (P150) | No disponible | No disponible |
| Interfaz | Servidor HTTP compatible con OpenAI | Depende del runtime | No disponible |

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos del modelo base ni sobre evaluación de seguridad en la documentación proporcionada.
- Alucinación: no se aportan evaluaciones de veracidad; se trata de un modelo de 4.000 millones de parámetros y no hay datos que respalden su fiabilidad en tareas factuales.
- Contexto limitado: el servidor del bundle usa 4.224 tokens por defecto, lo que restringe conversaciones largas, RAG con muchos fragmentos y análisis de documentos extensos.
- Mono-usuario: `max_num_seqs: 1` implica que no sirve para cargas concurrentes; el throughput agregado no está medido.
- Idiomas: no disponibles; no se puede asumir buen rendimiento en castellano ni en idiomas distintos del inglés sin evaluación propia.
- Razonamiento desactivado por defecto: el modo de pensamiento debe activarse de forma explícita con `enable_thinking`, y no se publican métricas de calidad con el modo activado.
- Arranque en frío: la primera petición compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que incrementa la latencia inicial.
- Dependencia de hardware y software concreto: requiere Linux x86_64, un chip Blackhole, TT-KMD >= 2.11 y ttnn 0.83.0; no hay ruta documentada en GPU convencional.
- Licencia: Apache-2.0 permite uso comercial con atribución; los scripts y el servidor son Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc., y los pesos mantienen la licencia upstream Apache-2.0.
- Madurez: repositorio con 0 descargas y 1 like en el momento de la consulta, creado el 2026-12-20 y actualizado el 2026-12-29; proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Modelo multimodal no incluido: el bundle sirve solo texto de entrada y texto de salida, aunque el modelo base pueda tener otras capacidades.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3.5-4B-tt-model
- Repositorio de pesos bfp8: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- repositorio tensix-bfp-gptq (recursos gráficos citados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
