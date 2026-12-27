# Xylolabs/Qwen2.5-7B-Instruct-tt-model

## Resumen

Qwen2.5-7B-Instruct-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo Qwen/Qwen2.5-7B-Instruct sobre hardware Tenstorrent Blackhole P150 (un único chip, o configuraciones multi-chip p300 y p300x2). No se trata de un modelo nuevo: los pesos son los de Qwen2.5-7B-Instruct, redistribuidos en un formato cuantizado bfp8-packed orientado a la arquitectura Tensix. El repositorio contiene el bundle de scripts, manifiesto y configuración de servidor HTTP compatible con OpenAI.

Es relevante porque demuestra una vía de inferencia en aceleradores no-GPU (ASIC de Tenstorrent) con un servidor OpenAI-compatible funcionando sobre ttnn 0.83.0 y vLLM como stack de integración. Las métricas publicadas en la model card son concretas: 44,58 tok/s de generación en un chip P150 con ISL 512 y OSL 128, 62,56 tok/s en p300 (2 chips) y 86,60 tok/s en p300x2 (4 chips), con un consumo de 68,0 W, 132,7 W y 225,2 W respectivamente.

El proyecto se presenta como iniciativa comunitaria independiente y no está afiliado ni patrocinado por Tenstorrent Inc. La licencia del bundle es Apache-2.0 y los pesos siguen la licencia original Apache-2.0 de Qwen2.5-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (heredados del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 4.224 tokens en el servidor desplegado (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8-packed (9,12 GB de pesos) |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos cargados desde Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix (`bfp8-packed/`, 9,12 GB) |
| Hardware objetivo | Blackhole P150 (1 chip), p300 (2 chips), p300x2 (4 chips) |
| Runtime | ttnn == 0.83.0, tensix-runner, tensix-kernels, tt-model-manager |
| Servidor | HTTP compatible con OpenAI, `max_num_seqs = 1` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only de 7.000 millones de parámetros entrenado por Alibaba Qwen. Este repositorio no añade entrenamiento ni fine-tuning; su aportación es la conversión de pesos a bfp8-packed y la integración con el stack de ejecución de Xylolabs (tensix-runner, tensix-kernels) sobre ttnn 0.83.0, con el objetivo de ejecutar los kernels Tensix en el chip Blackhole.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni el detalle de las etapas de RLHF o DPO del modelo base: la model card de este repositorio se limita a la integración y no reproduce esos datos. Tampoco se documentan innovaciones técnicas propias del modelo más allá de la cuantización bfp8 y la compilación de kernels TT-NN por longitud de prompt (caché `.tt-cache`), que se menciona en la sección de limitaciones.

## Capacidades

- Generación de texto en modo instruct, con el comportamiento de chat de Qwen2.5-7B-Instruct.
- Soporte de tool calling: la model card incluye una comprobación `tt-model check --tools` y el changelog del 2026-12-27 menciona resultados de herramientas en el formato nativo del modelo y errores claros ante peticiones inválidas.
- API HTTP compatible con OpenAI, lo que facilita integrarlo con clientes existentes.
- Capacidad multilingüe heredada del modelo base, aunque la lista de idiomas no está documentada en esta ficha.
- No se documentan capacidades de visión, audio ni modos de razonamiento extendido específicos.

## Casos de uso

- Prototipado en hardware Tenstorrent: permite validar modelos de lenguaje de 7B sobre un Blackhole P150 sin depender de GPU NVIDIA, útil para laboratorios que quieran evaluar la familia Blackhole como alternativa de inferencia.
- Despliegue de un endpoint OpenAI-compatible: el bundle `tt-model serve --port 20000` expone una API que pueden consumir clientes ya escritos para OpenAI, con la restricción de una petición concurrente (`max_num_seqs = 1`).
- Automatización con agentes ligeros: con soporte de tool calling y contexto de 4.224 tokens, sirve para flujos de agente de un solo hilo donde las herramientas resuelven el estado y el modelo apenas necesita retener contexto largo.
- Evaluación de cuantización bfp8: útil para medir el impacto de bfp8 frente al bf16 de Qwen original (la model card remite a la ficha Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix para divergencia KL y precisión en check de respuestas).
- Investigación en runtimes alternativos: el repositorio combina tensix-runner, tensix-kernels y ttnn 0.83.0, por lo que sirve como referencia para portar modelos similares a Tenstorrent.
- Entornos de consumo energético restringido: con 68,0 W en un solo chip P150 y 44,58 tok/s, encaja en escenarios de edge o laboratorio donde la potencia disponible es limitada, siempre que se acepte un único usuario concurrente.

## Benchmarks y rendimiento

Los únicos datos numéricos publicados en la información disponible son las métricas de rendimiento del propio servidor (QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0, ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | d4096 tg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 131,2 | 3.901,0 | 44,58 | 68,0 | 1,542 | 41,66 |
| p300 (2 chips) | 512 | 128 | 83,5 | 6.129,5 | 62,56 | 132,7 | 2,019 | 58,91 |
| p300x2 (4 chips) | 512 | 128 | 68,0 | 7.534,3 | 86,60 | 225,2 | 2,562 | 76,21 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite a la ficha Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix para divergencia KL y precisión en check de respuestas.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole P150 (o p300/p300x2 en configuraciones multi-chip). No es un modelo para GPU convencional: el repo está orientado exclusivamente a Tenstorrent.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y `tt-model` (tenstorrent/tt-model-manager).
- Dependencias de compilación: SFPI 7.96.0, provisionado por `install.sh` en el venv del bundle si hace falta.
- Memoria de pesos: 9,12 GB en bfp8-packed. No se indica VRAM en el sentido de GPU; la cifra relevante es la huella de memoria del chip Blackhole, que la model card no detalla explícitamente.
- Perfil energético medido: 68,0 W (p150), 132,7 W (p300), 225,2 W (p300x2).
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`. No se documenta el uso con vLLM, llama.cpp, Ollama o TGI en este repositorio, aunque la etiqueta `vllm` figura en tags y el servidor expone API compatible con OpenAI.
- Latencia y throughput: TTFT de 131,2 ms a 68,0 ms según número de chips; generación de 44,58 a 86,60 tok/s; primera compilación lenta porque TT-NN compila kernels por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Criterio | Xylolabs/Qwen2.5-7B-Instruct-tt-model | Qwen/Qwen2.5-7B-Instruct | Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix |
|---|---|---|---|
| Tipo | Paquete de ejecución Tenstorrent | Modelo base (pesos bf16 originales) | Pesos cuantizados bfp8-packed para Tensix |
| Parametros | 7B | 7B | 7B |
| Contexto | 4.224 en el servidor (`max_model_len`) | 32.768 en el modelo base (heredado) | no disponible |
| Hardware | Blackhole P150 / p300 / p300x2 | GPU o CPU convencional | Blackhole |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Rendimiento | 44,58–86,60 tok/s según chips | no disponible en esta ficha | remitirse a la ficha del repo |

No se dispone de datos suficientes para comparar con alternativas de otros 7B (Llama 3.1 8B, Mistral 7B v0.3) en términos de rendimiento sobre Blackhole: no hay cifras proporcionadas.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente: `max_num_seqs = 1`, por lo que no hay paralelismo en producción multi-usuario.
- Contexto efectivo limitado a 4.224 tokens en el servidor desplegado, frente a contextos mayores del modelo base.
- Primera ejecución lenta: los kernels TT-NN se compilan por longitud de prompt en `.tt-cache`, un coste de arranque no incluido en las cifras de throughput.
- No se documentan idiomas soportados ni sesgos del modelo base en esta ficha.
- Riesgo de alucinación heredado de Qwen2.5-7B-Instruct; no hay datos de calibración en la model card de este repositorio.
- Licencia: Apache-2.0 permite uso comercial, incluida la redistribución, siempre que se cumplan las obligaciones de la Apache-2.0 en los scripts y manifiestos y se respete la licencia original de los pesos.
- Marcas: proyecto comunitario independiente; no afiliado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La model card advierte de un cambio de comportamiento en el formato de resultados de herramientas (versión del 2026-12-27); actualizaciones del bundle pueden romper integraciones previas si se inspeccionan respuestas de forma estricta.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
