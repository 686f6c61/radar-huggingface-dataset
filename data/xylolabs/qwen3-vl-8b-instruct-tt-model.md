# Xylolabs/Qwen3-VL-8B-Instruct-tt-model

## Resumen

Qwen3-VL-8B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo multimodal Qwen/Qwen3-VL-8B-Instruct sobre hardware Tenstorrent Blackhole, en concreto sobre una unica chip Blackhole P150 de 32 GB de GDDR6. No se trata de un modelo entrenado desde cero, sino de una distribucion optimizada (bundle) que combina pesos cuantizados en formato bfp4-packed de 8,32 GB con el runtime tensix-runner, los kernels tensix-kernels y una pila ttnn 0.83.0 que expone un servidor HTTP compatible con la API de OpenAI.

El modelo base, Qwen3-VL-8B-Instruct, es un transformer multimodal de 8 B de parametros desarrollado por Alibaba Qwen, orientado a generacion de texto e instrucciones. La contribucion de este bundle es hacer viable la inferencia de ese modelo en aceleradores Tenstorrent: en el perfil p150 (una chip) alcanza un TTFT de 129,0 ms y 64,04 tokens/s en generacion con ISL 512 y OSL 128, y en configuraciones multiproceso p300 y p300x2 sube hasta 106,02 tokens/s.

