# Xylolabs/Ornith-1.5-35B-A3B-tt-model

## Resumen

Ornith-1.5-35B-A3B-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo base Ornith-1.5-35B-A3B (de ornith-ai) sobre hardware Tenstorrent Blackhole, concretamente sobre un chip P150 o configuraciones multi-chip P300 y P300x2. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, tal como indica su denominacion A3B.

El artefacto publicado no contiene pesos nuevos entrenados por Xylolabs, sino un bundle de scripts, servidor compatible con la API de OpenAI y configuracion de inferencia que carga los pesos cuantizados en formato bfp4 (block floating point de 4 bits) desde el repositorio Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix, con un tamano empaquetado de 21,24 GB. El objetivo es permitir la inferencia local del modelo sobre aceleradores Tenstorrent usando tensix-runner, tensix-kernels y ttnn 0.83.0.

Su relevancia es acotada pero practica: demuestra la ejecucion de un MoE de 35B en un unico chip Blackhole de 32 GB GDDR6 con cuantizacion de 4 bits y un servidor HTTP compatible con OpenAI, lo que abre la puerta a despliegues en entornos donde no se quiere depender de GPUs de NVIDIA. El contexto por defecto en el servidor es de 4.224 tokens y el soporte de multiple concurrencia es limitado (max_num_seqs: 1). El proyecto no esta afiliado ni respaldado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la denominacion del modelo base y las etiquetas (moe) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (indicado por el sufijo A3B) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor; no disponible la longitud maxima del modelo base |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits, empaquetado como text-bfp4-packed) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos; Apache-2.0 para los scripts del bundle y el servidor |
| Formato de pesos | Pesos bfp4 empaquetados (text-bfp4-packed, 21,24 GB), cargados desde Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer con arquitectura Mixture of Experts de 35.000 millones de parametros totales y unos 3.000 millones activos por token. Esta publicacion de Xylolabs no entrena ni ajusta el modelo: empaqueta los pesos del modelo base en formato bfp4 (block floating point de 4 bits) y proporciona los kernels y el servidor necesarios para ejecutarlo sobre Tenstorrent Blackhole mediante tensix-runner, tensix-kernels y ttnn 0.83.0. La cuantizacion bfp4 reduce el peso total a 21,24 GB, lo que permite que el modelo quepa en un unico chip Blackhole con 32 GB de GDDR6.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO. El bundle destaca por su integracion de bajo nivel con el hardware Tenstorrent: empaquetado local de caches MoE en el primer arranque, compilacion de kernels TT-NN por longitud de prompt y soporte de modo "thinking" desactivable por defecto, que se habilita con enable_thinking en la plantilla de chat (etiquetas think). No se menciona decodificacion especulativa; las metricas publicadas indican decodificacion plana sin MTP.

## Capacidades

- Generacion de texto con arquitectura MoE de 35B totales y 3B activos, orientada a inferencia de texto en un entorno local.
- Soporte de tool calling y function calling: el servidor incluye un comando de comprobacion dedicado (tt-model check --tools) y, en la ultima version, conserva los tipos de los argumentos en las llamadas a herramientas.
- Modo de razonamiento ("thinking") desactivable: por defecto esta apagado y se activa mediante chat_template_kwargs con enable_thinking a true.
- Servidor HTTP compatible con la API de OpenAI, lo que facilita integrarlo con clientes y frameworks existentes de tipo vLLM o librerias de agentes.
- Soporte de streaming de respuestas, con tratamiento especifico de listas y ocultacion de cadenas de parada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.
- Capacidades de agente multi-paso: no se detallan explicitamente mas alla del soporte de tool calling.

## Casos de uso

- Inferencia local de un MoE de 35B en un unico chip Tenstorrent: el bundle permite desplegar un modelo de 35B con cuantizacion bfp4 en 21,24 GB sobre un chip Blackhole P150 de 32 GB, evitando GPUs NVIDIA y manteniendo los datos en local.
- Asistente de codigo en entornos de desarrollo internos: el soporte de tool calling y el servidor compatible con OpenAI permiten integrar el modelo en extensiones y agentes de programacion que llaman a funciones externas, como ejecucion de tests o lectura de ficheros.
- Automatizacion de atencion al cliente con contexto acotado: con 4.224 tokens por defecto, el modelo es adecuado para conversaciones de varios turnos de alcance medio, siempre que el historial se recorte o resuma por debajo de ese limite.
- Experimentacion en investigacion de cuantizacion y hardware: el repositorio documenta el flujo de empaquetado bfp4, caches MoE y compilacion de kernels TT-NN, lo que lo hace util como referencia para replicar el pipeline de cuantizacion en otros modelos.
- Generacion de texto en modo "thinking" para tareas de razonamiento: activando enable_thinking en la peticion se puede obtener un modo de razonamiento para problemas que requieren pasos intermedios, aunque sin datos de benchmarks no se puede cuantificar la mejora.
- Evaluacion comparativa de rendimiento en Blackhole: las metricas publicadas (TTFT, throughput prefil l y decodificacion, vatios) permiten usar el bundle como banco de pruebas para comparar configuraciones de 1, 2 y 4 chips en un entorno Tipo QuietBox 2.
- Despliegue en entornos con multiples usuarios de baja concurrencia: con max_num_seqs limitado a 1, es mas adecuado para uso individual o colas serializadas que para alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

