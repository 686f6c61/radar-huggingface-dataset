# Xylolabs/AREX-2-tt-model

## Resumen

AREX-2-tt-model es un bundle de despliegue de Xylolabs que ejecuta el modelo base BAAI/AREX-2 sobre aceleradores Tenstorrent Blackhole (perfil P150 y variantes p300) mediante el stack tensix-runner y tensix-kernels sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo, sino un empaquetado de pesos cuantizados en bfp4 (18,57 GB) junto con scripts de instalación y un manifiesto que permite levantar el modelo con el gestor `tt-model` de Tenstorrent.

El problema que resuelve es el despliegue de un LLM grande sobre hardware no convencional (ASICs Tensix de Tenstorrent en placas Blackhole P150 y QuietBox 2), evitando al desarrollador compilar kernels y gestionar cuantizaciones manualmente. Su relevancia ahora reside en que la cuantización bfp4 específica para la unidad Tensix y los perfiles medidos (hasta 45,73 tokens/s de generación en configuración de 4 chips) muestran una alternativa al despliegue en GPU NVIDIA para inferencia de modelos de decenas de miles de millones de parámetros.

La versión publicado data de diciembre de 2026 (creada el 20 de diciembre, actualizada el 22). El modelo base BAAI/AREX-2 está publicado en Hugging Face y es el que aporta la arquitectura y el conocimiento; el bundle de Xylolabs solo añade el artefacto ejecutable y la integración con `tt-model`, `vllm` y Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base BAAI/AREX-2) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4224 tokens (max_model_len en el servidor HTTP) |
| Tipos de cuantizacion | bfp4-packed (formato bfp4 específico de Tensix) |
| Idiomas soportados | No disponible (el bundle indica text-only, sin lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (carpeta `bfp4-packed/`, 18.57 GB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El bundle no describe la arquitectura del modelo subyacente: hereda la de BAAI/AREX-2 y lo único que documenta es el pipeline de despliegue. La inferencia se ejecuta con `tensix-runner` y `tensix-kernels` (Lenguaje Tenstorrent, commits fijados en `install.sh`), sobre `ttnn==0.83.0` y un servidor HTTP compatible con OpenAI. Los pesos se cargan desde el repositorio Xylolabs/AREX-2-Tenstorrent-Tensix (revisión `409e9c7909b0`) y en la variante `bfp4-packed/` ocupan 18,57 GB.

Respecto al entrenamiento, no hay información en la documentación disponible sobre el número de tokens, composición del dataset ni si el modelo base usó RLHF o DPO. Tampoco se describen innovaciones técnicas propias del bundle más allá de la cuantización bfp4 adaptada a la unidad Tensix y el troceado por chips (1 chip en P150, 2 chips en p300, 4 chips en p300x2). La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce un coste de arranque específico de esta integración.

## Capacidades

- Generación de texto (pipeline `text-generation`).
- Tool calling / function calling: el README invoca `tt-model check --tools`, lo que confirma soporte de herramientas en la verificación del servidor.
- Modo servidor compatible con la API de OpenAI (endpoint HTTP) con un único socket de secuencia (`max_num_seqs = 1`).
- Soporte de longitudes de prompt variables: se compilan kernels TT-NN para cada longitud de prompt y se cachean en `.tt-cache`.
- Capacidades multimodales: no enrutadas por el endpoint HTTP; el bundle declara explícitamente que es text-only en este empaquetado.
- Multiidioma: no declarado.
- Razonamiento avanzado o modo thinking: no documentado en la información disponible.

## Casos de uso

- **Despliegue en hardware Tenstorrent dedicado**: levantar el modelo en una placa Blackhole P150 o QuietBox 2 usando `tt-model pull --with-weights` y `tt-model serve --port 20000`. Adecuado para laboratorios que quieran evaluar rendimiento de modelos grandes sobre ASICs Tensix sin tocar el stack de kernels.
- **Servicio de inferencia de texto autogestionado**: exponer un endpoint OpenAI-compatible para una aplicación interna con un único usuario o baja concurrencia (el servidor soporta `max_num_seqs = 1`). Útil como sustituto local de una API comercial cuando hay que controlar costes y privacidad.
- **Benchmarking y pruebas de rendimiento en ASIC**: usar los perfiles documentados (ISL 512, OSL 128) para medir TTFT, throughput de prefill y decodificación (pp/g) y consumo en vatios en configuraciones de 1, 2 y 4 chips. Permite comparar frente a GPU frente a la misma carga.
- **Evaluación de cuantización bfp4**: comparar la salida del modelo cuantizado en bfp4 con el modelo base BAAI/AREX-2 original (el repositorio hermano Xylolabs/AREX-2-Tenstorrent-Tensix documenta divergencia KL y precisión de answer-check). Útil para validar si la pérdida de calidad es aceptable en tareas generativas.
- **Integración con tool calling en asistentes locales**: el soporte de `--tools` permite probar agentes simples que invocan herramientas en un entorno aislado, siempre que la longitud de contexto no supere 4224 tokens.
- **Prototipado de aplicaciones sobre Tenstorrent**: desarrolladores que quieran probar su pipeline de generación (hasta 4224 tokens de contexto) contra el servidor OpenAI-compatible antes de migrar a producción en infraestructura Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento del bundle sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con perfil ISL 512 / OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 507,9 | 1008,1 | 21,45 | 77,9 | 3,529 | 1 chip bfp4-packed (d4096: 20,99) |
| p300 | 512 | 128 | 1 | 320,0 | 1599,8 | 31,85 | 143,4 | 4,270 | 2 chips bfp4-packed (d4096: 31,36) |
| p300x2 | 512 | 128 | 1 | 286,8 | 1785,2 | 45,73 | 264,6 | 5,020 | 4 chips bfp4-packed (d4096: 45,41) |

No hay cifras de calidad (perplejidad, exactitud, KL) en esta ficha; el autor remite a Xylolabs/AREX-2-Tenstorrent-Tensix para esas medidas.

## Requisitos de hardware

- **Acelerador obligatorio**: Tenstorrent Blackhole. El bundle está pensado para la placa QuietBox 2 con 4x Blackhole `p300c` (180 W TDP). Perfiles soportados: p150 (1 chip), p300 (2 chips) y p300x2 (4 chips).
- **Almacenamiento**: los pesos cuantizados bfp4 ocupan 18,57 GB.
- **Sistema operativo y drivers**: Linux x86_64, TT-KMD >= 2.11. `install.sh` provisiona SFPI 7.96.0 en el entorno virtual si es necesario.
- **Sistema de gestión**: `tt-model` (del repositorio `tenstorrent/tt-model-manager`).
- **GPU NVIDIA**: no aplica; el bundle no se ejecuta sobre GPU CUDA.
- **Despliegue**: el servidor HTTP de `tt-model` expone una API compatible con OpenAI en el puerto configurado (20000 en el quickstart). No se documenta vLLM, llama.cpp ni TGI como backends alternativos para este bundle.
- **Latencia y throughput estimados**: según la tabla de rendimiento, entre 21,45 y 45,73 tok/s de generación y 286,8–507,9 ms de TTFT (ISL 512, OSL 128, 1 usuario) según el número de chips.
- **Concurrencia**: un único slot de secuencia (`max_num_seqs = 1`), por lo que no es un servidor multiusuario.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en el mismo formato de bundle (cuantización bfp4 sobre Tenstorrent). Como referencia, el propio bundle sirve AREX-2 de BAAI; podrían citarse otros despliegues de modelos de categoría similar sobre GPU (llama.cpp, vLLM con cuantización int4/bf16) pero no se aportan cifras que permitan una comparación honesta.

| Modelo | Parametros | Contexto | Licencia | Dispositivo |
|---|---|---|---|---|
| Xylolabs/AREX-2-tt-model (esta ficha) | No disponible | 4224 | Apache-2.0 | Blackhole P150/p300/p300x2 |
| BAAI/AREX-2 (modelo base) | No disponible | No disponible | Apache-2.0 | GPU / de propósito general |
| Alternativas cuantizadas en int4/bf16 sobre GPU | No disponible | No disponible | Variable | GPU NVIDIA |

No se indican modelos comparables adicionales en la información disponible.

## Limitaciones y advertencias

- Servidor HTTP de **una sola petición** (`max_num_seqs = 1`): no apto para producción multiusuario ni para batching concurrente.
- Contexto máximo de **4224 tokens**, inferior a los 4096 tokens de la variante d4096 y por debajo de la ventana que suelen ofrecer modelos de su categoría; hay que diseñar los prompts respetando ese límite.
- **Text-only**: las entradas de imagen y audio no se enrutan a través del endpoint HTTP, aunque el modelo base las soporte.
- **Arranque lento**: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`; el primer token puede tardar más de lo que indica el TTFT medido.
- **Restricciones de hardware**: no funciona sin placa Tenstorrent Blackhole y sin TT-KMD >= 2.11; no hay alternativa CUDA en este bundle.
- **Sesgos y alucinación**: no hay documentación específica en la ficha sobre sesgos o tasa de alucinación; se heredan los del modelo base BAAI/AREX-2, no evaluados aquí.
- **Licencia**: Apache-2.0 para los scripts y el manifiesto (copyright Jiyong Youn, Xylolabs Inc., 2026) y para los pesos del modelo base. Uso comercial permitido siempre que se cumplan las condiciones de la licencia.
- **Marca**: proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc. y el bundle no está afiliado ni patrocinado por ellos.
- **Cuantización bfp4**: es una cuantización agresiva; el autor remite al repositorio hermano para la divergencia KL y la precisión de answer-check. No hay cifras en esta ficha, por lo que conviene medir la calidad antes de desplegar en un caso sensible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-tt-model
- Modelo base BAAI/AREX-2: https://huggingface.co/BAAI/AREX-2
- Pesos y evaluación (divergencia KL, answer-check): https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
