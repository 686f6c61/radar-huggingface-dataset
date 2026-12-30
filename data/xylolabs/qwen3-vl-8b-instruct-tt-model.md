# Xylolabs/Qwen3-VL-8B-Instruct-tt-model

## Resumen

Qwen3-VL-8B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-VL-8B-Instruct sobre aceleradores Tenstorrent Blackhole. No es un modelo nuevo: es una distribucion preparada para Tenstorrent, con pesos cuantizados en bfp4-packed (8,32 GB) alojados en Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix, scripts de instalacion y un servidor HTTP compatible con la API de OpenAI.

El modelo base, Qwen3-VL-8B-Instruct, es un transformer multimodal de 8.000 millones de parametros desarrollado por Alibaba Qwen. Este bundle, sin embargo, sirve unicamente el modelo de texto (entrada de texto, salida de texto): no expone la capacidad de vision del modelo original.

Su relevancia radica en que abre la inferencia de un modelo de la familia Qwen3 a hardware no-GPU (Blackhole P150, P300 y TT-QuietBox 2), con metricas publicadas de TTFT, throughput y consumo energetico, y con soporte de tool calling verificado mediante el comando `tt-model check --tools`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-VL-8B-Instruct; detalles de arquitectura interna no disponibles en la informacion proporcionada) |
| Parametros totales | 8.000 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor de servicio |
| Tipos de cuantizacion | bfp4-packed (formato TensorFP/BFP4 de Tenstorrent) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor: Apache-2.0, Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed (8,32 GB), alojados en Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix (revision f985ec5ea9a2); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El bundle no documenta detalles de entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni uso de RLHF o DPO. La informacion disponible se limita a que se ejecuta Qwen/Qwen3-VL-8B-Instruct con cuantizacion bfp4-packed sobre el stack de Tenstorrent: tensix-runner y tensix-kernels (commits fijados en `install.sh`), sobre ttnn==0.83.0, con un servidor HTTP compatible con OpenAI.

Como innovacion tecnica destacable del paquete, la cuantizacion bfp4-packed reduce los pesos a 8,32 GB para caber en un chip Blackhole de 32 GB GDDR6. El servidor compila kernels TT-NN por longitud de prompt en la primera ejecucion (cache `.tt-cache`), funciona en modo usuario unico (`max_num_seqs: 1`) y la decodificacion es plana, sin MTP. El changelog de 2026-12-30 anade que las llamadas a herramientas conservan los tipos de argumento, que los streams mantienen listas y ocultan las cadenas de parada, y que un puerto ocupado se reporta antes de cargar los pesos.

## Capacidades

- Generacion de texto en modo texto a texto (la parte de vision del modelo base no se sirve en este bundle).
- Soporte de tool calling y function calling, verificado con `tt-model check --tools`.
- Compatibilidad con la API de OpenAI mediante el servidor HTTP en el puerto configurable (por ejemplo, 20000).
- Ejecucion sobre hardware Tenstorrent Blackhole (P150, P300, TT-QuietBox 2) mediante `tt-model` (tt-model-manager).
- Servicio en modo usuario unico con contexto por defecto de 4.224 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan modo de razonamiento, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Prototipado en hardware no-GPU: desarrolladores que disponen de un Blackhole P150 o TT-QuietBox 2 pueden levantar un endpoint compatible con OpenAI con dos comandos (`tt-model pull` y `tt-model serve`) y evaluar un modelo de 8B sin adquirir GPUs.
- Automatizacion de agentes con tool calling: el bundle verifica el soporte de herramientas (`tt-model check --tools`) y conserva los tipos de argumento en las llamadas, lo que permite integrarlo como backend de agentes que invocan funciones externas.
- Investigacion en eficiencia energetica: el perfil p150 reporta 83,7 W y 1,261 J/token en generacion con 512 tokens de entrada y 128 de salida, lo que permite medir coste energetico por token en un chip de 180 W TDP (p300c) frente a GPUs.
- Despliegue en entornos con restricciones de suministro de GPU: organizaciones que ya operan infraestructura Tenstorrent pueden ofrecer un endpoint de texto en local con `max_num_seqs: 1` para un unico usuario o tarea.
- Evaluacion de cuantizacion bfp4: comparar la calidad y la latencia de un Qwen3 de 8B cuantizado a bfp4-packed frente a versiones en fp16/bf16 en GPU, usando el mismo prompt y midiendo TTFT y tokens por segundo.
- Escalado multi-chip: el modelo publica perfiles para 1 chip (p150), 2 chips (p300) y 4 chips (p300x2), de modo que se puede estudiar el escalado de TTFT (de 129,0 ms a 67,8 ms) y de generacion (de 64,04 a 106,02 tokens/s) con el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de rendimiento de inferencia medidas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion plana sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 129,0 | 3.970,4 | 64,04 | 83,7 | 1,261 | 1 chip, bfp4-packed (d4096: 56,97) |
| p300 | 512 | 128 | 1 | 92,6 | 5.529,5 | 87,09 | 131,6 | 1,450 | 2 chips, bfp4-packed (d4096: 76,26) |
| p300x2 | 512 | 128 | 1 | 67,8 | 7.547,1 | 106,02 | 223,8 | 1,942 | 4 chips, bfp4-packed (d4096: 94,78) |

