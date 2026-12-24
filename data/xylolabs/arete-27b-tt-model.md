# Xylolabs/Arete-27B-tt-model

## Resumen

Arete-27B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje NousResearch/Arete-27B (27.000 millones de parametros) sobre aceleradores Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de una adaptacion cuantizada en formato bfp4 ("bfp4-packed") que se sirve mediante un servidor HTTP compatible con OpenAI, construido sobre `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`.

El paquete resuelve un problema concreto de infraestructura: hasta ahora la mayoria de los modelos open source de gran tamano solo se despliegan de forma practica en GPU de NVIDIA o AMD. Este bundle ofrece una via para correr un modelo de 27B en hardware Blackhole (una unica chip P150, o configuraciones multichip p300 y p300x2) con los pesos empaquetados en 18,57 GB.

Es relevante porque demuestra la madurez incipiente del stack de software de Tenstorrent (TT-KMD >= 2.11, tt-model-manager) y porque publica cifras de rendimiento medibles: en una P150 se alcanzan 21,09 tokens/s de generacion con un TTFT de 502,5 ms para ISL 512 / OSL 128, y en p300x2 (4 chips) se llega a 49,41 tokens/s. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, segun el modelo base NousResearch/Arete-27B (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 27.000 millones (indicado por el nombre del modelo base) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | 4.224 tokens en el servidor desplegado (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4-packed (BFP4, formato de bajo numero de bits para Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos empaquetados `bfp4-packed/`, 18,57 GB, cargados desde Xylolabs/Arete-27B-Tenstorrent-Tensix (commit `962cabafe99d`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es NousResearch/Arete-27B, un transformer de 27B de parametros. La contribucion de Xylolabs es de despliegue y cuantizacion: los pesos se transforman a bfp4 (bloques de bajo rango dinamico y 4 bits, un formato nativo de la arquitectura Tensix de Tenstorrent) mediante la herramienta `tensix-bfp-gptq`, y se sirven a traves de kernels compilados con `tensix-kernels` sobre `ttnn==0.83.0`.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base utilizo RLHF, DPO o tecnicas similares. La cuantizacion bfp4 introduce el compromiso habitual de compresion: el paquete ocupa 18,57 GB frente al mayor tamano que ocuparia el modelo en precisiones superiores, a cambio de potencial perdida de calidad. El autor remite a la ficha de Xylolabs/Arete-27B-Tenstorrent-Tensix para consultar la divergencia KL y la tasa de acierto en respuestas, pero esas cifras no se incluyen aqui.

## Capacidades

- Generacion de texto autoregresiva en ingles u otros idiomas (idiomas no confirmados en la informacion proporcionada).
- Soporte de uso de herramientas: el quickstart incluye `tt-model check --tools`, lo que indica compatibilidad con tool calling en el servidor.
- Servidor HTTP compatible con la API de OpenAI, lo que facilita integraciones existentes.
- Ejecucion sobre hardware Tenstorrent Blackhole (P150, p300, p300x2, QuietBox 2).
- Capacidades numericas cuantizadas en bfp4, optimizadas para throughput en Tensix.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Prototipado en hardware Tenstorrent: equipos que ya disponen de una Blackhole P150 o un QuietBox 2 pueden levantar un endpoint compatible con OpenAI mediante `tt-model serve` y validar prompts reales sin depender de GPU NVIDIA.
- Servicio de generacion de texto de baja concurrencia: al estar limitado a `max_num_seqs = 1`, resulta adecuado para demostraciones, estaciones de trabajo individuales o entornos internos donde no hace falta batching.
- Pruebas de cuantizacion: permite evaluar la calidad de bfp4 frente a precisiones superiores usando el modelo de 27B como referencia, comparando respuestas y midiendo divergencia KL.
- Integraciones con clientes OpenAI: cualquier aplicacion que apunte a la API de OpenAI puede redirigirse al endpoint local en el puerto 20000, util para portar codigo existente a hardware alternativo.
- Flujos con tool calling en local: el soporte `--tools` permite probar agentes simples o funciones externas sin salir de la maquina.
- Evaluacion de coste energetico y termico: las metricas publicas (84,9 W en P150, 143,4 W en p300, 262,2 W en p300x2, y J/tok entre 3,877 y 4,971) permiten estimar consumo frente a GPU.
- Investigacion en eficiencia de inferencia: la combinacion bfp4 + kernels Tensix es un caso de estudio para comparar throughput en silicios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas cifras publicadas son de inferencia en hardware Blackhole:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Generacion (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 502,5 | 1.019,0 | 21,09 | 84,9 | 3,877 | 1 chip bfp4-packed (d4096: 20,58) |
| p300 | 512 | 128 | 1 | 319,8 | 1.601,1 | 31,90 | 143,4 | 4,267 | 2 chips bfp4-packed (d4096: 31,38) |
| p300x2 | 512 | 128 | 1 | 235,3 | 2.176,3 | 49,41 | 262,2 | 4,971 | 4 chips bfp4-packed (d4096: 48,67) |

Mediciones realizadas sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`).

## Requisitos de hardware

- Hardware minimo: una Blackhole P150 (1 chip) sobre Linux x86_64 con TT-KMD >= 2.11 y `tt-model-manager` instalado.
- Configuraciones de mayor rendimiento: p300 (2 chips) y p300x2 (4 chips), probadas en QuietBox 2.
- Memoria: los pesos bfp4-packed ocupan 18,57 GB, lo que condiciona el chip o conjunto de chips necesario; el bundle no usa VRAM de GPU.
- Software: `ttnn==0.83.0`, SFPI 7.96.0 (provisionado por `install.sh` si falta), `tensix-runner` y `tensix-kernels` con commits fijados en el script de instalacion.
- Compilacion: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce una latencia inicial.
- No cabe en GPUs consumer: es un despliegue especifico para aceleradores Tenstorrent, no para RTX o A100/H100.
- Latencia y throughput: TTFT de 502,5 ms (p150) a 235,3 ms (p300x2) para ISL 512, y generacion de 21,09 a 49,41 tokens/s; consumo de 84,9 W a 262,2 W.
- Concurrencia: `max_num_seqs = 1` y `max_model_len = 4.224`.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otras implementaciones cuantizadas de Arete-27B ni frente a despliegues en GPU en la informacion proporcionada. La comparativa mas directa es entre perfiles del propio paquete:

| Perfil | Chips | TTFT (ms) | Generacion (tok/s) | Potencia (W) |
|---|---:|---:|---:|---:|
| p150 | 1 | 502,5 | 21,09 | 84,9 |
| p300 | 2 | 319,8 | 31,90 | 143,4 |
| p300x2 | 4 | 235,3 | 49,41 | 262,2 |

Alternativas de modelos de 27B o de precisiones superiores de Arete-27B: no disponible.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea: `max_num_seqs = 1` impide servir a varios usuarios en paralelo sin batching.
- Ventana de contexto efectiva limitada a 4.224 tokens en el servidor, muy inferior al contexto que podria soportar el modelo base.
- La cuantizacion bfp4 puede degradar la precision de las respuestas frente a safetensors en bf16 o fp16; no se publican metricas de calidad en el paquete.
- La primera ejecucion requiere compilacion de kernels por longitud de prompt, lo que incrementa la latencia inicial.
- Dependencia fuerte del stack Tenstorrent: TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0 y commits concretos de `tensix-runner` y `tensix-kernels`; cambios de version pueden romper la compatibilidad.
- Solo Linux x86_64; no se mencionan builds para ARM ni macOS.
- Idiomas soportados y sesgos del modelo base no se detallan en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de lenguaje, no mitigado de forma especifica en este paquete.
- Aviso de marcas: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.
- Licencia Apache-2.0 tanto para scripts como para pesos heredados de NousResearch/Arete-27B; permite uso comercial, pero exige consultar `NOTICE` y la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-tt-model
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Pesos: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (referenciado en los recursos del README): https://github.com/XylolabsInc/tensix-bfp-gptq
