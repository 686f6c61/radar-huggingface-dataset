# Xylolabs/Qwen3.5-9B-tt-model

## Resumen

Xylolabs/Qwen3.5-9B-tt-model es un paquete de despliegue (bundle) que permite ejecutar el modelo base Qwen/Qwen3.5-9B sobre aceleradores Tenstorrent Blackhole, en concreto sobre una chip P150 de 32 GB de GDDR6. No es un modelo entrenado desde cero: es una integracion de inferencia que combina pesos cuantizados en formato bfp8-packed con el servidor compatible con OpenAI de tensix-runner y los kernels de tensix-kernels sobre ttnn 0.83.0.

El modelo subyacente es un transformer de 9.000 millones de parametros de la familia Qwen3.5, con licencia Apache-2.0. La relevancia de este bundle es que ofrece una alternativa de hardware no NVIDIA para servir el modelo en local, con metricas de rendimiento publicadas por el autor: 41,37 tokens/s de generacion en una sola chip P150, 67,48 tokens/s con dos chips y 102,09 tokens/s con cuatro chips, en todos los casos con batch 1 y sin decodificacion especulativa.

El proyecto es una iniciativa comunitaria independiente de Xylolabs Inc. y no esta afiliada ni respaldada por Tenstorrent Inc. En el momento de redactar esta ficha el repositorio cuenta con 0 descargas y 0 likes, y el modelo base Qwen/Qwen3.5-9B no tiene ficha publica detallada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles finos de la arquitectura no disponibles |
| Parametros totales | 9B (segun nombre del modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en el bundle (`max_num_seqs: 1`) |
| Tipos de cuantizacion | bfp8-packed (Blackfloat-8 empaquetado, formato propio de Tenstorrent); no se documentan otras cuantizaciones en el bundle |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 (scripts y servidor: Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos: Apache-2.0 upstream) |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 12,83 GB, cargado desde Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix, commit `b9e46e40916e`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer de 9B de parametros de la familia Qwen3.5. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el entrenamiento del modelo base.

La innovacion tecnica de este repositorio es el proceso de despliegue sobre hardware Tenstorrent, no el entrenamiento. Los pesos se almacenan en bfp8-packed, un formato de cuantizacion de 8 bits empaquetado propio de Tenstorrent, y se ejecutan mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. El bundle fija las versiones de los commits de los kernels en `install.sh` y provisiona SFPI 7.96.0 en el entorno virtual si es necesario. El arranque inicial compila kernels TT-NN por longitud de prompt en `.tt-cache`, por lo que el primer uso de cada longitud de entrada introduce latencia de compilacion.

## Capacidades

- Generacion de texto en formato servidor HTTP compatible con OpenAI (`/v1/chat/completions` y equivalentes via tensix-runner).
- Soporte de tool calling y function calling, verificado por el comando `tt-model check --tools` documentado en el quickstart.
- Inferencia en modo texto unico: los inputs de imagen y audio no se enrutan a traves del endpoint HTTP en este bundle.
- Ejecucion sobre Tenstorrent Blackhole en configuraciones de 1, 2 y 4 chips (P150, p300, p300x2), con escalado vertical del throughput.
- Razonamiento multi-turno limitado por el contexto de 4.224 tokens y por el servicio de un solo usuario (`max_num_seqs: 1`).
- Modo thinking (etiquetas think propias de Qwen3) no confirmado en la informacion disponible para este bundle.
- Capacidades multilingues: no disponibles en la documentacion del repositorio.

## Casos de uso

- Despliegue local en hardware Tenstorrent: equipos con Blackhole P150 o TT-QuietBox 2 pueden servir Qwen3.5-9B sin GPU NVIDIA usando `tt-model pull` y `tt-model serve`; el bundle abstrae la compilacion de kernels y la gestion de pesos en bfp8-packed.
- Prototipado de agentes con tool calling: el servidor expone API compatible con OpenAI y soporta function calling, de modo que frameworks habituales (LangChain, LlamaIndex, OpenAI SDK) pueden apuntar a `http://localhost:20000/v1` sin cambios.
- Evaluacion comparativa de eficiencia energetica: la model card publica telemetria a 4 Hz con consumo de 74,7 W en p150, 137,2 W en p300 y 249,5 W en p300x2, lo que permite calcular tokens por vatio (aproximadamente 0,55 tokens/J en p150 y 0,49 en p300) en estudios de coste energetico de inferencia.
- Servicio interactivo de un solo usuario para generacion de codigo o asistencia de escritura: con 41,37 tokens/s en una P150 y TTFT de 188,8 ms para ISL 512, es viable para uso personal en editor con respuestas de hasta 128 tokens.
- Inferencia en infraestructura de borde (edge): el TDP de 180 W del TT-QuietBox 2 y el requisito de Linux x86_64 con TT-KMD >= 2.11 encajan en entornos de laboratorio o aplicaciones de oficina donde no hay alimentacion para GPUs de datacenter.
- Escalado a mayor throughput con p300x2: en aplicaciones de batch offline (generacion masiva de resumenes, clasificacion) los 102,09 tokens/s de generacion con cuatro chips reducen el tiempo total de proceso frente a la configuracion de un chip.
- Pruebas de integracion de modelos Qwen en pipelines internos: el bundle se puede usar como referencia para validar prompts, herramientas y flujos de agentes antes de moverlos a un backend de produccion con vLLM sobre GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible sobre capacidades del modelo base (MMLU, HumanEval, GSM8K, etc.). Si se proporcionan metricas de rendimiento del bundle en hardware Tenstorrent:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Consumo (W) | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip bfp8-packed) | 512 | 128 | 1 | 188,8 | 2.711,9 | 41,37 | 74,7 | 1,625 |
| p300 (2 chips bfp8-packed) | 512 | 128 | 1 | 136,4 | 3.752,7 | 67,48 | 137,2 | 1,910 |
| p300x2 (4 chips bfp8-packed) | 512 | 128 | 1 | 100,0 | 5.119,8 | 102,09 | 249,5 | 2,289 |

