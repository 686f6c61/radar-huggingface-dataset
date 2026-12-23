# Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tensix-BFP4-GateUp8 es una cuantización del modelo multimodal zai-org/GLM-4.6V-Flash publicada por Xylolabs, empaquetada específicamente para hardware Tenstorrent Tensix (Blackhole y Wormhole) mediante el formato de tiles de tt-metal/ttnn. El repositorio contiene únicamente los pesos del decodificador de texto y la cabeza LM en `bfp4-mix-packed/`, no el encoder de visión, por lo que la inferencia es exclusivamente de texto a texto pese a que el pipeline declarado sea image-text-to-text.

La cuantización emplea block floating point con precisión mixta: atención y MLP down en `bfloat4_b` (con `bfloat8_b` en las capas 0-2), gate/up del MLP en `bfloat8_b` y el resto en `bf16`, todo en tiles Tensix. El resultado ocupa 9,430 GB y se ejecuta con `tensix-runner` (v0.2.0 o superior), una herramienta de Xylolabs para desplegar modelos en aceleradores Tenstorrent.

Es relevante porque demuestra que un modelo multimodal de la familia GLM-4.6V puede comprimirse a 4 bits por bloque y ejecutarse en un único chip Blackhole p300c con 50 W de consumo, manteniendo una fidelidad de 92,8 % top-1 y KL media de 0,02167 frente al modelo original. Está orientado a desarrolladores que trabajan con hardware Tenstorrent y necesitan modelos cuantizados listos para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (GLM-4.6V), decodificador de texto cuantizado en tiles Tensix |
| Parámetros totales | No disponible (el recuento del repo no está verificado y no debe inferirse) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Block floating point: `bfloat4_b`, `bfloat8_b` y `bf16` (precisión mixta) |
| Idiomas soportados | Chino (zh) e inglés (en); la evaluación KL cubre inglés y coreano |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-mix-packed/`), no safetensors estándar; se pueden desempaquetar a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-4.6V-Flash, un modelo multimodal de la familia GLM-4.6V con pipeline image-text-to-text. Esta publicación no entrena desde cero: es una cuantización post-entrenamiento (GPTQ con block floating point) del decodificador de texto y la cabeza LM, empaquetada en tiles Tensix para tt-metal/ttnn. La precisión asignada por capa es asimétrica: atención y MLP down en `bfloat4_b` (excepto capas 0-2 en `bfloat8_b`), MLP gate y up en `bfloat8_b`, y el resto en `bf16`.

El proceso de cuantización está implementado en XylolabsInc/tensix-bfp-gptq y requiere `tensix-runner` v0.2.0 o superior para la ejecución. La fidelidad se midió con KL media de 0,02167 y top-1 del 92,8 % sobre 16.256 posiciones de inglés y coreano (WikiText-2 y Wikipedia en coreano). No se dispone de información sobre el dataset de entrenamiento original del modelo base, si hubo RLHF/DPO ni innovaciones como decodificación especulativa.

## Capacidades

- Generación de texto a partir de texto (el encoder de visión no está incluido en este repositorio).
- Razonamiento y respuesta en inglés y chino.
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c y, presumiblemente, Wormhole) mediante `tensix-runner`.
- Decodificación greedy verificada con paridad 32/32 frente al modelo original en la ruta de texto.
- Soporte de cuantización block floating point con precisión mixta por capa.
- No se documentan tool calling, function calling, agentes, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: desplegar el modelo en un Blackhole p300c con 50 W de consumo para tareas de generación de texto en inglés y chino, aprovechando el formato de tiles nativo de tt-metal.
- Evaluación de cuantización BFP4: servir como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` frente a `bf16` en modelos multimodales de la familia GLM-4.6V, usando las métricas KL y top-1 publicadas.
- Prototipado en entornos de bajo consumo: escenarios donde el límite térmico o energético es crítico (3,931 J/tok a 50 W) y se prefiere un chip Tenstorrent a una GPU convencional.
- Investigación en block floating point: estudiar la asignación de precisión por capa (atención y down en 4 bits, gate/up en 8 bits) y su efecto en la calidad del modelo.
- Pipelines de generación de texto en producción sobre TT-QuietBox 2: integrar `tensix-runner` en flujos batch 1 con decodificación eager para cargas de trabajo de baja latencia.
- Conversión y desempaquetado a Transformers: usar `tensix_bfp.packed unpack` para obtener pesos `bf16` y ejecutar el modelo en entornos estándar con la librería transformers, útil para validación cruzada.

## Benchmarks y rendimiento

Métricas de cuantización (KL media y top-1 sobre 16.256 posiciones de inglés y coreano):

| Carpeta | Precisión | Tamaño (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mix-packed/` | Atención y MLP down `bfloat4_b` (`bfloat8_b` en capas 0-2); MLP gate/up `bfloat8_b`; resto `bf16` | 9,430 | 0,02167 | 92,8 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación eager, `ttnn 0.83.0`, paridad greedy 32/32 en ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-mix-packed/` | 1 | 3.934 | 11,57 | 11,58 | 50,0 | 3,931 |

## Requisitos de hardware

- VRAM/VRAM equivalente: 9,430 GB de pesos empaquetados en tiles Tensix; no aplica VRAM de GPU convencional en el formato nativo.
- Hardware objetivo: un chip Tenstorrent Blackhole p300c (TT-QuietBox 2); no se documenta soporte para Wormhole ni para GPU NVIDIA/AMD en el formato empaquetado.
- No cabe en GPU consumer en formato Tensix; para ejecutarlo con Transformers hay que desempaquetar a `bf16`, lo que aumenta el tamaño de los pesos (no se indica la cifra exacta).
- Despliegue: `tensix-runner` v0.2.0 o superior (comando `tensix-runner run ...`); desempaquetado con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).
- Latencia y throughput: pp512 de 3.934 tok/s, tg128 de 11,57 tok/s (d0) y 11,58 tok/s (d4096), con 50,0 W y 3,931 J/tok en un Blackhole p300c.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tensix-BFP4-GateUp8 | No disponible | No disponible | KL 0,02167; top-1 92,8 %; 11,57 tok/s en Blackhole p300c | MIT | Hugging Face, formato Tensix |
| zai-org/GLM-4.6V-Flash (base) | No disponible | No disponible | Referencia de fidelidad (top-1 100 %) | No disponible | Hugging Face |
| Otros modelos GLM-4.6V cuantizados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) más allá del modelo base.

## Limitaciones y advertencias

- El repositorio solo incluye el decodificador de texto y la cabeza LM: no hay encoder de visión, por lo que no se puede usar para tareas image-text-to-text pese al pipeline declarado.
- La cuantización `bfloat4_b` introduce una pérdida de fidelidad medible (top-1 92,8 %, KL media 0,02167); no es equivalente al modelo original en `bf16`.
- El formato de pesos es propietario de Tenstorrent (tiles Tensix) y requiere `tensix-runner` v0.2.0 o superior; no es directamente compatible con transformers, vLLM, llama.cpp ni Ollama sin desempaquetar.
- El rendimiento medido es con batch 1 y decodificación eager; el throughput de generación (11,57 tok/s) es bajo para cargas de producción de alta concurrencia.
- Los benchmarks de cuantización cubren inglés y coreano, pero los idiomas declarados son chino e inglés; no hay evaluación publicada en chino.
- La licencia MIT se hereda del modelo base; el aviso NOTICE lista los cambios, pero conviene revisar las condiciones del modelo original zai-org/GLM-4.6V-Flash.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8/blob/main/BENCHMARKS.md
