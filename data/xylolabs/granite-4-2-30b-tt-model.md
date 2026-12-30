# Xylolabs/granite-4.2-30b-tt-model

## Resumen

Xylolabs/granite-4.2-30b-tt-model es un paquete de despliegue ("tt-model") publicado por Xylolabs que permite ejecutar el modelo de lenguaje ibm-granite/granite-4.2-30b de IBM sobre aceleradores Tenstorrent Blackhole, concretamente en una tarjeta P150 con un solo chip Blackhole. No se trata de un modelo entrenado desde cero, sino de una integración de inferencia que combina scripts de servicio, manifiesto y pesos ya cuantizados en formato bfp4 (block floating point de 4 bits) empaquetado, con un total de 17,66 GB.

El objetivo es habilitar la inferencia local de un modelo de 30.000 millones de parámetros sobre hardware de Tenstorrent sin GPU convencional, mediante la ruta de bajo nivel TT-NN (`ttnn==0.83.0`) y un servidor HTTP compatible con la API de OpenAI. El paquete se apoya en el gestor `tt-model` de Tenstorrent y en el runtime `tensix-runner` de Xylolabs, y carga los pesos desde el repositorio Xylolabs/granite-4.2-30b-Tenstorrent-Tensix.

Es relevante ahora porque demuestra que modelos abiertos de clase 30B con licencia Apache 2.0 pueden servirse en un único chip Blackhole con decodificación de hasta 10,20 tokens por segundo en el perfil p150 y 14,16 tokens por segundo en la configuración de 4 chips p300x2, con un consumo medido entre 65,2 y 183,7 vatios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base ibm-granite/granite-4.2-30b (arquitectura interna del base no detallada en la informacion disponible); empaquetado como tt-model para TT-NN sobre Blackhole |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | 4224 tokens en el servidor de servicio (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4 y bfp4-packed (block floating point de 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle); pesos segun ibm-granite/granite-4.2-30b, tambien Apache-2.0 |
| Formato de pesos | Pesos empaquetados bfp4-packed (17,66 GB, revision `ff99400f244c`), cargados desde Xylolabs/granite-4.2-30b-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El bundle no entrena un modelo nuevo: reutiliza ibm-granite/granite-4.2-30b y lo adapta para ejecutarse sobre la pila TT-NN (`ttnn==0.83.0`) mediante `tensix-runner`, un runtime de Xylolabs que expone un servidor HTTP compatible con la API de OpenAI. Los pesos se almacenan en cuantización bfp4-packed, un formato de bloque de 4 bits pensado para las unidades Tensix de Blackhole, lo que reduce la huella de memoria a 17,66 GB.

En el plan de servicio, el servidor procesa una única secuencia simultánea (`max_num_seqs = 1`) y una longitud máxima de modelo de 4224 tokens. La primera ejecución compila los kernels TT-NN por cada longitud de prompt en el directorio `.tt-cache`, lo que introduce un coste de arranque que amortiza en peticiones posteriores. El modo de razonamiento ("thinking") está desactivado por defecto y se activa por petición mediante `chat_template_kwargs` con `enable_thinking: true`. No se detallan en la información disponible datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto en modo chat, con plantilla conversacional y soporte de streaming de respuestas.
- Modo de razonamiento opcional ("thinking") activable por petición, desactivado por defecto.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`; el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming con tratamiento explícito de listas y ocultación de cadenas de parada en las respuestas transmitidas.
- Servidor HTTP compatible con la API de OpenAI, lo que facilita la integración con clientes existentes.
- Capacidades concretas de razonamiento, código o matemáticas no se documentan específicamente en esta model card; dependen del modelo base ibm-granite/granite-4.2-30b.
- Capacidades multimodales o de audio no disponibles.

## Casos de uso

- Servicio local de chat en servidor propio: se levanta con `tt-model serve ... --port 20000` y expone un endpoint compatible con OpenAI, útil para equipos que quieren conversar con un modelo de 30B sin GPU y con control total de los datos.
- Asistentes con tool calling: el soporte de function calling y la conservación de tipos de argumentos permiten conectar el modelo a APIs internas o bases de datos mediante clientes OpenAI estándar.
- Prototipado de agentes: la activación del modo de razonamiento por petición permite alternar entre respuestas rápidas (sin thinking) y respuestas con pasos intermedios cuando la tarea lo requiera.
- Evaluación de hardware Tenstorrent: el bundle incluye perfiles p150, p300 y p300x2 con métricas de TTFT, tokens por segundo, vatios y julios por token, útil para dimensionar instalaciones con 1, 2 o 4 chips antes de comprar.
- Despliegue en entornos con restricción de consumo: con 65,2 W en perfil p150 y 103,4 W en p300, el modelo encaja en instalaciones con presupuesto energético limitado frente a GPUs de centros de datos.
- Integración en laboratorios de investigación sobre cuantización: al publicarse los pesos en bfp4-packed junto con referencias de divergencia KL y precisión de answer-check en el repositorio de pesos, sirve como banco de pruebas de cuantización de 4 bits sobre Tenstorrent.
- Demostraciones didácticas y talleres: el arranque guiado (`tt-model pull ... --with-weights`, `tt-model check ...`) reduce la barrera para ejecutar un modelo de 30B en hardware no convencional.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con ISL 512, OSL 128 y 1 usuario:

| Perfil | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Consumo (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---|
| p150 | 382,7 | 1.338,0 | 10,20 | 65,2 | 6,410 | 1 chip, bfp4 (d4096: 9,80) |
| p300 | 268,7 | 1.905,2 | 13,38 | 103,4 | 7,772 | 2 chips, bfp4-packed (d4096: 12,73) |
| p300x2 | 266,0 | 1.924,9 | 14,16 | 183,7 | 13,030 | 4 chips, bfp4-packed (d4096: 13,44) |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite al repositorio Xylolabs/granite-4.2-30b-Tenstorrent-Tensix para datos de divergencia KL y precisión de answer-check.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole. El perfil base p150 usa 1 chip Blackhole; p300 usa 2 chips; p300x2 usa 4 chips (QuietBox 2 con 4x Blackhole `p300c`, 180 W TDP).
- Memoria de pesos: 17,66 GB en bfp4-packed, por lo que no cabe en GPUs de consumo y requiere el subsistema de memoria del Blackhole correspondiente.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model` (tt-model-manager de Tenstorrent) y SFPI 7.96.0, que `install.sh` instala automáticamente en el entorno virtual del bundle si falta.
- Despliegue: `tt-model pull Xylolabs/granite-4.2-30b-tt-model --with-weights` y `tt-model serve Xylolabs/granite-4.2-30b-tt-model --port 20000`. No se ofrecen rutas alternativas como vLLM estándar sobre GPU, llama.cpp u Ollama en esta ficha; aunque la etiqueta incluye `vllm`, el servidor descrito es el de TT-NN compatible con la API de OpenAI.
- Latencia y throughput: TTFT de 382,7 ms (p150) a 266,0 ms (p300x2); generación de 10,20 a 14,16 tokens/s por usuario único; prefill de 1.338 a 1.924,9 tokens/s.
- Concurrencia: limitada a `max_num_seqs = 1` y 4224 tokens de contexto por petición.
- Recalentamiento de arranque: la primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, aumentando el tiempo de la primera solicitud.

## Comparativa con modelos similares

No hay en la información proporcionada datos de calidad del modelo base ibm-granite-4.2-30b frente a otros modelos, ni de otros paquetes tt-model comparables. La siguiente tabla recoge únicamente lo verificable en la ficha:

| Aspecto | granite-4.2-30b-tt-model | ibm-granite/granite-4.2-30b | Otras alternativas |
|---|---|---|---|
| Parametros | 30B | 30B | No disponible |
| Formato de pesos | bfp4-packed, 17,66 GB | Pesos del modelo base (formato no detallado) | No disponible |
| Contexto | 4224 tokens en servicio | No disponible en esta ficha | No disponible |
| Hardware | Blackhole P150 / p300 / p300x2 | GPU/CPU convencionales | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible |
| Rendimiento publicado | 10,20 a 14,16 tok/s en 1 usuario | No disponible | No disponible |

## Limitaciones y advertencias

- Restricción de concurrencia: `max_num_seqs = 1` y `max_model_len = 4224` limitan el uso a un usuario por instancia y a contextos cortos frente a los modelos de la familia Granite de contexto amplio.
- Hardware propietario: solo funciona sobre Blackhole con TT-KMD >= 2.11 y `ttnn==0.83.0`; no se puede ejecutar en GPUs NVIDIA o AMD ni en CPU con los scripts incluidos.
- Arranque lento: la compilación de kernels por longitud de prompt en `.tt-cache` implica una primera petición costosa y un directorio de caché que debe gestionarse en despliegues.
- Cuantización de 4 bits: bfp4-packed reduce la precisión numérica; la propia card remite a datos de divergencia KL y answer-check del repositorio de pesos, pero no se han publicado resultados de benchmarks de calidad en esta ficha.
- Modo de razonamiento desactivado por defecto: si no se envía `enable_thinking: true`, el modelo responde sin deliberación interna, lo que afecta a tareas de razonamiento complejo.
- Idiomas soportados: no disponibles en la metadata, lo que impide garantizar soporte multilingüe más allá de lo que ofrezca el modelo base.
- Licencia: Apache-2.0 para scripts, manifiesto y pesos, con uso comercial permitido; aun así, conviene revisar el NOTICE y la licencia del modelo base.
- Proyecto comunitario: la card declara que es un proyecto comunitario independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio recién publicado (creado el 20 de diciembre de 2026) con 0 descargas y 0 likes, lo que implica poca validación externa y un binario propenso a cambios; el changelog del 30 de diciembre de 2026 todavía corrige comportamiento de tool calls y streaming.

## Enlaces

- [Xylolabs/granite-4.2-30b-tt-model en Hugging Face](https://huggingface.co/Xylolabs/granite-4.2-30b-tt-model)
- [Pesos Xylolabs/granite-4.2-30b-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix)
- [Modelo base ibm-granite/granite-4.2-30b](https://huggingface.co/ibm-granite/granite-4.2-30b)
- [Guía de ejecución del Model Zoo](https://modelzoo.xylolabs.com/m/granite-4.2-30b-tt-model/)
- [tenstorrent/tt-model-manager (GitHub)](https://github.com/tenstorrent/tt-model-manager)
- [XylolabsInc/tensix-runner (GitHub)](https://github.com/XylolabsInc/tensix-runner)
- [XylolabsInc/tensix-bfp-gptq (GitHub)](https://github.com/XylolabsInc/tensix-bfp-gptq)