Es relevante ahora porque Tenstorrent Blackhole es una alternativa de silicio no NVIDIA para inferencia de LLM, y este tipo de paquetes precompilados de cuantizacion en bloque de 4 bits (bfp4) con un servidor OpenAI-compatible reduce la friccion para que desarrolladores e investigadores puedan evaluar modelos open weight de 8 B fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-VL-8B-Instruct); empaquetado para Tenstorrent Blackhole con ttnn 0.83.0 y tensix-runner |
| Parametros totales | 8 B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (`max_num_seqs: 1`) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits); pesos en `bfp4-packed/` de 8,32 GB |
| Idiomas soportados | No disponible (la model card del bundle no los enumera) |
| Licencia | Apache-2.0 (scripts del bundle y servidor: Copyright 2026 Jiyong Youn / Xylolabs Inc.; pesos con licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed (pesos de Tenstorrent, repo `Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix`, revision `f985ec5ea9a2`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-8B-Instruct, un transformer multimodal de 8 B de parametros de la familia Qwen3 de Alibaba Qwen. La informacion disponible del bundle no documenta la arquitectura interna del transformer ni el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO y si hubo fase de reasoning/thinking).

Lo que si documenta la model card es la adaptacion al hardware objetivo: los pesos se cuantizan a bfp4-packed (block floating point de 4 bits, 8,32 GB en disco) y se ejecutan sobre una chip Tenstorrent Blackhole P150 mediante los repositorios tensix-runner y tensix-kernels, con commits fijados en `install.sh`, sobre ttnn 0.83.0. El bundle compila kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque. La cifra "d4096" que aparece en la tabla de rendimiento corresponde a `d4096` en el perfil de decodificacion y se reporta junto a los tokens/s.

## Capacidades

- Generacion de texto e instrucciones en ingles y otros idiomas (la model card no lista idiomas concretos; el modelo base Qwen3-VL es multilingue).
- Razonamiento y cuestiones de conocimiento general segun el modelo base Qwen3-VL-8B-Instruct.
- Soporte de tool calling / function calling: el quickstart incluye `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI mediante `tt-model serve` en el puerto indicado (por defecto 20000).
- En este bundle, inferencia solo de texto: la model card indica que las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Single-user serving (`max_num_seqs: 1`) con 4.224 tokens de contexto por defecto.

## Casos de uso

- Evaluacion de inferencia en silicio Tenstorrent: desarrolladores que quieran medir throughput y TTFT de un LLM de 8 B sobre Blackhole P150 sin portar el modelo desde cero, usando `tt-model serve` y el benchmark de la model card.
- Servicio local de asistente de texto para un unico usuario: con `max_num_seqs: 1` y 4.224 tokens de contexto, el bundle encaja en un cuadro de desarrollo que requiera respuestas de un chatbot de instrucciones en local.
- Agentes con tool calling en prototipos: el soporte de `--tools` permite probar cadenas de llamadas a funciones desde un endpoint OpenAI-compatible.
- Pipelines de CI para software no CUDA: sustituir un endpoint CUDA por un servidor ttnn en pruebas de integracion de aplicaciones que consuman la API de OpenAI.
- Investigacion de cuantizacion bfp4: comparar calidad y velocidad de pesos bfp4-packed frente a pesos de mayor precision del mismo modelo base.
- Entornos con requisitos de independencia del vendor: despliegue en un Linux x86_64 con Blackhole y TT-KMD >= 2.11 para proyectos que necesiten hardware alternativo a NVIDIA/AMD.

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento del bundle (no benchmarks de calidad tipo MMLU/HumanEval/GSM8K). Se midieron en Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificacion sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 129,0 | 3.970,4 | 64,04 | 83,7 | 1,261 | 1 chip bfp4-packed (d4096: 56,97) |
| p300 | 512 | 128 | 1 | 92,6 | 5.529,5 | 87,09 | 131,6 | 1,450 | 2 chips bfp4-packed (d4096: 76,26) |
| p300x2 | 512 | 128 | 1 | 67,8 | 7.547,1 | 106,02 | 223,8 | 1,942 | 4 chips bfp4-packed (d4096: 94,78) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador: una chip Tenstorrent Blackhole P150 con 32 GB de GDDR6 como minimo; configuraciones p300 (2 chips) y p300x2 (4 chips) para mayor throughput.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y `tt-model-manager` instalado.
- Pesos: 8,32 GB en bfp4-packed; no cabe en GPU de consumo porque no usa CUDA, sino el backend TT-NN.
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`; el servidor es compatible con la API de OpenAI.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache` y provisiona SFPI 7.96.0 en el venv del bundle si hace falta.
- Latencia y throughput: TTFT de 67,8 a 129,0 ms y generacion de 64,04 a 106,02 tok/s segun perfil; consumo de 83,7 a 223,8 W y de 1,261 a 1,942 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en este hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-tt-model (este) | 8 B | 4.224 tokens por defecto | Hasta 106,02 tok/s en p300x2; 64,04 tok/s en p150 | Apache-2.0 | HF (Xylolabs) |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8 B | No disponible en la informacion | No disponible en Blackhole sin este bundle | Apache-2.0 | HF (Qwen) |
| Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8 B | No disponible | Suministra los pesos bfp4-packed del bundle | Apache-2.0 (upstream) | HF (Xylolabs) |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos empaquetados para Tenstorrent o con variantes de 8 B de otros fabricantes.

## Limitaciones y advertencias

- El bundle solo sirve texto por HTTP; imagenes y audio no se enrutan por el endpoint, aunque el modelo base sea multimodal.
- Single-user (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens: no apto para cargas concurrentes ni para conversaciones que superen esa ventana.
- Primer arranque lento por compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Requiere hardware concreto: Linux x86_64, Blackhole P150 (32 GB) y TT-KMD >= 2.11; no funciona en GPU convencionales ni en Apple Silicon.
- El modelo base no documenta en esta informacion su composicion de datos, idiomas ni sesgos; el bundle puede heredar sesgos y alucinaciones tipicas de un LLM de 8 B.
- Riesgo de alucinacion inherente al modelo generativo y a la cuantizacion bfp4, que reduce precision respecto a los pesos originales.
- La licencia Apache-2.0 aplica a los scripts del bundle; los pesos conservan la licencia upstream apache-2.0. Es un proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Estado temprano: 0 descargas y 0 likes en el momento de la consulta, creado el 20 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Codigo fuente: XylolabsInc/tensix-kernels y XylolabsInc/tensix-runner (repositorios publicos en GitHub)
- Demo publica: no disponible
