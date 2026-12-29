# Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model

## Resumen
`Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model` es un bundle de despliegue (scripts, servidor HTTP compatible con OpenAI y kernels TT-NN) publicado por Xylolabs que ejecuta el modelo `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` sobre una única chip Tenstorrent Blackhole `P150`. No se trata de un modelo nuevo, sino de una cuantización empaquetada en bfp4 y adaptada al hardware Tensix, con pesos hospedados aparte en `Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix`.

El modelo base es un MoE híbrido Mamba2 + atención con 30 mil millones de parámetros totales y unos 3 mil millones activos por token (de ahí el sufijo A3B), lo que permite latencias de decodificación propias de un modelo pequeño con capacidad de uno grande. El problema que resuelve este bundle es habilitar inferencia local de ese modelo sin GPU NVIDIA, usando dos chips Blackhole en topología TP4 (perfil p300x2) o una sola chip `P150`.

Es relevante ahora porque demuestra que un MoE de 30B cabe en 32 GB de GDDR6 con cuantización bfp4 y mantiene tool calling y modo razonamiento, abriendo una vía alternativa a las GPU para despliegues de agentes en hardware dedicado. La versión data del 28 de diciembre de 2026 y acumula 173 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas Mamba2 (etiquetas `mamba2`, `moe`) |
| Parametros totales | 30B (según el identificador del modelo base) |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor (`--max-seq` ajustable, limitado por 32 GB de GDDR6); contexto nativo del modelo base: no disponible en la información proporcionada |
| Tipos de cuantizacion | bfp4 empaquetado (`bfp4-packed/`); el base está en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Scripts y servidor: Apache-2.0; pesos: `nvidia-nemotron-open-model-license` |
| Formato de pesos | Pesos Tenstorrent/Tensix en `bfp4-packed/` hospedados en `Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix`; el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento
El modelo base `NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` es un MoE híbrido que combina capas Mamba2 (state space model) con mecanismo de mezcla de expertos de 30B parámetros totales y ~3B activos. No se dispone de detalles en la información proporcionada sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni métodos de alineación.

El bundle de Xylolabs añade la capa de ejecución: cuantización bfp4 empaquetada (formato propio de Blocks Floating Point para Tensix), kernels `tensix-kernels`, el ejecutor `tensix-runner` y un servidor HTTP compatible con OpenAI sobre `ttnn==0.83.0`. El soporte se reparte en dos perfiles: `p150` (una chip Blackhole) y `p300x2` (dos chips en topología TP4, es decir, 4 chips por tensor-parallel). En el arranque se reempaquetan los expertos y se compilan los kernels TT-NN; el segundo arranque tarda 54 segundos en 4 núcleos de una CPU Ryzen 9 9950X.

## Capacidades
- Generación de texto en modo chat con plantilla y servidor HTTP compatible con OpenAI.
- Razonamiento en modo "thinking": está desactivado por defecto y se activa con `"chat_template_kwargs": {"enable_thinking": true}` en la petición (etiquetas think en las respuestas).
- Tool calling / function calling: validado en el propio bundle con `tt-model check --tools`; el resultado de herramientas se devuelve en el formato propio del modelo.
- Razonamiento multi-paso para agentes: el propio quickstart invita a que un agente de código ejecute la instalación; esto es un uso demostrado, no una garantía de fiabilidad para agentes complejos.
- Generación determinista por defecto (decodificación greedy en el dispositivo).
- Capacidades multilingües: no disponible.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso
- Servidor local de chat con API compatible con OpenAI: levantar el servicio con `tt-model serve ... --port 20000` y conectar cualquier cliente HTTP que hable con la API de OpenAI; adecuado cuando no se quiere depender de GPUs NVIDIA y se tiene hardware Tenstorrent Blackhole.
- Asistentes de código con tool calling en local: el bundle valida que funcionan las herramientas (`tt-model check --tools`) y sirve para IDE o agentes de código que requieran función de ejecución de herramientas con ventana corta (4.224 tokens).
- Despliegue de agentes en un appliance dedicado (TT-QuietBox 2): el perfil `p300x2` permite servir un MoE de 30B dentro de un consumo de 205,8 W medidos y con 160,79 tokens/s de decodificación para batch 1.
- Prototipos de razonamiento paso a paso con modo thinking: activando `enable_thinking` se obtienen respuestas con traza de razonamiento, útil para evaluación de técnicas de prompting en un entorno determinista (decodificación greedy).
- Inferencia en entornos sin GPU de alto consumo: el perfil p150 opera a 70,5 W con 130,42 tokens/s, encajando en centros de datos con límites de potencia o en racks de cómputo alternativo.
- Interoperabilidad con vLLM: el bundle se etiqueta como `vllm` y expone un endpoint OpenAI, de modo que puede colocarse detrás de un router que reparta peticiones entre este servicios y otros backends de inferencia.
- Evaluación de cuantización bfp4 frente a BF16: al tener ambos pesos publicados, se puede comparar la degradación de calidad de bfp4 en tareas de razonamiento frente a la versión de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo publica medidas de rendimiento de servicios del bundle:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 598,8 | 855,1 | 130,42 | 70,5 | 0,503 | 1 chip, bfp4-packed (d4096: 127,75) |
| p300x2 | 512 | 128 | 1 | 486,3 | 1.053,0 | 160,79 | 205,8 | 1,150 | 4 chips TP4, bfp4-packed (d4096: 157,06) |

