# Xylolabs/LFM3-1.7B-tt-model

## Resumen

Xylolabs/LFM3-1.7B-tt-model es un paquete de despliegue y cuantizacion preparado por Xylolabs para ejecutar el modelo LiquidAI/LFM3-1.7B sobre aceleradores Tenstorrent Blackhole (perfil P150, un chip). No es un reentrenamiento del modelo base: se trata de un bundle que combina un servidor HTTP compatible con OpenAI, scripts de instalacion y pesos en formato bfp8 (2,10 GB) cargados desde Xylolabs/LFM3-1.7B-Tenstorrent-Tensix y ejecutados sobre tt- statt/ttnn 0.83.0 con los repositorios tensix-runner y tensix-kernels de Xylolabs.

El modelo base LFM3-1.7B procede de LiquidAI y cuenta con 1,7 mil millones de parametros, disenado como modelo de lenguaje de pequeno tamano para generacion de texto, con soporte de modo de razonamiento (thinking) y tool calling. Su relevancia en este bundle es que demuestra la ejecucion de un LLM moderno completo en hardware no convencional (Blackhole) mediante cuantizacion bfp8 y kernels propios, sin depender de NVIDIA.

La version publicada el 2026-12-27 incluye correcciones en el formato de resultados de herramientas, gestion de errores de peticiones y preservacion de etiquetas de herramienta en las respuestas. La licencia de pesos hereda lfm1.0 del modelo base, mientras que scripts y manifiesto del bundle son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B); ejecucion mediante kernels TT-NN sobre Tenstorrent Blackhole |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4224 tokens (max_model_len en el servidor) |
| Tipos de cuantizacion | bfp8 (2,10 GB de pesos) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp8 (directorio `bfp8/` en Xylolabs/LFM3-1.7B-Tenstorrent-Tensix) |

## Arquitectura y entrenamiento

