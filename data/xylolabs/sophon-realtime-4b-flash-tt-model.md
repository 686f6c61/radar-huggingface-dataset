# Xylolabs/Sophon-Realtime-4B-Flash-tt-model

## Resumen

Sophon-Realtime-4B-Flash-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de generacion de texto adventists-ai/Sophon-Realtime-4B-Flash sobre hardware Tenstorrent Blackhole, en concreto un chip P150 o configuraciones multi-chip como p300 y p300x2. No se trata de un modelo entrenado desde cero, sino de una adaptacion cuantizada a bfp8 del modelo base de 4.000 millones de parametros, acompanada de scripts de instalacion, manifiesto y un servidor HTTP compatible con la API de OpenAI.

La relevancia de este lanzamiento reside en que demuestra inferencia de un LLM de 4B en aceleradores Tensix (Blackhole) mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0. El bundle carga pesos de 8,06 GB en formato bfp8 desde el repositorio Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix y expone un servidor con soporte de tool calling verificable mediante el comando `tt-model check --tools`.

La ficha se centra en el paquete publicado, ya que la model card no detalla la arquitectura interna del modelo base ni datos de entrenamiento. Todos los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de generacion de texto; el paquete es una adaptacion bfp8 para Tenstorrent Blackhole) |
| Parametros totales | 4B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (Block Floating Point de 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle); pesos sujetos a la licencia del modelo base, tambien Apache-2.0 |
| Formato de pesos | bfp8 (directorio `bfp8/`, 8,06 GB); no se indica si hay safetensors o GGUF |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base Sophon-Realtime-4B-Flash (tipo de transformer, atencion, capas, dimensiones ocultas) ni sobre sus datos de entrenamiento, regimen de ajuste (RLHF, DPO) o innovaciones tecnicas. El nombre sugiere un modelo orientado a interacciones en tiempo real, pero no se documenta en detalle.

Lo que si se documenta es la adaptacion para hardware Tenstorrent: los pesos se convierten a bfp8 y se ejecutan sobre ttnn 0.83.0 con los kernels de tensix-kernels y el runtime tensix-runner. El bundle incluye scripts de instalacion que compilan kernels TT-NN por longitud de prompt en la cache `.tt-cache` durante el primer arranque, lo que implica un coste inicial de compilacion. El servidor expone una API compatible con OpenAI y soporta tool calling.

## Capacidades

- Generacion de texto autoregresiva.
- Soporte de tool calling / function calling (verificable con `tt-model check --tools`).
- Servidor HTTP compatible con la API de OpenAI.
- Razonamiento multi-turno limitado por la ventana de contexto de 4224 tokens.
- Capacidades multilingues: no documentadas.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Prototipado e investigacion en hardware Tenstorrent: el bundle permite evaluar un LLM de 4B sobre Blackhole P150 sin reescribir el stack de inferencia, usando `tt-model pull` y `tt-model serve`.
- Asistentes conversacionales de baja latencia en entornos edge: con TTFT de 104,2 ms y 84,97 tokens/s en P150 para ISL 512/OSL 128, encaja en aplicaciones de respuesta rapida con contexto moderado.
- Automatizacion de agentes con tool calling: el servidor compatible con OpenAI y el soporte de herramientas permiten integrar el modelo en flujos que consultan APIs externas.
- Generacion de texto en entornos con restricciones de consumo: 72,5 W en P150 y hasta 223,7 W en p300x2, con metricas de energia por token de 0,822 a 1,554 J/tok.
- Escenarios de inferencia con un solo usuario concurrente: el servidor usa `max_num_seqs = 1`, por lo que es adecuado para prototipos interactivos, no para batching de alto rendimiento.
- Evaluacion comparativa de cuantizacion: el paquete permite medir divergencia KL y precision de respuestas frente al modelo original usando los scripts y referencias del repositorio Tenstorrent-Tensix.

## Benchmarks y rendimiento

La model card publica metricas de rendimiento de inferencia (no benchmarks de calidad tipo MMLU o HumanEval). Se presentan tal cual:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 104,2 | 4.914,5 | 84,97 | 72,5 | 0,822 | 1 chip bfp8 (d4096: 71,73) |
| p300 | 512 | 128 | 1 | 78,3 | 6.537,0 | 122,58 | 136,8 | 1,018 | 2 chips bfp8 (d4096: 102,70) |
| p300x2 | 512 | 128 | 1 | 69,6 | 7.355,5 | 131,92 | 223,7 | 1,554 | 4 chips bfp8 (d4096: 114,32) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). Para divergencia KL y precision de respuestas se remite al repositorio Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Linux x86_64 con chip Tenstorrent Blackhole P150; TT-KMD >= 2.11; ttnn 0.83.0.
- Configuraciones soportadas: 1 chip (p150), 2 chips (p300), 4 chips (p300x2, QuietBox 2 con 4x p300c y 180 W TDP).
- Consumo: 72,5 W (p150), 136,8 W (p300), 223,7 W (p300x2).
- Peso en disco de los pesos bfp8: 8,06 GB.
- Compilacion inicial de kernels TT-NN por longitud de prompt en `.tt-cache`.
- No aplica a GPU convencionales (NVIDIA, AMD) ni a consumer GPU; el despliegue esta orientado exclusivamente a Blackhole.
- Despliegue mediante tt-model-manager: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI (la etiqueta `vllm` aparece en los tags, pero el README no detalla ese camino).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-tt-model | 4B (segun nombre) | 4224 | Blackhole P150 / p300 / p300x2 | Apache-2.0 | HF (Xylolabs) |
| adventists-ai/Sophon-Realtime-4B-Flash | 4B (segun nombre) | no disponible | GPU convencional (no documentado) | Apache-2.0 | HF |
| Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix | 4B (segun nombre) | no disponible | Blackhole | Apache-2.0 (pesos sujetos al modelo base) | HF |

No se dispone de datos de rendimiento de modelos comparables de terceros en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`): no apto para cargas con varios usuarios simultaneos sin arquitectura externa de colas.
- Ventana de contexto limitada a 4224 tokens: restringe conversaciones largas y documentos extensos.
- Primer arranque con compilacion de kernels TT-NN por longitud de prompt; la latencia inicial puede ser alta.
- Dependencia estricta de versiones: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0 y SFPI 7.96.0.
- No es un proyecto oficial de Tenstorrent: la model card lo declara proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Idiomas soportados no documentados; riesgo de comportamiento deficiente en castellano u otros idiomas no verificados.
- No se documentan sesgos, tasas de alucinacion ni datos de entrenamiento; conviene validar la calidad frente al modelo base antes de produccion.
- La licencia Apache-2.0 del bundle cubre scripts y manifiesto; los pesos siguen la licencia del modelo base adventists-ai/Sophon-Realtime-4B-Flash (Apache-2.0), por lo que el uso comercial esta permitido sujeto a los terminos de dicha licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-tt-model
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