Medido sobre Blackhole p300c (TT-QuietBox 2), 180 W TDP, batch 1, decodificación trazada sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz. El servidor es de usuario único (`max_num_seqs: 1`) y serializa peticiones HTTP concurrentes.

## Requisitos de hardware
- GPU/hardware: una chip Tenstorrent Blackhole tipo `P150` (perfil p150) o cuatro chips Blackhole en topología TP4 (perfil p300x2, p. ej. TT-QuietBox 2 / p300c).
- Requisitos de sistema: Linux x86_64, `TT-KMD >= 2.11`, herramienta `tt-model` del repo `tenstorrent/tt-model-manager`; el `install.sh` instala SFPI 7.96.0 en el venv del bundle.
- Memoria: 32 GB de GDDR6 por la limitación de ventana de contexto indicada; el bundle reempaqueta expertos y compila kernels en el primer arranque.
- No es compatible con GPU consumer (RTX 4090, etc.) según la información disponible: el despliegue es únicamente sobre Tenstorrent Tensix.
- Consumo: 70,5 W (p150) y 205,8 W (p300x2) medidos en decodificación.
- Latencia y throughput: TTFT de 598,8 ms / 486,3 ms y 130,42 / 160,79 tok/s de generación a batch 1; segunda puesta en marcha en 54 segundos en 4 núcleos de Ryzen 9 9950X.
- Despliegue: `tt-model pull`, `tt-model serve` (HTTP OpenAI-compatible, `ttnn==0.83.0`), e integración prevista vía `tensix-runner` y `tensix-kernels`; no se documenta soporte de llama.cpp, vLLM nativo, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B-tt-model (bundle Xylolabs) | 30B totales / ~3B activos, bfp4 | 4.224 por defecto | 130,4-160,8 tok/s @ batch 1; 0,503-1,150 J/tok | Apache-2.0 (servidor) + nvidia-nemotron-open-model-license (pesos) | Hugging Face + repo `Xylolabs/tensix-bfp-gptq` y `tenstorrent/tt-model-manager` |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (base) | 30B totales / ~3B activos, BF16 | no disponible | no disponible en la información | nvidia-nemotron-open-model-license | Hugging Face |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix (pesos bfp4) | 30B totales / ~3B activos, bfp4 | depende del servidor | no disponible | nvidia-nemotron-open-model-license | Hugging Face (`343728d598ee`) |

No se dispone de datos en la información proporcionada para comparar con otros modelos de 30B MoE (tipo Mixtral o similares) en esta ficha.

## Limitaciones y advertencias
- Servicio de usuario único: `max_num_seqs: 1` y serialización de peticiones; no sirve para carga concurrente ni alta disponibilidad sin escalado manual.
- Ventana de contexto por defecto de 4.224 tokens; ampliarla exige jugar con `--max-seq` dentro de los 32 GB de GDDR6, lo que puede comprometer memoria.
- Decodificación greedy por defecto, lo que reduce la diversidad y puede ser problemático para tareas creativas o de muestreo esperado.
- El modo thinking está desactivado por defecto; activarlo cambia el comportamiento de calidad y latencia.
- Es un bundle de hardware específico: no funciona en GPU ni en CPU; una máquina sin Blackhole no puede ejecutarlo.
- El primer arranque requiere reempaquetar expertos y compilar kernels TT-NN (54 s de segunda puesta en marcha; el primer arranque es más lento), lo que complica despliegues efímeros o autoscaling.
- Licencia de pesos `nvidia-nemotron-open-model-license`: hay que revisar los términos antes de uso comercial; el Apache-2.0 solo cubre scripts y servidor.
- Proyecto comunitario independiente: no está afiliado, patrocinado ni respaldado por Tenstorrent Inc.; `Tenstorrent`, `Tensix`, `Blackhole` y `Wormhole` son marcas de Tenstorrent Inc.
- No se publican tarjetas de evaluación de calidad, sesgos ni tasas de alucinación; se recomienda evaluar la degradación de bfp4 frente a BF16 antes de ponerlo en producción.
- El changelog del 27-12-2026 introduce cambios en el formato de devolución de resultados de herramientas y en la retención de etiquetas de herramienta; conviene repull el bundle si se había descargado antes.
- Idiomas soportados no documentados: no se puede garantizar calidad más allá del inglés.

## Enlaces
- Hugging Face del bundle: https://huggingface.co/Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-30b-a3b-tt-model/
- Gestor de modelos: https://github.com/tenstorrent/tt-model-manager
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia de pesos: https://huggingface.co/Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model/blob/main/LICENSE-MODEL