El objeto servido es LiquidAI/LFM3-1.7B, un transformer denso de 1,7 mil millones de parametros. Sobre el, Xylolabs aplica una capa de ejecucion para Tenstorrent Blackhole: compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`, carga de pesos bfp8 desde el repositorio Xylolabs/LFM3-1.7B-Tenstorrent-Tensix (commit 05e5465b96cf) y exposicion via servidor HTTP compatible con OpenAI, junto con compatibilidad con el catalogo y el gestor `tt-model` de Tenstorrent.

No se dispone de datos sobre el proceso de entrenamiento del LFM3-1.7B (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) en la informacion proporcionada. El bundle no modifica los pesos mas alla de la cuantizacion bfp8. La innovacion tecnica destacable esta en el plano del despliegue: kernels `tensix-kernels` y `tensix-runner` que permiten un throughput de generacion de 86,84 tokens/s en un perfil p150 con una sola peticion concurrente.

## Capacidades

- Generacion de texto autoregresiva con soporte de chat template.
- Modo de razonamiento ("thinking") desactivable o activable por peticion mediante `chat_template_kwargs.enable_thinking`.
- Soporte de tool calling / function calling (validado con `tt-model check --tools`).
- API compatible con OpenAI (endpoint HTTP en el puerto 20000 por defecto).
- Conservacion de etiquetas de herramienta en las respuestas (cambio del 2026-12-27).
- Gestion de errores explicitos para peticiones mal formadas.
- No se dispone de informacion sobre capacidades multilingues, vision o audio en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar un LLM de 1,7B en un Blackhole P150 dentro de una QuietBox 2 sin GPU NVIDIA, gestionado con `tt-model pull`, `tt-model serve` y `tt-model stop`.
- Agentes de codigo que orquestan despliegues: el README propone un flujo autoasistido mediante el que un agente de programacion ejecuta el bundle e invoca "Slowstart for humans", adecuado para prototipado rapido de pilotos en este hardware.
- Evaluacion de cuantizacion bfp8 versus el modelo base: comparar KL divergence y exactitud de respuestas frente al LFM3-1.7B sin cuantizar usando como referencia el repositorio LFM3-1.7B-Tenstorrent-Tensix.
- Servicio de chat de baja concurrencia interna: con `max_num_seqs = 1` y TTFT de 63,8 ms a ISL 512, es viable para asistentes de desarrollador por turno, apoyo a scripts de automatizacion o herramientas CLI desatendidas.
- Integracion en pipelines con interface OpenAI: sustituir endpoints OpenAI por el servidor local en pruebas unitarias o entornos de desarrollo aislados, manteniendo el contrato de la API.
- Generacion con razonamiento controlado: activar el modo thinking para tareas de mayor complejidad logica y desactivarlo en produccion para reducir coste y latencia.
- Investigacion en compilacion de kernels NT: usar el bundle como referencia para estudiar compilacion TT-NN cacheada por longitud de prompt en `.tt-cache` y el rendimiento resultante.

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 63.8 | 8.027,8 | 86,84 | 56,2 | 0,622 | 1 chip bfp8 (d4096: 82,63) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a Xylolabs/LFM3-1.7B-Tenstorrent-Tensix para datos de KL divergence y exactitud en comprobaciones de respuesta.

## Requisitos de hardware

- Acelerador obligatorio: Blackhole P150 (un chip) o equipos QuietBox 2 con 4x Blackhole p300c.
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, y `tt-model` (gestor de modelos de Tenstorrent).
- SFPI: `install.sh` provisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Memoria de pesos: 2,10 GB en bfp8; no se requiere GPU NVIDIA.
- VRAM estimada en GPU convencional: no disponible (el bundle esta orientado a Blackhole; no se documenta via de ejecucion en GPU).
- Despliegue: servidor HTTP compatible con OpenAI via `tt-model serve ... --port 20000`. No se documenta soporte en vLLM, llama.cpp ni Ollama para este bundle.
- Consumo: 56,2 W medidos en perfil p150, 0,622 J por token.
- Limitacion de concurrencia: `max_num_seqs = 1`.
- Latencia observada: TTFT 63,8 ms con ISL 512 y 86,84 tok/s de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-tt-model | 1,7B (base) | 4224 tokens | ttg 86,84 tok/s, TTFT 63,8 ms (p150, ISL 512/OSL 128) | lfm1.0 (pesos) | Hugging Face (bundle para Tenstorrent Blackhole) |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible en la informacion | No disponible | lfm1.0 | Hugging Face |
| Xylolabs/LFM3-1.7B-Tenstorrent-Tensix | 1,7B (base) | No disponible | Incluye KL divergence y exactitud (no detalladas) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de calidad para establecer una comparativa de rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Concurrencia estricta: el servidor HTTP admite una unica secuencia (`max_num_seqs = 1`), no adecuado para cargas con multiples usuarios simultaneos.
- Ventana de contexto recortada: `max_model_len = 4224` tokens, inferior a la del modelo base sin bundle.
- Compilacion inicial: el primer arranque compila kernels TT-NN por cada longitud de prompt en `.tt-cache`, lo que anade latencia en la primera peticion de cada tamano.
- Requisitos de hardware y software especificos: Blackhole P150, TT-KMD >= 2.11 y `ttnn==0.83.0`; no es portable a GPU convencional sin otra configuracion no documentada.
- Licencia de pesos `lfm1.0`: es necesario revisar `LICENSE-MODEL` antes de uso comercial; la licencia del bundle (Apache-2.0) solo cubre scripts y manifiesto.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de calidad del modelo cuantizado bfp8 en la informacion proporcionada.
- Sesgos e idiomas: no se dispone de informacion sobre sesgos conocidos ni lista de idiomas soportados.
- Proyecto comunitario: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/LFM3-1.7B-tt-model
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Pesos bfp8 (Tenstorrent-Tensix): https://huggingface.co/Xylolabs/LFM3-1.7B-Tenstorrent-Tensix
- Licencia del modelo: https://huggingface.co/Xylolabs/LFM3-1.7B-tt-model/blob/main/LICENSE-MODEL
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
