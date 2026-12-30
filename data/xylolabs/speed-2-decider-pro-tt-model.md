# Xylolabs/Speed-2-Decider-Pro-tt-model

## Resumen

Speed-2-Decider-Pro-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo de texto sKT-Ai-Labs/Speed-2-Decider-Pro sobre hardware Tenstorrent Blackhole, en concreto sobre un chip P150. No es un modelo entrenado desde cero: es una adaptación de inferencia con pesos cuantizados en bfp8 y un manifiesto de ejecución que integra tt-model-manager, tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

El interés practico esta en que permite servir un modelo de generación de texto en aceleradores Tenstorrent sin pasar por GPU convencionales, con un perfil medido de 61,4 ms de TTFT y 662,56 tokens/s de generación para una petición de 512 tokens de entrada y 128 de salida con un único usuario. Los pesos en bfp8-packed ocupan 1,21 GB y se cargan desde el repositorio Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix. La licencia del paquete y de los pesos es Apache-2.0.

La ficha se publica el 20 de diciembre de 2026 y se actualiza el 29 de diciembre de 2026, con un changelog del 30 de diciembre que corrige el tratamiento de tipos de argumentos en tool calls y la gestión de streams. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base de generacion de texto; despliegue sobre TT-NN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica segun la informacion disponible |
| Longitud de contexto | 4224 tokens (max_model_len del servidor de servicio) |
| Tipos de cuantizacion | bfp8 (formato bfp8-packed) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos sujetos a la licencia del modelo base, Apache-2.0) |
| Formato de pesos | bfp8-packed (directorio bfp8-packed/, 1,21 GB); pesos alojados en Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix (revision 53867de079a1) |
| Modelo base | sKT-Ai-Labs/Speed-2-Decider-Pro |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip); medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP) |
| Runtime | ttnn 0.83.0, tensix-runner y tensix-kernels, via tt-model-manager |
| Servidor | HTTP compatible con OpenAI, max_num_seqs = 1 |
| Fecha de creacion / actualizacion | 2026-12-20 / 2026-12-29 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base sKT-Ai-Labs/Speed-2-Decider-Pro ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la capa de despliegue: los pesos se convierten a bfp8-packed y se ejecutan con kernels Tensix personalizados (tensix-runner y tensix-kernels, con commits fijados en install.sh) sobre ttnn 0.83.0. El bundle provisiona SFPI 7.96.0 en el entorno virtual si es necesario.

La innovacion tecnica del paquete es la compilacion de kernels TT-NN por longitud de prompt en la primera ejecución, almacenados en `.tt-cache`, y un servidor OpenAI-compatible limitado a una sola secuencia concurrente (max_num_seqs = 1) con longitud maxima de modelo de 4224 tokens. El changelog del 30 de diciembre indica que las tool calls conservan los tipos de argumento, que los streams mantienen listas y ocultan cadenas de parada, y que un puerto ocupado se notifica antes de cargar el modelo.

## Capacidades

- Generacion de texto auto-regresiva con pipeline text-generation.
- Tool calling / function calling, con conservacion de tipos de argumento en las llamadas segun el changelog del 30 de diciembre de 2026.
- Servicio mediante API HTTP compatible con OpenAI (endpoints de chat/completions y streaming con listas y ocultacion de stop strings).
- Ejecución en un único chip Blackhole P150 con latencia medida de 61,4 ms de TTFT.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline declarado es exclusivamente text-generation.

## Casos de uso

