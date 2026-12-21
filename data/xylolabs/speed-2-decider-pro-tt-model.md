# Xylolabs/Speed-2-Decider-Pro-tt-model

## Resumen

Speed-2-Decider-Pro-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de generacion de texto sKT-Ai-Labs/Speed-2-Decider-Pro sobre hardware Tenstorrent Blackhole, concretamente en un chip P150. No se trata de un modelo entrenado desde cero, sino de una distribucion optimizada (bundle) que incluye scripts, manifiesto y pesos cuantizados en formato bfp8-packed para el stack TT-NN (`ttnn==0.83.0`), con un servidor HTTP compatible con la API de OpenAI.

El paquete esta orientado a desarrolladores que quieren servir el modelo en aceleradores Tenstorrent sin pasar por el proceso de conversion y compilacion manual de kernels. Segun la model card, los pesos se cargan desde el repositorio Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix (aproximadamente 1,21 GB en bfp8-packed), y el despliegue se gestiona mediante la herramienta `tt-model` del proyecto tt-model-manager de Tenstorrent.

Su relevancia es acotada pero especifica: demuestra que un modelo de la familia Speed-2-Decider-Pro puede ejecutarse en un unico chip Blackhole con un rendimiento medido de 662,56 tokens por segundo en generacion y 8.345,1 tokens por segundo en prefill para una secuencia de entrada de 512 tokens y salida de 128, con un consumo de 40,5 W y 0,055 J/token. La licencia del bundle es Apache-2.0 y los pesos heredan la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base sKT-Ai-Labs/Speed-2-Decider-Pro; el bundle no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8-packed (formato nativo de Tenstorrent/TT-NN) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle y pesos) |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 1,21 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base sKT-Ai-Labs/Speed-2-Decider-Pro: no se indican tipo de transformer, numero de capas, dimensiones de atencion ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se detalla es la capa de despliegue: el bundle utiliza `tensix-runner` y `tensix-kernels` de Xylolabs sobre `ttnn==0.83.0`, con pesos cuantizados a bfp8-packed y un servidor HTTP compatible con OpenAI.

El proceso de ejecucion compila kernels TT-NN por longitud de prompt en un directorio `.tt-cache` durante el primer arranque, lo que implica un coste inicial de compilacion que se amortiza en arranques posteriores. El bundle requiere Linux x86_64, un chip Blackhole P150, TT-KMD >= 2.11 y `tt-model` (tt-model-manager); `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

## Capacidades

- Generacion de texto autoregresiva mediante un servidor HTTP compatible con OpenAI.
- Soporte de tool calling: la model card incluye un comando de verificacion `tt-model check --tools`, lo que indica que el modelo base expone capacidades de llamada a herramientas.
- Despliegue gestionado con `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`.
- Ejecucion en un unico chip Blackhole P150 con cuantizacion bfp8-packed.
- Capacidades multilingues: no disponible.
- Razonamiento multi-paso, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto en hardware Tenstorrent: el bundle permite levantar un endpoint compatible con OpenAI en un chip Blackhole P150 mediante `tt-model serve`, util para entornos donde se quiere evaluar o producir inferencia sobre aceleradores Tenstorrent sin depender de GPU.
- Prototipado de aplicaciones con tool calling: el soporte de `tt-model check --tools` y la compatibilidad con la API de OpenAI facilitan integrar el modelo en flujos de function calling desde clientes que ya hablan el protocolo OpenAI.
- Evaluacion comparativa de eficiencia energetica: con 40,5 W y 0,055 J/token medidos, el bundle sirve para estudios de coste energetico por token frente a GPU convencionales en cargas de un solo usuario.
- Pruebas de integracion en pipelines de CI: al ser un bundle reproducible con manifiesto y scripts Apache-2.0, se puede incorporar a validaciones automatizadas de despliegue en hardware Tenstorrent.
- Investigacion sobre cuantizacion bfp8: permite medir el impacto de la cuantizacion bfp8-packed en calidad (la model card remite al repositorio de pesos para divergencia KL y precision de answer-check).
- Demostraciones locales en QuietBox 2: el perfil p150 esta medido en QuietBox 2 (4x Blackhole p300c), por lo que es adecuado para demos en ese chasis con un solo chip activo.
- Generacion de texto de un solo usuario con contexto medio: con `max_model_len = 4224` y `max_num_seqs = 1`, encaja en asistentes interactivos de un unico cliente, no en cargas concurrentes.

## Benchmarks y rendimiento

La model card publica una tabla de rendimiento del perfil p150:

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 61,4 | 8.345,1 | 662,56 | 40,5 | 0,055 | 1 chip bfp8-packed (d4096: 579,51) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`). No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la model card remite a Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix para divergencia KL y precision de answer-check.

## Requisitos de hardware

- Hardware obligatorio: 1 chip Tenstorrent Blackhole P150 (el bundle esta etiquetado para Blackhole/P150).
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model` (tt-model-manager) y SFPI 7.96.0 (provisionado por `install.sh` si falta).
- Memoria de pesos: 1,21 GB en bfp8-packed.
- No cabe en GPU consumer: el formato bfp8-packed y los kernels Tensix son especificos de Tenstorrent; no se menciona soporte para CUDA, ROCm, llama.cpp, Ollama, vLLM estandar ni TGI.
- Despliegue: `tt-model pull Xylolabs/Speed-2-Decider-Pro-tt-model --with-weights` y `tt-model serve ... --port 20000`.
- Rendimiento medido: TTFT de 61,4 (unidades segun la tabla, prefill de 512 tokens), 8.345,1 tok/s en prefill, 662,56 tok/s en generacion, 40,5 W y 0,055 J/token con un usuario.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, con coste inicial adicional.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El bundle es especifico de hardware Tenstorrent Blackhole y no se ofrecen metricas de calidad frente a alternativas. Los unicos puntos de referencia son el modelo base sKT-Ai-Labs/Speed-2-Decider-Pro (misma familia, sin bundle Tenstorrent) y el repositorio de pesos Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix, que contiene los mismos pesos en bfp8-packed junto con datos de divergencia KL y answer-check.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Speed-2-Decider-Pro-tt-model | no disponible | 4224 | Apache-2.0 | Bundle Tenstorrent Blackhole P150 |
| sKT-Ai-Labs/Speed-2-Decider-Pro | no disponible | no disponible | Apache-2.0 | Modelo base en Hugging Face |
| Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix | no disponible | no disponible | Apache-2.0 (segun modelo base) | Pesos bfp8-packed (1,21 GB) |

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente: `max_num_seqs = 1`, por lo que no es adecuado para cargas multiusuario sin encolar peticiones.
- Contexto limitado a 4224 tokens (`max_model_len = 4224`).
- Dependencia estricta de hardware Tenstorrent Blackhole P150 y de versiones concretas de software (TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0).
- Primer arranque lento por compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`.
- No se han publicado datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de calidad en la informacion disponible.
- Licencia Apache-2.0 en bundle y pesos, pero conviene verificar los terminos del modelo base sKT-Ai-Labs/Speed-2-Decider-Pro antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto muy reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-tt-model
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
