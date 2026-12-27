# Xylolabs/granite-4.2-30b-tt-model

## Resumen

`Xylolabs/granite-4.2-30b-tt-model` es un paquete de despliegue que permite ejecutar el modelo de codigo abierto `ibm-granite/granite-4.2-30b` sobre aceleradores Tenstorrent Blackhole, en concreto sobre un chip P150 o sobre configuraciones multi-chip p300 y p300x2. Lo desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye como un bundle gestionado por la herramienta `tt-model` del repositorio `tt-model-manager`.

El modelo subyacente es un transformer de 30.000 millones de parametros de la familia Granite 4.2 de IBM, orientado a generacion de texto, razonamiento y uso de herramientas. El paquete no cambia la arquitectura ni el entrenamiento: lo que aporta es la infraestructura de ejecucion en el stack TT-NN (`ttnn==0.83.0`) con un servidor HTTP compatible con la API de OpenAI y pesos cuantizados en `bfp4` (formato block floating point de 4 bits propio del hardware Tensix), con un tamano de 17,66 GB.

Su relevancia practica radica en que demuestra inferencia de un modelo de 30B en un unico chip Blackhole P150 con unos 65,2 W de consumo y 10,20 tokens/s de generacion, asi que interesa a quienes evaluan hardware alternativo a GPU para servir modelos abiertos en local. La version actual del bundle es del 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Granite 4.2 (modelo base `ibm-granite/granite-4.2-30b`); detalles internos de arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 30.000 millones (segun el identificador del modelo base; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 4.224 tokens en el servidor HTTP del bundle (`max_model_len = 4224`, `max_num_seqs = 1`) |
| Tipos de cuantizacion | `bfp4` (block floating point de 4 bits); pesos empaquetados en `bfp4-packed/` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle: Apache-2.0, copyright 2026 Jiyong Youn y Xylolabs Inc.; pesos: Apache-2.0 segun el modelo base) |
| Formato de pesos | Pesos empaquetados en `bfp4-packed/` (17,66 GB) en el repositorio `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix`, commit `ff99400f244c` |

## Arquitectura y entrenamiento

El modelo subyacente, `ibm-granite/granite-4.2-30b`, es un modelo de generacion de texto de 30B parametros de IBM entrenado con tecnicas de alineacion (la informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO). El bundle de Xylolabs no modifica ni reentrena esos pesos: lo que hace es cuantizarlos en bloque mediante el proyecto `tensix-bfp-gptq` y empaquetarlos para ejecutarse sobre el stack TT-NN.

La innovacion tecnica principal del paquete es de despliegue, no de arquitectura: se ejecuta sobre `tensix-runner` con la ruta TT-NN estandar de `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con OpenAI y gestionando el ciclo de vida del servicio mediante `tt-model` (`pull`, `serve`, `check`, `stop`). El primer arranque compila kernels TT-NN especificos para cada longitud de prompt en la cache `.tt-cache`, por lo que la latencia inicial es alta y luego se amortiza. El modo de razonamiento del modelo base esta desactivado por defecto y se activa por peticion con `"chat_template_kwargs": {"enable_thinking": true}`.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con la API de OpenAI.
- Modo de razonamiento opcional (`enable_thinking`), desactivado por defecto.
- Soporte de tool calling y function calling (`tt-model check --tools` permite verificarlo); la version del 27 de diciembre de 2026 devuelve los resultados de herramientas en el formato propio del modelo y conserva las etiquetas de herramienta en las respuestas.
- Razonamiento multi-paso propio de la familia Granite 4.2 (capacidades concretas no detalladas en la informacion disponible).
- Capacidades multilingues: no disponibles.
- Sin soporte de vision ni audio segun la informacion proporcionada.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: sirve el modelo en un unico chip Blackhole P150 con 65,2 W y un servidor compatible con OpenAI, util para laboratorios que quieren evaluar aceleradores alternativos a GPU con una API ya conocida.
- Integracion con agentes de codigo: el flujo documentado permite que un agente ejecute `tt-model pull` y `tt-model serve` y verifique con `tt-model check "Say hello in one sentence."` y `tt-model check --tools`; el modelo soporta tool calling, requisito basico para agentes.
- Prototipado de aplicaciones de razonamiento: para tareas que no requieren concurrencia ni ventanas largas, el modo `enable_thinking` aporta una cadena de razonamiento opcional sin cambiar el binario ni la configuracion del servidor.
- Laboratorio de cuantizacion: al ser una cuantizacion `bfp4` de un modelo de 30B con 17,66 GB de pesos, sirve para comparar la calidad de la cuantizacion frente al modelo original usando las metricas de divergencia KL y exactitud de respuestas publicadas en el repositorio de pesos.
- Demostraciones en ferias y entornos aislados: un equipo de 4 chips p300c en formato QuietBox 2 con 180 W TDP y 183,7 W medidos en inferencia resulta viable para mostrar inferencia de 30B sin infraestructura de centro de datos.
- Evaluacion de tool calling en produccion: la combinacion de servidor OpenAI-compatible y soporte de herramientas permite sustituir en pruebas un backend GPU por uno en Blackhole sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de inferencia del bundle, medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`) con ISL 512, OSL 128 y 1 usuario:

