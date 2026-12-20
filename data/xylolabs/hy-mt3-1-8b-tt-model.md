# Xylolabs/Hy-MT3-1.8B-tt-model

## Resumen

Hy-MT3-1.8B-tt-model es un paquete de despliegue publicado por Xylolabs (autor identificado en la licencia como Jiyong Youn, Xylolabs Inc.) que permite ejecutar el modelo base tencent/Hy-MT3-1.8B sobre hardware Tenstorrent Blackhole P150 mediante el stack tensix-runner, tensix-kernels y ttnn 0.83.0. No es un modelo entrenado desde cero, sino una adaptación de inferencia con pesos cuantizados en bfp8 (3,59 GB) y un servidor HTTP compatible con la API de OpenAI.

El interés practico reside en la portabilidad: el bundle `tt-model` permite descargar pesos, levantar el servidor y validar tool calling con tres comandos (`tt-model pull`, `tt-model serve`, `tt-model check`). El modelo base tiene 1.800 millones de parametros y la model card reporta metricas de rendimiento sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP) con ventanas de 512 tokens de entrada y 128 de salida.

La relevancia actual es acotada: se trata de un proyecto comunitario independiente, sin vinculos con Tenstorrent Inc., con 0 descargas y 0 likes en el momento de la consulta, orientado a desarrolladores que ya disponen de aceleradores Blackhole y quieren servir un modelo de 1.8B en un entorno de baja potencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/Hy-MT3-1.8B; el bundle no documenta la arquitectura interna) |
| Parametros totales | 1.800 millones (1.8B, segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (Block Floating Point 8, formato nativo de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos sujetos a la licencia de tencent/Hy-MT3-1.8B, tambien Apache-2.0) |
| Formato de pesos | Pesos bfp8 servidos desde Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix (directorio `bfp8/`, 3,59 GB, revision `25f3f2b0a1cb`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base tencent/Hy-MT3-1.8B en la documentacion proporcionada: la model card del bundle no describe el tipo de transformer, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o similares. Tampoco se detalla el proceso de cuantizacion a bfp8 mas alla de la referencia al repositorio `tensix-bfp-gptq` de Xylolabs.

Lo que si se documenta es la pila de ejecucion: el modelo corre sobre un chip Blackhole P150 con `ttnn==0.83.0`, usando `tensix-runner` (commit `eabf478dc37db5707bebb437646cad58eba2d7b6`) y `tensix-kernels` (commit `be7b4e29f02362d2dd1900a6bf79036f4742c750`). La innovacion tecnica destacable es la compilacion de kernels TT-NN por longitud de prompt en el directorio `.tt-cache` durante el primer arranque, lo que implica un coste de compilacion inicial antes de alcanzar el rendimiento en regimen estable. El servidor expone una API HTTP compatible con OpenAI y el bundle incluye un `install.sh` que aprovisiona SFPI 7.96.0 en el entorno virtual si es necesario.

## Capacidades

- Generacion de texto autoregresiva como tarea principal (`pipeline_tag: text-generation`).
- Soporte de tool calling / function calling: la model card incluye el comando `tt-model check --tools` como verificacion explicita de esta capacidad.
- Servidor HTTP compatible con la API de OpenAI, lo que permite integrarlo con clientes y frameworks que hablan el protocolo OpenAI.
- Ejecucion en aceleradores Tenstorrent Blackhole P150, con perfiles documentados para 1, 2 y 4 chips (p150, p300, p300x2).
- Capacidades multilingues: no disponible.
- Razonamiento avanzado, matematicas, vision, audio, modo de pensamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto en entornos de borde con Tenstorrent: el bundle levanta un servidor OpenAI-compatible en el puerto 20000 con `tt-model serve`, adecuado para despliegues en los que ya se dispone de un Blackhole P150 y se busca un modelo de 1.8B con consumo contenido (52,4 W en el perfil p150).
- Integracion con clientes que usan la API de OpenAI: al exponer el protocolo estandar, el modelo puede conectarse a aplicaciones existentes sin reescribir el cliente, siempre que se respete el limite de una peticion concurrente.
- Prototipado de agentes con tool calling: el modelo soporta function calling (verificable con `tt-model check --tools`), lo que permite construir flujos de llamada a herramientas en fase de prueba, aunque el servidor de una sola peticion limita el paralelismo.
- Evaluacion de rendimiento en hardware Tenstorrent: los perfiles p150, p300 y p300x2 con metricas de TTFT (131,7 ms, 40,7 ms y 42,2 ms), throughput de prefill (3.888, 12.592,6 y 12.132,8 tokens/s) y generacion (79,18, 74,51 y 75,08 tokens/s) sirven para comparar configuraciones de 1, 2 y 4 chips.
- Despliegue en entornos de baja potencia: con 52,4 W en el perfil de un chip y 180 W TDP en QuietBox 2, el modelo encaja en escenarios con restricciones termicas o de consumo donde no es viable una GPU de datacenter.
- Validacion de pipelines de cuantizacion bfp8: el bundle y el repositorio `tensix-bfp-gptq` permiten estudiar el impacto de la cuantizacion bfp8 frente a los pesos originales, con datos de divergencia KL y precision de respuesta publicados en el repositorio de pesos.
- Generacion de texto con contexto moderado: con `max_model_len = 4224` tokens, es util para tareas de resumen, clasificacion o generacion de respuestas cortas donde no se requiere una ventana extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta metricas de rendimiento de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`) con ISL 512 y OSL 128:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 131,7 | 3.888,0 | 79,18 | 52,4 | 0,630 | 1 chip bfp8 (d4096: 70,46) |
| p300 | 512 | 128 | 1 | 40,7 | 12.592,6 | 74,51 | 89,2 | 1,186 | 2 chips bfp8 (d4096: 67,61) |
| p300x2 | 512 | 128 | 1 | 42,2 | 12.132,8 | 75,08 | 170,4 | 2,205 | 4 chips bfp8 (d4096: 67,06) |

Los valores entre parentesis (`d4096`) corresponden a una configuracion alternativa de dimension de modelo documentada por el autor. Para datos de divergencia KL y precision de respuesta se remite al repositorio Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix.

## Requisitos de hardware

- VRAM equivalente: los pesos bfp8 ocupan 3,59 GB; en Blackhole la memoria se gestiona como memoria del chip, no como VRAM de GPU.
- Acelerador obligatorio: Tenstorrent Blackhole P150 (un chip) como minimo; los perfiles p300 y p300x2 usan 2 y 4 chips respectivamente.
- No cabe en GPU consumer: el bundle esta especificamente construido para el stack TT-NN/Tenstorrent, por lo que no es ejecutable en RTX 4090 ni en GPUs NVIDIA/AMD sin una conversion distinta no documentada.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager` y SFPI 7.96.0 (aprovisionado por `install.sh`).
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`; el servidor es compatible con la API de OpenAI.
- Latencia y throughput: TTFT de 131,7 ms (p150), 40,7 ms (p300) y 42,2 ms (p300x2); generacion de 79,18, 74,51 y 75,08 tokens/s; consumo de 52,4, 89,2 y 170,4 W; eficiencia de 0,630, 1,186 y 2,205 J/token.
- Consideracion de arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base tencent/Hy-MT3-1.8B ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-tt-model | 1,8B | 4224 tokens | Blackhole P150 (Tenstorrent) | Apache-2.0 | Hugging Face, 0 descargas |
| tencent/Hy-MT3-1.8B | 1,8B | no disponible | GPU convencional (no documentado aqui) | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix | 1,8B | no disponible | Tenstorrent Blackhole | no disponible | Hugging Face (repositorio de pesos) |

No se identifican en la informacion disponible otros modelos de la misma categoria (1.8B para hardware Tenstorrent) con los que comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente: `max_num_seqs = 1`, lo que impide atender trafico paralelo y limita el uso en produccion con multiples usuarios.
- Ventana de contexto reducida: `max_model_len = 4224` tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Compilacion inicial de kernels: el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, con el coste de tiempo asociado.
- Dependencia de hardware propietario: requiere Blackhole P150 y TT-KMD >= 2.11; no hay ruta documentada para GPU convencional.
- Idiomas soportados no documentados: no se puede garantizar el comportamiento multilingue.
- Sesgos y riesgo de alucinacion: no hay informacion publicada sobre sesgos, datos de entrenamiento ni tasas de alucinacion del modelo base.
- Madurez del proyecto: 0 descargas y 0 likes en Hugging Face; proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Licencia: scripts y manifiesto bajo Apache-2.0; los pesos siguen la licencia de tencent/Hy-MT3-1.8B (Apache-2.0), que conviene verificar antes de un uso comercial.
- Marcas registradas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; el bundle no cuenta con su respaldo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-tt-model
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Repositorio de pesos bfp8: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
