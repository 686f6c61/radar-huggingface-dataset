# Xylolabs/MiniCPM5-1B-tt-model

## Resumen

MiniCPM5-1B-tt-model es un bundle de despliegue publicado por Xylolabs que empaqueta el modelo de lenguaje openbmb/MiniCPM5-1B (aproximadamente 1.000 millones de parametros) para ejecutarse sobre hardware acelerador Tenstorrent Blackhole, concretamente en una tarjeta P150. No se trata de un modelo entrenado desde cero, sino de una adaptacion de inferencia: los pesos del modelo base se cargan en formato bfp8 desde el repositorio hermano Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix (1,53 GB) y se sirven con una pila propia de kernels Tensix.

El objetivo es ofrecer una alternativa de inferencia fuera del ecosistema GPU (NVIDIA/AMD) para modelos de texto de tamano pequeno, con un servidor HTTP compatible con la API de OpenAI y soporte de tool calling. Es relevante porque demuestra que un modelo transformer de 1B puede ejecutarse en un chip de arquitectura no convencional con metricas de throughput publicadas y un flujo de instalacion gestionado mediante tt-model-manager.

La ficha describe tanto el modelo base (arquitectura, capacidades, licencia Apache-2.0) como las particularidades del bundle de Xylolabs (requisitos de hardware Tenstorrent, servidor de inferencia y datos de rendimiento medidos). El repositorio acumula 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de openbmb/MiniCPM5-1B); ejecucion sobre Tenstorrent Blackhole con kernels Tensix y TT-NN |
| Parametros totales | Aproximadamente 1.000 millones (derivado del nombre MiniCPM5-1B; el autor no detalla el recuento exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.224 tokens en el servidor de inferencia (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (formato de bloque flotante de 8 bits propio de Tenstorrent); no se documentan otras opciones |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache-2.0 (scripts y manifiesto); los pesos siguen la licencia de openbmb/MiniCPM5-1B (Apache-2.0) |
| Formato de pesos | bfp8 sobre Tenstorrent (directorio `bfp8/`, 1,53 GB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es openbmb/MiniCPM5-1B, un transformer decoder-only de aproximadamente 1B parametros entrenado por OpenBMB. La model card de este repositorio no documenta la composicion del dataset, el numero de tokens de entrenamiento, ni si se aplicaron fases de RLHF, DPO o similar; toda esa informacion corresponde al repositorio del modelo base y no se reproduce aqui.

La innovacion de este bundle es la capa de ejecucion: Xylolabs adapta el modelo para correr sobre una tarjeta Blackhole P150 mediante `tensix-runner` y `tensix-kernels`, con `ttnn==0.83.0` y compilacion JIT de kernels TT-NN por longitud de prompt en el directorio `.tt-cache`. Los pesos se almacenan en bfp8, un formato de bloque de 8 bits disenado para los bloques Tensix del chip. El servidor expone una API compatible con OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`, lo que implica procesamiento estrictamente de una peticion a la vez.

## Capacidades

- Generacion de texto autoregresiva en modo chat completions con API compatible con OpenAI.
- Tool calling / function calling: el bundle incluye la comprobacion `tt-model check --tools` y, segun el changelog, conserva los tipos de los argumentos en las llamadas a herramientas.
- Streaming de respuestas, con soporte de listas en el stream y ocultacion de cadenas de parada.
- Razonamiento y codigo heredados del modelo base MiniCPM5-1B (no se detallan capacidades especificas en la model card).
- Capacidades multilingues: no disponibles (la model card no declara idiomas).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en esta model card.

## Casos de uso

- Asistente de chat local en un QuietBox 2: el bundle sirve un endpoint compatible con OpenAI sobre una P150 con TTFT de 29,9 ms para ISL 512, adecuado para conversaciones interactivas de un solo usuario en entornos de desarrollo o laboratorio.
- Automatizacion con tool calling en flujos agenticos: el servidor mantiene los tipos de argumentos en las llamadas a funciones, por lo que puede integrarse como backend de agentes que invocan APIs externas en entornos donde no hay GPU NVIDIA disponible.
- Prototipado de aplicaciones LLM sobre Tenstorrent: permite validar prompts, plantillas y flujos de agente contra un modelo de 1B antes de portar la carga a hardware mayor, usando el mismo stack tt-model-manager y ttnn.
- Inferencia en infraestructura de bajo consumo: con 60 W de potencia registrada en el perfil medido, el conjunto es apto para despliegues en los que la eficiencia energetica importa mas que el throughput agregado.
- Evaluacion comparativa de formatos bfp8: investigadores que estudian cuantizacion en hardware especializado pueden usar este bundle como referencia reproducible (los pesos bfp8 y los kernels estan versionados con commits fijados en `install.sh`).
- Servicio de generacion de texto de un solo hilo para tareas batch pequenas: con `max_num_seqs = 1`, encaja en pipelines donde las peticiones llegan secuencialmente y la latencia por peticion (253,79 tokens/s de generacion) es suficiente.

## Benchmarks y rendimiento

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican datos de rendimiento de inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 29,9 | 17.133,5 | 253,79 | 60,0 | 0,216 | 1 chip bfp8 (d4096: 210,17) |

Medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). La model card remite a Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix para datos de divergencia KL y precision de comprobacion de respuestas.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole P150 (1 chip), sobre Linux x86_64, con TT-KMD >= 2.11.
- No se ejecuta en GPU NVIDIA, AMD ni consumer GPU: requiere el stack Tenstorrent (ttnn 0.83.0 y kernels Tensix).
- Tamano de pesos: 1,53 GB en bfp8, por lo que la huella de memoria es reducida para el estandar del chip.
- Gestion de despliegue: `tt-model-manager` (comandos `tt-model pull`, `serve`, `check`, `stop`); el instalador provisiona SFPI 7.96.0 en el entorno virtual.
- Servidor: HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000), con `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia y throughput medidos: TTFT 29,9 ms con ISL 512; 17.133,5 tok/s de prefill; 253,79 tok/s de generacion; 0,216 J/tok.
- Primera ejecucion: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade tiempo de arranque inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-tt-model | ~1B | 4.224 (servidor) | Blackhole P150 | Apache-2.0 | HF, 0 descargas |
| openbmb/MiniCPM5-1B | ~1B | No disponible en esta ficha | GPU estandar (formato original) | Apache-2.0 | HF (modelo base) |
| Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix | ~1B | No disponible | Blackhole | Apache-2.0 (pesos del base) | HF (pesos bfp8) |

No se dispone de datos de otros modelos de 1B comparables en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo base y su empaquetado para Tenstorrent.

## Limitaciones y advertencias

- El servidor limita la concurrencia a una peticion (`max_num_seqs = 1`) y el contexto a 4.224 tokens; no es apto para cargas multi-usuario.
- La primera ejecucion compila kernels por longitud de prompt, lo que introduce latencia de arranque y uso de disco en `.tt-cache`.
- No se declaran idiomas soportados ni se publican evaluaciones de calidad, sesgos o tasas de alucinacion; deben consultarse en el repositorio del modelo base.
- Requiere hardware Tenstorrent Blackhole P150 y Linux x86_64 con TT-KMD >= 2.11: no hay soporte documentado para GPU consumer ni para otros aceleradores.
- La licencia Apache-2.0 de los scripts y del manifiesto es compatible con uso comercial; los pesos heredan la licencia Apache-2.0 de openbmb/MiniCPM5-1B, que conviene verificar en el repositorio original.
- Proyecto comunitario independiente: la model card indica explicitamente que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El bundle tiene 0 descargas y 0 likes y fue creado el 20 de diciembre de 2026, con ultima actualizacion el 29 de diciembre de 2026: es un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Pesos bfp8: https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