| Perfil | Chips | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Potencia (W) | J/tok | Notas |
|---|---|---:|---:|---:|---:|---:|---|
| p150 | 1 | 382,7 | 1.338,0 | 10,20 | 65,2 | 6,410 | bfp4; a d4096: 9,80 tg |
| p300 | 2 | 268,7 | 1.905,2 | 13,38 | 103,4 | 7,772 | bfp4-packed; a d4096: 12,73 tg |
| p300x2 | 4 | 266,0 | 1.924,9 | 14,16 | 183,7 | 13,030 | bfp4-packed; a d4096: 13,44 tg |

Las metricas de calidad de la cuantizacion (divergencia KL y exactitud de answer-check) se remiten al repositorio `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` y no estan cuantificadas en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Linux x86_64 con un acelerador Tenstorrent Blackhole `P150` como minimo, y TT-KMD >= 2.11; el bundle provisiona SFPI 7.96.0 en el venv si es necesario.
- Configuraciones escalables: p150 (1 chip), p300 (2 chips) y p300x2 (4 chips, por ejemplo un QuietBox 2 con 4x Blackhole p300c).
- No cabe en GPU consumer: el requisito es el acelerador Blackhole, no VRAM de GPU.
- Arranque: `tt-model pull Xylolabs/granite-4.2-30b-tt-model --with-weights` descarga el bundle y los 17,66 GB de pesos; `tt-model serve ... --port 20000` levanta el servidor.
- Despliegue: mediante `tt-model-manager` y el servidor HTTP OpenAI-compatible incluido; la informacion no menciona soporte de vLLM, llama.cpp, Ollama ni TGI pese a que la etiqueta `vllm` aparece en los tags.
- Rendimiento: 10,20 tokens/s (p150), 13,38 (p300) y 14,16 (p300x2) con ISL 512/OSL 128 y un usuario; TTFT de 382,7/268,7/266,0 ms y consumo de 65,2/103,4/183,7 W.
- Latencia inicial: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-tt-model (este bundle) | 30B (bfp4) | 4.224 tokens en servidor | Apache-2.0 | 1-4 chips Blackhole | Hugging Face, 0 descargas, 0 likes |
| ibm-granite/granite-4.2-30b | 30B | No disponible | Apache-2.0 | GPU | Repositorio oficial de IBM en Hugging Face |
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix | 30B (bfp4-packed) | No disponible | Apache-2.0 | Blackhole | Repositorio de pesos en Hugging Face |
| Otros modelos de ~30B de codigo abierto (p. ej. rangos Qwen o Llama) | ~30B | No disponible | No disponible | GPU | No evaluado en la informacion proporcionada |

La comparativa se limita al ecosistema Granite y a los activos de Xylolabs: no hay datos de contexto, rendimiento ni licencia de modelos de otros fabricantes en la informacion disponible que permitan una tabla homogenea.

## Limitaciones y advertencias

- Servidor de peticion unica: `max_num_seqs = 1`, no apto para cargas concurrentes en produccion.
- Ventana de contexto muy reducida en el servidor: `max_model_len = 4224` tokens, muy por debajo de lo habitual en modelos de 30B.
- La primera ejecucion compila kernels TT-NN por cada longitud de prompt en `.tt-cache`, con latencia inicial elevada.
- El modo de razonamiento esta desactivado por defecto; si se necesita hay que enviar `"chat_template_kwargs": {"enable_thinking": true}` en cada peticion.
- Cualquier cambio de bundle exige volver a descargarlo (`tt-model pull` de nuevo con `--with-weights`).
- Es un proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia: scripts y manifiesto Apache-2.0; pesos bajo la licencia del modelo base `ibm-granite/granite-4.2-30b` (apache-2.0), por lo que el uso comercial esta permitido con las condiciones habituales de Apache-2.0.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion proporcionada; al tratarse de una cuantizacion de 4 bits, cabe esperar degradacion de calidad frente a los pesos originales, aunque no se cuantifica en la ficha.
- Idiomas soportados no disponibles: no se puede asumir cobertura mas alla del ingles sin verificar.
- El identificador del repositorio aparece como `Xylolabs/granite-4.2-30b-tt-model`, mientras que tags como `tt-model-cache`, `tt-model-catalog` y `tt-model-manager` sugieren una distribucion gestionada por herramienta; conviene verificar la ruta exacta al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-tt-model
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de pesos: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Runner: https://github.com/XylolabsInc/tensix-runner
- Gestionador de modelos: https://github.com/tenstorrent/tt-model-manager
- Cuantizacion bfp4: https://github.com/XylolabsInc/tensix-bfp-gptq
- Recursos graficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
