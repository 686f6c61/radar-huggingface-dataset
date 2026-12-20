# Xylolabs/Sico-GUI-0.8B-tt-model

## Resumen

Sico-GUI-0.8B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-0.8B sobre aceleradores Tenstorrent Blackhole P150. No es un modelo entrenado desde cero: se trata de un bundle de inferencia que incluye manifiesto, scripts y pesos adaptados al formato bfp8 del hardware Tensix, servido mediante un endpoint HTTP compatible con la API de OpenAI.

El modelo subyacente, Sico-GUI-0.8B, es un modelo de generacion de texto de 0,8 mil millones de parametros orientado a tareas de interfaz grafica (GUI) y razonamiento sobre pantallas, derivado de la familia Qwen3. Este bundle concreto esta pensado para entornos con chips Blackhole, con soporte de tool calling mediante `tt-model check --tools`.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos pequeños en hardware alternativo a GPU, con metricas publicadas de throughput y consumo energetico (187,41 tokens/s y 52,9 W en un chip). Es un proyecto comunitario independiente, no afiliado a Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3), segun etiquetas del modelo base |
| Parametros totales | 0,8 mil millones (0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len` del servidor) |
| Tipos de cuantizacion | bfp8 (block floating point 8 bits, formato nativo Tensix) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y manifiesto Apache-2.0 |
| Formato de pesos | bfp8 (1,73 GB), cargados desde Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base microsoft/Sico-GUI-0.8B, un transformer de 0,8B de parametros de la familia Qwen3, especializado en comprension y generacion de interfaces graficas. Los detalles exactos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este paquete es la adaptacion de los pesos al formato bfp8 para su ejecucion en el stack Tenstorrent: `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels`. El servidor HTTP es compatible con OpenAI y soporta tool calling. La primera ejecucion compila kernels TT-NN por longitud de prompt en la cache `.tt-cache`, lo que introduce una latencia inicial.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.
- Comprension de interfaces graficas y tareas relacionadas con GUI (orientacion del modelo base Sico-GUI).
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Servicio mediante endpoint HTTP compatible con OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: el modelo base podria soportarlos, pero este bundle solo sirve texto; las entradas de imagen y audio no se enrutan por el endpoint HTTP.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de agentes GUI en hardware Tenstorrent: el modelo puede interpretar descripciones de pantallas y generar acciones o texto asociado, ejecutandose en un chip Blackhole P150 sin GPU.
- Asistente de texto en entornos embebidos o de bajo consumo: con 52,9 W medidos y 187,41 tokens/s, es adecuado para despliegues donde el consumo energetico es critico.
- Pruebas de tool calling en pipelines de agentes: el servidor compatible con OpenAI permite integrar el modelo en frameworks de agentes que invocan funciones externas.
- Prototipado de aplicaciones de GUI asistida: util para validar flujos de generacion de texto sobre descripciones de interfaz antes de escalar a modelos mayores.
- Evaluacion de la pila Tenstorrent en produccion: sirve como referencia para medir latencia (TTFT de 57,6 ms con ISL 512) y throughput en un chip.
- Servicio de generacion de texto de un solo usuario en entornos de desarrollo: con `max_num_seqs = 1`, encaja en escenarios de uso individual o pruebas internas.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (QuietBox 2, 4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 57,6 | 8.889,2 | 187,41 | 52,9 | 0,260 |

Nota: 1 chip bfp8 (d4096: 179,42). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card remite a Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix para divergencia KL y precision de answer-check.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole P150 (1 chip), Linux x86_64, TT-KMD >= 2.11.
- VRAM: no aplica GPU; los pesos bfp8 ocupan 1,73 GB en memoria del dispositivo.
- GPU recomendadas: no aplica; este bundle es especifico de Tenstorrent.
- Cabe en consumer GPU: no, el bundle esta ligado al stack `ttnn` y a Blackhole.
- Despliegue: `tt-model pull` / `tt-model serve` (tt-model-manager), servidor HTTP compatible con OpenAI en el puerto 20000; `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`.
- Latencia y throughput: TTFT 57,6 ms, 187,41 tokens/s de generacion, 52,9 W, 0,260 J/tok (ISL 512, OSL 128, 1 usuario).
- Compilacion inicial de kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-0.8B-tt-model (bundle) | 0,8B | 4224 | Blackhole P150 | MIT (pesos) / Apache-2.0 (scripts) | Hugging Face, Xylolabs |
| microsoft/Sico-GUI-0.8B (base) | 0,8B | no disponible | GPU convencional | MIT | Hugging Face, Microsoft |
| Qwen3-0.6B | 0,6B | no disponible | GPU, CPU | no disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor OpenAI de una sola peticion simultanea (`max_num_seqs = 1`) y contexto maximo de 4224 tokens.
- Solo texto en este bundle: imagen y audio no se enrutan por el endpoint HTTP.
- La primera ejecucion compila kernels TT-NN por longitud de prompt, lo que anade latencia inicial.
- Requiere hardware Tenstorrent Blackhole P150 y TT-KMD >= 2.11; no es portable a GPU sin reempaquetado.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no disponibles; conviene validar el idioma objetivo antes de produccion.
- Licencia MIT para pesos y Apache-2.0 para scripts; el proyecto es comunitario y no esta respaldado por Tenstorrent.
- Uso comercial permitido por MIT, pero sin garantias de soporte ni mantenimiento.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-tt-model
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
