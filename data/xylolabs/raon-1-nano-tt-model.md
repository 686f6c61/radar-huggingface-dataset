# Xylolabs/Raon-1-nano-tt-model

## Resumen

Raon-1-nano-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo base KRAFTON/Raon-1-nano sobre un acelerador Tenstorrent Blackhole en su variante P150. No se trata de una nueva generacion de modelos, sino de una distribucion de inferencia optimizada: incluye manifest, scripts y un servidor HTTP compatible con la API de OpenAI montado sobre `ttnn==0.83.0` y `tensix-runner`.

El paquete resuelve un problema concreto de infraestructura: llevar un modelo de generacion de texto a hardware Tenstorrent sin que el desarrollador tenga que compilar kernels ni gestionar la cache de TT-NN a mano. Los pesos se cargan cuantizados en bfp8 empaquetado (5,66 GB) desde el repositorio Xylolabs/Raon-1-nano-Tenstorrent-Tensix y se sirven a traves de `tt-model-manager`.

Es relevante ahora porque amplia la disponibilidad de modelos abiertos en aceleradores alternativos a las GPU convencionales. La informacion publicada no detalla parametros totales, longitud de contexto nativa ni idiomas del modelo base; los unicos limites declarados son los del servidor (`max_num_seqs = 1`, `max_model_len = 4224`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-nano; sin detalle arquitectonico en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens en el servidor incluido (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 empaquetado (`bfp8-packed/`) |
| Idiomas soportados | no disponible (la ficha de Hugging Face indica "no disponibles") |
| Licencia | Apache-2.0 (scripts y manifest); pesos bajo Apache-2.0 del modelo base |
| Formato de pesos | bfp8 empaquetado para Tenstorrent; tamano de descarga 5,66 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo base KRAFTON/Raon-1-nano. Lo que si se detalla es la capa de ejecucion: los pesos se almacenan en formato bfp8 empaquetado y se ejecutan con el runtime `ttnn` en version 0.83.0 sobre una unica chip Blackhole P150, mediante el proyecto `tensix-runner` de Xylolabs.

Un elemento tecnico destacable es la cache de kernels: en el primer arranque, TT-NN compila kernels por cada longitud de prompt y los guarda en `.tt-cache`, de modo que las ejecuciones posteriores con la misma longitud reutilizan esa compilacion. El despliegue se orquesta con `tt-model-manager`, que instala el bundle, provisiona SFPI 7.96.0 en el entorno virtual si es necesario y expone un servidor HTTP compatible con el cliente de OpenAI. No consta en la documentacion si el modelo base se entreno con RLHF, DPO o tecnicas equivalentes.

## Capacidades

- Generacion de texto autoregresiva mediante un endpoint compatible con la API de OpenAI.
- Soporte verificado de tool calling: el bundle incluye la comprobacion `tt-model check --tools`.
- Descarga y arranque automatizados con `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`.
- Ejecucion sobre hardware Tenstorrent Blackhole P150 con una sola chip.
- Provisionado automatico de dependencias (SFPI 7.96.0) en el entorno virtual del bundle.
- Compatibilidad con agentes de programacion mediante un prompt de arranque predefinido.
- Capacidades multimodales, de audio, de thinking mode o razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de hardware Tenstorrent en laboratorio: un equipo que quiera medir el rendimiento real de una P150 puede levantar el servidor en minutos con `tt-model serve` y atacar el endpoint desde cualquier cliente compatible con OpenAI, sin escribir kernels TT-NN.
- Prototipado con agentes de programacion: el prompt de arranque permite que un agente de codigo descargue, sirva y valide el modelo de forma autonoma, util para pruebas de integracion continua sobre hardware no NVIDIA.
- Pruebas de tool calling en pipelines propios: la verificacion `tt-model check --tools` sirve como smoke test para confirmar que el servidor responde correctamente a llamadas de herramientas antes de integrarlo en una aplicacion.
- Banco de pruebas para cuantizacion bfp8: al estar ya cuantizado en bfp8 empaquetado, el paquete permite comparar calidad de salida con otras variantes del mismo modelo base sin tener que reproducir el proceso de cuantizacion.
- Entornos de desarrollo con acceso limitado a GPU: cualquier estacion Linux x86_64 con una P150 y TT-KMD 2.11 o superior puede sustituir una estacion NVIDIA para tareas de prueba de prompts y prompts largos de hasta 4.224 tokens.
- Investigacion en inferencia de un solo flujo: por sus limites de un unico request concurrente, encaja en experimentos de latencia por peticion y en estudios de rendimiento de decodificacion secuencial sobre Blackhole.
- Caché precompilada para cargas repetidas: en escenarios donde el mismo conjunto de longitudes de prompt se consulta muchas veces, el `.tt-cache` generado tras el primer arranque evita recompilaciones y reduce el tiempo de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha de Xylolabs/Raon-1-nano-Tenstorrent-Tensix para las mediciones de rendimiento y los informes de precision, pero esos datos no se han facilitado en el material disponible.

## Requisitos de hardware

- Acelerador obligatorio: una chip Tenstorrent Blackhole P150. No se contemplan otras configuraciones en la informacion publicada.
- Memoria: los pesos en bfp8 empaquetado ocupan 5,66 GB; no se ha publicado un desglose de VRAM adicional para la cache KV ni para los buffers del runtime.
- GPU consumer: no aplicable. El paquete esta compilado para Tenstorrent y no se puede ejecutar en GPU NVIDIA o AMD convencionales.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager` y SFPI 7.96.0 (provisionado automaticamente si falta).
- Opciones de despliegue: `tt-model serve` sobre el puerto indicado (20000 en el quickstart) exponiendo un servidor HTTP compatible con OpenAI. No se mencionan vLLM en ejecucion local, llama.cpp, Ollama ni TGI (la etiqueta `vllm` aparece en los tags del repositorio, pero no se documenta su uso en la model card).
- Latencia y throughput: no disponibles. Si se menciona el coste de la primera compilacion de kernels TT-NN por longitud de prompt.

## Comparativa con modelos similares

| Modelo | Hardware objetivo | Contexto en servidor | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-tt-model | Tenstorrent Blackhole P150 | 4.224 tokens | bfp8 empaquetado | Apache-2.0 | Hugging Face |
| KRAFTON/Raon-1-nano (modelo base) | No especificado en la informacion disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Xylolabs/Raon-1-nano-Tenstorrent-Tensix (pesos) | Tenstorrent Blackhole P150 | No aplica (repositorio de pesos) | bfp8 empaquetado | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos de la misma categoria desplazados en hardware Tenstorrent ni sobre comparaciones de rendimiento con alternativas. No disponible.

## Limitaciones y advertencias

- Servidor de un solo request: `max_num_seqs = 1`, por lo que no admite concurrencia y no es adecuado para produccion con trafico paralelo.
- Ventana corta en el servidor: `max_model_len = 4224` tokens, inferior a la de muchos modelos de generacion actuales.
- Latencia de arranque: el primer lanzamiento compila kernels TT-NN por longitud de prompt en `.tt-cache`; las primeras peticiones de longitudes nuevas son mas lentas.
- Dependencia de hardware especifico: requiere una Blackhole P150 y TT-KMD >= 2.11; no hay ruta de ejecucion en GPU convencional.
- Licencia: los scripts y el manifest son Apache-2.0 y los pesos heredan la licencia Apache-2.0 de KRAFTON/Raon-1-nano, que permite uso comercial con las obligaciones de atribucion habituales; conviene revisar el modelo base para condiciones adicionales no recogidas aqui.
- Sesgos y riesgo de alucinacion: no hay documentacion publicada al respecto; al ser un derivado del modelo base, los sesgos y tasas de alucinacion dependen de este.
- Idiomas: no se ha publicado la lista de idiomas soportados.
- Marca: el proyecto es comunitario e independiente y no cuenta con afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- Metricas de rendimiento: no se han publicado tablas de benchmarks en la informacion disponible, por lo que no se debe asumir ninguna cifra de precision o velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-tt-model
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio de pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/400dfc5584eef7a2ea84ad40adff19a0afa6d3b6
- tensix-bfp-gptq (recursos graficos): https://github.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
