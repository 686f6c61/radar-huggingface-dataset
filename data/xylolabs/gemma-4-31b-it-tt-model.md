# Xylolabs/gemma-4-31B-it-tt-model

## Resumen

`Xylolabs/gemma-4-31B-it-tt-model` es un paquete de despliegue y cuantizacion para ejecutar el modelo `google/gemma-4-31B-it` sobre aceleradores Tenstorrent Blackhole P300 (dos chips, paralelismo tensorial TP2). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina scripts de instalacion, servidor HTTP compatible con OpenAI y pesos cuantizados en formato bfp4 (4 bits en bloque) mediante GPTQ, cargados desde el repositorio `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix`.

El modelo base es un transformer denso de 31.000 millones de parametros con capacidad de vision en su version original, aunque en este bundle la torre de vision no esta habilitada y el servicio es solo texto. La propuesta de valor es ejecutar un modelo de 31B en hardware no-GPU (ASIC Tensix) con un stack de inferencia basado en `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels`, exponiendo una API compatible con OpenAI para integrarse en pipelines existentes.

Es relevante ahora porque demuestra que el ecosistema de cuantizacion de bajo bit (bfp4) y el tooling de terceros (`tt-model-manager`) permiten portar modelos frontier abiertos a aceleradores alternativos a NVIDIA, con metricas de rendimiento publicadas (26,96 tok/s por usuario en decode, 1.021,8 tok/s en prefill con ISL 512) y un flujo de instalacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `google/gemma-4-31B-it`), cuantizado en bfp4 |
| Parametros totales | 31.000 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits), GPTQ; perfil `bfp4-mlp-packed` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor); pesos con licencia upstream `apache-2.0` |
| Formato de pesos | Pesos cargados desde `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` (commit `859d39e1e8f8`); sin copias almacenadas en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-31B-it`, un transformer denso de 31B parametros de la familia Gemma 4 en su variante instruction-tuned. Este repositorio no entrena ni ajusta el modelo: es un bundle de despliegue que cuantiza los pesos a bfp4 mediante GPTQ (proyecto `tensix-bfp-gptq`) y los ejecuta sobre dos chips Tenstorrent Blackhole P300 en configuracion TP2 (paralelismo tensorial 1x2). El runtime es `ttnn==0.83.0` con kernels propios de Xylolabs (`tensix-runner`, `tensix-kernels`) y decodificacion trazada en modo eager/traced (32/32 operaciones eager-vs-traced segun la model card).

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF/DPO, porque la model card no los incluye y esta ficha no inventa esos datos. La innovacion tecnica destacable de este bundle es la cuantizacion bfp4 con empaquetado de capas MLP (`bfp4-mlp-packed`) para encajar el modelo en la memoria y el ancho de banda de dos Blackhole, junto con la integracion en `tt-model-manager` para pull, serve y check de modelos en hardware Tenstorrent. La decodificacion especulativa (MTP) esta desactivada en las mediciones publicadas ("MTP off").

## Capacidades

- Generacion de texto en modo chat/instruction-tuned, heredada de `google/gemma-4-31B-it`.
- Soporte de tool calling / function calling: la model card incluye un comando de verificacion especifico (`tt-model check --tools`), lo que confirma soporte de llamadas a herramientas en el servidor.
- Razonamiento y matematicas: capacidades del modelo base Gemma 4, aunque no se publican benchmarks en este repositorio.
- Capacidades multilingues: no disponible (la model card no lista idiomas).
- Vision: el modelo base tiene torre de vision, pero en este bundle la vision no esta habilitada ("Text-only serving; the vision tower is not enabled on Blackhole in this bundle").
- Servidor HTTP compatible con OpenAI para integracion directa con clientes existentes.
- Modo de decodificacion greedy por defecto en dispositivo.
- No se menciona modo thinking, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el servidor expone una API compatible con OpenAI y soporta tool calling, por lo que puede gestionar conversaciones multi-turno de hasta 4.352 tokens de contexto integrandose en un backend existente sin adaptar el cliente.
- Asistentes de codigo en entornos on-premise con hardware no-NVIDIA: util en organizaciones que ya disponen de equipos Tenstorrent Blackhole y quieren ejecutar un modelo de 31B en local sin GPU NVIDIA, mediante `tt-model serve` y un cliente OpenAI.
- Prototipado de agentes con function calling: el soporte de herramientas permite construir agentes que invocan APIs internas, con la ventaja de ejecucion en un ASIC de bajo consumo (la model card reporta potencia y energia como "-" en el perfil medido, pero el hardware Blackhole esta orientado a eficiencia energetica).
- Evaluacion comparativa de cuantizacion bfp4: investigadores que quieran medir el impacto de bfp4 frente a fp16/INT4 en un modelo de 31B pueden usar este bundle como referencia reproducible con metricas publicadas (TTFT 502,1 ms, prefill 1.021,8 tok/s, decode 26,96 tok/s).
- Despliegue de un unico usuario para tareas batch o asincronas: con `max_num_seqs: 1`, es adecuado para colas de trabajos donde el throughput por usuario importa mas que la concurrencia, como generacion de resumenes o clasificacion de documentos.
- Servicio de inferencia en entornos con requisitos de licencia permisiva: tanto scripts como pesos usan Apache-2.0, lo que facilita uso comercial sin restricciones adicionales, siempre que se cumpla la licencia upstream.
- Banco de pruebas para desarrolladores de kernels Tensix: el repositorio fija commits de `tensix-runner` y `tensix-kernels` en `install.sh`, sirviendo como caso de estudio reproducible para optimizar kernels en Blackhole.

## Benchmarks y rendimiento

La model card publica un unico perfil de rendimiento medido en una placa Blackhole p300c (2 chips, TT-QuietBox 2), batch 1, decodificacion trazada sin MTP, `ttnn 0.83.0`:

| Profile | ISL | OSL | Users | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/u) | Power (W) | Energy (J/tok) | Notes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300 | 512 | 128 | 1 | 502,1 | 1.021,8 | 26,96 | - | - | 2-chip TP2, bfp4-mlp-packed, 32/32 eager-vs-traced |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras de potencia y energia aparecen como "-" en la model card.

## Requisitos de hardware

- Hardware obligatorio: 2 chips Tenstorrent Blackhole en una placa P300 (TT-QuietBox 2), en configuracion TP2 (1x2 tensor parallel). No es ejecutable en GPU NVIDIA ni en CPU con este bundle.
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11; SFPI 7.96.0 se instala automaticamente en el venv del bundle si la toolchain del host difiere.
- VRAM: no aplica (no usa GPU); la memoria requerida es la de los dos chips Blackhole, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: no aplica; no hay soporte GPU en este bundle.
- Cabe en consumer GPU: no, este bundle esta especificamente orientado a ASIC Tenstorrent.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), servidor HTTP compatible con OpenAI en el puerto 20000; runtime `ttnn==0.83.0` con `tensix-runner` y `tensix-kernels`.
- Latencia y throughput: TTFT 502,1 ms con ISL 512 y OSL 128; prefill 1.021,8 tok/s; decode 26,96 tok/s por usuario con un solo usuario concurrente y decodificacion greedy.
- Concurrencia: `max_num_seqs: 1` (un solo usuario simultaneo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-tt-model | 31B (bfp4) | 4.352 tokens (bundle) | 2x Tenstorrent Blackhole P300 | Apache-2.0 | Hugging Face + tt-model-manager |
| google/gemma-4-31B-it | 31B | no disponible | GPU NVIDIA/AMD, CPU | no disponible en esta ficha (upstream Apache-2.0 segun el bundle) | Hugging Face |
| Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix | 31B (bfp4) | no disponible | 2x Tenstorrent Blackhole P300 | Apache-2.0 | Hugging Face (repositorio de pesos referenciado) |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada mas alla del propio modelo base y del repositorio de pesos. No se dispone de datos de rendimiento de `google/gemma-4-31B-it` en GPU para comparar directamente con el perfil p300 publicado.

## Limitaciones y advertencias

- Requiere exactamente 2 chips Blackhole en una placa P300 (1x2 tensor parallel); no funciona en una sola placa ni en hardware Tenstorrent Wormhole.
- Solo texto: la torre de vision del modelo base no esta habilitada en Blackhole en este bundle.
- Servicio de un solo usuario (`max_num_seqs: 1`) y contexto por defecto de 4.352 tokens, muy por debajo del contexto nativo del modelo base; no apto para cargas concurrentes.
- Decodificacion greedy por defecto en dispositivo; no se documenta soporte de sampling avanzado ni de decodificacion especulativa (MTP desactivado en las mediciones).
- Requiere Linux x86_64 y TT-KMD >= 2.11; no hay soporte para macOS, Windows ni ARM.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; al ser una cuantizacion bfp4 de un modelo instruction-tuned, cabe esperar degradacion de calidad respecto al modelo en fp16, pero no se publican evaluaciones que lo cuantifiquen.
- Licencia: scripts y servidor Apache-2.0; los pesos mantienen la licencia upstream `apache-2.0`. Verificar siempre los terminos de uso de Gemma 4 upstream antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los pesos no se almacenan en este repositorio: se cargan desde `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` en el commit `859d39e1e8f8`, por lo que la reproducibilidad depende de la disponibilidad de ese repositorio.
- No se publican datos de potencia ni energia en el perfil medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de pesos: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-31b-it-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