- Servicio local de generacion de texto en hardware Tenstorrent: desplegar el modelo con `tt-model serve` en un P150 para aplicaciones internas que consuman la API OpenAI-compatible sin depender de GPU NVIDIA.
- Asistentes de chat de un solo usuario con prompts de hasta 4224 tokens: el perfil medido (ISL 512, OSL 128, 1 usuario) lo hace adecuado para asistentes personales o estaciones de trabajo individuales donde la concurrencia es baja.
- Automatizacion con tool calling: integraciones que invocan funciones externas (consultas a bases de datos, APIs REST) aprovechando la conservacion de tipos de argumento en las llamadas.
- Evaluacion comparativa de aceleradores Tenstorrent: usar el paquete como referencia reproducible para medir TTFT (61,4 ms), throughput (662,56 tokens/s) y consumo (40,5 W, 0,055 J/token) frente a otras plataformas.
- Prototipado con agentes de codigo: el quickstart incluye un prompt para que un agente de programacion ejecute el despliegue completo (`tt-model pull ... --with-weights` y `tt-model serve`), util para entornos de desarrollo automatizados.
- Generacion de respuestas en entornos con restricciones energeticas: el perfil de 40,5 W y 0,055 J/token permite integrar el modelo en nodos edge o QuietBox 2 con presupuesto termico de 180 W TDP.
- Benchmarking de cuantizacion: comparar la variante bfp8-packed (d4096: 579,51 frente a 662,56 tokens/s del perfil principal) para evaluar el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

Se publica un perfil de rendimiento medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 61,4 | 8.345,1 | 662,56 | 40,5 | 0,055 | 1-chip bfp8-packed (d4096: 579,51) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix para datos de divergencia KL y precision de comprobacion de respuestas, pero esos valores no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole P150, 1 chip. No funciona sobre GPU NVIDIA o AMD; no hay versiones CUDA/ROCm documentadas en este paquete.
- Memoria: los pesos en bfp8-packed ocupan 1,21 GB; la huella total no se detalla, pero el entorno de referencia es un QuietBox 2 con 4 Blackhole p300c y 180 W TDP.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (el instalador lo provisiona).
- Software: tt-model-manager (`tt-model`), ttnn 0.83.0, tensix-runner y tensix-kernels.
- Opciones de despliegue: `tt-model pull` + `tt-model serve` con servidor HTTP OpenAI-compatible en el puerto configurable (ejemplo: 20000); `tt-model check` para validacion.
- Throughput y latencia: 61,4 ms de TTFT, 662,56 tokens/s de generacion, 0,055 J/token con 1 usuario y contexto de 512+128 tokens.
- Restriccion importante: max_num_seqs = 1, por lo que no hay procesamiento por lotes concurrente; la primera ejecución compila kernels por longitud de prompt en `.tt-cache` y anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Speed-2-Decider-Pro-tt-model | no disponible | 4224 tokens | Blackhole P150 (1 chip) | bfp8-packed | Apache-2.0 |
| sKT-Ai-Labs/Speed-2-Decider-Pro (modelo base) | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |
| Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix (pesos) | no disponible | no disponible | Tensix (Blackhole) | bfp8-packed | Apache-2.0 |

No se dispone de datos de rendimiento de calidad ni de especificaciones de parametros de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La información sobre parametros, arquitectura interna, datos de entrenamiento e idiomas del modelo base no esta disponible; cualquier evaluacion de calidad debe consultarse en el repositorio del modelo base.
- El servidor limita la concurrencia a 1 secuencia (max_num_seqs = 1) y la longitud de contexto a 4224 tokens; no es adecuado para cargas con multiples usuarios simultaneos.
- La primera ejecución compila kernels TT-NN por longitud de prompt, lo que introduce latencia adicional en arranque y en cambios de longitud de prompt.
- Dependencia estricta de hardware Tenstorrent Blackhole P150, TT-KMD >= 2.11 y Linux x86_64; no hay soporte documentado para otros aceleradores.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en este paquete; deben evaluarse en el modelo base.
- El changelog del 30 de diciembre indica correcciones recientes en tool calls y streaming, por lo que se recomienda usar la ultima revision del bundle.
- Los scripts y el manifiesto son Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos siguen la licencia del modelo base (Apache-2.0).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un nivel de adopcion muy bajo y menor probabilidad de soporte comunitario.

## Enlaces

- Hugging Face (paquete de despliegue): https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-tt-model
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (recursos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
