# Xylolabs/Aion-1.0-Instruct-2.3B-tt-model

## Resumen

Aion-1.0-Instruct-2.3B-tt-model es un paquete listo para ejecutar (bundle) publicado por Xylolabs que permite desplegar el modelo de lenguaje microsoft/Aion-1.0-Instruct-2.3B sobre un acelerador Tenstorrent Blackhole P150, un chip de inferencia de la propia Tenstorrent. No se trata de un modelo entrenado desde cero por Xylolabs, sino de una adaptacion de inferencia: los pesos han sido cuantizados a `bfp8` (block floating point de 8 bits) y se sirven mediante `ttnn`, la pila de software de Tenstorrent, exponiendo un servidor HTTP compatible con la API de OpenAI.

El bundle integra el modelo base con `tensix-runner`, `tensix-kernels` y `tt-model-manager`, de modo que el usuario puede descargar pesos, compilar kernels TT-NN y levantar un servidor con un par de comandos (`tt-model pull`, `tt-model serve`). Esto lo hace relevante para quienes quieren evaluar el modelo sobre hardware nativo de Tenstorrent sin construir a mano la cadena de compilacion.

El modelo base es un instruct de 2.3B parametros, de licencia MIT, orientado a generacion de texto y uso conversacional/agentico. El bundle declara compatibilidad con tool calling a traves de la opcion `--tools` de `tt-model check` y una ventana de servicio limitada a 4224 tokens (`max_model_len = 4224`) con un unico peticion en vuelo (`max_num_seqs = 1`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de microsoft/Aion-1.0-Instruct-2.3B; no se detalla en la informacion disponible) |
| Parametros totales | 2.3B (segun el identificador del modelo) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | 4224 tokens en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 (block floating point 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT en los pesos; scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | Pesos bfp8 servidos por ttnn (4.59 GB) desde Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/Aion-1.0-Instruct-2.3B, un transformer de tipo decoder-only afinado para instrucciones. La model card del bundle no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se empleo RLHF, DPO u otra etapa de alineacion; toda esa informacion pertenece al modelo base y no se ha incluido en la ficha.

La innovacion tecnica principal del bundle es la ruta de ejecucion sobre Tenstorrent: los pesos se almacenan en formato `bfp8` (bloque de flotantes de 8 bits que comparten exponente de bloque, reduciendo el ancho de banda de memoria con respecto a fp16/bf16) y se ejecutan con kernels compilados para el chip Blackhole P150 mediante `ttnn == 0.83.0` y la Swiss Floating-Point ISA (SFPI `7.96.0`). El servidor es compatible con la API HTTP de OpenAI y delega la gestion del ciclo de vida del modelo en `tt-model-manager`.

## Capacidades

- Generacion de texto autoregresiva en modo chat/instruct.
- Soporte de tool calling / function calling (verificable con `tt-model check --tools`); en la actualizacion del 27 de diciembre de 2026 se conservan las etiquetas de tool en las respuestas.
- Servicio compatible con la API de OpenAI (endpoints tipo `/v1/chat/completions`).
- Modo de un unico request en vuelo (`max_num_seqs = 1`), apto para evaluacion, no para alta concurrencia.
- Capacidades multilingues: no disponibles (no declaradas en la ficha).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de hardware Tenstorrent: comprobar la pila `ttnn`, `tensix-runner` y `tt-model-manager` sobre un Blackhole P150 con un modelo instruct de 2.3B y medir latencia/throughput en un entorno controlado.
- Pruebas de integracion de servidores compatibles con OpenAI: el bundle expone una API OpenAI, de modo que clientes existentes (SDKs, frameworks de orquestacion) pueden apuntar al endpoint local `http://localhost:20000` sin cambios.
- Desarrollo de asistentes conversacionales de baja latencia en el borde: con 2.3B y cuantizacion bfp8, el modelo cabe en un unico chip y sirve conversaciones de un turno a la vez, util para prototipos en local.
- Validacion de flujos con tool calling: `tt-model check --tools` permite probar la deteccion y emision de llamadas a herramientas antes de montar un agente completo.
- Demostraciones de inferencia soberana o aislada: al ejecutarse sobre un chip propio (no GPU), encaja en escenarios donde no se quiere usar aceleradores NVIDIA/AMD.
- Integracion en pipelines de CI/CD de la propia pila Tenstorrent: usar el bundle como smoke test de regresion tras actualizar `ttnn` o los kernels (por ejemplo, para validar los cambios del changelog de diciembre de 2026).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina de `Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix` para las mediciones de rendimiento y los informes de precision, pero dichos datos no se han incluido aqui.

Datos de rendimiento operativos si disponibles: la primera ejecucion compila los kernels TT-NN; la siguiente ejecucion tarda 24 segundos en un procesador de 4 nucleos de un Ryzen 9 9950X.

## Requisitos de hardware

- Acelerador obligatorio: 1 chip Tenstorrent Blackhole P150.
- Sistema operativo: Linux x86_64.
- Version de driver: TT-KMD >= 2.11.
- Pila software: `ttnn == 0.83.0`, SFPI `7.96.0` (el `install.sh` la instala en el entorno virtual del bundle si hace falta), `tt-model-manager` y `tensix-runner` / `tensix-kernels`.
- VRAM/VRAM equivalente: pesos bfp8 de 4.59 GB cargados en la memoria del Blackhole P150.
- No apto para GPU consumer (RTX 4090, etc.) ni para GPUs de datacenter: el bundle esta vinculado a `ttnn` y al backend de Tenstorrent.
- Opciones de despliegue: `tt-model pull` + `tt-model serve` (servidor HTTP compatible con OpenAI en el puerto 20000); no se documentan rutas alternativas con vLLM, llama.cpp, Ollama o TGI (la etiqueta `vllm` aparece en los tags del repositorio, pero el tutorial solo describe `tt-model`).
- Latencia y throughput: no disponibles numericamente; el servidor limita a `max_num_seqs = 1`.
- Nota de compilacion: la primera puesta en marcha compila kernels TT-NN; arranques posteriores tardan ~24 s en 4 nucleos de Ryzen 9 9950X.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos comparativos frente a otros modelos en la misma categoria o sobre el mismo hardware.

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Aion-1.0-Instruct-2.3B-tt-model | 2.3B | 4224 tokens en servidor | Tenstorrent Blackhole P150 (ttnn) | MIT / Apache-2.0 (bundle) | Hugging Face, 0 descargas al crear ficha |
| microsoft/Aion-1.0-Instruct-2.3B | 2.3B | No disponible | No disponible | MIT | Hugging Face |
| Alternativas cuantizadas en bfp8 sobre Tenstorrent | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ventana de servicio muy limitada: `max_model_len = 4224` tokens; no apta para contextos largos ni documentacion extensa.
- Concurrencia nula practica: `max_num_seqs = 1`; el servidor es de un unico request en vuelo, insuficiente para produccion con trafico concurrente.
- Hardware exotico: requiere un Blackhole P150 fisico, TT-KMD >= 2.11, Linux x86_64 y la pila `ttnn`; no hay alternativa documentada en GPU.
- Primera compilacion de kernels TT-NN costosa; prever tiempos de arranque largos en despliegues frios.
- La informacion sobre entrenamiento (dataset, alineacion, sesgos, capacidad multilingue) no se incluye en la ficha; consultar la model card de microsoft/Aion-1.0-Instruct-2.3B antes de usar en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Licencia: pesos bajo MIT (permite uso comercial); scripts y manifiesto del bundle bajo Apache-2.0. Respetar ambos ficheros `LICENSE` y `NOTICE`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a su titular.
- El repositorio tiene 0 descargas y 0 likes en el momento de crear la ficha; considerar que es una publicacion reciente (21 de diciembre de 2026) y con escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-tt-model
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Pesos bfp8 sobre Tenstorrent: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-tt-model/
- Repositorio tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner (Xylolabs): https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (Xylolabs): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