Lo que si se publica es rendimiento de inferencia en hardware Blackhole (p300c, TT-QuietBox 2, 180 W TDP, batch 1, decodificacion plana sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 1 | 265,7 ms | 1.926,8 tok/s | 73,79 tok/s | 63,7 W | 0,796 |
| p300 (2 chips) | 512 | 128 | 1 | 207,7 ms | 2.465,2 tok/s | 86,86 tok/s | 106,4 W | 1,106 |
| p300x2 (4 chips) | 512 | 128 | 1 | 180,4 ms | 2.837,6 tok/s | 95,27 tok/s | 185,7 W | 1,722 |

Se incluyen menciones a resultados con d4096 (71,62; 85,50 y 93,54 tok/s respectivamente), aunque no se detalla el significado exacto de esa variante.

## Requisitos de hardware

- Requiere Linux x86_64, un chip Tenstorrent Blackhole (P150 con 32 GB de GDDR6) y TT-KMD en version 2.11 o superior.
- Configuraciones soportadas: P150 (1 chip), P300 (2 chips) y P300x2 (4 chips). Los 21,24 GB de pesos bfp4 caben en un unico chip Blackhole de 32 GB.
- No se ejecuta sobre GPUs de NVIDIA u otras marcas: se basa en tensix-runner, tensix-kernels y ttnn 0.83.0, por lo que no hay opciones de despliegue en vLLM clasico, llama.cpp, Ollama o TGI.
- Instalacion y gestion mediante el gestor tt-model (tt-model pull, tt-model serve, tt-model check, tt-model stop) del repositorio tenstorrent/tt-model-manager.
- Dependencias del bundle: SFPI 7.96.0 (se provisiona en el venv del bundle si hace falta) y commits fijados de tensix-runner y tensix-kernels.
- El primer arranque empaqueta caches MoE locales y compila kernels TT-NN por longitud de prompt, con lo que la primera peticion tarda mas.
- Rendimiento esperado (batch 1, ISL 512, OSL 128): entre 73,79 y 95,27 tok/s de generacion segun numero de chips; TTFT de 180 a 266 ms; consumo de 63,7 a 185,7 W.
- Concurrencia: max_num_seqs configurado a 1, es decir, una peticion en vuelo a la vez.
- No cabe en GPUs de consumo al uso (RTX 4090, etc.) porque el backend no las soporta.

## Comparativa con modelos similares

| Aspecto | Ornith-1.5-35B-A3B-tt-model | Ornith-1.5-35B-A3B (base) | Modelos MoE 30-35B en GPU | Modelos MoE grandes en Tenstorrent |
|---|---|---|---|---|
| Parametros totales | 35B (aprox.) | 35B (aprox.) | No disponible | No disponible |
| Parametros activos | 3B (aprox.) | 3B (aprox.) | No disponible | No disponible |
| Contexto | 4.224 tokens por defecto en el servidor | No disponible | No disponible | No disponible |
| Hardware | Tenstorrent Blackhole P150/P300/P300x2 | GPU/CPU generico(1) | GPU NVIDIA/AMD | Blackhole |
| Cuantizacion | bfp4 empaquetado (21,24 GB) | Original del modelo base | bfp4/FP8/INT4 segun backend | bfp4 |
| Licencia | MIT (pesos), Apache-2.0 (bundle) | No disponible en la informacion proporcionada | No disponible | No disponible |
| API | HTTP compatible OpenAI via ttnn 0.83.0 | No disponible | vLLM, TGI, etc. | Paquetes tt-model |

(1) El modelo base se publica en Hugging Face como un modelo de generacion de texto; su backend de ejecucion original no se detalla en la informacion suministrada. No hay datos de benchmarks que permitan comparar calidad frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados: no se puede verificar la calidad del modelo base frente a alternativas de 35B MoE.
- Contexto por defecto de solo 4.224 tokens; no se indica cual es el contexto maximo nativo del modelo base.
- Concurrencia limitada a max_num_seqs igual a 1: no es apto para cargas de produccion con multiples usuarios simultaneos.
- Depende de hardware especifico: chip Tenstorrent Blackhole, kernel KMD 2.11 o superior y Linux x86_64. No hay soporte para GPU ni para macOS/Windows.
- Cuantizacion agresiva (bfp4): es esperable cierta degradacion de calidad respecto a pesos en precision completa o FP8, aunque no se proporcionan mediciones al respecto.
- Capacidades multilingues, sesgos y riesgo de alucinacion del modelo base no estan documentados; al ser una inferencia de texto sin datos de entrenamiento publicos, el riesgo de alucinacion no puede acotarse con datos.
- Licencia: los scripts del bundle y el servidor son Apache-2.0 (Copyright 2026 Jiyong Youn y Xylolabs Inc.); los pesos conservan la licencia upstream MIT (fichero LICENSE-MODEL). Las etiquetas son compatibles con uso comercial, pero conviene revisar los ficheros de licencia de los pesos originales.
- Proyecto comunitario independiente: no esta afiliado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El primer arranque implica empaquetado de caches MoE y compilacion de kernels TT-NN, lo que aumenta la latencia inicial y el tiempo de preparacion.
- Las metricas de rendimiento proporcionadas son a batch 1 y sin decodificacion especulativa (MTP), por lo que no representan escenarios de mayor carga.
- El modelo se publico el 20 de diciembre de 2026 y se actualizo el 29 de diciembre de 2026; las etiquetas de version en el changelog indican una iteracion muy reciente con cambios de comportamiento en tool calling y streaming. Conviene fijar las versiones del bundle en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-tt-model/
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos e informacion de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
