# Xylolabs/Hy-MT3-30B-A3B-tt-model

## Resumen

Hy-MT3-30B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo tencent/Hy-MT3-30B-A3B sobre hardware Tenstorrent Blackhole P150 (un unico chip). No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos preempaquetados en cuantizacion bfp4 (formato `bfp4m-packed`, 24,39 GB) que se sirve mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI.

El modelo base es un MoE de 30B parametros totales con 3B activos por token (segun la nomenclatura A3B), orientado a generacion de texto. La relevancia de esta ficha radica en que documenta una via alternativa de inferencia fuera del ecosistema NVIDIA/AMD: aceleradores Tenstorrent con pila propia (TT-KMD, tt-model-manager, TT-NN).

El proyecto se declara como iniciativa comunitaria independiente, sin afiliacion con Tenstorrent Inc. La licencia del bundle es Apache-2.0 y los pesos heredan la licencia del modelo base (Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer; detalles de capas no disponibles |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor incluido) |
| Tipos de cuantizacion | bfp4 (block floating point 4 bits, formato `bfp4m-packed`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | `bfp4m-packed` (24,39 GB), cargados desde Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix (revision `b78ad8b0b410`) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-30B-A3B emplea una arquitectura de mezcla de expertos con 30B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimensiones de atencion, numero de expertos, tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica de este bundle no reside en el modelo sino en el stack de despliegue: repacking de expertos a formato `bfp4m-packed`, compilacion de kernels TT-NN para el chip Blackhole P150 y servicio a traves de `tensix-runner` con servidor HTTP compatible con OpenAI. El proceso de compilacion inicial tarda 16 minutos en 4 nucleos de un Ryzen 9 9950X; los arranques posteriores tardan 99 segundos.

## Capacidades

- Generacion de texto en modo chat o completado via API HTTP compatible con OpenAI.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, sin evaluacion publicada en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el servidor limita a `max_num_seqs = 1`, lo que restringe el paralelismo.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia local sobre acelerador Tenstorrent: despliegue de un MoE de 30B en un unico chip Blackhole P150 para entornos que no usan GPU NVIDIA/AMD, con servidor HTTP compatible con OpenAI.
- Prototipado de aplicaciones LLM en hardware alternativo: usar el endpoint compatible con OpenAI para conectar clientes existentes (SDKs de OpenAI, LangChain, etc.) sin reescribir integraciones.
- Evaluacion de la pila TT-NN y tensix-runner: el bundle sirve como referencia reproducible para medir rendimiento y precision de kernels en Blackhole.
- Generacion de texto en un solo hilo: tareas de completado o chat de baja concurrencia donde el limite `max_num_seqs = 1` no es un cuello de botella.
- Investigacion academica sobre cuantizacion bfp4: permite comparar precision y rendimiento frente a cuantizaciones estandar (INT4, FP8) en el mismo modelo base.
- Benchmarking de hardware Tenstorrent: los informes de rendimiento y precision publicados en el repositorio de pesos permiten comparar Blackhole P150 con otras plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento y los informes de precision se publican en el repositorio Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix, pero no se incluyen cifras en esta ficha.

Datos operativos conocidos:

| Metrica | Valor |
|---|---|
| Arranque inicial (compilacion + repack) | 16 minutos en 4 nucleos de Ryzen 9 9950X |
| Arranque posterior | 99 segundos |
| Tamano de pesos bfp4 | 24,39 GB |
| Concurrencia maxima | 1 secuencia (`max_num_seqs = 1`) |
| Contexto maximo servido | 4224 tokens |

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150 (requisito obligatorio; no hay soporte para GPU convencional en este bundle).
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11.
- Software: `ttnn==0.83.0`, `tt-model-manager` (`tt-model`), SFPI 7.96.0 (instalado por `install.sh` en el venv del bundle).
- Memoria: los pesos ocupan 24,39 GB en formato `bfp4m-packed`; el requisito exacto de memoria del chip no esta detallado en la informacion disponible.
- GPU consumer: no aplica; el bundle no se ejecuta en RTX 4090 ni similares.
- Opciones de despliegue: `tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop` (servidor HTTP compatible con OpenAI en el puerto indicado, por ejemplo 20000). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en este bundle, aunque la etiqueta `vllm` aparece en los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-tt-model (este bundle) | 30B totales / 3B activos | 4224 tokens | Blackhole P150 | Apache-2.0 | Hugging Face (bundle) |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / 3B activos | no disponible | GPU convencional | Apache-2.0 | Hugging Face |
| Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | Blackhole P150 | Apache-2.0 | Hugging Face (pesos) |

No se dispone de datos de benchmarks ni de otros bundles comparables en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (`max_num_seqs = 1`): no apto para cargas concurrentes sin encolar peticiones.
- Contexto limitado a 4224 tokens, muy por debajo de los 32K-128K habituales en modelos actuales.
- Arranque inicial de 16 minutos por repack de expertos y compilacion de kernels TT-NN; planificar despliegues con arranque en caliente.
- Requiere hardware Tenstorrent Blackhole P150 y Linux x86_64; no hay alternativa en GPU.
- Dependencia de versiones concretas: `ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0 y commits fijados en `install.sh`; actualizaciones de la pila pueden romper la compatibilidad.
- Licencia Apache-2.0 en bundle y pesos, permisiva para uso comercial, pero el proyecto es comunitario y no cuenta con soporte oficial de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; aplicar las precauciones habituales de un modelo de 30B sin informe de seguridad publicado.
- Idiomas soportados no documentados; no asumir cobertura multilingue sin validacion previa.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-tt-model
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta tt-model-manager: https://github.com/tenstorrent/tt-model-manager