ISL: longitud de entrada; OSL: longitud de salida; pp: prefill; tg: generacion de tokens.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole (32 GB GDDR6) como minimo; perfiles publicados para P150 (1 chip), P300 (2 chips) y TT-QuietBox 2 con 4 chips (p300x2).
- Sistema operativo y driver: Linux x86_64, TT-KMD >= 2.11.
- Software: ttnn==0.83.0, tt-model (tt-model-manager), SFPI 7.96.0 (provisionado por `install.sh` en el venv del bundle si es necesario).
- Peso de los pesos: 8,32 GB en bfp4-packed, por lo que caben de sobra en los 32 GB de un chip Blackhole.
- Consumo medido en p300c: 180 W TDP; 83,7 W en el perfil p150, 131,6 W en p300 y 223,8 W en p300x2.
- Despliegue: servidor HTTP compatible con OpenAI servido por `tt-model serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle. La etiqueta `vllm` del repositorio aparece en los tags, pero la model card describe el servidor de tt-model.
- Latencia: TTFT de 67,8 a 129,0 ms segun perfil; generacion de 64,04 a 106,02 tokens/s; coste de 1,261 a 1,942 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Cuantizacion | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-tt-model | 8B | 4.224 tokens por defecto | Blackhole P150/P300/QuietBox 2 | bfp4-packed | Apache-2.0 | TTFT 67,8-129,0 ms; 64-106 tok/s; 1,26-1,94 J/tok |
| Qwen/Qwen3-VL-8B-Instruct | 8B | No disponible | GPU (no especificado) | No disponible | Apache-2.0 (segun el bundle) | No disponible |
| Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B | No disponible | Tenstorrent Tensix | bfp4-packed | Apache-2.0 | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Solo se sirve el modelo de texto: no hay capacidad de vision aunque el modelo base sea VL ("Serves the text model: text in, text out").
- Contexto por defecto de 4.224 tokens y modo de un solo usuario (`max_num_seqs: 1`), lo que limita el uso concurrente y las conversaciones de contexto largo.
- Requiere hardware especifico Tenstorrent Blackhole (32 GB GDDR6) con TT-KMD >= 2.11 y Linux x86_64; no funciona en GPUs convencionales ni en macOS/Windows segun la informacion disponible.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia de arranque y ocupa espacio en disco.
- La cuantizacion bfp4-packed puede degradar la calidad frente al modelo en bf16/fp16; no hay evaluaciones de calidad publicadas en la informacion disponible.
- No se documentan idiomas soportados de forma explicita; debe tomarse como no disponible.
- El proyecto es independiente de Tenstorrent Inc. y no esta afiliado, respaldado ni patrocinado por la empresa; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los scripts y el servidor son Apache-2.0 (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.); los pesos mantienen la licencia upstream apache-2.0.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
