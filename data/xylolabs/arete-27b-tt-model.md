# Xylolabs/Arete-27B-tt-model

## Resumen

Arete-27B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base NousResearch/Arete-27B sobre hardware Tenstorrent Blackhole, concretamente una o varias chips P150, mediante el stack tensix-runner y tensix-kernels sobre `ttnn==0.83.0`. No es un modelo entrenado desde cero, sino un bundle de inferencia que expone un servidor HTTP compatible con la API de OpenAI y carga los pesos ya convertidos a un formato propietario denominado bfp4-packed, con un tamano de 18,57 GB.

El modelo base tiene 27.000 millones de parametros y esta orientado a generacion de texto. La relevancia de este paquete radica en que demuestra la viabilidad de servir un modelo de 27B en aceleradores Tenstorrent con cuantizacion de 4 bits, ofreciendo metricas de rendimiento publicadas para configuraciones de 1, 2 y 4 chips, con consumos que van de 84,9 W a 262,2 W y velocidades de generacion de 21,09 a 49,41 tokens por segundo.

El proyecto se distribuye bajo licencia Apache-2.0, tanto los scripts del bundle como los pesos heredados del modelo base, y esta pensado para entornos Linux x86_64 con el driver TT-KMD en version 2.11 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NousResearch/Arete-27B; el bundle no detalla la arquitectura interna) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp4-packed (formato propietario de Tenstorrent/Xylolabs) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (18,57 GB), cargados desde Xylolabs/Arete-27B-Tenstorrent-Tensix (commit `962cabafe99d`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base NousResearch/Arete-27B ni sus datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. Lo que si detalla la model card es la capa de despliegue: el modelo se ejecuta sobre `ttnn==0.83.0` mediante tensix-runner y tensix-kernels, con pesos almacenados en formato bfp4-packed, una representacion de 4 bits con bloque flotante disenada para las unidades Tensix de Blackhole.

El bundle incluye scripts de instalacion que aprovisionan SFPI 7.96.0 en el entorno virtual del paquete si es necesario, y utiliza `tt-model-manager` para la gestion del ciclo de vida (descarga, arranque, comprobacion y parada del servidor). La primera ejecucion compila kernels TT-NN por longitud de prompt en la cache `.tt-cache`, lo que anade latencia inicial.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling, verificable mediante el comando `tt-model check --tools`.
- Ejecucion en hardware Tenstorrent Blackhole P150, P300 y configuraciones multi-chip (p300x2 con 4 chips).
- Despliegue gestionado con `tt-model` (pull, serve, check, stop).
- Capacidades multilingues: no disponible.
- Vision, audio, modo thinking o razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto en entornos con aceleradores Tenstorrent: el bundle permite levantar un endpoint compatible con OpenAI en una P150 con un solo comando (`tt-model serve`), lo que facilita integrar el modelo en aplicaciones existentes que ya hablan el protocolo de OpenAI sin reescribir el cliente.
- Prototipado de agentes con tool calling en hardware no-GPU: la verificacion `tt-model check --tools` confirma que el modelo puede invocar funciones, lo que habilita agentes sencillos en despliegues donde no se dispone de NVIDIA.
- Evaluacion de rendimiento energetico: con metricas publicadas de 84,9 W en P150 y 3,877 J/token, el paquete sirve para estudios comparativos de eficiencia entre aceleradores en cargas de inferencia de 27B.
- Despliegue en borde o entornos de bajo consumo: la configuracion de un chip con 84,9 W y 21,09 tokens/s es adecuada para aplicaciones interactivas de un solo usuario donde el consumo importa mas que el throughput.
- Escalado horizontal con multi-chip: la configuracion p300x2 con 4 chips alcanza 49,41 tokens/s y 2.176,3 tokens/s de prefill, util para servir a un usuario con mayor exigencia de latencia o para procesar prompts largos.
- Banco de pruebas de cuantizacion bfp4: el bundle permite medir divergencia KL y precision de respuestas frente al modelo base en fp16/bf16, segun se referencia en el repositorio de pesos.

## Benchmarks y rendimiento

La model card publica metricas de rendimiento de inferencia (no benchmarks de calidad como MMLU o HumanEval):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 502,5 | 1.019,0 | 21,09 | 84,9 | 3,877 | 1 chip bfp4-packed (d4096: 20,58) |
| p300 | 512 | 128 | 1 | 319,8 | 1.601,1 | 31,90 | 143,4 | 4,267 | 2 chips bfp4-packed (d4096: 31,38) |
| p300x2 | 512 | 128 | 1 | 235,3 | 2.176,3 | 49,41 | 262,2 | 4,971 | 4 chips bfp4-packed (d4096: 48,67) |

Medidas sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`). Los datos de divergencia KL y precision de respuesta se remiten al repositorio Xylolabs/Arete-27B-Tenstorrent-Tensix, pero no se incluyen en la informacion disponible.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en memoria de los aceleradores Tenstorrent Blackhole. Los pesos bfp4-packed ocupan 18,57 GB.
- GPU recomendadas: no aplica. Hardware soportado: Blackhole P150 (1 chip), P300 (2 chips) y configuracion p300x2 (4 chips), como en QuietBox 2.
- Cabe en GPU consumer: no disponible; el paquete esta disenado exclusivamente para Blackhole.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager` y SFPI 7.96.0 (aprovisionado por `install.sh`).
- Despliegue: servidor HTTP compatible con OpenAI via tensix-runner; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: TTFT entre 235,3 ms y 502,5 ms; generacion entre 21,09 y 49,41 tokens/s segun configuracion; prefill entre 1.019,0 y 2.176,3 tokens/s.
- Consumo: 84,9 W (P150), 143,4 W (P300) y 262,2 W (p300x2); eficiencia de 3,877 a 4,971 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-tt-model (este) | 27B | 4.224 tokens | Tenstorrent Blackhole P150/P300 | Apache-2.0 | Hugging Face (bundle) |
| NousResearch/Arete-27B (base) | 27B | no disponible | GPU convencional | Apache-2.0 | Hugging Face |
| Alternativas de 27B en GPU | no disponible | no disponible | NVIDIA/AMD | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base NousResearch/Arete-27B, del que este paquete es una adaptacion de despliegue. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (`max_num_seqs = 1`), lo que impide servir a multiples usuarios en paralelo.
- Ventana de contexto limitada a 4.224 tokens (`max_model_len = 4224`), muy por debajo de modelos de 27B contemporaneos.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, anadiendo latencia inicial y consumo de disco.
- Dependencia de hardware especifico Tenstorrent Blackhole y de versiones concretas de software (TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0), lo que restringe la portabilidad.
- El formato bfp4-packed es propietario y no es directamente consumible por runtimes estandar como vLLM o llama.cpp.
- No se han publicado datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de calidad del modelo base en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero los pesos dependen de la licencia del modelo base NousResearch/Arete-27B (tambien Apache-2.0).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-tt-model
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Pesos convertidos: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq (assets y repositorio): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