Mediciones realizadas en Blackhole p300c (TT-QuietBox 2, 180 W TDP), batch 1, decodificacion sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz. El campo `d4096` de la model card muestra 41,63, 66,46 y 100,25 respectivamente para la variante de contexto 4096.

## Requisitos de hardware

- Acelerador: una chip Tenstorrent Blackhole (32 GB GDDR6), modelo P150 en configuracion minima; configuraciones p300 (2 chips) y p300x2 (4 chips) para mayor throughput.
- Memoria del peso: 12,83 GB en bfp8-packed, lo que obliga a un acelerador con al menos ~16 GB libres.
- Consumo: 74,7 W medidos en p150, 137,2 W en p300 y 249,5 W en p300x2; TDP nominal del TT-QuietBox 2 de 180 W.
- Host: Linux x86_64 obligatorio, TT-KMD >= 2.11; no se documenta soporte Windows ni macOS.
- No cabe en consumer GPU NVIDIA: el backend es especifico de Tenstorrent (tensix-runner, tensix-kernels, ttnn 0.83.0). Para usarlo en RTX 4090 o A100 habria que recurrir al modelo base Qwen/Qwen3.5-9B con otro runtime (vLLM estandar, llama.cpp, etc.), no incluido en este bundle.
- Opciones de despliegue: `tt-model pull` y `tt-model serve` (tt-model-manager), servidor compatible con OpenAI en el puerto 20000; tambien menciona vLLM en las etiquetas del repositorio, pero el quickstart documenta exclusivamente el servidor tensix-runner.
- Compilacion inicial: los kernels TT-NN se compilan por longitud de prompt en `.tt-cache`, lo que anade latencia en el primer uso de cada ISL.
- Latencia/throughput: TTFT 188,8 ms y 41,37 tokens/s en p150 para ISL 512 y OSL 128; 100,0 ms y 102,09 tokens/s en p300x2.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen/Qwen3.5-9B en la informacion proporcionada, por lo que una comparativa funcional esta condicionada a esa falta de datos. A continuacion se compara lo que si esta documentado del bundle y su formato de licencia y despliegue:

| Caracteristica | Xylolabs/Qwen3.5-9B-tt-model | Qwen/Qwen3.5-9B (base) | Alternativa cuantizada generica (GGUF/AWQ) |
|---|---|---|---|
| Parametros | 9B | 9B | 9B |
| Contexto | 4.224 tokens (por defecto en el bundle) | no disponible | no disponible |
| Hardware | Blackhole P150/P300 (Tenstorrent) | Multiples via vLLM/Transformers | Consumer GPU y CPU |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 (heredada) |
| Formato de pesos | bfp8-packed | no disponible en la ficha | GGUF, AWQ, GPTQ |
| Benchmarks publicados | No disponibles (modelo base) | No disponibles | No disponibles |
| Descargas | 0 | no disponible | no disponible |

La comparativa con otros modelos de la misma categoria (9B, licencia abierta) no se puede completar con datos numericos porque no se han proporcionado resultados de benchmarks ni fichas alternativas.

## Limitaciones y advertencias

- El bundle solo sirve texto: los inputs de imagen y audio no se enrutan a traves del endpoint HTTP, aunque el modelo base pueda tener capacidades multimodales segun la familia Qwen3.5.
- Servicio de un solo usuario (`max_num_seqs: 1`) con contexto por defecto de 4.224 tokens; no es adecuado para cargas concurrentes elevadas.
- Requiere Linux x86_64, una chip Blackhole fisica y TT-KMD >= 2.11; no hay soporte documentado para otros sistemas operativos ni para virtualizacion sin passthrough.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que provoca latencias irregulares en las primeras peticiones de cada ISL.
- Los pesos se distribuyen en un formato propietario bfp8-packed ligado al ecosistema Tenstorrent; portar el bundle a GPU NVIDIA no es posible sin re-cuantizar el modelo base por separado.
- El proyecto es una iniciativa comunitaria de Xylolabs Inc. no afiliada a Tenstorrent Inc.; la continuidad de los repositorios de kernels y servidor depende de Xylolabs.
- Repositorio sin descargas ni likes en el momento de la ficha (0 y 0), lo que indica poca validacion externa de la integracion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni idiomas soportados del modelo base en la informacion disponible; estos deben evaluarse directamente contra Qwen/Qwen3.5-9B antes de un uso en produccion.
- La licencia Apache-2.0 permite uso comercial, pero los scripts del bundle son Copyright (c) 2026 Jiyong Youn (hletrd) y Xylolabs Inc.; conviene conservar las atribuciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets citados): https://github.com/XylolabsInc/tensix-bfp-gptq
