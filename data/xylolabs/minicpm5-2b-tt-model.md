# Xylolabs/MiniCPM5-2B-tt-model

## Resumen

MiniCPM5-2B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de lenguaje openbmb/MiniCPM5-2B sobre aceleradores Tenstorrent Blackhole P150 mediante el stack tensix-runner, tensix-kernels y ttnn 0.83.0. No es un modelo nuevo: es una adaptacion de inferencia con pesos cuantizados en bfp8 (formato de bloque de punto flotante de 8 bits propio de la arquitectura Tensix) y un servidor HTTP compatible con la API de OpenAI.

El modelo base, MiniCPM5-2B, es un transformer denso de aproximadamente 2.000 millones de parametros desarrollado por OpenBMB, orientado a generacion de texto y razonamiento con un presupuesto de contexto reducido en esta configuracion (max_model_len = 4224). La relevancia de esta ficha radica en que demuestra la portabilidad de un LLM de tamano medio a hardware no-GPU de Tenstorrent, con metricas de rendimiento publicadas sobre un QuietBox 2 (4x Blackhole p300c, 180 W TDP).

El paquete incluye scripts y manifiesto Apache-2.0, y los pesos siguen la licencia Apache-2.0 del modelo base. Es un proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base openbmb/MiniCPM5-2B) |
| Parametros totales | ~2.000 millones (2B, segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.224 tokens (max_model_len = 4224 en el servidor) |
| Tipos de cuantizacion | bfp8 (block floating point 8 bits, formato Tensix); pesos en bfp8/ de 3,19 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts, manifiesto y pesos) |
| Formato de pesos | bfp8 (carpeta bfp8/, 3,19 GB, commit 15053d9d55d1); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El componente publicado es un bundle de inferencia, no un entrenamiento nuevo. El modelo subyacente es openbmb/MiniCPM5-2B, un transformer denso de ~2B parametros. Sobre el se aplica cuantizacion bfp8 (block floating point de 8 bits) para ejecutarse en los nucleos Tensix de Blackhole P150, con kernels compilados por TT-NN (ttnn 0.83.0) y un servidor HTTP compatible con OpenAI gestionado por tt-model-manager.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable de este paquete es la compilacion de kernels TT-NN por longitud de prompt en una cache (.tt-cache) durante el primer arranque, y la integracion con el catalogo tt-model-cache/tt-model-catalog.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling: el README incluye el comando `tt-model check --tools` para verificar function calling.
- Razonamiento y generacion de codigo heredados del modelo base MiniCPM5-2B (no se detallan capacidades especificas en la informacion).
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades de vision o audio: no disponible; el pipeline es text-generation.
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion en hardware Tenstorrent Blackhole P150 (1 chip), con soporte de QuietBox 2 (4x Blackhole p300c).

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un LLM de 2B en un chip Blackhole P150 usando `tt-model pull` y `tt-model serve`, util para entornos con aceleradores Tensix en lugar de GPU.
- Servidor local compatible con OpenAI: exponer el modelo en el puerto 20000 y consumirlo desde clientes que hablan el protocolo OpenAI, sin adaptar el codigo de aplicacion.
- Prototipado de agentes con tool calling: verificar y usar function calling mediante `tt-model check --tools` en flujos de agente de un solo paso.
- Inferencia de baja potencia: el perfil p150 consume 66,8 W con 1 usuario, adecuado para despliegues con restricciones termicas o energeticas (QuietBox 2, 180 W TDP por chip p300c).
- Evaluacion comparativa de cuantizacion bfp8: medir divergencia KL y precision de respuestas frente al modelo base, segun indica el README (en el repo de pesos Tenstorrent-Tensix).
- Generacion de texto en entornos air-gapped o de laboratorio: el bundle incluye install.sh que provisiona SFPI 7.96.0 en un venv local, facilitando instalaciones reproducibles.
- Pruebas de integracion CI con `tt-model check "Say hello in one sentence."` para validar el despliegue tras cambios de version de ttnn.

## Benchmarks y rendimiento

Rendimiento de inferencia publicado en el README (perfil p150, 1 chip bfp8, medido en QuietBox 2 con 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 70,7 | 7.245,7 | 124,49 | 66,8 | 0,504 | 1-chip bfp8 (d4096: 104,76) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El README remite al repo Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix para divergencia KL y precision de answer-check.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole P150 (1 chip) como minimo; tambien medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP).
- Requiere Linux x86_64, TT-KMD >= 2.11 y tt-model-manager (`tt-model`).
- Pesos bfp8 de 3,19 GB, lo que reduce el footprint frente a pesos FP16.
- No cabe en GPU consumer: el despliegue es especifico para hardware Tensix, no para CUDA.
- Opciones de despliegue: tt-model-manager (`tt-model pull/serve/check/stop`), servidor HTTP OpenAI-compatible en el puerto 20000; ttnn 0.83.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI (la etiqueta vllm aparece en los tags pero no se detalla su uso).
- Latencia y throughput: TTFT 70,7 ms, prefill 7.245,7 tok/s y decode 124,49 tok/s con ISL 512 y OSL 128 para 1 usuario; 66,8 W y 0,504 J/tok.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo base openbmb/MiniCPM5-2B (~2B, Apache-2.0) es la alternativa directa en GPU, pero no hay cifras de rendimiento de esta ficha para comparar. Otras alternativas de ~2B (por ejemplo, modelos densos de 1-3B con licencias permisivas) no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Servidor HTTP de una sola peticion: `max_num_seqs = 1`, sin batching concurrente.
- Contexto limitado a 4.224 tokens (`max_model_len = 4224`), inferior al de muchos modelos de su categoria.
- El primer lanzamiento compila kernels TT-NN por longitud de prompt en `.tt-cache`, con coste de arranque.
- Dependencia fuerte de versiones: TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 y Linux x86_64; cambios de version pueden romper el bundle.
- Hardware especifico Tenstorrent Blackhole; no es portable a GPU sin usar el modelo base.
- Riesgo de alucinacion y sesgos del modelo base MiniCPM5-2B: no se documentan en la informacion disponible.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial, pero los scripts y manifiesto son Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.; los pesos siguen la licencia de openbmb/MiniCPM5-2B.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sin descargas ni likes registrados en el momento de la ficha (0/0), lo que indica bajo nivel de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
