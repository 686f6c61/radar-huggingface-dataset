# Xylolabs/Aion-1.0-Instruct-2.3B-tt-model

## Resumen

Aion-1.0-Instruct-2.3B-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo instructivo microsoft/Aion-1.0-Instruct-2.3B (2.3B parametros) sobre un chip Tenstorrent Blackhole P150. No es un modelo entrenado desde cero, sino una adaptacion del checkpoint base de Microsoft al stack de Tenstorrent mediante cuantizacion BFP8 y kernels especificos (tensix-runner y tensix-kernels) sobre ttnn 0.83.0.

El bundle incluye scripts de instalacion, un manifiesto y un servidor HTTP compatible con la API de OpenAI, gestionado por la herramienta tt-model-manager de Tenstorrent. Su relevancia radica en que demuestra inferencia de un modelo instructivo con soporte de tool calling sobre aceleradores RISC-V propietarios de Tenstorrent, una alternativa en hardware de IA distinta de GPU convencionales.

El checkpoint pesa 4.59 GB en formato BFP8, con un max_model_len configurado en 4224 tokens y un rendimiento medido de 108.29 tok/s de generacion (111.48 tok/s en 512 tokens nuevos) y 8,524.6 tok/s de prefill en un chip Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de microsoft/Aion-1.0-Instruct-2.3B); detalles internos no disponibles |
| Parametros totales | 2.3B (segun identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len` en el servidor) |
| Tipos de cuantizacion | BFP8 (block floating point de 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos, `LICENSE-MODEL`); scripts y manifiesto Apache-2.0 |
| Formato de pesos | BFP8 en el repositorio Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix (4.59 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/Aion-1.0-Instruct-2.3B, un transformer de 2.3B parametros afinado para instrucciones. La ficha no proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

La capa de adaptacion de Xylolabs consiste en una cuantizacion a BFP8 (block floating point de 8 bits) y su ejecucion mediante tensix-runner y tensix-kernels sobre la pila ttnn 0.83.0, con SFPI 7.96.0 provisto por el instalador. El resultado es un servidor OpenAI-compatible con `max_num_seqs = 1` (una sola peticion simultanea) y compilacion previa de los kernels TT-NN en el primer arranque; los arranques posteriores tardan unos 24 segundos en 4 nucleos de un Ryzen 9 9950X. El changelog del 30-12-2026 menciona correcciones en la conservacion de tipos de argumentos en tool calls y en el stream de listas y ocultacion de secuencias de parada.

## Capacidades

- Generacion de texto instructiva en un modelo de 2.3B parametros.
- Soporte de tool calling / function calling, con verificacion mediante `tt-model check --tools` y conservacion de tipos de argumentos en las llamadas.
- Streaming de respuestas con manejo de listas y ocultacion de cadenas de parada.
- API HTTP compatible con OpenAI, lo que facilita la integracion con clientes existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito, vision, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: despliegue de un modelo instructivo en un chip Blackhole P150 sin GPU NVIDIA, util para entornos que ya disponen de QuietBox 2 o aceleradores Tenstorrent y quieren validar carga de trabajo de texto.
- Asistentes de texto con presupuesto de contexto corto: tareas de resumen, clasificacion y respuesta a preguntas en prompts de hasta 4224 tokens, donde el rendimiento de 108 tok/s de generacion resulta suficiente para uso interactivo de un unico usuario.
- Agentes simples con tool calling: el soporte de `max_num_seqs = 1` y la API OpenAI permiten prototipar agentes en un paso que invocan herramientas (consulta a APIs, ejecucion de funciones locales) sin batching concurrente.
- Validacion de pipelines CI para kernels Tenstorrent: el bundle con `tt-model check` y `tt-model serve` sirve como prueba de humo reproducible para verificar instalacion, compilacion de kernels y correccion de tool calls tras cambios de ttnn o TT-KMD.
- Prototipos de asistentes de atencion al cliente en entornos de un solo usuario: con 4224 tokens de contexto se cubren conversaciones breves multi-turno; el limite de una peticion simultanea lo hace adecuado solo para pruebas o despliegues muy pequenos.
- Investigacion en cuantizacion BFP8: el repositorio permite evaluar el impacto de block floating point en un modelo instructivo de 2.3B frente a precision completa, usando las metricas de rendimiento publicadas.

## Benchmarks y rendimiento

La ficha del autor no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones de inferencia en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Generacion (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 60.1 | 8,524.6 | 108.29 | 57.9 | 0.520 | Un chip BFP8; 111.48 tok/s en 512 tokens nuevos |

Los resultados de accuracy se remiten al repositorio Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix, pero no se detallan en la informacion disponible.

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole P150 (Linux x86_64, TT-KMD >= 2.11). No se ha disenado para GPU convencionales, por lo que la VRAM de GPU no aplica.
- Memoria de pesos: 4.59 GB en BFP8, cargados en el dispositivo.
- Ultima prueba publicada: QuietBox 2 con 4x Blackhole p300c, 180 W TDP; el perfil activo usa 1 chip (p150).
- Software: tt-model-manager, ttnn 0.83.0, SFPI 7.96.0 (provisto por `install.sh`), tensix-runner y tensix-kernels con commits fijados.
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000` (servidor OpenAI-compatible), `tt-model check` para validacion.
- Rendimiento: TTFT de 60.1 ms con ISL 512, prefill de 8,524.6 tok/s, generacion de 108.29 tok/s (111.48 tok/s en tramos de 512 tokens) y 57.9 W en el perfil p150.
- Limitacion de concurrencia: `max_num_seqs = 1`, una unica peticion simultanea.
- Arranque: primera ejecucion compila kernels TT-NN; arranques posteriores en torno a 24 s en 4 nucleos de Ryzen 9 9950X.
- No cabe en GPU de consumo convencional: depende de hardware Tenstorrent. No hay informacion sobre ejecucion con llama.cpp, vLLM o Ollama (vLLM aparece solo como tag del repositorio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Hardware objetivo |
|---|---:|---:|---|---|---|
| Aion-1.0-Instruct-2.3B-tt-model | 2.3B | 4224 | 108.29 tok/s gen, 8,524.6 tok/s prefill en Blackhole P150 | MIT (pesos) / Apache-2.0 (scripts) | Tenstorrent Blackhole |
| microsoft/Aion-1.0-Instruct-2.3B | 2.3B | no disponible | no disponible | MIT | GPU convencional (segun modelo base) |
| Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix | 2.3B | no disponible | remite a metricas de accuracy no detalladas | MIT | Tenstorrent Blackhole |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (modelos instructivos de 2-3B portados a aceleradores Tenstorrent).

## Limitaciones y advertencias

- El servidor limita a `max_num_seqs = 1`: no admite concurrencia, por lo que no es adecuado para despliegues multiusuario productivos sin cambios adicionales.
- Contexto maximo de 4224 tokens, notablemente inferior al de modelos contemporaneos; restringe tareas de razonamiento largo o documentos extensos.
- Dependencia estricta de hardware Tenstorrent Blackhole P150, Linux x86_64, TT-KMD >= 2.11 y ttnn 0.83.0; no es portable a GPU sin emplear el modelo base.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., segun el propio autor.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de calidad publicadas en la ficha; el riesgo de alucinacion de un modelo de 2.3B no cuantificado debe considerarse alto en tareas criticas.
- La cuantizacion BFP8 puede degradar la precision frente al checkpoint original en tareas sensibles; no se publican comparativas de accuracy en esta ficha.
- Los scripts y el manifiesto son Apache-2.0, pero los pesos siguen la licencia MIT del modelo base; cualquier redistribucion debe conservar `LICENSE-MODEL`.
- El changelog muestra correcciones recientes (30-12-2026) en streaming y tool calls; conviene fijar la version del bundle antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-tt-model
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-Tenstorrent-Tensix
- Guia de ejecucion (model zoo): https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets y scripts): https://github.com/XylolabsInc/tensix-bfp-gptq
