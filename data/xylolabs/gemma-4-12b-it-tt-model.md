# Xylolabs/gemma-4-12B-it-tt-model

## Resumen

`Xylolabs/gemma-4-12B-it-tt-model` es un bundle de despliegue que empaqueta el modelo `google/gemma-4-12B-it` cuantizado en formato bfp4 (bloque de punto flotante de 4 bits) para ejecutarse sobre aceleradores Tenstorrent Blackhole. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina scripts de despliegue, un servidor HTTP compatible con la API de OpenAI y pesos precuantizados alojados en el repositorio `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix`.

El modelo base es un transformer denso de 12.000 millones de parametros, instruido, con soporte de tool calling. El bundle resuelve un problema muy concreto: llevar la inferencia de un LLM de 12B a hardware Tenstorrent Blackhole (P150 de un chip y P300 de dos chips en TP2) mediante el runtime `ttnn` 0.83.0, `tensix-runner` y `tensix-kernels`, sin necesidad de GPU NVIDIA. Es relevante ahora porque amplia el ecosistema de inferencia mas alla de CUDA, con cifras medidas de throughput de decodificacion de 44,48 tokens/s en un chip y 57,71 tokens/s en dos chips.

El bundle esta pensado para un unico usuario (`max_num_seqs: 1`) y contexto por defecto de 4.352 tokens, por lo que su nicho es la evaluacion, el desarrollo local y despliegues de baja concurrencia sobre hardware Blackhole, no el serving de alta concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `google/gemma-4-12B-it`); bundle de inferencia sobre Tenstorrent Blackhole con `ttnn` 0.83.0 |
| Parametros totales | 12.000 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp4 (bloque de punto flotante de 4 bits, "bfp4-packed"); pesos precuantizados en `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor); pesos con licencia upstream Apache-2.0 |
| Formato de pesos | Pesos Tenstorrent/Tensix precuantizados en bfp4, cargados desde `Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix` (commit `64fc328c87c6`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un transformer denso de 12B parametros en version instruida (it). La model card de este bundle no documenta la arquitectura interna del modelo base, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla el proceso de cuantizacion bfp4 mas alla de que se trata de un esquema de bloque de punto flotante de 4 bits empaquetado ("bfp4-packed") generado con el tooling `tensix-bfp-gptq` de Xylolabs.

La innovacion tecnica relevante de este repositorio no esta en el modelo sino en el stack de despliegue: `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`), ejecutados sobre `ttnn` 0.83.0, con un servidor HTTP compatible con OpenAI. El bundle provisiona SFPI 7.96.0 en el entorno virtual si es necesario y compila kernels TT-NN en cache en el primer arranque (cada nueva longitud de prompt se compila una vez). La decodificacion en dispositivo es greedy por defecto y el modo MTP (multi-token prediction) esta desactivado en las mediciones publicadas ("plain traced decode").

## Capacidades

- Generacion de texto en modo instruido (chat), con decodificacion greedy por defecto en dispositivo.
- Tool calling / function calling: la model card incluye una comprobacion explicita (`tt-model check --tools`).
- Razonamiento multi-turno dentro de la ventana de 4.352 tokens por defecto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no habilitados en este bundle ("Text-only serving; image and audio inputs are not enabled in this bundle").
- Modo thinking: no disponible en la informacion proporcionada.
- Servidor HTTP compatible con la API de OpenAI en el puerto 20000.

## Casos de uso

- Evaluacion de hardware Tenstorrent Blackhole: el bundle permite levantar un endpoint compatible con OpenAI en un P150 o P300 y medir TTFT, throughput y consumo energetico con `tt-model check`, sin escribir kernels propios.
- Prototipado de asistentes conversacionales de un solo usuario: con `max_num_seqs: 1` y 4.352 tokens de contexto, encaja en demos locales, cuadernos de investigacion y estaciones de trabajo individuales.
- Pruebas de tool calling en pipelines de agentes: la comprobacion `tt-model check --tools` y el servidor compatible con OpenAI permiten integrar el modelo en frameworks de agentes para validar el flujo de llamadas a funciones antes de pasar a produccion.
- Desarrollo de aplicaciones de texto en entornos sin GPU NVIDIA: al ejecutarse sobre Blackhole con Linux x86_64 y TT-KMD >= 2.11, sirve como alternativa para equipos con aceleradores Tenstorrent (por ejemplo, TT-QuietBox 2).
- Benchmarking de cuantizacion bfp4: comparar la calidad de salida del modelo cuantizado a 4 bits frente al modelo base en tareas de generacion y tool calling, usando el mismo prompt y decodificacion greedy.
- Generacion de codigo y texto tecnico en modo interactivo: el modelo base instruido de 12B es adecuado para autocompletado, resumenes y explicaciones de codigo en un entorno de desarrollo local, siempre que las peticiones quepan en 4.352 tokens.
- Validacion de escalado en TP2: el comando `tt-model serve ... -- --chips 2` permite medir el escalado de dos chips (P300) frente a uno (P150) para planificar despliegues.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (Blackhole p300c / TT-QuietBox 2, 125 W TDP por chip, batch 1, decodificacion trazada simple con MTP desactivado, `ttnn` 0.83.0, hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 206,7 | 2.476,6 | 44,48 | 73,3 | 1,605 | 1 chip, bfp4-packed (tg512: 45,70; d4096: 43,36) |
| p300 | 512 | 128 | 1 | 162,4 | 3.155,7 | 57,71 | 121,0 | 2,050 | 2 chips TP2, bfp4-packed (tg512: 59,03; d4096: 55,32) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole obligatorio: al menos un chip (P150); configuracion de dos chips (P300, TP2) para mayor throughput.
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11; SFPI 7.96.0 se provisiona automaticamente en el entorno virtual durante la instalacion si hace falta.
- Runtime: `ttnn` 0.83.0, `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`.
- VRAM: no aplica en el sentido de GPU NVIDIA; los pesos bfp4 se cargan en la memoria del chip Blackhole. La model card no publica el consumo de memoria del dispositivo.
- No cabe en GPU de consumo (RTX 4090 y similares) con este bundle, porque el formato de pesos y los kernels son especificos de Tenstorrent.
- Despliegue: `tt-model pull Xylolabs/gemma-4-12B-it-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`, `tt-model stop`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle (aunque la etiqueta `vllm` aparece en los tags del repositorio).
- Latencia y throughput: TTFT de 206,7 ms en P150 y 162,4 ms en P300 con ISL 512 y OSL 128; decodificacion de 44,48 tokens/s (P150) y 57,71 tokens/s (P300); 73,3 W y 121,0 W respectivamente; 1,605 y 2,050 J/token.
- Primer arranque: compila kernels TT-NN en la cache del bundle; cada longitud de prompt nueva se compila una vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-tt-model | 12B (denso, bfp4) | 4.352 tokens (por defecto) | Apache-2.0 | Tenstorrent Blackhole P150 / P300 | Bundle de despliegue; 44,48-57,71 tokens/s de decodificacion |
| google/gemma-4-12B-it | 12B (denso) | No disponible | Apache-2.0 (segun el bundle) | GPU NVIDIA / TPU | Modelo base sin cuantizar; referencia de calidad |
| Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix | 12B (denso, bfp4) | No disponible | Apache-2.0 | Tenstorrent Blackhole | Solo pesos; el bundle `tt-model` los consume |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo cuantizado a bfp4 frente al modelo base ni frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Solo texto: las entradas de imagen y audio no estan habilitadas en este bundle.
- Servicio de un solo usuario (`max_num_seqs: 1`): no es adecuado para serving concurrente.
- Contexto por defecto de 4.352 tokens: los prompts y conversaciones deben ajustarse a esa ventana.
- Decodificacion greedy por defecto en dispositivo; no se documenta muestreo con temperatura.
- Requiere Linux x86_64, al menos un chip Tenstorrent Blackhole y TT-KMD >= 2.11; no es portable a GPU NVIDIA ni a CPU.
- El primer arranque compila kernels TT-NN en cache; cada nueva longitud de prompt incurre en una compilacion unica.
- Cuantizacion bfp4: no se publican evaluaciones de degradacion de calidad frente al modelo base, por lo que conviene validar la salida en tareas criticas.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; son los heredados del modelo base `google/gemma-4-12B-it`.
- Licencia: scripts y servidor Apache-2.0; los pesos mantienen la licencia upstream Apache-2.0. Verificar las condiciones de uso comercial del modelo base antes de desplegar en produccion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene muy poca traccion (45 descargas, 1 like) y fue creado en diciembre de 2026; no hay historial de mantenimiento a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-it-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
